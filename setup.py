from setuptools import find_packages, setup

setup(
    name="mediaconvert-toolkit",
    version="0.1.0",
    description="Python package for media conversion and analysis",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    author="MediaConvert Team",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    include_package_data=True,
    python_requires=">=3.10",
    install_requires=[],
    extras_require={
        "bigdata": [
            "apache-beam",
        ],
        "dev": [
            "pytest",
            "pytest-cov",
            "hypothesis",
            "ruff",
            "build",
            "twine",
            "sphinx",
            "sphinx-rtd-theme",
        ],
    },
    entry_points={
        "console_scripts": [
            "mediaconvert=mediaconvert.cli:main",
        ],
    },
)
