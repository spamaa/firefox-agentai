
import win32console
import win32con

from app_errors import ConfigurationError
from hotkey_listener import parse_hotkey


CTRL_MASK = 0x000C
ALT_MASK = 0x0003
SHIFT_MASK = 0x0010


class ConsoleExitListener:

    def __init__(self, hotkey: str):
        self.modifiers, self.virtual_key = parse_hotkey(hotkey)

        if self.modifiers & win32con.MOD_WIN:
            raise ConfigurationError(
                "Windows key modifier is not supported "
                "for console exit hotkeys."
            )

        self.stdin = win32console.GetStdHandle(
            win32console.STD_INPUT_HANDLE
        )

        self.original_mode = None

    def start(self) -> None:
        self.original_mode = self.stdin.GetConsoleMode()

        new_mode = (
            self.original_mode
            & ~win32console.ENABLE_PROCESSED_INPUT
        )

        self.stdin.SetConsoleMode(new_mode)

    def stop(self) -> None:
        if self.original_mode is not None:
            self.stdin.SetConsoleMode(self.original_mode)
            self.original_mode = None

    def poll(self) -> bool:
        event_count = self.stdin.GetNumberOfConsoleInputEvents()

        if event_count == 0:
            return False

        events = self.stdin.ReadConsoleInput(event_count)

        for event in events:
            if event.EventType != win32console.KEY_EVENT:
                continue

            if not event.KeyDown:
                continue

            if event.VirtualKeyCode != self.virtual_key:
                continue

            control_state = event.ControlKeyState
            modifiers = 0

            if control_state & CTRL_MASK:
                modifiers |= win32con.MOD_CONTROL

            if control_state & ALT_MASK:
                modifiers |= win32con.MOD_ALT

            if control_state & SHIFT_MASK:
                modifiers |= win32con.MOD_SHIFT

            if modifiers == self.modifiers:
                return True

        return False
