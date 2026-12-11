"""Apache Beam pipeline for multimedia analytics."""

import json
import logging
from pathlib import Path

from .analyzer import (
    add_record,
    create_accumulator,
    finalize_accumulator,
    merge_accumulators,
)
from .exceptions import DependencyNotFoundError

logger = logging.getLogger(__name__)


def run_beam_analysis(
    records,
    output_path: str | Path,
) -> Path:
    """Run batch media analytics using Apache Beam.

    Parameters
    ----------
    records : iterable of dict
        Structured multimedia metadata.
    output_path : str or Path
        Destination JSON Lines report.

    Returns
    -------
    Path
        Path to the generated report.

    Raises
    ------
    DependencyNotFoundError
        If Apache Beam is unavailable.
    FileExistsError
        If the destination already exists.
    """
    try:
        import apache_beam as beam
    except ImportError as error:
        raise DependencyNotFoundError(
            "Install Apache Beam to use Big Data features."
        ) from error

    class NormalizeRecord(beam.DoFn):
        """Normalize individual metadata records."""

        def process(self, record):
            normalized = dict(record)

            normalized.setdefault("valid", True)

            normalized["format"] = (
                normalized.get("format") or "unknown"
            )

            yield normalized

    class MediaStatistics(beam.CombineFn):
        """Aggregate multimedia statistics incrementally."""

        def create_accumulator(self):
            return create_accumulator()

        def add_input(self, accumulator, record):
            return add_record(accumulator, record)

        def merge_accumulators(self, accumulators):
            return merge_accumulators(accumulators)

        def extract_output(self, accumulator):
            return finalize_accumulator(accumulator)

    output_path = Path(output_path).resolve()

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    if output_path.exists():
        raise FileExistsError(output_path)

    logger.info("Starting Apache Beam analysis.")

    with beam.Pipeline(runner="DirectRunner") as pipeline:

        normalized = (
            pipeline
            | "Create records" >> beam.Create(list(records))
            | "Normalize records" >> beam.ParDo(
                NormalizeRecord()
            )
        )

        format_counts = (
            normalized
            | "Filter valid" >> beam.Filter(
                lambda record: record["valid"]
            )
            | "Extract format" >> beam.Map(
                lambda record: (record["format"], 1)
            )
            | "Count by format" >> beam.CombinePerKey(sum)
            | "Format counts" >> beam.Map(
                lambda item: {
                    "type": "format_count",
                    "format": item[0],
                    "count": item[1],
                }
            )
        )

        statistics = (
            normalized
            | "Compute statistics" >> beam.CombineGlobally(
                MediaStatistics()
            )
            | "Format summary" >> beam.Map(
                lambda record: {
                    "type": "summary",
                    **record,
                }
            )
        )

        (
            (format_counts, statistics)
            | "Merge reports" >> beam.Flatten()
            | "Serialize JSON" >> beam.Map(
                lambda record: json.dumps(
                    record,
                    ensure_ascii=False,
                    allow_nan=False,
                )
            )
            | "Write report" >> beam.io.WriteToText(
                str(output_path),
                shard_name_template="",
                num_shards=1,
            )
        )

    logger.info("Apache Beam analysis completed.")

    return output_path
