#!/usr/bin/env python
"""Recommend crops and generate farmer-friendly advice (needs an API key).

    python scripts/advise.py --n 90 --p 40 --k 35 --ph 6.0 --temp 25 --humidity 80 --rainfall 200
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agroadvisor.advise import advise  # noqa: E402
from agroadvisor.config import get_settings  # noqa: E402
from agroadvisor.crops import load_crops  # noqa: E402
from agroadvisor.models import SoilClimate  # noqa: E402
from agroadvisor.recommend import recommend  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    ap = argparse.ArgumentParser(description="Crop recommendation + advice.")
    ap.add_argument("--n", type=float, default=90)
    ap.add_argument("--p", type=float, default=40)
    ap.add_argument("--k", type=float, default=35)
    ap.add_argument("--ph", type=float, default=6.0)
    ap.add_argument("--temp", type=float, default=25)
    ap.add_argument("--humidity", type=float, default=80)
    ap.add_argument("--rainfall", type=float, default=200)
    args = ap.parse_args()

    sc = SoilClimate(args.n, args.p, args.k, args.ph, args.temp, args.humidity, args.rainfall)
    crops = load_crops(str(ROOT / "data" / "crops.json"))
    recs = recommend(sc, crops, k=3)

    print("Top crops:", ", ".join(f"{r.crop} ({r.score:.2f})" for r in recs), "\n")
    print(advise(sc, recs, get_settings()))


if __name__ == "__main__":
    main()
