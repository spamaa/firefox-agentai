
import json
import threading
import traceback
from pathlib import Path

from app_errors import AppError, ConfigurationError
from console_exit_listener import ConsoleExitListener
from firefox_detector import get_firefox_window
from firefox_viewport import get_firefox_viewport
from hotkey_listener import HotkeyListener
from screen_capture import capture_region
from vision_client import (
    ManualVisionClient,
    MockVisionClient,
    OpenAIVisionClient,
    VisionClient,
)


def load_config(config_path: Path) -> dict:
    try:
        with config_path.open("r", encoding="utf-8") as file:
            config = json.load(file)

    except (OSError, json.JSONDecodeError) as exc:
        raise ConfigurationError(
            f"Failed to load configuration: {exc}"
        ) from exc

    if not isinstance(config, dict):
        raise ConfigurationError(
            "Configuration must be a JSON object."
        )

    prompt = config.get("prompt")
    viewport_path = config.get("viewport_path")

    if not isinstance(prompt, str) or not prompt.strip():
        raise ConfigurationError(
            "'prompt' must be a non-empty string."
        )

    if (
        not isinstance(viewport_path, str)
        or not viewport_path.strip()
    ):
        raise ConfigurationError(
            "'viewport_path' must be a non-empty string."
        )

    vision_client = config.get("vision_client")

    if vision_client not in ("manual", "mock", "openai"):
        raise ConfigurationError(
            "'vision_client' must be one of: manual, mock, openai."
        )

    hotkey = config.get("hotkey")

    if not isinstance(hotkey, str) or not hotkey.strip():
        raise ConfigurationError(
            "'hotkey' must be a non-empty string."
        )

    exit_hotkey = config.get("exit_hotkey")

    if (
        not isinstance(exit_hotkey, str)
        or not exit_hotkey.strip()
    ):
        raise ConfigurationError(
            "'exit_hotkey' must be a non-empty string."
        )

    return config


def create_vision_client(client_type: str) -> VisionClient:
    if client_type == "manual":
        return ManualVisionClient()

    if client_type == "mock":
        return MockVisionClient()

    if client_type == "openai":
        return OpenAIVisionClient()

    raise ConfigurationError(
        f"Unsupported vision client: {client_type}"
    )


def analyze_viewport(
    vision_client: VisionClient,
    prompt: str,
    output_path: Path,
    exit_hotkey: str
) -> None:
    try:
        # 1. Find Firefox window
        window = get_firefox_window()

        # 2. Find browser viewport
        viewport = get_firefox_viewport(window["hwnd"])

        # 3. Capture viewport
        output_path.parent.mkdir(parents=True, exist_ok=True)

        capture_region(viewport, output_path)

        print(f"Viewport saved: {output_path}")
        print(
            f"Viewport dimensions: "
            f"{viewport.width}x{viewport.height}"
        )

        # 4. Analyze screenshot
        response = vision_client.analyze_image(
            output_path,
            prompt
        )

        # 5. Display response
        print("\n===============")
        print("\nVision response:")
        print("\n=== BEGIN ============================================================")
        print(response)
        print("\n=== END ==============================================================")
        print("\n\n\n")
        print(f"Press {exit_hotkey} to exit.")

    except AppError as exc:
        print(f"Application error: {exc}")

    except Exception as exc:
        print(f"Unexpected error: {exc}")


def main(vision_client: VisionClient | None = None) -> None:
    project_root = Path(__file__).resolve().parent.parent

    try:
        # 1. Load configuration
        config = load_config(project_root / "config.json")

        prompt = config["prompt"]
        output_path = project_root / config["viewport_path"]
        exit_hotkey = config["exit_hotkey"]

        # 2. Create vision client if not provided
        if vision_client is None:
            vision_client = create_vision_client(
                config["vision_client"]
            )

        # 3. Prepare analysis lock
        analysis_lock = threading.Lock()

        def run_analysis() -> None:
            try:
                analyze_viewport(
                    vision_client,
                    prompt,
                    output_path,
                    exit_hotkey
                )
            finally:
                analysis_lock.release()

        # 4. Define hotkey callback
        def on_hotkey() -> None:
            if not analysis_lock.acquire(blocking=False):
                print("Analysis already running. Hotkey ignored.")
                return

            try:
                worker = threading.Thread(
                    target=run_analysis,
                    name="VisionAnalysis"
                )
                worker.start()

            except Exception:
                analysis_lock.release()
                raise

        # 5. Prepare listeners
        listener = HotkeyListener(
            config["hotkey"],
            on_hotkey
        )

        exit_listener = ConsoleExitListener(exit_hotkey)

        print("=" * 60)
        print("Firefox AI Agent".center(60))
        print("AI-powered browser viewport analyzer".center(60))
        print()
        print("!!! LICENSE INFORMATION !!!".center(60))
        print()
        print("-" * 60)
        print()
        print("This software is NOT freeware.")
        print("Please read licence.md for full license terms.")
        print()
        print("By using, copying, or distributing the Program,\nyou acknowledge that you have READ AND ACCEPTED the terms\nof this License.")
        print()
        print("The author kindly requests a voluntary license contribution")
        print("of at least USD 1.00.")
        print("The amount is entirely at the user's discretion.")
        print()
        print("PayPal: https://paypal.me/foxagentai")
        print("=" * 60)
        print()

        print(f"Hotkey: {config['hotkey']}")
        print(f"Exit hotkey: {exit_hotkey}")

        # 6. Start console exit listener and run
        exit_listener.start()

        try:
            listener.run(exit_listener.poll)
        finally:
            exit_listener.stop()

        print("\nApplication stopped.")

    except KeyboardInterrupt:
        print("\nApplication stopped.")

    except AppError as exc:
        print(f"Application error: {exc}")

    except Exception:
        traceback.print_exc()


if __name__ == "__main__":
    main()
