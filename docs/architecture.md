# Architecture

```mermaid
flowchart TD
    S["Soil + climate inputs<br/>N · P · K · pH · temp · humidity · rainfall"] --> SC["Score each crop<br/>(per-parameter suitability)"]
    KB["Crop profiles<br/>(ideal ranges, crops.json)"] --> SC
    SC --> R["Ranked recommendations<br/>(score + which params fit)"]
    R --> A["LLM advisory (optional)<br/>plain-language tips"]
```

## Scoring — explainable on purpose

For each parameter, the value scores **1.0 inside** the crop's ideal range and
falls off **linearly** with distance outside it (relative to the range width).
The crop's score is the average across the seven parameters, and the result also
reports **which parameters fit** — so a farmer (or an auditor) can see *why* a
crop was recommended, not just a number.

## Design choices

- **Transparent engine, not a black box.** No opaque model — the ranking is a
  simple, inspectable score that's fully unit-tested with no API key.
- **Knowledge lives in data.** Crop agronomic ranges are JSON, easy to extend or
  localise per region.
- **LLM only explains.** The optional advisory step turns the ranked result into
  practical, grounded tips; it never changes the recommendation.
