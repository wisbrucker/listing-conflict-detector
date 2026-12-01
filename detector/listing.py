"""A listing as the prompts see it. The title is its own wording before the first comma; everything after the first
comma is option values the site appended, so it counts as options (rules/rules.md, section 2, "The sources")."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read_jsonl(path: Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def split_title(raw_title: str) -> tuple[str, list[str]]:
    """(the title's own wording, the appended option values)."""
    own, *appended = [part.strip() for part in raw_title.split(",")]
    return own, [a for a in appended if a]


def normalise(row: dict) -> dict:
    """Accepts a stored listing (title already split, `ota_from_title` present) or a raw one (`raw_title`)."""
    row = dict(row, itemid=str(row["itemid"]), ota=row.get("ota") or {})
    if "ota_from_title" not in row or row["ota_from_title"] is None:
        row["title"], row["ota_from_title"] = split_title(row.get("raw_title") or row["title"])
    return row


def prompt_fields(row: dict) -> dict[str, str]:
    """What fills {title} and {ota} in a prompt. Options are name=value; appended title parts have no name."""
    table = [f"{k}={v}" for k, v in row["ota"].items()]
    return {"title": row["title"], "ota": " | ".join(table + list(row["ota_from_title"]))}


def option_values(row: dict) -> tuple[str, ...]:
    return tuple(map(str, list(row["ota"].values()) + list(row["ota_from_title"])))
