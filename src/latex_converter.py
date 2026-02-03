import subprocess
import os
from .config import Config
import logging

logger = logging.getLogger(__name__)

def convert_txt_to_latex(txt_path: str, output_dir: str, config: Config) -> str:
    """Convert plain text to LaTeX using Pandoc."""
    os.makedirs(output_dir, exist_ok=True)
    base_name = os.path.splitext(os.path.basename(txt_path))[0]
    latex_path = os.path.join(output_dir, f"{base_name}.tex")
    
    logger.info(f"Converting {txt_path} to LaTeX")
    cmd = [
        config['pandoc_path'],
        '-t', 'latex',
        '-o', latex_path,
        txt_path
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        logger.error(f"Pandoc failed: {result.stderr}")
        raise RuntimeError(f"Pandoc failed: {result.stderr}")
    
    logger.info(f"LaTeX conversion completed: {latex_path}")
    return latex_path