# MediaConvert - Packaging validation

## Validation information

- Validation date: 2026-12-11T10:54:31.605283+00:00
- Source commit: ca8ef4b751b8b2345649b6384e24d7ccda283a9a
- Distribution: MediaConvert
- Version: 0.1.0
- Python requirement: >=3.10

## Distribution artifacts

- Wheel: mediaconvert-0.1.0-py3-none-any.whl
- Source distribution: mediaconvert-0.1.0.tar.gz

## Packaging checks

- Wheel construction: PASSED
- Source distribution construction: PASSED
- Twine strict validation: PASSED
- Expected module inclusion: PASSED
- Clean environment installation: PASSED
- Installed package imports: PASSED
- Initial conversion smoke test: PASSED

## Automated tests

```text
============================= test session starts ==============================
platform linux -- Python 3.13.18, pytest-9.2.0, pluggy-1.7.0 -- /content/mediaconvert-release-az7ak5sf/bin/python
cachedir: .pytest_cache
hypothesis profile 'default'
rootdir: /tmp
plugins: hypothesis-6.173.0, cov-7.1.0
collecting ... collected 62 items

mediaconvert-release-tests-bfn_eg8t/tests/integration/test_audio_conversion.py::test_real_conversion[mp3] PASSED [  1%]
mediaconvert-release-tests-bfn_eg8t/tests/integration/test_audio_conversion.py::test_real_conversion[wav] PASSED [  3%]
mediaconvert-release-tests-bfn_eg8t/tests/integration/test_audio_conversion.py::test_real_conversion[flac] PASSED [  4%]
mediaconvert-release-tests-bfn_eg8t/tests/integration/test_audio_conversion.py::test_real_conversion[ogg] PASSED [  6%]
mediaconvert-release-tests-bfn_eg8t/tests/integration/test_audio_conversion.py::test_overwrite PASSED [  8%]
mediaconvert-release-tests-bfn_eg8t/tests/integration/test_audio_conversion.py::test_invalid_media PASSED [  9%]
mediaconvert-release-tests-bfn_eg8t/tests/integration/test_audio_conversion.py::test_conversion_logging PASSED [ 11%]
mediaconvert-release-tests-bfn_eg8t/tests/integration/test_beam_pipeline.py::test_beam_statistics PASSED [ 12%]
mediaconvert-release-tests-bfn_eg8t/tests/integration/test_beam_pipeline.py::test_empty_pipeline PASSED [ 14%]
mediaconvert-release-tests-bfn_eg8t/tests/integration/test_metadata_extraction.py::test_wav_metadata PASSED [ 16%]
mediaconvert-release-tests-bfn_eg8t/tests/integration/test_metadata_extraction.py::test_audio_codec PASSED [ 17%]
mediaconvert-release-tests-bfn_eg8t/tests/integration/test_metadata_extraction.py::test_audio_without_video PASSED [ 19%]
mediaconvert-release-tests-bfn_eg8t/tests/integration/test_metadata_extraction.py::test_invalid_media PASSED [ 20%]
mediaconvert-release-tests-bfn_eg8t/tests/integration/test_metadata_extraction.py::test_conversion_and_metadata PASSED [ 22%]
mediaconvert-release-tests-bfn_eg8t/tests/integration/test_metadata_extraction.py::test_metadata_logging PASSED [ 24%]
mediaconvert-release-tests-bfn_eg8t/tests/property/test_analyzer_properties.py::test_total_size_matches_sum PASSED [ 25%]
mediaconvert-release-tests-bfn_eg8t/tests/property/test_analyzer_properties.py::test_format_counts_match_total PASSED [ 27%]
mediaconvert-release-tests-bfn_eg8t/tests/property/test_analyzer_properties.py::test_average_duration_is_bounded PASSED [ 29%]
mediaconvert-release-tests-bfn_eg8t/tests/property/test_analyzer_properties.py::test_valid_invalid_consistency PASSED [ 30%]
mediaconvert-release-tests-bfn_eg8t/tests/property/test_analyzer_properties.py::test_analysis_is_order_independent PASSED [ 32%]
mediaconvert-release-tests-bfn_eg8t/tests/property/test_analyzer_properties.py::test_partial_aggregation_matches_full_analysis PASSED [ 33%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_analyzer.py::test_empty_records PASSED [ 35%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_analyzer.py::test_valid_records PASSED [ 37%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_analyzer.py::test_invalid_record PASSED [ 38%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_analyzer.py::test_missing_duration PASSED [ 40%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_analyzer.py::test_missing_size PASSED [ 41%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_analyzer.py::test_generator_input PASSED [ 43%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_analyzer.py::test_merge_partial_results PASSED [ 45%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_audio_converter.py::test_missing_source PASSED [ 46%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_audio_converter.py::test_unsupported_format PASSED [ 48%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_audio_converter.py::test_same_input_output PASSED [ 50%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_audio_converter.py::test_invalid_bitrate[-10] PASSED [ 51%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_audio_converter.py::test_invalid_bitrate[0] PASSED [ 53%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_audio_converter.py::test_invalid_bitrate[500] PASSED [ 54%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_audio_converter.py::test_invalid_bitrate[True] PASSED [ 56%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_audio_converter.py::test_invalid_bitrate[192] PASSED [ 58%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_audio_converter.py::test_existing_output PASSED [ 59%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_audio_converter.py::test_missing_ffmpeg PASSED [ 61%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_exceptions.py::test_exception_inheritance[ConversionError] PASSED [ 62%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_exceptions.py::test_exception_inheritance[DependencyNotFoundError] PASSED [ 64%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_exceptions.py::test_exception_inheritance[InvalidMediaFileError] PASSED [ 66%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_exceptions.py::test_exception_inheritance[MetadataError] PASSED [ 67%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_exceptions.py::test_exception_inheritance[UnsupportedFormatError] PASSED [ 69%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_exceptions.py::test_exception_message PASSED [ 70%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_exceptions.py::test_base_exception PASSED [ 72%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_logging.py::test_default_logging_level PASSED [ 74%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_logging.py::test_custom_logging_level PASSED [ 75%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_metadata.py::test_missing_file PASSED [ 77%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_metadata.py::test_empty_file PASSED [ 79%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_metadata.py::test_invalid_float[None] PASSED [ 80%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_metadata.py::test_invalid_float[N/A] PASSED [ 82%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_metadata.py::test_invalid_float[nan] PASSED [ 83%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_metadata.py::test_invalid_float[inf] PASSED [ 85%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_metadata.py::test_invalid_float[unknown] PASSED [ 87%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_metadata.py::test_valid_float[1.5-1.5] PASSED [ 88%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_metadata.py::test_valid_float[0-0.0] PASSED [ 90%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_metadata.py::test_valid_float[10-10.0] PASSED [ 91%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_metadata.py::test_optional_int[44100-44100] PASSED [ 93%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_metadata.py::test_optional_int[192000-192000] PASSED [ 95%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_metadata.py::test_optional_int[N/A-None] PASSED [ 96%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_metadata.py::test_optional_int[None-None] PASSED [ 98%]
mediaconvert-release-tests-bfn_eg8t/tests/unit/test_metadata.py::test_missing_ffprobe PASSED [100%]

================================ tests coverage ================================
_______________ coverage: platform linux, python 3.13.18-final-0 _______________

Name                                                                                                  Stmts   Miss  Cover   Missing
-----------------------------------------------------------------------------------------------------------------------------------
/content/mediaconvert-release-az7ak5sf/lib/python3.13/site-packages/MediaConvert/__init__.py              3      0   100%
/content/mediaconvert-release-az7ak5sf/lib/python3.13/site-packages/MediaConvert/analyzer.py             43      0   100%
/content/mediaconvert-release-az7ak5sf/lib/python3.13/site-packages/MediaConvert/audio_converter.py      47      2    96%   81, 144
/content/mediaconvert-release-az7ak5sf/lib/python3.13/site-packages/MediaConvert/beam_pipeline.py        38      3    92%   45-46, 87
/content/mediaconvert-release-az7ak5sf/lib/python3.13/site-packages/MediaConvert/converter.py            20     16    20%   12-52
/content/mediaconvert-release-az7ak5sf/lib/python3.13/site-packages/MediaConvert/exceptions.py            6      0   100%
/content/mediaconvert-release-az7ak5sf/lib/python3.13/site-packages/MediaConvert/logging_config.py        3      0   100%
/content/mediaconvert-release-az7ak5sf/lib/python3.13/site-packages/MediaConvert/metadata.py             49      5    90%   113-119, 146
-----------------------------------------------------------------------------------------------------------------------------------
TOTAL                                                                                                   209     26    88%
============================= 62 passed in 16.15s ==============================
```

## Documentation tests

```text
Trying:
    analyze_files([])["file_count"]
Expecting:
    0
ok
Trying:
    records = [
        {"format": "wav", "duration": 10, "size_bytes": 100},
        {"format": "mp3", "duration": 20, "size_bytes": 200},
    ]
Expecting nothing
ok
Trying:
    analyze_files(records)["average_duration"]
Expecting:
    15.0
ok
Trying:
    analyze_files(records)["total_size_bytes"]
Expecting:
    300
ok
5 items had no tests:
    MediaConvert.analyzer
    MediaConvert.analyzer.add_record
    MediaConvert.analyzer.create_accumulator
    MediaConvert.analyzer.finalize_accumulator
    MediaConvert.analyzer.merge_accumulators
1 item passed all tests:
   4 tests in MediaConvert.analyzer.analyze_files
4 tests in 6 items.
4 passed.
Test passed.
Doctests executed: 4
Doctests failed: 0
```

## Scope and limitations

This report validates the package at the source commit
identified above.

Apache Beam was installed separately in the test environment.
The pipeline uses the local DirectRunner.

The final CLI, optional dependency declarations, documentation
and complete project integration must be validated after all
team contributions have been merged.
