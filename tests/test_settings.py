import json
from unittest.mock import patch

import artstation_artwork_downloader.main as app_module
from artstation_artwork_downloader import settings


def test_save_and_load():
    data = {
        "save_path": "/some/dir",
        "image_dimension": "4k",
        "theme": "dark",
        "skip_existing": False,
    }
    settings.save_settings(data)
    assert settings.load_settings() == data


def test_corrupt_file_returns_empty(isolated_settings):
    isolated_settings.parent.mkdir(parents=True, exist_ok=True)
    isolated_settings.write_text("{not valid json", encoding="utf-8")
    assert settings.load_settings() == {}


def test_restores_settings_on_start(isolated_settings, tmp_path):
    isolated_settings.parent.mkdir(parents=True, exist_ok=True)
    isolated_settings.write_text(
        json.dumps(
            {
                "save_path": str(tmp_path),
                "image_dimension": "4k",
                "theme": "dark",
                "skip_existing": False,
            }
        ),
        encoding="utf-8",
    )
    with patch.object(app_module.cffi_requests, "Session"):
        app = app_module.ArtStationArtworkDownloader()
        app.withdraw()
        try:
            assert app.SAVE_PATH.get() == str(tmp_path)
            assert app.img_quality.get() == "4k"
            assert app.current_theme == "dark"
            assert app.SKIP_EXISTING.get() is False
        finally:
            app.destroy()


def test_ignores_deleted_save_path(isolated_settings, tmp_path):
    isolated_settings.parent.mkdir(parents=True, exist_ok=True)
    isolated_settings.write_text(
        json.dumps({"save_path": str(tmp_path / "deleted")}), encoding="utf-8"
    )
    with patch.object(app_module.cffi_requests, "Session"):
        app = app_module.ArtStationArtworkDownloader()
        app.withdraw()
        try:
            assert app.SAVE_PATH.get() == ""
        finally:
            app.destroy()


def test_select_path_updates_in_memory(app, tmp_path):
    with patch.object(
        app_module.filedialog, "askdirectory", return_value=str(tmp_path)
    ):
        app.select_path()
    assert app.SAVE_PATH.get() == str(tmp_path)


# def test_select_path_saves(app, tmp_path): # select_path() no longer triggers a write
#     with patch.object(
#         app_module.filedialog, "askdirectory", return_value=str(tmp_path)
#     ):
#         app.select_path()
#     assert settings.load_settings()["save_path"] == str(tmp_path)


def test_cancelled_dialog_keeps_save_path(app, tmp_path):
    app.SAVE_PATH.set(str(tmp_path))
    with patch.object(app_module.filedialog, "askdirectory", return_value=""):
        app.select_path()
    assert app.SAVE_PATH.get() == str(tmp_path)


def test_on_close_saves_changed_settings(app, tmp_path):
    app.SAVE_PATH.set(str(tmp_path))
    app.img_quality.set("4k")
    app.SKIP_EXISTING.set(False)
    app._on_close()
    saved = settings.load_settings()
    assert saved["save_path"] == str(tmp_path)
    assert saved["image_dimension"] == "4k"
    assert saved["skip_existing"] is False


def test_on_close_skips_write_when_unchanged(app, isolated_settings):
    isolated_settings.parent.mkdir(parents=True, exist_ok=True)
    # Simulate: file on disk matches current UI state (user changed nothing)
    app._settings = {
        "save_path": app.SAVE_PATH.get(),
        "image_dimension": app.img_quality.get(),
        "theme": app.current_theme,
        "skip_existing": app.SKIP_EXISTING.get(),
    }
    with patch("artstation_artwork_downloader.main.save_settings") as mock_save:
        app._on_close()
        mock_save.assert_not_called()
