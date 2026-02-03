import os
import yaml
from typing import Dict, Any
import shutil
import logging

logger = logging.getLogger(__name__)

class Config:
    def __init__(self, config_path: str = None):
        self.config = self._load_defaults()
        if config_path and os.path.exists(config_path):
            self.config.update(self._load_config(config_path))
        self._validate()

    def _load_defaults(self) -> Dict[str, Any]:
        return {
            'poppler_path': 'pdftoppm',
            'tesseract_path': 'tesseract',
            'pandoc_path': 'pandoc',
            'languages': 'deu+eng',
            'psm': 1,
            'oem': 1
        }

    def _load_config(self, path: str) -> Dict[str, Any]:
        with open(path, 'r') as f:
            return yaml.safe_load(f) or {}

    def _validate(self):
        # Validate tool paths
        for tool in ['poppler_path', 'tesseract_path', 'pandoc_path']:
            path = self.config[tool]
            if not shutil.which(path):
                logger.error(f"Tool not found: {path}")
                raise FileNotFoundError(f"Tool not found: {path}. Please install {tool.split('_')[0]} or update config.")

        # Validate ranges
        if not (0 <= self.config['psm'] <= 13):
            logger.error(f"Invalid psm: {self.config['psm']}")
            raise ValueError("psm must be between 0 and 13")
        if not (0 <= self.config['oem'] <= 3):
            logger.error(f"Invalid oem: {self.config['oem']}")
            raise ValueError("oem must be between 0 and 3")
        
        logger.info("Configuration validated successfully")

    def __getitem__(self, key):
        return self.config[key]

    def get(self, key, default=None):
        return self.config.get(key, default)