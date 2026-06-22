"""Tests for loading crop profiles (pure)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agroadvisor.crops import load_crops  # noqa: E402
from agroadvisor.models import PARAMS  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def test_load_crops():
    crops = load_crops(str(ROOT / "data" / "crops.json"))
    assert len(crops) >= 8
    names = {c.name for c in crops}
    assert {"rice", "wheat", "maize", "soybean"} <= names
    for c in crops:
        for param in PARAMS:
            lo, hi = getattr(c, param)
            assert lo <= hi
