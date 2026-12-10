"""Integration tests for FFprobe metadata extraction."""

import logging
import shutil
import wave

import pytest

from MediaConvert.audio_converter import convert_audio
from MediaConvert.exceptions import MetadataError
from MediaConvert.metadata import extract_metadata

pytestmark = pytest.mark.skipif(
    shutil.which("ffprobe") is None,
    reason="FFprobe is required",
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


def test_wav_metadata(sample_wav):
    result = extract_metadata(sample_wav)

    assert result["filename"] == "sample.wav"
    assert result["extension"] == ".wav"
    assert result["duration"] == pytest.approx(1.0)
    assert result["sample_rate"] == 44100
    assert result["channels"] == 1
    assert result["size_bytes"] > 0
    assert result["valid"] is True


def test_audio_codec(sample_wav):
    result = extract_metadata(sample_wav)

    assert result["audio_codec"] == "pcm_s16le"


def test_audio_without_video(sample_wav):
    result = extract_metadata(sample_wav)

    assert result["video_codec"] is None
    assert result["width"] is None
    assert result["height"] is None


def test_invalid_media(tmp_path):
    source = tmp_path / "invalid.wav"
    source.write_bytes(b"invalid multimedia file")

    with pytest.raises(MetadataError):
        extract_metadata(source)


@pytest.mark.skipif(
    shutil.which("ffmpeg") is None,
    reason="FFmpeg is required",
)
def test_conversion_and_metadata(sample_wav, tmp_path):
    output = tmp_path / "converted.mp3"

    convert_audio(sample_wav, output)

    result = extract_metadata(output)

    assert result["audio_codec"] == "mp3"
    assert result["duration"] > 0
    assert result["valid"] is True


def test_metadata_logging(sample_wav, caplog):
    with caplog.at_level(logging.INFO):
        extract_metadata(sample_wav)

    assert "Starting metadata extraction" in caplog.text
    assert "Metadata extraction completed" in caplog.text
