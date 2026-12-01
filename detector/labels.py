"""The label schema, as a check. One label per listing:

  {"itemid": "...", "set": "...", "verdict": "CONFLICT" | "NO_CONFLICT", "status": "settled", "basis": "...",
   "conflicts": [
      {"pair": "image_title" | "image_ota" | "title_ota", "axis": <class>, "conflict": "3 to 6 word summary",
       "support": "Source A: exact quote or visual vs. Source B: exact quote or visual"}]}

Version 1 had undecided listings (verdict "UNSETTLED", status "unsettled"); version 2 has none. The check still allows them.
"""

from pathlib import Path

from .listing import read_jsonl
from .score import CLASSES

PAIRS = {"image_title": ("Image", "Title"), "image_ota": ("Image", "OTA"), "title_ota": ("Title", "OTA")}
VERDICTS = ("CONFLICT", "NO_CONFLICT")


def problems(label: dict) -> list[str]:
    out = []
    if label.get("verdict") == "UNSETTLED" and label.get("status") == "unsettled":
        return out  # not yet decided: kept in the full dataset, in no scored set
    if label.get("verdict") not in VERDICTS:
        out.append(f"verdict {label.get('verdict')!r}")
    rows = label.get("conflicts")
    if not isinstance(rows, list):
        return out + ["conflicts is not a list"]
    if (label.get("verdict") == "CONFLICT") != bool(rows):
        out.append("verdict and conflicts disagree")
    seen = set()
    for c in rows:
        if c.get("pair") not in PAIRS:
            out.append(f"pair {c.get('pair')!r}")
        if c.get("axis") not in CLASSES:
            out.append(f"class {c.get('axis')!r}")
        summary, support = c.get("conflict"), c.get("support")
        if not isinstance(summary, str) or not summary.strip():
            out.append(f"summary is not text: {summary!r}")
        elif not 3 <= len(summary.split()) <= 6:
            out.append(f"summary is not 3 to 6 words: {summary!r}")
        first, second = PAIRS.get(c.get("pair"), ("", ""))
        if not isinstance(support, str) or not support.startswith(first + ":") or f" vs. {second}:" not in support:
            out.append(f"support is not '{first}: ... vs. {second}: ...'")
        if (c.get("pair"), c.get("axis")) in seen:
            out.append(f"two rows for {c.get('pair')} / {c.get('axis')}")
        seen.add((c.get("pair"), c.get("axis")))
    return out


def check_file(path: Path) -> list[str]:
    out, ids = [], set()
    for label in read_jsonl(path):
        if label.get("itemid") in ids:
            out.append(f"{label.get('itemid')}: listed twice")
        ids.add(label.get("itemid"))
        out += [f"{label.get('itemid')}: {p}" for p in problems(label)]
    return out
