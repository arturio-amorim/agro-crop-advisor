"""Load crop agronomic profiles from JSON."""
from __future__ import annotations

import json
from typing import List

from .models import PARAMS, CropProfile


def load_crops(path: str) -> List[CropProfile]:
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    crops: List[CropProfile] = []
    for d in data:
        ranges = {p: tuple(d[p]) for p in PARAMS}
        crops.append(CropProfile(name=d["name"], **ranges))
    return crops
