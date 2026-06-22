"""Tests for the scoring engine (pure, no API key)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agroadvisor.crops import load_crops  # noqa: E402
from agroadvisor.models import SoilClimate  # noqa: E402
from agroadvisor.recommend import _param_score, recommend, score_crop  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CROPS = load_crops(str(ROOT / "data" / "crops.json"))


def test_param_score_in_and_out_of_range():
    assert _param_score(5, 0, 10) == 1.0          # inside
    assert _param_score(20, 0, 10) == 0.0         # one full width (10) above -> 0
    assert _param_score(13, 0, 10) == 0.7         # 0.3 width above -> 0.7
    assert 0 < _param_score(15, 0, 10) < 1.0      # half a width above -> partial


def test_rice_ideal_inputs_rank_rice_first():
    sc = SoilClimate(n=90, p=40, k=35, ph=6.0, temperature=25, humidity=80, rainfall=200)
    recs = recommend(sc, CROPS, k=3)
    assert recs[0].crop == "rice"
    assert recs[0].score == 1.0
    assert all(recs[0].matches.values())


def test_scores_are_descending():
    sc = SoilClimate(n=70, p=45, k=40, ph=6.5, temperature=24, humidity=65, rainfall=120)
    recs = recommend(sc, CROPS, k=5)
    scores = [r.score for r in recs]
    assert scores == sorted(scores, reverse=True)


def test_score_crop_reports_matches():
    sc = SoilClimate(n=90, p=40, k=35, ph=6.0, temperature=25, humidity=80, rainfall=200)
    rice = next(c for c in CROPS if c.name == "rice")
    rec = score_crop(sc, rice)
    assert rec.matches["humidity"] is True
    assert 0.0 <= rec.score <= 1.0
