
import unittest
import sys
from pathlib import Path
from unittest.mock import patch

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = PROJECT_ROOT / "src"
sys.path.insert(0, str(SRC_DIR))

from firefox_detector import get_firefox_window
from app_errors import (
    FirefoxNotFoundError,
    FirefoxDetectionError
)


class TestFirefoxDetector(unittest.TestCase):

    def test_firefox_not_found(self):
        with patch(
            "firefox_detector.win32gui.EnumWindows"
        ) as mock_enum:

            mock_enum.side_effect = lambda callback, param: None

            with self.assertRaises(FirefoxNotFoundError):
                get_firefox_window()

    def test_firefox_detection_error(self):
        with patch(
            "firefox_detector.win32gui.EnumWindows",
            side_effect=RuntimeError("Windows API error")
        ):

            with self.assertRaises(FirefoxDetectionError):
                get_firefox_window()
                

    def test_skip_problematic_window(self):

        def mock_enum_windows(callback, param):
            # First window: simulate an error.
            callback(100, param)

            # Second window: simulate a valid Firefox window.
            callback(200, param)

        with patch(
            "firefox_detector.win32gui.EnumWindows",
            side_effect=mock_enum_windows
        ), patch(
            "firefox_detector.win32gui.IsWindowVisible",
            return_value=True
        ), patch(
            "firefox_detector.win32process.GetWindowThreadProcessId",
            side_effect=[RuntimeError("Window error"), (1, 2000)]
        ), patch(
            "firefox_detector.psutil.Process"
        ) as mock_process, patch(
            "firefox_detector.win32gui.GetClientRect",
            return_value=(0, 0, 1200, 800)
        ), patch(
            "firefox_detector.win32gui.ClientToScreen",
            side_effect=[(100, 100), (1300, 900)]
        ), patch(
            "firefox_detector.win32gui.GetWindowText",
            return_value="Firefox"
        ):

            mock_process.return_value.name.return_value = "firefox.exe"

            result = get_firefox_window()

            self.assertEqual(result["hwnd"], 200)
            self.assertEqual(result["title"], "Firefox")
            self.assertEqual(result["width"], 1200)
            self.assertEqual(result["height"], 800)


if __name__ == "__main__":
    unittest.main()
