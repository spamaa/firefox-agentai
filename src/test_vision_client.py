
from pathlib import Path

from vision_client import MockVisionClient


def main():
    client = MockVisionClient()

    image_path = Path("captures/viewport.png")

    response = client.analyze_image(
        image_path,
        "Describe the visible browser page."
    )

    print("\nResponse:")
    print(response)


if __name__ == "__main__":
    main()
