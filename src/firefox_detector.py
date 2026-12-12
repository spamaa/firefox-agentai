import win32gui
import win32process
import psutil


def get_firefox_window():
    windows = []

    def callback(hwnd, _):
        if not win32gui.IsWindowVisible(hwnd):
            return True

        _, pid = win32process.GetWindowThreadProcessId(hwnd)

        try:
            process = psutil.Process(pid)

            if process.name().lower() == "firefox.exe":
                rect = win32gui.GetClientRect(hwnd)

                left, top = win32gui.ClientToScreen(
                    hwnd, (rect[0], rect[1])
                )

                right, bottom = win32gui.ClientToScreen(
                    hwnd, (rect[2], rect[3])
                )

                windows.append({
                    "hwnd": hwnd,
                    "title": win32gui.GetWindowText(hwnd),
                    "left": left,
                    "top": top,
                    "width": right - left,
                    "height": bottom - top
                })

        except psutil.Error:
            pass

        return True

    win32gui.EnumWindows(callback, None)

    return windows[0] if windows else None
