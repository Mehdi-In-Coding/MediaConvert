"""Unit tests for custom exceptions."""

import pytest

from MediaConvert.exceptions import (
    ConversionError,
    DependencyNotFoundError,
    InvalidMediaFileError,
    MediaConvertError,
    MetadataError,
    UnsupportedFormatError,
)


@pytest.mark.parametrize(
    "error_class",
    [
        ConversionError,
        DependencyNotFoundError,
        InvalidMediaFileError,
        MetadataError,
        UnsupportedFormatError,
    ],
)
def test_exception_inheritance(error_class):
    assert issubclass(error_class, MediaConvertError)


def test_exception_message():
    error = ConversionError("Conversion failed")
    assert str(error) == "Conversion failed"


def test_base_exception():
    with pytest.raises(MediaConvertError):
        raise ConversionError("Conversion failed")
