# Quick Start: OCR-to-LaTeX Pipeline

## Prerequisites

- Python 3.8+
- Poppler (pdftoppm)
- Tesseract OCR
- Pandoc

### Windows Installation

```powershell
# Install Python from python.org

# Install Poppler (via Chocolatey)
choco install poppler

# Install Tesseract
choco install tesseract

# Install Pandoc
choco install pandoc
```

### Linux Installation

```bash
# Python (usually pre-installed)
sudo apt update
sudo apt install python3 python3-pip

# Poppler
sudo apt install poppler-utils

# Tesseract
sudo apt install tesseract-ocr tesseract-ocr-deu tesseract-ocr-eng

# Pandoc
sudo apt install pandoc
```

### macOS Installation

```bash
# Python via Homebrew
brew install python

# Poppler
brew install poppler

# Tesseract
brew install tesseract tesseract-lang

# Pandoc
brew install pandoc
```

## Installation

```bash
git clone <repo>
cd ocr-to-latex
pip install -e .
```

## Configuration

Create `config.yaml`:

```yaml
poppler_path: pdftoppm  # or full path if needed
tesseract_path: tesseract
pandoc_path: pandoc
languages: deu+eng
psm: 1
oem: 1
```

## Usage

```bash
# Basic usage
ocr2latex input.pdf

# With custom output
ocr2latex input.pdf --output result.tex

# With config
ocr2latex input.pdf --config config.yaml

# Override settings
ocr2latex input.pdf --lang eng
```

## Example Output

Input: `sample.pdf` (2 pages)

Output: `sample.tex` with LaTeX document containing extracted text.