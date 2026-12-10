
"""Smoke test for the installed MediaConvert package."""

import tempfile
import wave
from pathlib import Path

import MediaConvert
from MediaConvert import convert


def main():
    print("MediaConvert imported successfully.")
    print("Version:", MediaConvert.__version__)
    print("Package location:", MediaConvert.__file__)

    with tempfile.TemporaryDirectory() as directory:
        folder = Path(directory)

        source = folder / "test.wav"
        output = folder / "test.mp3"

        # Generate one second of silent audio.
        with wave.open(str(source), "wb") as audio:
            audio.setnchannels(1)
            audio.setsampwidth(2)
            audio.setframerate(44100)
            audio.writeframes(b"\x00\x00" * 44100)

        result = convert(source, output)

        assert result.is_file()
        assert result.stat().st_size > 0

        print("WAV file generated successfully.")
        print("MP3 conversion successful.")
        print("Output size:", result.stat().st_size, "bytes")

    print("ALL TESTS PASSED")


if __name__ == "__main__":
    main()
