"""Scoring. A conflict counts only when it is named with its class.

A listing counts for a class when the detector names a conflict of that class and the label has one. It counts for the
whole detector when at least one class the detector names is a class the label has. Flagging a listing for the wrong
reason is a wrong flag."""

CLASSES = ["color", "size_weight_unit", "spec_model_contents", "product", "quantity", "brand", "packaging"]
NAMES = {"color": "Colour", "size_weight_unit": "Size and unit", "spec_model_contents": "Model and contents",
         "product": "Product", "quantity": "Quantity", "brand": "Brand", "packaging": "Packaging"}


def named(conflicts: list[dict]) -> set[str]:
    return {c["axis"] for c in conflicts if c.get("axis")}


def score(labels: dict[str, list[dict]], predictions: dict[str, list[dict]], only: str | None = None) -> tuple[int, int, int]:
    """(right, flagged, labeled) over the labeled listings."""
    right = flagged = labeled = 0
    for itemid, label in labels.items():
        said, real = named(predictions.get(itemid, [])), named(label)
        if only:
            said, real = said & {only}, real & {only}
        flagged += bool(said)
        labeled += bool(real)
        right += bool(said & real)
    return right, flagged, labeled


def fmt(t: tuple[int, int, int]) -> str:
    right, flagged, labeled = t
    pct = lambda a, b: f"{a / b * 100:.1f} ({a}/{b})" if b else "none"
    return f"P {pct(right, flagged)} / R {pct(right, labeled)}"


def table(labels: dict, ours: dict, bar: dict | None = None) -> str:
    cols = ["Ours"] + (["The bar"] if bar is not None else [])
    runs = [ours] + ([bar] if bar is not None else [])
    lines = ["| | " + " | ".join(cols) + " |", "|---" * (len(cols) + 1) + "|",
             "| Whole detector | " + " | ".join(fmt(score(labels, r)) for r in runs) + " |"]
    lines += [f"| {NAMES[c]} | " + " | ".join(fmt(score(labels, r, c)) for r in runs) + " |" for c in CLASSES]
    return "\n".join(lines)
