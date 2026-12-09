import json
import logging
import os
import sys
from pathlib import Path

logger = logging.getLogger(__name__)

# APP_NAME = "ArtStation Artwork Downloader"
SETTINGS_FILENAME = "settings.json"


def config_dir() -> Path:
    # if sys.platform == "win32":
    #     base = os.environ.get("APPDATA") or str(Path.home() / "AppData" / "Roaming")
    #     return Path(base) / APP_NAME
    # if sys.platform == "darwin":
    #     return Path.home() / "Library" / "Application Support" / APP_NAME
    # base = os.environ.get("XDG_CONFIG_HOME") or str(Path.home() / ".config")
    # return Path(base) / "artstation-artwork-downloader"
    return (
        Path(sys.executable).parent
        if getattr(sys, "frozen", False)
        else Path(__file__).parent
    )


def load_settings() -> dict:
    path = config_dir() / SETTINGS_FILENAME
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return {}
    except (OSError, ValueError) as e:
        logger.warning("Could not read settings from %s: %s", path, e)
        return {}
    if not isinstance(data, dict):
        logger.warning("Ignoring settings file %s: not a JSON object", path)
        return {}
    return data


def save_settings(settings: dict) -> None:
    path = config_dir() / SETTINGS_FILENAME
    # Write to a temporary file first, then replace the settings file in one step, so an interrupted write never leaves a corrupted file behind
    tmp = path.with_suffix(".tmp")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(settings, f, indent=2)
        os.replace(tmp, path)
    except OSError as e:
        logger.warning("Could not save settings to %s: %s", path, e)
