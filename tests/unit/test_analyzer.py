"""Unit tests for incremental media analysis."""

import pytest

from MediaConvert.analyzer import (
    add_record,
    analyze_files,
    create_accumulator,
    finalize_accumulator,
    merge_accumulators,
)


def test_empty_records():
    result = analyze_files([])

    assert result["file_count"] == 0
    assert result["total_size_bytes"] == 0
    assert result["average_duration"] is None


def test_valid_records():
    records = [
        {
            "format": "wav",
            "duration": 10,
            "size_bytes": 1000,
        },
        {
            "format": "mp3",
            "duration": 20,
            "size_bytes": 3000,
        },
    ]

    result = analyze_files(records)

    assert result["file_count"] == 2
    assert result["total_size_bytes"] == 4000
    assert result["average_duration"] == 15
    assert result["formats"] == {"mp3": 1, "wav": 1}


def test_invalid_record():
    records = [
        {"valid": False, "reason": "Invalid file"},
        {
            "valid": True,
            "format": "wav",
            "duration": 5,
            "size_bytes": 100,
        },
    ]

    result = analyze_files(records)

    assert result["valid_count"] == 1
    assert result["invalid_count"] == 1
    assert result["total_size_bytes"] == 100


def test_missing_duration():
    result = analyze_files([
        {"format": "wav", "duration": None}
    ])

    assert result["average_duration"] is None
    assert result["missing_duration_count"] == 1


def test_missing_size():
    result = analyze_files([
        {"format": "wav", "size_bytes": None}
    ])

    assert result["average_size_bytes"] is None
    assert result["missing_size_count"] == 1


def test_generator_input():
    records = (
        {"format": "wav", "duration": 1}
        for _ in range(10)
    )

    result = analyze_files(records)

    assert result["file_count"] == 10
    assert result["total_duration"] == pytest.approx(10)


def test_merge_partial_results():
    first = create_accumulator()
    second = create_accumulator()

    records = [
        {"format": "wav", "duration": 10, "size_bytes": 100},
        {"format": "mp3", "duration": 20, "size_bytes": 200},
    ]

    add_record(first, records[0])
    add_record(second, records[1])

    merged = merge_accumulators([first, second])

    assert finalize_accumulator(merged) == analyze_files(records)
