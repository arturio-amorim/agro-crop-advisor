"""Domain models (pure dataclasses)."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Tuple

# the soil/climate parameters scored, in order
PARAMS = ("n", "p", "k", "ph", "temperature", "humidity", "rainfall")

Range = Tuple[float, float]


@dataclass
class SoilClimate:
    n: float            # nitrogen (kg/ha)
    p: float            # phosphorus (kg/ha)
    k: float            # potassium (kg/ha)
    ph: float           # soil pH
    temperature: float  # average temperature (°C)
    humidity: float     # relative humidity (%)
    rainfall: float     # rainfall (mm)


@dataclass
class CropProfile:
    name: str
    n: Range
    p: Range
    k: Range
    ph: Range
    temperature: Range
    humidity: Range
    rainfall: Range


@dataclass
class Recommendation:
    crop: str
    score: float                  # 0.0 .. 1.0
    matches: Dict[str, bool] = field(default_factory=dict)  # param -> within ideal range
