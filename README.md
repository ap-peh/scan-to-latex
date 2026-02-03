# OCR-to-LaTeX Pipeline

Convert scanned PDF documents to editable LaTeX format using offline OCR tools.

## Prerequisites

- Python 3.8+
- Poppler (pdftoppm)
- Tesseract OCR
- Pandoc

### Installation

#### Windows
```powershell
# Install via Chocolatey
choco install poppler tesseract pandoc
```

#### Linux
```bash
sudo apt update
sudo apt install poppler-utils tesseract-ocr pandoc
```

#### macOS
```bash
brew install poppler tesseract pandoc
```

## Installation

```bash
git clone <repo>
cd ocr-to-latex
pip install -e .
```

## Usage

### Basic Usage

```bash
ocr2latex input.pdf
# Outputs: input.tex
```

### Advanced Usage

```bash
# Custom output file
ocr2latex input.pdf --output result.tex

# Use custom config
ocr2latex input.pdf --config my-config.yaml

# Override settings
ocr2latex input.pdf --lang eng --psm 3 --oem 2
```
## Step-by-Step Execution

Follow these steps to convert a PDF to LaTeX using the OCR-to-LaTeX Pipeline:

### 1. Install Prerequisites

Ensure all required tools are installed on your system:

- **Python 3.8+**: Download from [python.org](https://python.org) if not installed.
- **Poppler, Tesseract, Pandoc**: Use the installation commands from the Prerequisites section above.

Verify installations:
```bash
pdftoppm -v
tesseract --version
pandoc --version
```

### 2. Install the OCR-to-LaTeX Package

```bash
git clone <repository-url>
cd ocr-to-latex
pip install -e .
```

This installs the package in editable mode and makes the `ocr2latex` command available.

### 3. Prepare Configuration (Optional)

Create a `config.yaml` file to customize tool paths and OCR settings. The file can be placed anywhere on your system.

Example `config.yaml`:

```yaml
poppler_path: pdftoppm
tesseract_path: tesseract
pandoc_path: pandoc
languages: deu+eng
psm: 1
oem: 1
```

If you don't create a config file, default values are used. You can specify the path to the config file when running the command using the `--config` option (see step 5).

If not provided, default values are used.

### 4. Prepare Input PDF

Place your scanned PDF file in a directory, e.g., `input.pdf`.

### 5. Run the Conversion

Execute the pipeline:

```bash
ocr2latex input.pdf
```

For custom output or config:
```bash
ocr2latex input.pdf --output result.tex --config config.yaml
```

### 6. Check the Output

- The script will print progress messages.
- Look for the output LaTeX file (default: `input.tex`).
- Open the `.tex` file in a LaTeX editor (e.g., TeXstudio) to compile and view the result.

### Alternative: Direct Script Execution

If you prefer not to install the package, run the script directly:

```bash
python src/cli.py input.pdf
```

Ensure you're in the project root directory.

### Expected Output

- **Success**: LaTeX file created, processing time displayed.
- **Errors**: Check error messages; common issues are missing tools or invalid PDF.
### Configuration

Create `config.yaml`:

```yaml
poppler_path: pdftoppm
tesseract_path: tesseract
pandoc_path: pandoc
languages: deu+eng
psm: 1
oem: 1
```

## How It Works

1. **PDF Extraction**: Poppler converts PDF pages to PNG images
2. **OCR Processing**: Tesseract performs OCR on PNGs, generating hOCR
3. **LaTeX Conversion**: Pandoc converts hOCR to LaTeX fragments
4. **Document Assembly**: Fragments are combined into a complete LaTeX document

## Troubleshooting

- **Tool not found**: Ensure Poppler, Tesseract, and Pandoc are installed and in PATH
- **Poor OCR quality**: Adjust PSM/OEM parameters or improve image quality
- **LaTeX errors**: Check for special characters or formatting issues
- **Command 'ocr2latex' not found (Windows)**: The script is installed in your user Scripts directory (e.g., `C:\Users\<username>\AppData\Roaming\Python\Python313\Scripts`). Add this directory to your PATH environment variable, or run the command with the full path: `C:\Users\<username>\AppData\Roaming\Python\Python313\Scripts\ocr2latex.exe input.pdf`. Alternatively, run directly without installation: `python src/cli.py input.pdf` from the project directory.

## License

[Add license information]