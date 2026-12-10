"""Unit tests for metadata extraction."""

import pytest

from MediaConvert.exceptions import (
    DependencyNotFoundError,
    InvalidMediaFileError,
)
from MediaConvert.metadata import (
    _optional_float,
    _optional_int,
    extract_metadata,
)


def test_missing_file(tmp_path):
    with pytest.raises(InvalidMediaFileError):
        extract_metadata(tmp_path / "missing.wav")


def test_empty_file(tmp_path):
    source = tmp_path / "empty.wav"
    source.touch()

    with pytest.raises(InvalidMediaFileError):
        extract_metadata(source)


@pytest.mark.parametrize(
    "value",
    [None, "N/A", "nan", "inf", "unknown"],
)
def test_invalid_float(value):
    assert _optional_float(value) is None


@pytest.mark.parametrize(
    "value, expected",
    [
        ("1.5", 1.5),
        ("0", 0.0),
        (10, 10.0),
    ],
)
def test_valid_float(value, expected):
    assert _optional_float(value) == expected


@pytest.mark.parametrize(
    "value, expected",
    [
        ("44100", 44100),
        ("192000", 192000),
        ("N/A", None),
        (None, None),
    ],
)
def test_optional_int(value, expected):
    assert _optional_int(value) == expected


def test_missing_ffprobe(tmp_path, monkeypatch):
    source = tmp_path / "sample.wav"
    source.write_bytes(b"sample")

    monkeypatch.setattr(
        "MediaConvert.metadata.shutil.which",
        lambda _: None,
    )

    with pytest.raises(DependencyNotFoundError):
        extract_metadata(source)
