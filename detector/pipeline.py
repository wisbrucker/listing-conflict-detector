"""The detector: the calls listed in pipeline.json, then code (decide.py) turns the written facts into conflicts."""

import asyncio
import json
import mimetypes
from pathlib import Path

from . import decide
from .listing import ROOT, normalise, option_values, prompt_fields

CONFIG = json.loads((Path(__file__).parent / "pipeline.json").read_text())


def conflicts_from_answers(row: dict, answers: dict[str, str | None]) -> list[dict]:
    """answers: call name -> the model's raw reply. An unreadable reply contributes nothing."""
    out: list[dict] = []
    for call in CONFIG["calls"]:
        out += decide.claims(answers.get(call["name"]), option_values(row), row) or []
    return out


def load_image(row: dict, images_dir: Path | None) -> tuple[bytes, str]:
    """The picture from `images_dir/<itemid>.*` when it is there, else downloaded from main_image_url."""
    found = sorted(images_dir.glob(f"{row['itemid']}.*")) if images_dir else []
    if found:
        return found[0].read_bytes(), mimetypes.guess_type(found[0].name)[0] or "image/jpeg"
    import requests  # imported here so scoring stored answers needs no network package; it carries its own certificates

    resp = requests.get(row["main_image_url"], timeout=30)
    resp.raise_for_status()
    return resp.content, resp.headers.get("content-type", "image/jpeg").split(";")[0]


async def detect(rows: list[dict], images_dir: Path | None = None, concurrency: int = 16) -> list[dict]:
    """One result per listing: verdict, conflicts, the raw answers and the tokens used. A listing whose picture or call
    fails gets verdict "ERROR" and the reason."""
    from .gemini import Gemini

    model = Gemini(CONFIG["model"], CONFIG.get("thinking"))
    prompts = {c["name"]: (ROOT / c["prompt"]).read_text(encoding="utf-8") for c in CONFIG["calls"]}
    sem = asyncio.Semaphore(concurrency)

    async def one(row: dict) -> dict:
        row = normalise(row)
        try:
            return await run(row)
        except Exception as e:  # a dead picture link or a refused call: recorded, the other listings still finish
            return {"itemid": row["itemid"], "verdict": "ERROR", "error": f"{type(e).__name__}: {e}", "conflicts": [],
                    "answers": {}, "input_tokens": 0, "output_tokens": 0, "thinking_tokens": 0}

    async def run(row: dict) -> dict:
        fields = prompt_fields(row)
        answers, tokens = {}, {"input_tokens": 0, "output_tokens": 0, "thinking_tokens": 0}
        async with sem:
            image = await asyncio.to_thread(load_image, row, images_dir) if any(c["image"] for c in CONFIG["calls"]) else None
            for call in CONFIG["calls"]:
                text = prompts[call["name"]].replace("{title}", fields["title"]).replace("{ota}", fields["ota"])
                reply = await model.call(text, *(image if call["image"] else (None, None)), call.get("resolution"))
                answers[call["name"]] = reply["raw"]
                for k in tokens:
                    tokens[k] += reply[k]
        found = conflicts_from_answers(row, answers)
        return {"itemid": row["itemid"], "verdict": "CONFLICT" if found else "NO_CONFLICT", "conflicts": found,
                "answers": answers, **tokens}

    return await asyncio.gather(*(one(r) for r in rows))


def cost_per_1000(results: list[dict]) -> float:
    price = CONFIG["price_usd_per_million_tokens"]
    usd = sum(r["input_tokens"] * price["input"] + (r["output_tokens"] + r["thinking_tokens"]) * price["output"]
              for r in results) / 1e6
    done = sum(r.get("verdict") != "ERROR" for r in results)
    return usd / max(done, 1) * 1000
