import subprocess
import os
from .config import Config
import logging

logger = logging.getLogger(__name__)

def extract_pdf_pages(pdf_path: str, output_dir: str, config: Config) -> list[str]:
    """Extract PDF pages to PNG files using Poppler."""
    os.makedirs(output_dir, exist_ok=True)
    logger.info(f"Extracting pages from {pdf_path} to {output_dir}")
    
    # Run pdftoppm to extract all pages
    cmd = [
        config['poppler_path'],
        '-png',  # output format
        pdf_path,
        os.path.join(output_dir, 'page')  # output prefix
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        logger.error(f"pdftoppm failed: {result.stderr}")
        raise RuntimeError(f"pdftoppm failed: {result.stderr}")
    
    # Find generated PNG files
    png_files = []
    for file in os.listdir(output_dir):
        if file.startswith('page-') and file.endswith('.png'):
            png_files.append(os.path.join(output_dir, file))
    
    png_files.sort()  # Ensure page order
    logger.info(f"Extracted {len(png_files)} PNG files")
    return png_files