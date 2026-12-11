"""Incremental statistical analysis of multimedia metadata."""

import logging
from collections import Counter
from collections.abc import Iterable

logger = logging.getLogger(__name__)


def create_accumulator() -> dict:
    """Create an empty statistical accumulator."""
    return {
        "file_count": 0,
        "valid_count": 0,
        "invalid_count": 0,
        "total_size_bytes": 0,
        "size_count": 0,
        "total_duration": 0.0,
        "duration_count": 0,
        "formats": Counter(),
    }


def add_record(accumulator: dict, record: dict) -> dict:
    """Update an accumulator with one metadata record."""
    accumulator["file_count"] += 1

    if not record.get("valid", True):
        accumulator["invalid_count"] += 1
        return accumulator

    accumulator["valid_count"] += 1

    size = record.get("size_bytes")
    duration = record.get("duration")
    media_format = record.get("format") or "unknown"

    accumulator["formats"][media_format] += 1

    if size is not None:
        accumulator["total_size_bytes"] += size
        accumulator["size_count"] += 1

    if duration is not None:
        accumulator["total_duration"] += duration
        accumulator["duration_count"] += 1

    return accumulator


def merge_accumulators(accumulators: Iterable[dict]) -> dict:
    """Merge partial statistical results."""
    result = create_accumulator()

    for accumulator in accumulators:
        for key in result:
            if key == "formats":
                result[key].update(accumulator[key])
            else:
                result[key] += accumulator[key]

    return result


def finalize_accumulator(accumulator: dict) -> dict:
    """Transform an accumulator into a statistical report."""
    size_count = accumulator["size_count"]
    duration_count = accumulator["duration_count"]

    return {
        "file_count": accumulator["file_count"],
        "valid_count": accumulator["valid_count"],
        "invalid_count": accumulator["invalid_count"],
        "total_size_bytes": accumulator["total_size_bytes"],
        "average_size_bytes": (
            accumulator["total_size_bytes"] / size_count
            if size_count else None
        ),
        "total_duration": accumulator["total_duration"],
        "average_duration": (
            accumulator["total_duration"] / duration_count
            if duration_count else None
        ),
        "missing_duration_count": (
            accumulator["valid_count"] - duration_count
        ),
        "missing_size_count": (
            accumulator["valid_count"] - size_count
        ),
        "formats": dict(
            sorted(accumulator["formats"].items())
        ),
    }


def analyze_files(records: Iterable[dict]) -> dict:
    """Compute descriptive statistics for media records.

    Parameters
    ----------
    records : iterable of dict
        Media metadata records containing format, size,
        duration and validity information.

    Returns
    -------
    dict
        Aggregated multimedia statistics.

    Examples
    --------
    >>> analyze_files([])["file_count"]
    0

    >>> records = [
    ...     {"format": "wav", "duration": 10, "size_bytes": 100},
    ...     {"format": "mp3", "duration": 20, "size_bytes": 200},
    ... ]
    >>> analyze_files(records)["average_duration"]
    15.0
    >>> analyze_files(records)["total_size_bytes"]
    300
    """
    logger.info("Starting media analysis.")

    accumulator = create_accumulator()

    for record in records:
        add_record(accumulator, record)

    result = finalize_accumulator(accumulator)

    logger.info(
        "Analysis completed: %s files.",
        result["file_count"],
    )

    return result
