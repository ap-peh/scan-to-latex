from setuptools import setup, find_packages

setup(
    name="ocr-to-latex",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "pyyaml",
    ],
    entry_points={
        "console_scripts": [
            "ocr2latex=src.cli:main",
        ],
    },
)