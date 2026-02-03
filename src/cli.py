import argparse
import os
import sys
import tempfile
import time
import logging
from .config import Config
from .pdf_extractor import extract_pdf_pages
from .ocr_processor import run_ocr_on_png
from .latex_converter import convert_txt_to_latex
from .document_assembler import assemble_document

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def load_input_pdf(input_path: str) -> str:
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input PDF not found: {input_path}")
    if not input_path.lower().endswith('.pdf'):
        raise ValueError("Input must be a PDF file")
    return os.path.abspath(input_path)

def create_temp_dir() -> str:
    return tempfile.mkdtemp(prefix='ocr2latex_')

def main():
    parser = argparse.ArgumentParser(description="Convert PDF to LaTeX using OCR")
    parser.add_argument('input', help='Path to input PDF file')
    parser.add_argument('--output', '-o', help='Path for output LaTeX file (default: input.tex)')
    parser.add_argument('--config', '-c', help='Path to config YAML file')
    parser.add_argument('--lang', help='OCR languages (default: from config)')
    parser.add_argument('--psm', type=int, help='Page segmentation mode (default: from config)')
    parser.add_argument('--oem', type=int, help='OCR engine mode (default: from config)')

    args = parser.parse_args()

    start_time = time.time()

    try:
        config = Config(args.config)
        if args.lang:
            config.config['languages'] = args.lang
        if args.psm is not None:
            config.config['psm'] = args.psm
        if args.oem is not None:
            config.config['oem'] = args.oem

        input_pdf = load_input_pdf(args.input)
        output_tex = args.output or os.path.splitext(args.input)[0] + '.tex'
        temp_dir = create_temp_dir()

        print(f"Input: {input_pdf}")
        print(f"Output: {output_tex}")
        print(f"Temp dir: {temp_dir}")

        # Step 1: Extract PDF pages to PNG
        pages_dir = os.path.join(temp_dir, 'pages')
        png_files = extract_pdf_pages(input_pdf, pages_dir, config)
        print(f"Extracted {len(png_files)} pages")

        # Step 2: Run OCR on each PNG
        txt_dir = os.path.join(temp_dir, 'txt')
        txt_files = []
        for png_file in png_files:
            txt_file = run_ocr_on_png(png_file, txt_dir, config)
            txt_files.append(txt_file)
        print(f"Processed {len(txt_files)} OCR files")

        # Step 3: Convert text to LaTeX
        latex_dir = os.path.join(temp_dir, 'latex')
        latex_files = []
        for txt_file in txt_files:
            latex_file = convert_txt_to_latex(txt_file, latex_dir, config)
            latex_files.append(latex_file)
        print(f"Converted {len(latex_files)} LaTeX fragments")

        # Step 4: Assemble document
        assemble_document(latex_files, output_tex)
        print(f"Assembled document: {output_tex}")

        # Cleanup temp dir
        import shutil
        shutil.rmtree(temp_dir)

        elapsed = time.time() - start_time
        print(".2f")
        logger.info(".2f")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()

if __name__ == '__main__':
    main()