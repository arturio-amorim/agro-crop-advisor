#!/usr/bin/env python
"""Rank crops for given soil + climate — fully offline, no key.

    python scripts/recommend.py --n 90 --p 40 --k 35 --ph 6.0 \
        --temp 25 --humidity 80 --rainfall 200
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agroadvisor.crops import load_crops  # noqa: E402
from agroadvisor.models import SoilClimate  # noqa: E402
from agroadvisor.recommend import recommend  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    ap = argparse.ArgumentParser(description="Crop recommendation.")
    ap.add_argument("--n", type=float, default=90)
    ap.add_argument("--p", type=float, default=40)
    ap.add_argument("--k", type=float, default=35)
    ap.add_argument("--ph", type=float, default=6.0)
    ap.add_argument("--temp", type=float, default=25)
    ap.add_argument("--humidity", type=float, default=80)
    ap.add_argument("--rainfall", type=float, default=200)
    ap.add_argument("--k-top", type=int, default=3)
    args = ap.parse_args()

    sc = SoilClimate(args.n, args.p, args.k, args.ph, args.temp, args.humidity, args.rainfall)
    crops = load_crops(str(ROOT / "data" / "crops.json"))
    for r in recommend(sc, crops, k=args.k_top):
        in_range = sum(r.matches.values())
        print(f"  {r.score:.2f}  {r.crop:<10} ({in_range}/{len(r.matches)} params ideal)")


if __name__ == "__main__":
    main()
