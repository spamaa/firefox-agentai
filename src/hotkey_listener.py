
import time
from collections.abc import Callable

import win32con
import win32gui

from app_errors import ConfigurationError


MODIFIER_KEYS = {
    "ctrl": win32con.MOD_CONTROL,
    "alt": win32con.MOD_ALT,
    "shift": win32con.MOD_SHIFT,
    "win": win32con.MOD_WIN,
}


FUNCTION_KEYS = {
    f"f{number}": getattr(win32con, f"VK_F{number}")
    for number in range(1, 13)
}

STANDARD_KEYS = {
    **{
        chr(code).lower(): code
        for code in range(ord("A"), ord("Z") + 1)
    },
    **{
        str(number): ord(str(number))
        for number in range(10)
    },
}

def parse_hotkey(hotkey: str) -> tuple[int, int]:
    if not isinstance(hotkey, str) or not hotkey.strip():
        raise ConfigurationError("Hotkey cannot be empty.")

    parts = [part.strip().lower() for part in hotkey.split("+")]

    if any(not part for part in parts):
        raise ConfigurationError(
            f"Invalid hotkey format: {hotkey}"
        )

    modifiers = 0
    virtual_key = None

    for part in parts:
        if part in MODIFIER_KEYS:
            modifier = MODIFIER_KEYS[part]

            if modifiers & modifier:
                raise ConfigurationError(
                    f"Duplicate modifier: {part}"
                )

            modifiers |= modifier

        elif part in FUNCTION_KEYS or part in STANDARD_KEYS:
            if virtual_key is not None:
                raise ConfigurationError(
                    "Hotkey must contain exactly one virtual key."
                )

            virtual_key = (
                FUNCTION_KEYS.get(part)
                or STANDARD_KEYS.get(part)
            )

        else:
            raise ConfigurationError(
                f"Unsupported key or modifier: {part}"
            )

    if virtual_key is None:
        raise ConfigurationError(
            "Hotkey must contain one virtual key."
        )

    if modifiers == 0:
        raise ConfigurationError(
            "Hotkey must contain at least one modifier."
        )

    return modifiers, virtual_key


class HotkeyListener:
    HOTKEY_ID = 1

    def __init__(
        self,
        hotkey: str,
        callback: Callable[[], None]
    ):
        self.modifiers, self.virtual_key = parse_hotkey(hotkey)
        self.callback = callback

    def run(
        self,
        should_stop: Callable[[], bool] | None = None
    ) -> None:
        win32gui.RegisterHotKey(
            None,
            self.HOTKEY_ID,
            self.modifiers,
            self.virtual_key
        )

        try:
            while True:
                if should_stop is not None and should_stop():
                    break

                result = win32gui.PeekMessage(
                    None,
                    0,
                    0,
                    win32con.PM_REMOVE
                )

                if not result[0]:
                    time.sleep(0.01)
                    continue

                _, message_data = result
                _, message_id, wparam, _, _, _ = message_data

                if message_id == win32con.WM_QUIT:
                    break

                if (
                    message_id == win32con.WM_HOTKEY
                    and wparam == self.HOTKEY_ID
                ):
                    self.callback()

        finally:
            win32gui.UnregisterHotKey(
                None,
                self.HOTKEY_ID
            )