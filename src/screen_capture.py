import mss
from pathlib import Path
from PIL import Image

from models import Region
from app_errors import ScreenCaptureError


def capture_region(region: Region, output_path: Path) -> Path:
    if region.width <= 0 or region.height <= 0:
        raise ScreenCaptureError("Invalid capture region.")

    try:
        with mss.mss() as sct:
            screenshot = sct.grab({
                "left": region.left,
                "top": region.top,
                "width": region.width,
                "height": region.height
            })

            image = Image.frombytes(
                "RGB",
                screenshot.size,
                screenshot.rgb
            )

            image.save(output_path, "PNG")

        return output_path

    except Exception as exc:
        raise ScreenCaptureError(
            f"Failed to capture screen: {exc}"
        ) from exc