"""Extract structured metadata from multimedia files."""

import json
import logging
import math
import shutil
import subprocess
from pathlib import Path

from .exceptions import (
    DependencyNotFoundError,
    InvalidMediaFileError,
    MetadataError,
)

logger = logging.getLogger(__name__)


def _optional_float(value):
    """Convert a value to a finite float or return None."""
    try:
        result = float(value)
        return result if math.isfinite(result) else None
    except (TypeError, ValueError, OverflowError):
        return None


def _optional_int(value):
    """Convert a value to an integer or return None."""
    try:
        return int(value)
    except (TypeError, ValueError, OverflowError):
        return None


def extract_metadata(path: str | Path) -> dict:
    """Extract structured metadata from a media file.

    Parameters
    ----------
    path : str or Path
        Path to the input multimedia file.

    Returns
    -------
    dict
        Structured metadata. Missing values are None.

    Raises
    ------
    InvalidMediaFileError
        If the input file is missing, empty or contains
        no audio or video stream.
    DependencyNotFoundError
        If FFprobe is unavailable.
    MetadataError
        If metadata extraction fails.
    """
    path = Path(path).expanduser().resolve()

    if not path.is_file():
        raise InvalidMediaFileError(
            f"File not found: {path}"
        )

    if path.stat().st_size == 0:
        raise InvalidMediaFileError(
            f"Empty media file: {path}"
        )

    ffprobe = shutil.which("ffprobe")

    if ffprobe is None:
        raise DependencyNotFoundError(
            "FFprobe is not installed."
        )

    logger.info(
        "Starting metadata extraction: %s",
        path.name,
    )

    command = [
        ffprobe,
        "-v", "error",
        "-show_format",
        "-show_streams",
        "-of", "json",
        str(path),
    ]

    try:
        result = subprocess.run(
            command,
            check=True,
            capture_output=True,
            text=True,
            timeout=60,
        )

        data = json.loads(result.stdout)

    except subprocess.CalledProcessError as error:
        logger.error(
            "Metadata extraction failed: %s",
            path.name,
        )

        raise MetadataError(
            error.stderr.strip() or "FFprobe failed."
        ) from error

    except subprocess.TimeoutExpired as error:
        raise MetadataError(
            "Metadata extraction timed out."
        ) from error

    except json.JSONDecodeError as error:
        raise MetadataError(
            "Invalid JSON response from FFprobe."
        ) from error

    media_format = data.get("format", {})
    streams = data.get("streams", [])

    audio = next(
        (
            stream for stream in streams
            if stream.get("codec_type") == "audio"
        ),
        {},
    )

    video = next(
        (
            stream for stream in streams
            if stream.get("codec_type") == "video"
            and not stream.get(
                "disposition", {}
            ).get("attached_pic", 0)
        ),
        {},
    )

    if not audio and not video:
        raise InvalidMediaFileError(
            "No audio or video stream found."
        )

    metadata = {
        "path": str(path),
        "filename": path.name,
        "extension": path.suffix.lower(),
        "format": media_format.get("format_name"),
        "size_bytes": path.stat().st_size,
        "duration": _optional_float(
            media_format.get("duration")
        ),
        "bit_rate": _optional_int(
            media_format.get("bit_rate")
        ),
        "audio_codec": audio.get("codec_name"),
        "sample_rate": _optional_int(
            audio.get("sample_rate")
        ),
        "channels": _optional_int(
            audio.get("channels")
        ),
        "video_codec": video.get("codec_name"),
        "width": _optional_int(video.get("width")),
        "height": _optional_int(video.get("height")),
        "valid": True,
    }

    logger.info(
        "Metadata extraction completed: %s",
        path.name,
    )

    return metadata
