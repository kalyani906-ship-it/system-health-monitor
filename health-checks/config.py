import json
import os

CONFIG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")


def load_config():
    """Read the settings from config.json."""
    with open(CONFIG_FILE, encoding="utf-8") as f:
        return json.load(f)
