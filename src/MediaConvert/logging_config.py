"""Logging configuration for MediaConvert."""

import logging


def configure_logging(level: int = logging.INFO) -> None:
    """Configure application logging.

    Parameters
    ----------
    level : int, default=logging.INFO
        Minimum logging level.
    """
    logging.basicConfig(
        level=level,
        format=(
            "%(asctime)s | %(levelname)s | "
            "%(name)s | %(message)s"
        ),
    )


