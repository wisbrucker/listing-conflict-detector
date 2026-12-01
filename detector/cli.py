"""Command line.

  python -m detector.cli score                 scores the stored answers against the labels and the bar; no model call
  python -m detector.cli score holdout_1_1000  one set only
  python -m detector.cli detect LISTINGS.jsonl --out RESULTS.jsonl [--images DIR]   runs the detector (paid calls)
  python -m detector.cli score-run RESULTS.jsonl   scores a file written by detect against the labels
  python -m detector.cli check-labels          checks every label against the label format
  python -m detector.cli gap                   per class: what this detector finds that the bar misses, and the reverse
  python -m detector.cli compare               the 700 unseen listings: the bar, this detector, the bar plus the text call
"""

import argparse
import asyncio
import json
import sys
from collections import Counter
from pathlib import Path

from . import decide, pipeline, score
from .labels import check_file
from .listing import ROOT, normalise, read_jsonl

DATA = ROOT / "data"
SETS = ["working", "hard_cases", "holdout_1_1000"]
UNSEEN = ["holdout_1001_1500", "test"]


def stored(name: str) -> tuple[dict, dict, dict, float]:
    """labels, our conflicts rebuilt from the stored raw answers, the bar's conflicts, our cost per 1,000 listings."""
    rows = {r["itemid"]: normalise(r) for r in read_jsonl(DATA / "listings.jsonl") if r["set"] == name}
    labels = {r["itemid"]: r["conflicts"] for r in read_jsonl(DATA / "labels.jsonl") if r["set"] == name}
    answers: dict[str, dict] = {i: {} for i in rows}
    tokens = {i: {"input_tokens": 0, "output_tokens": 0, "thinking_tokens": 0} for i in rows}
    for call in pipeline.CONFIG["calls"]:
        for a in read_jsonl(DATA / "answers" / "ours" / f"{name}.{call['name']}.jsonl"):
            answers[a["itemid"]][call["name"]] = a["raw"]
            for k in tokens[a["itemid"]]:
                tokens[a["itemid"]][k] += a.get(k) or 0
    ours = {i: pipeline.conflicts_from_answers(rows[i], answers[i]) for i in rows}
    bar = {b["itemid"]: b["conflicts"] if b["verdict"] == "CONFLICT" else [] for b in read_jsonl(DATA / "answers" / "bar" / f"{name}.jsonl")}
    return labels, ours, bar, pipeline.cost_per_1000(list(tokens.values()))


def cmd_score(names: list[str]) -> None:
    for name in names or SETS:
        labels, ours, bar, cost = stored(name)
        print(f"\n{name}: {len(labels)} listings, {sum(bool(v) for v in labels.values())} with a conflict; "
              f"ours USD {cost:.2f} per 1,000 listings\n")
        print(score.table(labels, ours, bar))


def cmd_gap(names: list[str]) -> None:
    """Per class: the labeled conflicts each detector finds, and who finds what the other misses."""
    count = {c: [0, 0, 0, 0, 0] for c in score.CLASSES}  # labeled, both, only ours, only the bar, neither
    for name in names or SETS:
        labels, ours, bar, _ = stored(name)
        for itemid, label in labels.items():
            for c in score.named(label):
                we, they = c in score.named(ours.get(itemid, [])), c in score.named(bar.get(itemid, []))
                count[c][0] += 1
                count[c][1 if we and they else 2 if we else 3 if they else 4] += 1
    print("| Class | Labeled | Both find | Only this detector | Only the bar | Neither |\n|---|---|---|---|---|---|")
    for c, n in count.items():
        print(f"| {score.NAMES[c]} | " + " | ".join(map(str, n)) + " |")
    total = [sum(n[i] for n in count.values()) for i in range(5)]
    print("| All classes | " + " | ".join(map(str, total)) + " |")


