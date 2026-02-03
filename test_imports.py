#!/usr/bin/env python3
"""
Simple test to verify the OCR-to-LaTeX pipeline imports and basic functionality.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

try:
    from src.config import Config
    print("✓ Config module imported successfully")

    # Test config loading with defaults (mock without validation)
    config = object.__new__(Config)
    config.config = {'poppler_path': 'pdftoppm', 'tesseract_path': 'tesseract', 'pandoc_path': 'pandoc', 'languages': 'deu+eng', 'psm': 1, 'oem': 1}
    print(f"✓ Config mock loaded: {config.config}")

    # Test with example config if exists
    example_config = os.path.join(os.path.dirname(__file__), 'examples', 'config.yaml')
    if os.path.exists(example_config):
        with open(example_config, 'r') as f:
            import yaml
            file_config = yaml.safe_load(f) or {}
        print(f"✓ Config file content: {file_config}")
    else:
        print("⚠ Example config not found, skipping file test")

    from src.pdf_extractor import extract_pdf_pages
    print("✓ PDF extractor module imported")

    from src.ocr_processor import run_ocr_on_png
    print("✓ OCR processor module imported")

    from src.latex_converter import convert_hocr_to_latex
    print("✓ LaTeX converter module imported")

    from src.document_assembler import assemble_document
    print("✓ Document assembler module imported")

    from src.cli import main
    print("✓ CLI module imported")

    print("\n🎉 All modules imported successfully!")
    print("The pipeline is ready for testing with actual tools.")

except ImportError as e:
    print(f"❌ Import error: {e}")
    sys.exit(1)
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)