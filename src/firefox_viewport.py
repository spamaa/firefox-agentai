
from pywinauto import Desktop

from models import Region
from app_errors import (
    ViewportNotFoundError,
    ViewportDetectionError
)

def find_documents(element, results=None, depth=0, max_depth=10):
    if results is None:
        results = []

    if depth > max_depth:
        return results

    # Try to inspect the current element.
    try:
        if element.element_info.control_type == "Document":
            rect = element.rectangle()

            width = rect.right - rect.left
            height = rect.bottom - rect.top

            if width > 0 and height > 0:
                results.append({
                    "name": element.window_text(),
                    "left": rect.left,
                    "top": rect.top,
                    "right": rect.right,
                    "bottom": rect.bottom,
                    "width": width,
                    "height": height
                })

    except Exception:
        # Ignore problems with the current element.
        pass

    # Try to retrieve its children.
    try:
        children = element.children()

    except Exception:
        # Cannot inspect this subtree.
        return results

    for child in children:
        find_documents(child, results, depth + 1, max_depth)

    return results

def get_firefox_viewport(hwnd) -> Region:
    try:
        desktop = Desktop(backend="uia")
        firefox = desktop.window(handle=hwnd).wrapper_object()

        documents = find_documents(firefox)

    except Exception as exc:
        raise ViewportDetectionError(
            f"Failed to detect Firefox viewport: {exc}"
        ) from exc

    if not documents:
        raise ViewportNotFoundError(
            "Firefox viewport not found."
        )

    document = documents[0]

    width = document["width"]
    height = document["height"]

    if width <= 0 or height <= 0:
        raise ViewportNotFoundError(
            "Firefox viewport has invalid dimensions."
        )

    return Region(
        left=document["left"],
        top=document["top"],
        width=width,
        height=height
    )

