
"""Student 5: Application configuration management."""

import json
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

DEFAULT_CONFIG = {
    "data_path": "data/processed/cleaned_books.csv",
    "recommendation_count": 5,
    "embedding_model": "sentence-transformers/all-MiniLM-L6-v2",
    "random_seed": 42
}


def load_config():
    """Load application settings with default values."""

    root = Path(__file__).resolve().parent.parent
    config_path = root / "config.json"

    if not config_path.exists():
        config_path = root / "config.example.json"

    try:
        with config_path.open(encoding="utf-8") as file:
            settings = json.load(file)

        if not isinstance(settings, dict):
            raise ValueError("Configuration must be a JSON object.")

        config = {**DEFAULT_CONFIG, **settings}

        count = config["recommendation_count"]

        if type(count) is not int or count < 1:
            raise ValueError("Recommendation count must be positive.")

        logger.info("Configuration loaded successfully.")
        return config

    except (OSError, ValueError) as error:
        logger.warning(
            "Using default configuration: %s", error
        )
        return DEFAULT_CONFIG.copy()
