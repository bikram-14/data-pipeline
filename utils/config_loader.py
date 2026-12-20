"""Read config/config.yaml and give full paths."""
from pathlib import Path

import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def load_config(path=None):
    path = Path(path) if path else PROJECT_ROOT / "config" / "config.yaml"
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def get_path(layer):
    """get_path('bronze') -> full path of the bronze folder."""
    config = load_config()
    return str(PROJECT_ROOT / config["paths"][layer])
