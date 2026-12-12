import mss
from PIL import Image


def capture_region(region, output_path):
    with mss.mss() as sct:
        screenshot = sct.grab(region)

        image = Image.frombytes(
            "RGB",
            screenshot.size,
            screenshot.rgb
        )

        image.save(output_path, "PNG")