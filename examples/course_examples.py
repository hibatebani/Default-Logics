"""Charge les exemples depuis example.json (modifiable à la main)."""
import json
from pathlib import Path

EXAMPLES = json.loads((Path(__file__).parent / "example.json").read_text(encoding="utf-8"))