from __future__ import annotations

from pathlib import Path

import pytest

from ufoLib2 import Font


def test_imageset(tmp_path: Path) -> None:
    font = Font()
    font.images["test.png"] = b"\x89PNG\r\n\x1a\n123"
    font.images["test2.png"] = b"\x89PNG\r\n\x1a\n456"
    font_path = tmp_path / "a.ufo"
    font.save(font_path)

    font = Font.open(font_path)
    assert font.images["test.png"] == b"\x89PNG\r\n\x1a\n123"
    assert font.images["test2.png"] == b"\x89PNG\r\n\x1a\n456"

    with pytest.raises(ValueError, match=r".*subdirectories.*"):
        font.images["directory/test2.png"] = b"\x89PNG\r\n\x1a\n456"
    with pytest.raises(KeyError):
        font.images["directory/test2.png"]


def test_dataset(tmp_path: Path) -> None:
    font = Font()
    font.data["test.png"] = b"123"
    font.data["directory/test2.png"] = b"456"
    font_path = tmp_path / "a.ufo"
    font.save(font_path)

    font = Font.open(font_path)
    assert font.data["test.png"] == b"123"
    assert font.data["directory/test2.png"] == b"456"


@pytest.mark.parametrize("store_name", ["data", "images"])
def test_save_after_undoing_new_file(tmp_path: Path, store_name: str) -> None:
    path = tmp_path / "font.ufo"
    font = Font()
    payload = b"\x89PNG\r\n\x1a\n123"
    store = getattr(font, store_name)
    store["keep.png"] = store["remove.png"] = payload
    font.save(path)

    with Font.open(path) as font:
        store = getattr(font, store_name)
        store["temporary.png"] = payload
        del store["temporary.png"]
        del store["remove.png"]
        font.save()

    with Font.open(path) as saved:
        assert dict(getattr(saved, store_name)) == {"keep.png": payload}


def test_undo_data_file_with_existing_subdirectory(tmp_path: Path) -> None:
    path = tmp_path / "font.ufo"
    font = Font()
    font.data["assets/palette"] = b"red"
    font.save(path)
    with Font.open(path) as font:
        font.data["assets"] = b"temporary"
        del font.data["assets"]
        font.save()

    with Font.open(path) as saved:
        assert saved.data["assets/palette"] == b"red"
