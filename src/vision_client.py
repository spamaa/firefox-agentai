import base64
import os

from abc import ABC, abstractmethod
from pathlib import Path

from openai import APIError, OpenAI

from app_errors import (
    VisionAPIError,
    VisionConfigurationError,
    VisionInputError,
)

class VisionClient(ABC):
    """
    Abstract interface for image analysis clients.
    """

    @abstractmethod
    def analyze_image(
        self,
        image_path: Path,
        prompt: str
    ) -> str:
        """
        Analyze an image and return a textual response.
        """
        pass


class MockVisionClient(VisionClient):
    """
    Mock implementation used for development without API access.
    """

    def analyze_image(
        self,
        image_path: Path,
        prompt: str
    ) -> str:

        if not image_path.is_file():
            raise VisionInputError(
                f"Image file not found: {image_path}"
            )

        if not prompt.strip():
            raise VisionInputError(
                "Prompt cannot be empty."
            )

        print("[MOCK] Image analysis requested.")
        print(f"[MOCK] Image: {image_path}")
        print(f"[MOCK] Prompt: {prompt}")

        return (
            "[MOCK RESPONSE]\n"
            "This is a simulated response from VisionClient.\n"
            "No actual image analysis was performed."
        )


class ManualVisionClient(VisionClient):
    """
    Manual implementation used to test prompts in OpenAI Playground.
    """

    def analyze_image(
        self,
        image_path: Path,
        prompt: str
    ) -> str:

        if not image_path.is_file():
            raise VisionInputError(
                f"Image file not found: {image_path}"
            )

        if not prompt.strip():
            raise VisionInputError(
                "Prompt cannot be empty."
            )
    
        print("\n[MANUAL] Image analysis requested.")
        print(f"[MANUAL] Image path: {image_path}")

        print("\n========== PROMPT BEGIN ==========")
        print(prompt)
        print("=========== PROMPT END ===========")

        print("\nUpload the image to OpenAI Playground.")
        print("Copy the prompt above and submit it.")

        input("\nPress ENTER when you are ready to paste the response...")

        print("\nPaste the model response below.")
        print("Enter a line containing only END to finish.\n")

        response_lines = []

        while True:
            line = input()

            if line.strip() == "END":
                break

            response_lines.append(line)

        return "\n".join(response_lines)

class OpenAIVisionClient(VisionClient):
    """
    OpenAI implementation used for image analysis.
    """

    def __init__(self, model: str = "gpt-4.1-mini"):
        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise VisionConfigurationError(
                "Environment variable OPENAI_API_KEY is not set."
            )

        self.model = model
        self.client = OpenAI(api_key=api_key)
        

    def analyze_image(
        self,
        image_path: Path,
        prompt: str
    ) -> str:

        # 1. Validate input
        if not image_path.is_file():
            raise VisionInputError(
                f"Image file not found: {image_path}"
            )

        if not prompt.strip():
            raise VisionInputError(
                "Prompt cannot be empty."
            )

        # 2. Read and encode image
        try:
            with image_path.open("rb") as image_file:
                image_data = base64.b64encode(
                    image_file.read()
                ).decode("utf-8")

        except OSError as exc:
            raise VisionInputError(
                f"Failed to read image: {exc}"
            ) from exc

        image_url = f"data:image/png;base64,{image_data}"

        # 3. Send request to OpenAI
        try:
            response = self.client.responses.create(
                model=self.model,
                input=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "input_text",
                                "text": prompt
                            },
                            {
                                "type": "input_image",
                                "image_url": image_url
                            }
                        ]
                    }
                ]
            )

        except APIError as exc:
            raise VisionAPIError(
                f"OpenAI API request failed: {exc}"
            ) from exc

        # 4. Extract textual response
        result = response.output_text

        if not result or not result.strip():
            raise VisionAPIError(
                "OpenAI API returned an empty response."
            )

        return result