def cmd_compare(names: list[str]) -> None:
    """One table over the given sets together: the bar, this detector, and the bar plus this detector's text call."""
    labels, ours, bar, plus = {}, {}, {}, {}
    for name in names or UNSEEN:
        lab, o, b, _ = stored(name)
        rows = {r["itemid"]: normalise(r) for r in read_jsonl(DATA / "listings.jsonl") if r["set"] == name}
        text = {a["itemid"]: a["raw"] for a in read_jsonl(DATA / "answers" / "ours" / f"{name}.text.jsonl")}
        for i in lab:
            plus[i] = b.get(i, []) + (decide.claims(text.get(i), pipeline.option_values(rows[i]), rows[i]) or [])
        labels |= lab; ours |= o; bar |= b
    print(f"\n{', '.join(names or UNSEEN)}: {len(labels)} listings, {sum(bool(v) for v in labels.values())} with a conflict\n")
    print("| | The bar | This detector | The bar plus the text call |\n|---|---|---|---|")
    for c in [None] + score.CLASSES:
        print(f"| {score.NAMES.get(c, 'Whole detector')} | " + " | ".join(score.fmt(score.score(labels, r, c)) for r in (bar, ours, plus)) + " |")


def cmd_detect(listings: Path, out: Path, images: Path | None) -> None:
    from dotenv import load_dotenv

    load_dotenv(ROOT / ".env")
    rows = read_jsonl(listings)
    results = asyncio.run(pipeline.detect(rows, images))
    out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in results), encoding="utf-8")
    flagged, failed = (sum(r["verdict"] == v for r in results) for v in ("CONFLICT", "ERROR"))
    print(f"wrote {out}: {len(results)} listings, {flagged} flagged, {failed} failed; USD {pipeline.cost_per_1000(results):.2f} per 1,000 listings")


def cmd_score_run(results: Path) -> None:
    """Scores a results file written by `detect` against the labels of the listings in it."""
    found = {r["itemid"]: r["conflicts"] for r in read_jsonl(results) if r["verdict"] != "ERROR"}
    rows = [r for r in read_jsonl(DATA / "labels.jsonl") if r["itemid"] in found and r["verdict"] != "UNSETTLED"]
    labels = {r["itemid"]: r["conflicts"] for r in rows}
    print(f"\n{results}: {len(labels)} labeled listings, {sum(bool(v) for v in labels.values())} with a conflict; "
          f"sets: {dict(Counter(r['set'] for r in rows))}\n")
    print(score.table(labels, found))


def cmd_check_labels() -> None:
    path = DATA / "labels.jsonl"
    rows, problems = read_jsonl(path), check_file(path)
    print(f"{path.name}: {len(rows)} labels, {len(problems)} problems")
    sets = {r["itemid"]: r["set"] for r in rows}
    kinds = Counter((sets[p.split(": ", 1)[0]], p.split(": ", 1)[1].split(":")[0]) for p in problems)
    for (name, kind), n in sorted(kinds.items()):
        print(f"   {n:5d}  {name}: {kind}")
    sys.exit(1 if problems else 0)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("score").add_argument("sets", nargs="*", help=", ".join(SETS))
    d = sub.add_parser("detect")
    d.add_argument("listings", type=Path)
    d.add_argument("--out", type=Path, required=True)
    d.add_argument("--images", type=Path)
    sub.add_parser("score-run").add_argument("results", type=Path)
    sub.add_parser("check-labels")
    sub.add_parser("gap").add_argument("sets", nargs="*", help=", ".join(SETS))
    sub.add_parser("compare").add_argument("sets", nargs="*", help=", ".join(UNSEEN))
    args = p.parse_args()
    if args.cmd == "score":
        cmd_score(args.sets)
    elif args.cmd == "gap":
        cmd_gap(args.sets)
    elif args.cmd == "compare":
        cmd_compare(args.sets)
    elif args.cmd == "score-run":
        cmd_score_run(args.results)
    elif args.cmd == "detect":
        cmd_detect(args.listings, args.out, args.images)
    else:
        cmd_check_labels()


if __name__ == "__main__":
    main()
