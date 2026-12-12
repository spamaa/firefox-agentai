
import sys
from pathlib import Path
import unittest
from types import SimpleNamespace
from unittest.mock import patch, MagicMock

import win32con
import win32console

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = PROJECT_ROOT / "src"
sys.path.insert(0, str(SRC_DIR))

from app_errors import ConfigurationError
from console_exit_listener import ConsoleExitListener


class TestConsoleExitListener(unittest.TestCase):

    def setUp(self):
        self.stdin = MagicMock()

        self.get_std_handle_patcher = patch(
            "console_exit_listener.win32console.GetStdHandle",
            return_value=self.stdin
        )

        self.get_std_handle = self.get_std_handle_patcher.start()
        self.addCleanup(self.get_std_handle_patcher.stop)

    def create_listener(self, hotkey="ctrl+c"):
        return ConsoleExitListener(hotkey)

    def create_key_event(
        self,
        key=ord("C"),
        key_down=True,
        control_state=0x0008,
        event_type=None
    ):
        if event_type is None:
            event_type = win32console.KEY_EVENT

        return SimpleNamespace(
            EventType=event_type,
            KeyDown=key_down,
            VirtualKeyCode=key,
            ControlKeyState=control_state
        )

    def test_initialization(self):
        listener = self.create_listener()

        self.assertEqual(listener.virtual_key, ord("C"))
        self.assertEqual(listener.modifiers, win32con.MOD_CONTROL)

        self.get_std_handle.assert_called_once_with(
            win32console.STD_INPUT_HANDLE
        )

    def test_windows_modifier_is_rejected(self):
        with self.assertRaises(ConfigurationError):
            self.create_listener("win+c")

    def test_start_disables_processed_input(self):
        listener = self.create_listener()

        original_mode = 0x0007
        self.stdin.GetConsoleMode.return_value = original_mode

        listener.start()

        self.assertEqual(listener.original_mode, original_mode)

        self.stdin.SetConsoleMode.assert_called_once_with(
            original_mode & ~win32console.ENABLE_PROCESSED_INPUT
        )

    def test_stop_restores_original_mode(self):
        listener = self.create_listener()
        listener.original_mode = 0x0007

        listener.stop()

        self.stdin.SetConsoleMode.assert_called_once_with(0x0007)
        self.assertIsNone(listener.original_mode)

    def test_stop_without_start_does_nothing(self):
        listener = self.create_listener()

        listener.stop()

        self.stdin.SetConsoleMode.assert_not_called()

    def test_poll_returns_false_when_no_events(self):
        listener = self.create_listener()

        self.stdin.GetNumberOfConsoleInputEvents.return_value = 0

        self.assertFalse(listener.poll())

        self.stdin.ReadConsoleInput.assert_not_called()

    def test_poll_detects_configured_hotkey(self):
        listener = self.create_listener("ctrl+c")

        event = self.create_key_event()

        self.stdin.GetNumberOfConsoleInputEvents.return_value = 1
        self.stdin.ReadConsoleInput.return_value = [event]

        self.assertTrue(listener.poll())

    def test_poll_ignores_key_up_event(self):
        listener = self.create_listener()

        event = self.create_key_event(key_down=False)

        self.stdin.GetNumberOfConsoleInputEvents.return_value = 1
        self.stdin.ReadConsoleInput.return_value = [event]

        self.assertFalse(listener.poll())

    def test_poll_ignores_different_key(self):
        listener = self.create_listener()

        event = self.create_key_event(key=ord("V"))

        self.stdin.GetNumberOfConsoleInputEvents.return_value = 1
        self.stdin.ReadConsoleInput.return_value = [event]

        self.assertFalse(listener.poll())

    def test_poll_ignores_different_modifier(self):
        listener = self.create_listener()

        event = self.create_key_event(control_state=0x0002)

        self.stdin.GetNumberOfConsoleInputEvents.return_value = 1
        self.stdin.ReadConsoleInput.return_value = [event]

        self.assertFalse(listener.poll())

    def test_poll_ignores_non_key_event(self):
        listener = self.create_listener()

        event = self.create_key_event(
            event_type=win32console.KEY_EVENT + 1
        )

        self.stdin.GetNumberOfConsoleInputEvents.return_value = 1
        self.stdin.ReadConsoleInput.return_value = [event]

        self.assertFalse(listener.poll())


if __name__ == "__main__":
    unittest.main()
