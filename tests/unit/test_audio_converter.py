"""Unit tests for advanced audio conversion."""

import pytest

from MediaConvert.audio_converter import convert_audio
from MediaConvert.exceptions import (
    ConversionError,
    DependencyNotFoundError,
    InvalidMediaFileError,
    UnsupportedFormatError,
)


def test_missing_source(tmp_path):
    with pytest.raises(InvalidMediaFileError):
        convert_audio(
            tmp_path / "missing.wav",
            tmp_path / "output.mp3",
        )


def test_unsupported_format(tmp_path):
    source = tmp_path / "input.wav"
    source.touch()

    with pytest.raises(UnsupportedFormatError):
        convert_audio(source, tmp_path / "output.xyz")


def test_same_input_output(tmp_path):
    source = tmp_path / "input.wav"
    source.touch()

    with pytest.raises(ConversionError):
        convert_audio(source, source)


@pytest.mark.parametrize(
    "bitrate",
    [-10, 0, 500, True, "192"],
)
def test_invalid_bitrate(tmp_path, bitrate):
    source = tmp_path / "input.wav"
    source.touch()

    with pytest.raises(ValueError):
        convert_audio(
            source,
            tmp_path / "output.mp3",
            bitrate=bitrate,
        )


def test_existing_output(tmp_path):
    source = tmp_path / "input.wav"
    source.touch()

    output = tmp_path / "output.mp3"
    output.write_bytes(b"existing file")

    with pytest.raises(FileExistsError):
        convert_audio(source, output)

    assert output.read_bytes() == b"existing file"


def test_missing_ffmpeg(tmp_path, monkeypatch):
    source = tmp_path / "input.wav"
    source.touch()

    monkeypatch.setattr(
        "MediaConvert.audio_converter.shutil.which",
        lambda _: None,
    )

    with pytest.raises(DependencyNotFoundError):
        convert_audio(source, tmp_path / "output.mp3")
