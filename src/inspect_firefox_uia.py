
from pywinauto import Desktop

from firefox_detector import get_firefox_window

def is_selected_tab(element):
    try:
        return element.iface_selection_item.CurrentIsSelected
    except Exception:
        return False
        
        
def inspect_element(element, depth=0, max_depth=10):
    if depth > max_depth:
        return

    indent = "  " * depth

    try:
        name = element.window_text()
        control_type = element.element_info.control_type
        class_name = element.class_name()
        rect = element.rectangle()

        width = rect.right - rect.left
        height = rect.bottom - rect.top

        print(
            f"{indent}{control_type}: {name!r} "
            f"[{class_name}] "
            f"({rect.left}, {rect.top}, "
            f"{width}x{height})"
        )

        # Pomijamy nieaktywne zakładki.
        if control_type == "TabItem":
            if not is_selected_tab(element):
                return

        for child in element.children():
            inspect_element(child, depth + 1, max_depth)

    except Exception as exc:
        print(f"{indent}Error: {exc}")



def find_documents(element, results=None, depth=0, max_depth=10):
    if results is None:
        results = []

    if depth > max_depth:
        return results

    try:
        if element.element_info.control_type == "Document":
            rect = element.rectangle()

            results.append({
                "name": element.window_text(),
                "left": rect.left,
                "top": rect.top,
                "right": rect.right,
                "bottom": rect.bottom,
                "width": rect.right - rect.left,
                "height": rect.bottom - rect.top
            })

        for child in element.children():
            find_documents(child, results, depth + 1, max_depth)

    except Exception as exc:
        print(f"Error: {exc}")

    return results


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

    print("\nFound documents:")

    for document in documents:
        print(document)

#    print("Firefox UI Automation tree:")
#    inspect_element(firefox)


if __name__ == "__main__":
    main()
