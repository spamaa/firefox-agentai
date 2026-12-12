import unittest
import sys
import json
from pathlib import Path
from tempfile import TemporaryDirectory

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = PROJECT_ROOT / "src"
sys.path.insert(0, str(SRC_DIR))

from main import load_config
from app_errors import ConfigurationError


class TestLoadConfig(unittest.TestCase):

    def setUp(self):
        self.temp_dir = TemporaryDirectory()
        self.config_path = Path(self.temp_dir.name) / "config.json"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_config_file_not_found(self):
        with self.assertRaises(ConfigurationError):
            load_config(self.config_path)

    def test_invalid_json(self):
        self.config_path.write_text(
            "{ invalid json }",
            encoding="utf-8"
        )

        with self.assertRaises(ConfigurationError):
            load_config(self.config_path)

    def test_config_is_not_json_object(self):
        self.config_path.write_text(
            json.dumps(["prompt", "viewport_path"]),
            encoding="utf-8"
        )

        with self.assertRaises(ConfigurationError):
            load_config(self.config_path)

    def test_empty_prompt(self):
        config = {
            "prompt": "   ",
            "viewport_path": "captures/viewport.png",
            "vision_client": "manual",
            "hotkey": "ctrl+alt+f12",
            "exit_hotkey": "ctrl+c"
        }

        self.config_path.write_text(
            json.dumps(config),
            encoding="utf-8"
        )

        with self.assertRaises(ConfigurationError):
            load_config(self.config_path)

    def test_empty_viewport_path(self):
        config = {
            "prompt": "Analyze the image",
            "viewport_path": "",
            "vision_client": "manual",
            "hotkey": "ctrl+alt+f12",
            "exit_hotkey": "ctrl+c"
        }

        self.config_path.write_text(
            json.dumps(config),
            encoding="utf-8"
        )

        with self.assertRaises(ConfigurationError):
            load_config(self.config_path)

    def test_missing_hotkey(self):
        config = {
            "prompt": "Analyze the image",
            "viewport_path": "captures/viewport.png",
            "vision_client": "manual",
            "exit_hotkey": "ctrl+c"
        }

        self.config_path.write_text(
            json.dumps(config),
            encoding="utf-8"
        )

        with self.assertRaises(ConfigurationError):
            load_config(self.config_path)

    def test_empty_hotkey(self):
        config = {
            "prompt": "Analyze the image",
            "viewport_path": "captures/viewport.png",
            "vision_client": "manual",
            "hotkey": "   ",
            "exit_hotkey": "ctrl+c"
        }

        self.config_path.write_text(
            json.dumps(config),
            encoding="utf-8"
        )

        with self.assertRaises(ConfigurationError):
            load_config(self.config_path)

    def test_missing_exit_hotkey(self):
        config = {
            "prompt": "Analyze the image",
            "viewport_path": "captures/viewport.png",
            "vision_client": "manual",
            "hotkey": "ctrl+alt+f12"
        }

        self.config_path.write_text(
            json.dumps(config),
            encoding="utf-8"
        )

        with self.assertRaises(ConfigurationError):
            load_config(self.config_path)

    def test_empty_exit_hotkey(self):
        config = {
            "prompt": "Analyze the image",
            "viewport_path": "captures/viewport.png",
            "vision_client": "manual",
            "hotkey": "ctrl+alt+f12",
            "exit_hotkey": "   "
        }

        self.config_path.write_text(
            json.dumps(config),
            encoding="utf-8"
        )

        with self.assertRaises(ConfigurationError):
            load_config(self.config_path)

    def test_valid_config(self):
        expected_config = {
            "prompt": "Analyze the image",
            "viewport_path": "captures/viewport.png",
            "vision_client": "manual",
            "hotkey": "ctrl+alt+f12",
            "exit_hotkey": "ctrl+c"
        }

        self.config_path.write_text(
            json.dumps(expected_config),
            encoding="utf-8"
        )

        result = load_config(self.config_path)

        self.assertEqual(result, expected_config)


if __name__ == "__main__":
    unittest.main()