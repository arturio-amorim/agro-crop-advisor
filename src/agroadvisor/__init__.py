"""agroadvisor — crop recommendation from soil + climate.

Transparent scoring engine (pure-Python, tested); LLM only for the
farmer-friendly explanation.
"""
from .config import Settings, get_settings
from .models import CropProfile, Recommendation, SoilClimate
from .recommend import recommend

__version__ = "0.1.0"
__all__ = ["Settings", "get_settings", "CropProfile", "Recommendation", "SoilClimate", "recommend", "__version__"]
