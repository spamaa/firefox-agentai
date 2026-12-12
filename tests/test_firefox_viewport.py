
import unittest
import sys
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace
from firefox_viewport import find_documents

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = PROJECT_ROOT / "src"

sys.path.insert(0, str(SRC_DIR))

from app_errors import (
    ViewportNotFoundError,
    ViewportDetectionError
)

from firefox_viewport import get_firefox_viewport


class TestFirefoxViewport(unittest.TestCase):

    @patch("firefox_viewport.find_documents")
    @patch("firefox_viewport.Desktop")
    def test_viewport_not_found(
        self,
        mock_desktop,
        mock_find_documents
    ):
        mock_find_documents.return_value = []

        with self.assertRaises(ViewportNotFoundError):
            get_firefox_viewport(hwnd=1234)

    @patch("firefox_viewport.Desktop")
    def test_viewport_detection_error(self, mock_desktop):
        mock_desktop.side_effect = RuntimeError(
            "Simulated UIA failure"
        )

        with self.assertRaises(ViewportDetectionError):
            get_firefox_viewport(hwnd=1234)


    def test_skip_problematic_element(self):
        class FakeElement:
            def __init__(self, control_type, children=None):
                self.element_info = SimpleNamespace(
                    control_type=control_type
                )
                self._children = children or []

            def children(self):
                return self._children

        class BrokenElement:
            element_info = SimpleNamespace(control_type="Pane")

            def children(self):
                raise RuntimeError("UIA element unavailable")

        class DocumentElement(FakeElement):
            def __init__(self):
                super().__init__("Document")

            def rectangle(self):
                return SimpleNamespace(
                    left=100,
                    top=200,
                    right=900,
                    bottom=700
                )

            def window_text(self):
                return "Firefox document"

        document = DocumentElement()

        root = FakeElement(
            "Window",
            children=[
                BrokenElement(),
                FakeElement("Pane", children=[document])
            ]
        )

        results = find_documents(root)

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["name"], "Firefox document")
        self.assertEqual(results[0]["width"], 800)
        self.assertEqual(results[0]["height"], 500)

if __name__ == "__main__":
    unittest.main()
