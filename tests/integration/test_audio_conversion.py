"""Integration tests for FFmpeg audio conversion."""

import logging
import shutil
import wave

import pytest

from MediaConvert.audio_converter import convert_audio
from MediaConvert.exceptions import ConversionError

pytestmark = pytest.mark.skipif(
    shutil.which("ffmpeg") is None,
    reason="FFmpeg is required",
)


@pytest.fixture
def sample_wav(tmp_path):
    """Generate one second of synthetic WAV audio."""
    path = tmp_path / "sample.wav"

    with wave.open(str(path), "wb") as audio:
        audio.setnchannels(1)
        audio.setsampwidth(2)
        audio.setframerate(44100)
        audio.writeframes(b"\x00\x00" * 44100)

    return path


@pytest.mark.parametrize(
    "extension",
    ["mp3", "wav", "flac", "ogg"],
)
def test_real_conversion(
    sample_wav,
    tmp_path,
    extension,
):
    output = tmp_path / f"converted.{extension}"

    result = convert_audio(sample_wav, output)

    assert result == output
    assert result.is_file()
    assert result.stat().st_size > 0


def test_overwrite(sample_wav, tmp_path):
    output = tmp_path / "output.mp3"
    output.write_bytes(b"old content")

    result = convert_audio(
        sample_wav,
        output,
        overwrite=True,
    )

    assert result.read_bytes() != b"old content"


def test_invalid_media(tmp_path):
    source = tmp_path / "invalid.wav"
    source.write_bytes(b"invalid audio")

    output = tmp_path / "output.mp3"

    with pytest.raises(ConversionError):
        convert_audio(source, output)

    assert not output.exists()


def test_conversion_logging(
    sample_wav,
    tmp_path,
    caplog,
):
    with caplog.at_level(logging.INFO):
        convert_audio(
            sample_wav,
            tmp_path / "output.mp3",
        )

    assert "Starting conversion" in caplog.text
    assert "Conversion completed" in caplog.text
