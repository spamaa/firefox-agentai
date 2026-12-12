
from pathlib import Path

from firefox_detector import get_firefox_window
from inspect_firefox_uia import find_documents
from screen_capture import capture_region

from pywinauto import Desktop


def main():
    window = get_firefox_window()

    if window is None:
        print("Firefox window not found.")
        return

    desktop = Desktop(backend="uia")

    firefox = desktop.window(
        handle=window["hwnd"]
    ).wrapper_object()

    documents = find_documents(firefox)

    if not documents:
        print("No documents found.")
        return

    document = documents[0]

    region = {
        "left": document["left"],
        "top": document["top"],
        "width": document["width"],
        "height": document["height"]
    }

    output_dir = Path("captures")
    output_dir.mkdir(exist_ok=True)

    output_path = output_dir / "viewport.png"

    capture_region(region, str(output_path))

    print(f"Viewport saved: {output_path}")
    print(f"Region: {region}")


if __name__ == "__main__":
    main()
