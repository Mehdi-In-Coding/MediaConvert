from pathlib import Path

readme = Path("README.md")

if not readme.exists() or not readme.read_text(
    encoding="utf-8"
).strip():
    readme.write_text(
        "# MediaConvert\n\n"
        "A Python package for multimedia conversion, "
        "metadata extraction and data analysis.\n\n"
        "## Installation\n\n"
        "```bash\n"
        "pip install -e .\n"
        "```\n",
        encoding="utf-8",
    )

print(readme.read_text(encoding="utf-8"))
