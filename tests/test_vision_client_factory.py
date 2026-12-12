
import unittest
import sys
from pathlib import Path
from unittest.mock import patch

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = PROJECT_ROOT / "src"
sys.path.insert(0, str(SRC_DIR))

from main import create_vision_client
from vision_client import (
    ManualVisionClient,
    MockVisionClient,
    OpenAIVisionClient,
)
from app_errors import ConfigurationError


class TestVisionClientFactory(unittest.TestCase):

    def test_create_manual_client(self):
        client = create_vision_client("manual")

        self.assertIsInstance(client, ManualVisionClient)

    def test_create_mock_client(self):
        client = create_vision_client("mock")

        self.assertIsInstance(client, MockVisionClient)

    @patch.dict("os.environ", {"OPENAI_API_KEY": "test-api-key"})
    @patch("main.OpenAIVisionClient")
    def test_create_openai_client(self, mock_openai):
        create_vision_client("openai")

        mock_openai.assert_called_once_with()

    def test_unsupported_client(self):
        with self.assertRaises(ConfigurationError):
            create_vision_client("unsupported")


if __name__ == "__main__":
    unittest.main()
