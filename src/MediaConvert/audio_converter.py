"""Advanced audio conversion using FFmpeg."""

import logging
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from .exceptions import (
    ConversionError,
    DependencyNotFoundError,
    InvalidMediaFileError,
    UnsupportedFormatError,
)

logger = logging.getLogger(__name__)

SUPPORTED_FORMATS = {
    "mp3": "libmp3lame",
    "wav": "pcm_s16le",
    "flac": "flac",
    "ogg": "libvorbis",
}


def convert_audio(
    source: str | Path,
    output: str | Path,
    *,
    bitrate: int = 192,
    overwrite: bool = False,
) -> Path:
    """Convert a media file into an audio file.

    Parameters
    ----------
    source : str or Path
        Input media file.
    output : str or Path
        Destination audio file.
    bitrate : int, default=192
        Requested audio bitrate in kbps.
    overwrite : bool, default=False
        Allow replacing an existing destination.

    Returns
    -------
    Path
        Absolute path to the converted file.
    """
    source = Path(source).expanduser().resolve()
    output = Path(output).expanduser().absolute()

    if not source.is_file():
        raise InvalidMediaFileError(
            f"Input file not found: {source}"
        )

    if source == output.resolve():
        raise ConversionError(
            "Input and output must be different files."
        )

    audio_format = output.suffix.lower().lstrip(".")

    if audio_format not in SUPPORTED_FORMATS:
        raise UnsupportedFormatError(
            f"Unsupported format: {audio_format}"
        )

    if (
        isinstance(bitrate, bool)
        or not isinstance(bitrate, int)
        or not 32 <= bitrate <= 320
    ):
        raise ValueError(
            "Bitrate must be an integer from 32 to 320."
        )

    if output.is_symlink():
        raise ConversionError(
            "Symbolic links are not supported as outputs."
        )

    if output.exists() and not overwrite:
        raise FileExistsError(output)

    ffmpeg = shutil.which("ffmpeg")

    if ffmpeg is None:
        raise DependencyNotFoundError(
            "FFmpeg is not installed."
        )

    output.parent.mkdir(parents=True, exist_ok=True)

    logger.info(
        "Starting conversion: %s -> %s",
        source.name,
        output.name,
    )

    with TemporaryDirectory(dir=output.parent) as directory:
        temporary_output = Path(directory) / output.name

        command = [
            ffmpeg,
            "-hide_banner",
            "-loglevel", "error",
            "-nostdin",
            "-i", str(source),
            "-map", "0:a:0",
            "-vn",
            "-c:a", SUPPORTED_FORMATS[audio_format],
        ]

        if audio_format in {"mp3", "ogg"}:
            command.extend(["-b:a", f"{bitrate}k"])

        command.extend([
            "-f", audio_format,
            str(temporary_output),
        ])

        try:
            subprocess.run(
                command,
                check=True,
                capture_output=True,
                text=True,
            )

        except subprocess.CalledProcessError as error:
            logger.error("FFmpeg conversion failed.")

            raise ConversionError(
                error.stderr.strip() or "Conversion failed."
            ) from error

        if (
            not temporary_output.is_file()
            or temporary_output.stat().st_size == 0
        ):
            raise ConversionError(
                "No valid output was generated."
            )

        if overwrite:
            temporary_output.replace(output)
        else:
            output.hardlink_to(temporary_output)

    logger.info(
        "Conversion completed: %s",
        output.name,
    )

    return output
