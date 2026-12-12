
import unittest
import sys
from pathlib import Path
from unittest.mock import patch

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = PROJECT_ROOT / "src"

sys.path.insert(0, str(SRC_DIR))

from vision_client import ManualVisionClient
from app_errors import VisionInputError


class TestManualVisionClient(unittest.TestCase):

    def setUp(self):
        self.client = ManualVisionClient()

    def test_missing_image(self):
        image_path = Path("missing.png")

        with self.assertRaises(VisionInputError):
            self.client.analyze_image(
                image_path,
                "Analyze image"
            )

    def test_empty_prompt(self):
        with patch.object(Path, "is_file", return_value=True):
            with self.assertRaises(VisionInputError):
                self.client.analyze_image(
                    Path("test.png"),
                    "   "
                )

    @patch("builtins.input")
    @patch.object(Path, "is_file", return_value=True)
    def test_successful_analysis(self, mock_is_file, mock_input):
        mock_input.side_effect = [
            "",                  # Press ENTER
            "This is a test response.",
            "END"
        ]

        response = self.client.analyze_image(
            Path("test.png"),
            "Analyze image"
        )

        self.assertEqual(
            response,
            "This is a test response."
        )


if __name__ == "__main__":
    unittest.main()
