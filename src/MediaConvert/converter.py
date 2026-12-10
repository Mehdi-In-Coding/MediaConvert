
"""Basic audio conversion functions."""

import shutil
import subprocess
from pathlib import Path


def convert(source, output):
    """Convert a WAV audio file to MP3."""

    source = Path(source).resolve()
    output = Path(output).resolve()

    if not source.is_file():
        raise FileNotFoundError(source)

    if source.suffix.lower() != ".wav":
        raise ValueError("The source must be a WAV file.")

    if output.suffix.lower() != ".mp3":
        raise ValueError("The output must be an MP3 file.")

    if output.exists():
        raise FileExistsError(output)

    ffmpeg = shutil.which("ffmpeg")

    if ffmpeg is None:
        raise RuntimeError("FFmpeg is not installed.")

    output.parent.mkdir(parents=True, exist_ok=True)

    subprocess.run(
        [
            ffmpeg,
            "-nostdin",
            "-n",
            "-i",
            str(source),
            "-codec:a",
            "libmp3lame",
            "-b:a",
            "192k",
            str(output),
        ],
        check=True,
        capture_output=True,
        text=True,
    )

    return output
