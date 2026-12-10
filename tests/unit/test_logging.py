"""Unit tests for logging configuration."""

import logging
from unittest.mock import patch

from MediaConvert.logging_config import configure_logging


def test_default_logging_level():
    with patch("logging.basicConfig") as mock:
        configure_logging()
        assert mock.call_args.kwargs["level"] == logging.INFO


def test_custom_logging_level():
    with patch("logging.basicConfig") as mock:
        configure_logging(logging.DEBUG)
        assert mock.call_args.kwargs["level"] == logging.DEBUG
