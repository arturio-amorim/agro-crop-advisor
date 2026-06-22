# 🌱 Agro Crop Advisor

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License: MIT](https://img.shields.io/badge/license-MIT-green)
![AgriTech](https://img.shields.io/badge/AgriTech-crop%20recommendation-2e7d32)

Recommend the most suitable crops for a field from **soil + climate** inputs,
using a **transparent scoring engine** — then explain the choice with an LLM in
plain language for the farmer.

> Agribusiness AI portfolio piece. The recommendation engine is **pure-Python
> and fully tested** (explainable, no black box); only the advisory text uses an
> LLM. Same engineering bar as the rest of my portfolio.

## ✨ Features

- **Explainable crop scoring** — per-parameter suitability (N, P, K, pH,
  temperature, humidity, rainfall) → ranked crops, with which parameters fit.
- **Knowledge in data** — crop agronomic ranges live in `crops.json`, easy to
  extend or localise.
- **LLM advisory (optional)** — turns the ranking into practical, grounded tips.
- **No black box, no key needed** for the recommendation itself.

## 🏗️ Architecture

```mermaid
flowchart LR
    S[Soil + climate] --> E["Scoring engine"] --> R[Ranked crops] --> A["LLM advice (optional)"]
    KB[crops.json] --> E
```

Details in [`docs/architecture.md`](docs/architecture.md).

## 🚀 Quickstart

```bash
pip install -e .

# 1. Recommend crops — fully offline, no key
python scripts/recommend.py --n 90 --p 40 --k 35 --ph 6.0 --temp 25 --humidity 80 --rainfall 200
```

Output:

```
  1.00  rice       (7/7 params ideal)
  0.98  coffee     (6/7 params ideal)
  0.98  sugarcane  (6/7 params ideal)
```

```bash
# 2. Add farmer-friendly advice (needs an API key)
cp .env.example .env       # add ANTHROPIC_API_KEY
python scripts/advise.py --n 90 --p 40 --k 35 --ph 6.0 --temp 25 --humidity 80 --rainfall 200
```

## 🗂️ Project structure

```
agro-crop-advisor/
├── src/agroadvisor/
│   ├── recommend.py   # transparent scoring engine  ← the core
│   ├── crops.py       # load crop profiles
│   ├── advise.py      # LLM advisory (optional)
│   └── models.py
├── data/crops.json    # crop agronomic ranges
├── scripts/           # recommend.py (offline), advise.py (LLM)
└── tests/             # scoring + loading, no key
```

## ✅ Tests

```bash
pytest -q     # scoring engine + crop loading, fully offline
```

## 🧭 Roadmap

- [x] Explainable scoring engine + crop knowledge base
- [x] Ranked recommendations with per-parameter fit
- [x] Optional LLM advisory
- [ ] Region presets + seasonal planting calendar
- [ ] Weather-API integration for live climate inputs
- [ ] Web form UI

## 📄 License

MIT — see [LICENSE](LICENSE).

---

Built by **Arturio Amorim Sobrinho** — AI/LLM Engineer.
[GitHub](https://github.com/arturio-amorim) · [LinkedIn](https://www.linkedin.com/in/arturio-amorim-33b60736/)
