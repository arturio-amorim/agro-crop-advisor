"""Turn a crop recommendation into farmer-friendly advice (needs an API key)."""
from __future__ import annotations

from typing import List

from .config import Settings
from .models import Recommendation, SoilClimate

SYSTEM_PROMPT = (
    "You are a practical agronomy advisor. Give concise, actionable advice to a "
    "farmer based ONLY on the provided recommendation and measured inputs. Do not "
    "invent numbers. Keep it grounded and easy to act on."
)


def advise(sc: SoilClimate, recommendations: List[Recommendation], settings: Settings) -> str:
    top = recommendations[0]
    recs = "\n".join(
        f"- {r.crop}: suitability {r.score:.2f} "
        f"({sum(r.matches.values())}/{len(r.matches)} params in ideal range)"
        for r in recommendations
    )
    inputs = (
        f"N={sc.n}, P={sc.p}, K={sc.k}, pH={sc.ph}, "
        f"temp={sc.temperature}C, humidity={sc.humidity}%, rainfall={sc.rainfall}mm"
    )
    prompt = (
        f"Soil & climate measurements:\n{inputs}\n\n"
        f"Ranked crop suitability:\n{recs}\n\n"
        f"Explain why {top.crop} is the best fit for these conditions, mention any "
        "parameter that is out of its ideal range, and give 3 practical tips for growing it here."
    )
    return _call(prompt, settings)


def _call(prompt: str, settings: Settings) -> str:
    if settings.llm_provider == "anthropic":
        import anthropic

        client = anthropic.Anthropic()
        msg = client.messages.create(
            model=settings.gen_model,
            max_tokens=500,
            temperature=0.3,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": prompt}],
        )
        return "".join(b.text for b in msg.content if b.type == "text").strip()

    from openai import OpenAI

    if settings.llm_provider == "ollama":
        client = OpenAI(base_url=settings.ollama_base_url, api_key="ollama")  # local, free
        model = settings.ollama_model
    else:
        client = OpenAI()
        model = settings.openai_model
    resp = client.chat.completions.create(
        model=model,
        temperature=0.3,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
    )
    return (resp.choices[0].message.content or "").strip()
