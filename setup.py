"""Packaging configuration for MediaConvert."""

from pathlib import Path

from setuptools import find_packages, setup

ROOT_DIR = Path(__file__).resolve().parent
README_PATH = ROOT_DIR / "README.md"

DESCRIPTION = "Python package for multimedia conversion"

LONG_DESCRIPTION = (
    README_PATH.read_text(encoding="utf-8").strip()
    if README_PATH.is_file()
    else DESCRIPTION
)

setup(
    name="MediaConvert",
    version="0.1.0",
    description=DESCRIPTION,
    long_description=LONG_DESCRIPTION or DESCRIPTION,
    long_description_content_type="text/markdown",
    author="MediaConvert Team",
    license="MIT",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.10",
    install_requires=[],
)
