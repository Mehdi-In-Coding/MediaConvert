
from setuptools import find_packages, setup

setup(
    name="MediaConvert",
    version="0.1.0",
    description="Python package for multimedia conversion",
    author="MediaConvert Team",
    license="MIT",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.10",
    install_requires=[],
)
