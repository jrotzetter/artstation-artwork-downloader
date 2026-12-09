# from pathlib import Path
from tkinter import TclError
from unittest.mock import MagicMock, patch

import pytest

import artstation_artwork_downloader.main as app_module
import artstation_artwork_downloader.settings as settings_module
from artstation_artwork_downloader.main import ArtStationArtworkDownloader


@pytest.fixture
def app():
    """Instantiate the Tk app with external I/O mocked out."""
    with patch.object(app_module.cffi_requests, "Session") as mock_sess:
        mock_sess.return_value = MagicMock()
        a = ArtStationArtworkDownloader()
        a.withdraw()  # withdraw() prevents the window from flashing on screen during tests
        a.update_idletasks()
        yield a
        try:
            a.destroy()
        except TclError:
            pass


@pytest.fixture(autouse=True)
def isolated_settings(tmp_path, monkeypatch):
    # home = tmp_path / "home"
    # monkeypatch.setattr(Path, "home", lambda: home)
    # monkeypatch.setenv("APPDATA", str(home / "AppData" / "Roaming"))
    # monkeypatch.setenv("XDG_CONFIG_HOME", str(home / ".config"))
    # return settings_module.config_dir() / settings_module.SETTINGS_FILENAME
    monkeypatch.setattr(settings_module, "config_dir", lambda: tmp_path)
    return tmp_path / settings_module.SETTINGS_FILENAME
