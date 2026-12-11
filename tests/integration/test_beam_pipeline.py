"""Integration tests for Apache Beam analytics."""

import json

import pytest

from MediaConvert.analyzer import analyze_files
from MediaConvert.beam_pipeline import run_beam_analysis

pytest.importorskip("apache_beam")


def read_reports(path):
    """Read JSON Lines reports."""
    return [
        json.loads(line)
        for line in path.read_text(
            encoding="utf-8"
        ).splitlines()
        if line.strip()
    ]


def test_beam_statistics(tmp_path):
    records = [
        {
            "format": "wav",
            "duration": 10,
            "size_bytes": 100,
        },
        {
            "format": "mp3",
            "duration": 20,
            "size_bytes": 200,
        },
        {
            "valid": False,
            "reason": "Invalid media",
        },
    ]

    output = tmp_path / "report.jsonl"

    result = run_beam_analysis(records, output)

    assert result.is_file()

    reports = read_reports(result)

    summary = next(
        report for report in reports
        if report["type"] == "summary"
    )

    assert summary["file_count"] == 3
    assert summary["valid_count"] == 2
    assert summary["invalid_count"] == 1
    assert summary["total_size_bytes"] == 300
    assert summary["average_duration"] == 15

    assert summary == {
        "type": "summary",
        **analyze_files(records),
    }

    counts = {
        report["format"]: report["count"]
        for report in reports
        if report["type"] == "format_count"
    }

    assert counts == {"wav": 1, "mp3": 1}


def test_empty_pipeline(tmp_path):
    output = tmp_path / "empty.jsonl"

    result = run_beam_analysis([], output)

    assert read_reports(result) == [
        {
            "type": "summary",
            **analyze_files([]),
        }
    ]
