
from pathlib import Path

import yaml


def load_yaml(file_path: str):
    """
    Load YAML file from config/ relative to project root.
    Returns the loaded dict.
    """
    project_root = Path(__file__).resolve().parent.parent.parent
    yaml_path = project_root / file_path

    if not yaml_path.exists():
        raise FileNotFoundError(f"YAML file not found at: {yaml_path.absolute()}")

    try:
        with open(yaml_path, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
        return data
    except Exception as e:
        raise IOError(f"Failed to read YAML at {yaml_path.absolute()}: {e}")