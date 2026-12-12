
import unittest
import sys
from pathlib import Path
from unittest.mock import patch, MagicMock

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = PROJECT_ROOT / "src"

sys.path.insert(0, str(SRC_DIR))

from models import Region
from app_errors import ScreenCaptureError
from screen_capture import capture_region


class TestScreenCapture(unittest.TestCase):

    def test_invalid_region(self):
        region = Region(
            left=0,
            top=0,
            width=0,
            height=100
        )

        with self.assertRaises(ScreenCaptureError):
            capture_region(region, Path("test.png"))

    @patch("screen_capture.mss.mss")
    def test_capture_failure(self, mock_mss):
        mock_mss.side_effect = RuntimeError(
            "Simulated capture failure"
        )

        region = Region(
            left=0,
            top=0,
            width=800,
            height=600
        )

        with self.assertRaises(ScreenCaptureError):
            capture_region(region, Path("test.png"))

    @patch("screen_capture.Image.frombytes")
    @patch("screen_capture.mss.mss")
    def test_successful_capture(
        self,
        mock_mss,
        mock_frombytes
    ):
        region = Region(
            left=10,
            top=20,
            width=800,
            height=600
        )

        output_path = Path("test.png")

        mock_sct = MagicMock()
        mock_mss.return_value.__enter__.return_value = mock_sct

        mock_screenshot = MagicMock()
        mock_screenshot.size = (800, 600)
        mock_screenshot.rgb = b"fake image data"

        mock_sct.grab.return_value = mock_screenshot

        mock_image = MagicMock()
        mock_frombytes.return_value = mock_image

        result = capture_region(region, output_path)

        self.assertEqual(result, output_path)

        mock_sct.grab.assert_called_once_with({
            "left": 10,
            "top": 20,
            "width": 800,
            "height": 600
        })

        mock_image.save.assert_called_once_with(
            output_path,
            "PNG"
        )


if __name__ == "__main__":
    unittest.main()
