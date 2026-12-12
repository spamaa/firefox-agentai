
import win32gui
import win32process
import psutil

from app_errors import (
    FirefoxNotFoundError,
    FirefoxDetectionError
)


def get_firefox_window():
    windows = []

    def callback(hwnd, _):
        try:
            if not win32gui.IsWindowVisible(hwnd):
                return True

            _, pid = win32process.GetWindowThreadProcessId(hwnd)

            process = psutil.Process(pid)

            if process.name().lower() != "firefox.exe":
                return True

            rect = win32gui.GetClientRect(hwnd)

            left, top = win32gui.ClientToScreen(
                hwnd, (rect[0], rect[1])
            )

            right, bottom = win32gui.ClientToScreen(
                hwnd, (rect[2], rect[3])
            )

            width = right - left
            height = bottom - top

            if width <= 0 or height <= 0:
                return True

            windows.append({
                "hwnd": hwnd,
                "title": win32gui.GetWindowText(hwnd),
                "left": left,
                "top": top,
                "width": width,
                "height": height
            })

        except psutil.Error:
            # Process may have terminated or become inaccessible.
            pass

        except Exception:
            # Ignore problems related to a single window.
            pass

        return True

    try:
        win32gui.EnumWindows(callback, None)

    except Exception as exc:
        raise FirefoxDetectionError(
            f"Failed to enumerate Firefox windows: {exc}"
        ) from exc

    if not windows:
        raise FirefoxNotFoundError(
            "Firefox window not found."
        )

    return windows[0]
