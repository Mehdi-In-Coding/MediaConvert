"""Property-based tests for multimedia statistics."""

from hypothesis import given
from hypothesis import strategies as st

from MediaConvert.analyzer import (
    add_record,
    analyze_files,
    create_accumulator,
    finalize_accumulator,
    merge_accumulators,
)

media_records = st.fixed_dictionaries({
    "format": st.sampled_from(
        ["wav", "mp3", "flac", "ogg"]
    ),
    "duration": st.integers(
        min_value=0,
        max_value=100000,
    ),
    "size_bytes": st.integers(
        min_value=0,
        max_value=10**9,
    ),
    "valid": st.booleans(),
})


@given(
    sizes=st.lists(
        st.integers(
            min_value=0,
            max_value=10**9,
        ),
        max_size=100,
    )
)
def test_total_size_matches_sum(sizes):
    """The total size must equal the sum of input sizes."""

    records = [
        {
            "format": "wav",
            "size_bytes": size,
        }
        for size in sizes
    ]

    result = analyze_files(records)

    assert result["total_size_bytes"] == sum(sizes)
    assert result["total_size_bytes"] >= 0


@given(
    formats=st.lists(
        st.sampled_from(
            ["wav", "mp3", "flac", "ogg"]
        ),
        max_size=100,
    )
)
def test_format_counts_match_total(formats):
    """Format counts must match the number of records."""

    records = [
        {"format": media_format}
        for media_format in formats
    ]

    result = analyze_files(records)

    assert sum(result["formats"].values()) == len(formats)


@given(
    durations=st.lists(
        st.integers(
            min_value=0,
            max_value=100000,
        ),
        min_size=1,
        max_size=100,
    )
)
def test_average_duration_is_bounded(durations):
    """The average must be between minimum and maximum."""

    records = [
        {
            "format": "wav",
            "duration": duration,
        }
        for duration in durations
    ]

    result = analyze_files(records)

    assert (
        min(durations)
        <= result["average_duration"]
        <= max(durations)
    )


@given(
    records=st.lists(
        media_records,
        max_size=100,
    )
)
def test_valid_invalid_consistency(records):
    """Valid and invalid counts must match the total."""

    result = analyze_files(records)

    assert result["file_count"] == len(records)

    assert (
        result["valid_count"]
        + result["invalid_count"]
        == len(records)
    )

    assert result["valid_count"] == sum(
        record["valid"] for record in records
    )


@given(
    records=st.lists(
        media_records,
        max_size=100,
    )
)
def test_analysis_is_order_independent(records):
    """Reversing records must preserve statistics."""

    assert (
        analyze_files(records)
        == analyze_files(reversed(records))
    )


@given(
    records=st.lists(
        media_records,
        max_size=100,
    )
)
def test_partial_aggregation_matches_full_analysis(records):
    """Partial aggregation must match complete analysis."""

    midpoint = len(records) // 2

    first = create_accumulator()
    second = create_accumulator()

    for record in records[:midpoint]:
        add_record(first, record)

    for record in records[midpoint:]:
        add_record(second, record)

    merged = merge_accumulators(
        [first, second]
    )

    assert (
        finalize_accumulator(merged)
        == analyze_files(records)
    )
