import base64
import os
import sys
import unittest
import httpx2

from openai import APIConnectionError
from pathlib import Path
from unittest.mock import patch, MagicMock

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = PROJECT_ROOT / "src"
sys.path.insert(0, str(SRC_DIR))

from vision_client import OpenAIVisionClient
from app_errors import (
    VisionConfigurationError,
    VisionInputError,
    VisionAPIError,
)

class TestOpenAIVisionClient(unittest.TestCase):

    @patch.dict(os.environ, {}, clear=True)
    @patch("vision_client.OpenAI")
    def test_missing_api_key(self, mock_openai):
        with self.assertRaises(VisionConfigurationError):
            OpenAIVisionClient()

        mock_openai.assert_not_called()

    @patch.dict(os.environ, {"OPENAI_API_KEY": "test-api-key"})
    @patch("vision_client.OpenAI")
    def test_successful_initialization(self, mock_openai):
        mock_client = MagicMock()
        mock_openai.return_value = mock_client

        client = OpenAIVisionClient()

        mock_openai.assert_called_once_with(
            api_key="test-api-key"
        )

        self.assertEqual(client.model, "gpt-4.1-mini")
        self.assertIs(client.client, mock_client)

    @patch.dict(os.environ, {"OPENAI_API_KEY": "test-api-key"})
    @patch("vision_client.OpenAI")
    def test_custom_model(self, mock_openai):
        client = OpenAIVisionClient(model="gpt-4.1")

        self.assertEqual(client.model, "gpt-4.1")

    @patch.dict(os.environ, {"OPENAI_API_KEY": "test-api-key"})
    @patch("vision_client.OpenAI")
    def test_missing_image_file(self, mock_openai):

        client = OpenAIVisionClient()

        image_path = Path("nonexistent_image.png")

        with self.assertRaises(VisionInputError):
            client.analyze_image(
                image_path=image_path,
                prompt="Analyze this image."
            )

        client.client.responses.create.assert_not_called()


    @patch.dict(os.environ, {"OPENAI_API_KEY": "test-api-key"})
    @patch("vision_client.OpenAI")
    def test_empty_prompt(self, mock_openai):

        client = OpenAIVisionClient()

        image_path = Path(__file__).parent / "test_image.png"
        image_path.touch()

        try:
            with self.assertRaises(VisionInputError):
                client.analyze_image(
                    image_path=image_path,
                    prompt="   "
                )

            client.client.responses.create.assert_not_called()

        finally:
            image_path.unlink(missing_ok=True)



    @patch.dict(os.environ, {"OPENAI_API_KEY": "test-api-key"})
    @patch("vision_client.OpenAI")
    def test_successful_image_analysis(self, mock_openai):

        client = OpenAIVisionClient()

        image_path = Path(__file__).parent / "test_image.png"
        image_content = b"\x89PNG\r\n\x1a\nTEST_IMAGE_DATA"
        image_path.write_bytes(image_content)

        mock_response = MagicMock()
        mock_response.output_text = "This is a test response."

        client.client.responses.create.return_value = mock_response

        try:
            result = client.analyze_image(
                image_path=image_path,
                prompt="Analyze this image."
            )

            self.assertEqual(result, "This is a test response.")

            client.client.responses.create.assert_called_once()

            call_args = client.client.responses.create.call_args

            self.assertEqual(
                call_args.kwargs["model"],
                "gpt-4.1-mini"
            )

            request_content = call_args.kwargs["input"][0]["content"]

            self.assertEqual(
                request_content[0]["type"],
                "input_text"
            )

            self.assertEqual(
                request_content[0]["text"],
                "Analyze this image."
            )

            self.assertEqual(
                request_content[1]["type"],
                "input_image"
            )

            image_url = request_content[1]["image_url"]

            self.assertTrue(
                image_url.startswith("data:image/png;base64,")
            )

            encoded_image = image_url.split(",", 1)[1]

            decoded_image = base64.b64decode(encoded_image)

            self.assertEqual(decoded_image, image_content)

        finally:
            image_path.unlink(missing_ok=True)


    @patch.dict(os.environ, {"OPENAI_API_KEY": "test-api-key"})
    @patch("vision_client.OpenAI")
    def test_api_error(self, mock_openai):

        client = OpenAIVisionClient()

        image_path = Path(__file__).parent / "test_image.png"
        image_path.write_bytes(b"TEST_IMAGE_DATA")

        request = httpx2.Request(
            "POST",
            "https://api.openai.com/v1/responses"
        )

        client.client.responses.create.side_effect = (
            APIConnectionError(request=request)
        )

        try:
            with self.assertRaises(VisionAPIError):
                client.analyze_image(
                    image_path=image_path,
                    prompt="Analyze this image."
                )

        finally:
            image_path.unlink(missing_ok=True)




    @patch.dict(os.environ, {"OPENAI_API_KEY": "test-api-key"})
    @patch("vision_client.OpenAI")
    def test_empty_api_response(self, mock_openai):

        client = OpenAIVisionClient()

        image_path = Path(__file__).parent / "test_image.png"
        image_path.write_bytes(b"TEST_IMAGE_DATA")

        mock_response = MagicMock()
        mock_response.output_text = ""

        client.client.responses.create.return_value = mock_response

        try:
            with self.assertRaises(VisionAPIError):
                client.analyze_image(
                    image_path=image_path,
                    prompt="Analyze this image."
                )

        finally:
            image_path.unlink(missing_ok=True)
            
            

if __name__ == "__main__":
    unittest.main()
