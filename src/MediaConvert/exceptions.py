"""Custom exceptions for MediaConvert."""


class MediaConvertError(Exception):
    """Base exception for MediaConvert errors."""


class ConversionError(MediaConvertError):
    """Raised when a conversion fails."""


class InvalidMediaFileError(MediaConvertError):
    """Raised when a media file is invalid."""


class UnsupportedFormatError(MediaConvertError):
    """Raised when an unsupported format is requested."""


class MetadataError(MediaConvertError):
    """Raised when metadata extraction fails."""


class DependencyNotFoundError(MediaConvertError):
    """Raised when a required dependency is missing."""
