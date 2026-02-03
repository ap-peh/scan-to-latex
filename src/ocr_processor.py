import subprocess
import os
from .config import Config
import logging

logger = logging.getLogger(__name__)

def run_ocr_on_png(png_path: str, output_dir: str, config: Config) -> str:
    """Run OCR on PNG file using Tesseract, output plain text."""
    os.makedirs(output_dir, exist_ok=True)
    base_name = os.path.splitext(os.path.basename(png_path))[0]
    txt_path = os.path.join(output_dir, f"{base_name}.txt")
    
    logger.info(f"Running OCR on {png_path}")
    cmd = [
        config['tesseract_path'],
        png_path,
        os.path.splitext(txt_path)[0],  # tesseract adds .txt
        '-l', config['languages'],
        '--oem', str(config['oem']),
        '--psm', str(config['psm'])
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        logger.error(f"Tesseract failed: {result.stderr}")
        raise RuntimeError(f"Tesseract failed: {result.stderr}")
    
    logger.info(f"OCR completed: {txt_path}")
    return txt_path