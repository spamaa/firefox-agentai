import unittest
import sys
from pathlib import Path
from unittest.mock import Mock, patch

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = PROJECT_ROOT / "src"
sys.path.insert(0, str(SRC_DIR))

import win32con

import hotkey_listener
from hotkey_listener import (
    HotkeyListener,
    parse_hotkey,
)
from app_errors import ConfigurationError


class TestParseHotkey(unittest.TestCase):

    def test_valid_hotkey(self):
        modifiers, virtual_key = parse_hotkey("ctrl+alt+f12")

        expected_modifiers = (
            win32con.MOD_CONTROL | win32con.MOD_ALT
        )

        self.assertEqual(modifiers, expected_modifiers)
        self.assertEqual(virtual_key, win32con.VK_F12)

    def test_case_insensitive_hotkey(self):
        modifiers, virtual_key = parse_hotkey("CTRL+ALT+F12")

        self.assertEqual(
            modifiers,
            win32con.MOD_CONTROL | win32con.MOD_ALT
        )
        self.assertEqual(virtual_key, win32con.VK_F12)

    def test_missing_modifier(self):
        with self.assertRaises(ConfigurationError):
            parse_hotkey("f12")

    def test_unsupported_modifier(self):
        with self.assertRaises(ConfigurationError):
            parse_hotkey("ctrl+super+f12")

    def test_unsupported_key(self):
        with self.assertRaises(ConfigurationError):
            parse_hotkey("ctrl+alt+home")

    def test_duplicate_modifier(self):
        with self.assertRaises(ConfigurationError):
            parse_hotkey("ctrl+ctrl+f12")

    def test_empty_hotkey(self):
        with self.assertRaises(ConfigurationError):
            parse_hotkey("")

    def test_invalid_format(self):
        with self.assertRaises(ConfigurationError):
            parse_hotkey("ctrl++f12")



    def test_modifier_order_does_not_matter(self):
        combinations = [
            "ctrl+alt+f12",
            "ctrl+f12+alt",
            "alt+ctrl+f12",
            "alt+f12+ctrl",
            "f12+ctrl+alt",
            "f12+alt+ctrl"
        ]

        expected = parse_hotkey("ctrl+alt+f12")

        for combination in combinations:
            with self.subTest(combination=combination):
                self.assertEqual(
                    parse_hotkey(combination),
                    expected
                )

    def test_missing_virtual_key(self):
        with self.assertRaises(ConfigurationError):
            parse_hotkey("ctrl+alt")

    def test_multiple_virtual_keys(self):
        with self.assertRaises(ConfigurationError):
            parse_hotkey("ctrl+f11+f12")

    def test_missing_modifier(self):
        with self.assertRaises(ConfigurationError):
            parse_hotkey("f12")




class TestHotkeyListener(unittest.TestCase):

    def setUp(self):
        self.callback = Mock()
        self.listener = HotkeyListener(
            "ctrl+alt+f12",
            self.callback
        )

    def test_registers_hotkey_and_invokes_callback(self):
        hotkey_message = (
            1,
            (
                0,
                win32con.WM_HOTKEY,
                self.listener.HOTKEY_ID,
                0,
                0,
                (0, 0)
            )
        )

        quit_message = (
            1,
            (
                0,
                win32con.WM_QUIT,
                0,
                0,
                0,
                (0, 0)
            )
        )

        with (
            patch.object(
                hotkey_listener.win32gui,
                "RegisterHotKey"
            ) as register,
            patch.object(
                hotkey_listener.win32gui,
                "PeekMessage",
                side_effect=[hotkey_message, quit_message]
            ),
            patch.object(
                hotkey_listener.win32gui,
                "UnregisterHotKey"
            ) as unregister
        ):
            self.listener.run()

        register.assert_called_once_with(
            None,
            HotkeyListener.HOTKEY_ID,
            win32con.MOD_CONTROL | win32con.MOD_ALT,
            win32con.VK_F12
        )

        self.callback.assert_called_once_with()

        unregister.assert_called_once_with(
            None,
            HotkeyListener.HOTKEY_ID
        )

    def test_wm_quit_stops_listener(self):
        quit_message = (
            1,
            (
                0,
                win32con.WM_QUIT,
                0,
                0,
                0,
                (0, 0)
            )
        )

        with (
            patch.object(
                hotkey_listener.win32gui,
                "RegisterHotKey"
            ),
            patch.object(
                hotkey_listener.win32gui,
                "PeekMessage",
                return_value=quit_message
            ),
            patch.object(
                hotkey_listener.win32gui,
                "UnregisterHotKey"
            ) as unregister
        ):
            self.listener.run()

        self.callback.assert_not_called()
        unregister.assert_called_once()

    def test_empty_queue_does_not_stop_listener(self):
        empty_queue = (
            0,
            (0, 0, 0, 0, 0, (0, 0))
        )

        quit_message = (
            1,
            (
                0,
                win32con.WM_QUIT,
                0,
                0,
                0,
                (0, 0)
            )
        )

        with (
            patch.object(
                hotkey_listener.win32gui,
                "RegisterHotKey"
            ),
            patch.object(
                hotkey_listener.win32gui,
                "PeekMessage",
                side_effect=[empty_queue, quit_message]
            ) as peek_message,
            patch.object(
                hotkey_listener.win32gui,
                "UnregisterHotKey"
            ) as unregister,
            patch.object(
                hotkey_listener.time,
                "sleep"
            ) as sleep
        ):
            self.listener.run()

        self.callback.assert_not_called()
        self.assertEqual(peek_message.call_count, 2)
        sleep.assert_called_once_with(0.01)
        unregister.assert_called_once()

    def test_registration_error_is_propagated(self):
        with (
            patch.object(
                hotkey_listener.win32gui,
                "RegisterHotKey",
                side_effect=OSError("Hotkey registration failed")
            ),
            patch.object(
                hotkey_listener.win32gui,
                "UnregisterHotKey"
            ) as unregister
        ):
            with self.assertRaisesRegex(
                OSError,
                "Hotkey registration failed"
            ):
                self.listener.run()

        unregister.assert_not_called()

    def test_other_message_is_ignored(self):
        other_message = (
            1,
            (
                0,
                win32con.WM_USER,
                123,
                456,
                0,
                (0, 0)
            )
        )

        quit_message = (
            1,
            (
                0,
                win32con.WM_QUIT,
                0,
                0,
                0,
                (0, 0)
            )
        )

        with (
            patch.object(
                hotkey_listener.win32gui,
                "RegisterHotKey"
            ),
            patch.object(
                hotkey_listener.win32gui,
                "PeekMessage",
                side_effect=[other_message, quit_message]
            ),
            patch.object(
                hotkey_listener.win32gui,
                "UnregisterHotKey"
            ) as unregister
        ):
            self.listener.run()

        self.callback.assert_not_called()
        unregister.assert_called_once_with(
            None,
            self.listener.HOTKEY_ID
        )

        
    
if __name__ == "__main__":
    unittest.main()
