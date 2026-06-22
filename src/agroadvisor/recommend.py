"""Transparent crop-suitability scoring (pure Python, fully testable).

Each parameter scores 1.0 inside the crop's ideal range, falling off linearly
with distance outside it (relative to the range width). The crop score is the
average across parameters — explainable, not a black box.
"""
from __future__ import annotations

from typing import List

from .models import PARAMS, CropProfile, Recommendation, SoilClimate


def _param_score(value: float, lo: float, hi: float) -> float:
    if lo <= value <= hi:
        return 1.0
    width = max(hi - lo, 1e-6)
    distance = (lo - value) if value < lo else (value - hi)
    return max(0.0, 1.0 - distance / width)


def score_crop(sc: SoilClimate, crop: CropProfile) -> Recommendation:
    total = 0.0
    matches = {}
    for param in PARAMS:
        lo, hi = getattr(crop, param)
        value = getattr(sc, param)
        total += _param_score(value, lo, hi)
        matches[param] = lo <= value <= hi
    return Recommendation(crop=crop.name, score=round(total / len(PARAMS), 4), matches=matches)


def recommend(sc: SoilClimate, crops: List[CropProfile], k: int = 3) -> List[Recommendation]:
    ranked = [score_crop(sc, c) for c in crops]
    ranked.sort(key=lambda r: r.score, reverse=True)
    return ranked[:k]
