
import unittest
import sys
from pathlib import Path
from unittest.mock import patch, MagicMock

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = PROJECT_ROOT / "src"
sys.path.insert(0, str(SRC_DIR))

import main as app


class TestMain(unittest.TestCase):

    @patch("main.threading.Thread")
    @patch("main.ConsoleExitListener")
    @patch("main.HotkeyListener")
    @patch("main.load_config")
    @patch("main.create_vision_client")
    @patch("main.get_firefox_window")
    @patch("main.get_firefox_viewport")
    @patch("main.capture_region")
    def test_main_creates_vision_client(
        self,
        mock_capture,
        mock_viewport,
        mock_window,
        mock_create_client,
        mock_load_config,
        mock_listener_class,
        mock_exit_listener_class,
        mock_thread_class
    ):
        # Arrange
        mock_load_config.return_value = {
            "prompt": "Test prompt",
            "viewport_path": "captures/test.png",
            "vision_client": "mock",
            "hotkey": "ctrl+alt+f12",
            "exit_hotkey": "ctrl+c"
        }

        mock_window.return_value = {"hwnd": 123}

        mock_viewport.return_value = MagicMock(
            width=800,
            height=600
        )

        mock_client = MagicMock()
        mock_client.analyze_image.return_value = "Test response"

        mock_create_client.return_value = mock_client

        mock_thread_class.return_value.start.side_effect = (
            lambda: mock_thread_class.call_args.kwargs["target"]()
        )

        mock_listener_class.return_value.run.side_effect = (
            lambda poll_callback: mock_listener_class.call_args.args[1]()
        )

        # Act
        app.main()

        # Assert
        mock_create_client.assert_called_once_with("mock")
        mock_listener_class.assert_called_once_with(
            "ctrl+alt+f12",
            unittest.mock.ANY
        )

        mock_exit_listener_class.assert_called_once_with("ctrl+c")
        mock_exit_listener_class.return_value.start.assert_called_once()
        mock_exit_listener_class.return_value.stop.assert_called_once()

        mock_listener_class.return_value.run.assert_called_once_with(
            mock_exit_listener_class.return_value.poll
        )

        mock_thread_class.assert_called_once()
        mock_capture.assert_called_once()
        mock_client.analyze_image.assert_called_once()

    @patch("main.threading.Thread")
    @patch("main.ConsoleExitListener")
    @patch("main.HotkeyListener")
    @patch("main.load_config")
    @patch("main.create_vision_client")
    @patch("main.get_firefox_window")
    @patch("main.get_firefox_viewport")
    @patch("main.capture_region")
    def test_main_uses_provided_vision_client(
        self,
        mock_capture,
        mock_viewport,
        mock_window,
        mock_create_client,
        mock_load_config,
        mock_listener_class,
        mock_exit_listener_class,
        mock_thread_class
    ):
        # Arrange
        mock_load_config.return_value = {
            "prompt": "Test prompt",
            "viewport_path": "captures/test.png",
            "vision_client": "mock",
            "hotkey": "ctrl+alt+f12",
            "exit_hotkey": "ctrl+c"
        }

        mock_window.return_value = {"hwnd": 123}

        mock_viewport.return_value = MagicMock(
            width=800,
            height=600
        )

        provided_client = MagicMock()
        provided_client.analyze_image.return_value = "Provided response"

        mock_thread_class.return_value.start.side_effect = (
            lambda: mock_thread_class.call_args.kwargs["target"]()
        )

        mock_listener_class.return_value.run.side_effect = (
            lambda poll_callback: mock_listener_class.call_args.args[1]()
        )

        # Act
        app.main(provided_client)

        # Assert
        mock_create_client.assert_not_called()

        mock_listener_class.assert_called_once_with(
            "ctrl+alt+f12",
            unittest.mock.ANY
        )

        mock_exit_listener_class.assert_called_once_with("ctrl+c")
        mock_exit_listener_class.return_value.start.assert_called_once()
        mock_exit_listener_class.return_value.stop.assert_called_once()

        mock_listener_class.return_value.run.assert_called_once_with(
            mock_exit_listener_class.return_value.poll
        )

        mock_thread_class.assert_called_once()
        mock_capture.assert_called_once()
        provided_client.analyze_image.assert_called_once()


if __name__ == "__main__":
    unittest.main()
