"""Code decides. The model only writes facts (the colours it sees, the values it reads). This module turns those
facts into conflicts: pair, class, the stated value and what it was compared with.

Each rule below cites the rulebook it was built under (version 1.7, not kept here; section numbers are that
version's) or the measurement that put it here. The current rules are rules/rules.md, version 1.9. Where a rule is in code and
not in the prompt, it is because the prompt line was tried first and did not change the model's answers.
"""

import json
import re

from . import colour

FENCE = re.compile(r"^```(?:json)?\s*|\s*```$")
CLASS_OF = {"size": "size_weight_unit", "model": "spec_model_contents", "product": "product", "count": "quantity"}


def claims(raw: str | None, values: tuple[str, ...] = (), row: dict | None = None) -> list[dict] | None:
    """The conflicts in one raw model reply, from either call. None when the reply is not readable JSON.
    values: the listing's option values. row: the listing (title, ota, ota_from_title)."""
    try:
        d = json.loads(FENCE.sub("", (raw or "").strip()))
        d.get("colors")
    except (ValueError, AttributeError):
        return None
    return _colour_claims(d, values, row) + _text_claims(d, row)


# ---- colour call (prompts/colour.md) ----

TINTS = {"peach", "pink", "mint", "lavender", "light blue", "yellow"}


def _colour_claims(d: dict, values: tuple[str, ...], row: dict | None) -> list[dict]:
    rows = [c for c in d.get("colors") or [] if isinstance(c, dict) and not _unlisted_code(c)]
    title = {n for c in rows if _is_title(c) for n in _names(c)}
    mains = {n for c in rows for n in _mains(c)}
    # rules.md section 3: a title listing several colours is no conflict when the picture matches one of them
    lists_options = len(title) >= 2 and any(colour.same(a, b) for a in title for b in mains)
    allowed = _picture_pairs(d, row)
    picture = [
        {"pair": _pair(c), "axis": "color", "seen": c.get("seen") or c.get("main_colors"), "stated": c.get("stated"),
         "stated_english": c.get("stated_english")}
        for c in rows
        if not any(colour.same(a, b) for a in _names(c) for b in _mains(c))  # the table calls the main colour the same
        and not (_is_title(c) and lists_options)
        and (allowed is None or _pair(c) in allowed)
        and (c.get("conflict") is True and not _all_shown(c, values) or _tint_on_neutral(c))]
    options_against_title = [
        {"pair": "title_ota", "axis": "color", "ota": c.get("stated")}
        for c in rows if not _is_title(c) and c.get("differs_from_title") is True and _title_has_colour(row)]
    return picture + options_against_title


def _picture_pairs(d: dict, row: dict | None) -> set | None:
    """The pairs that may carry a colour flag: those where a colour word that code finds in the source is in the family
    of none of the colours the picture shows, on any item or any chip. None: the reply has no picture facts."""
    if "item_colors" not in d or row is None:
        return None
    shown = [n for key in ("item_colors", "chip_colors") for c in d.get(key) or [] for n in colour.stated(str(c).lower(), False)]
    if not [n for c in d.get("item_colors") or [] for n in colour.stated(str(c).lower(), False)]:
        return set()
    sources = [("image_title", str(row["title"]), True)]
    sources += [("image_ota", str(v), k != "색상") for k, v in (row.get("ota") or {}).items()]
    sources += [("image_ota", str(v), True) for v in row.get("ota_from_title") or []]
    return {pair for pair, text, whole in sources
            if (words := colour.stated(text, whole) or colour.stated(text, False))
            and not any(colour.same(w, s) for w in words for s in shown)}


def _all_shown(c: dict, values: tuple[str, ...]) -> bool:
    """An option value naming two or more colours is one colourway: no conflict only when every named colour is on
    the item, as its main colour or on any other part (original policy: "completely absent from the item" is a conflict,
    "appearing anywhere on a two-tone item" is not)."""
    word = str(c.get("stated") or "").strip().lower()
    hits = [colour.stated(v, False) for v in values if word and word in v.lower()] if not _is_title(c) else []
    named = max(hits, key=len, default=[])
    shown = _mains(c) + [n for m in c.get("other_colors") or [] for n in colour.stated(str(m), False)]
    return len(named) >= 2 and all(any(colour.same(n, m) for m in shown) for n in named)


def _tint_on_neutral(c: dict) -> bool:
    """rules.md section 1.5: a stated tint is not a neutral. The model lets apricot pass on a cream product."""
    names, mains = _names(c), _mains(c)
    return (c.get("conflict") is False and bool(names) and bool(mains)
            and set(names) <= TINTS and all(m in colour.LADDER for m in mains))


def _unlisted_code(c: dict) -> bool:
    """rules.md section 5: a letter code that is not on the list is not stated. GR and BL are on it."""
    w = str(c.get("stated") or "").strip()
    return (re.fullmatch(r"[A-Z]{2,5}", w) is not None and sum(ch in "AEIOU" for ch in w) <= 1
            and w not in colour.CODES and w not in ("GR", "BL") and not colour.stated(w, True))


def _title_has_colour(row: dict | None) -> bool:
    """Options against title on colour stands only when code finds a colour word in the title's own wording."""
    return row is None or bool(colour.stated(str(row["title"]), False))


def _is_title(c: dict) -> bool:
    return str(c.get("source")).lower() == "title"


def _pair(c: dict) -> str:
    return "image_title" if _is_title(c) else "image_ota"


def _names(c: dict) -> list:
    return colour.stated(str(c.get("stated") or ""), False) or colour.stated(str(c.get("stated_english") or ""), False)


def _mains(c: dict) -> list:
    return [n for m in c.get("main_colors") or [] for n in colour.stated(str(m), False)]


# ---- text call (prompts/text.md): options against the title ----

LETTER_SIZE = r"\s*(?:X{0,3}[SML]|[2-9]XL|FREE|F)\s*(?:\(.*\))?\s*"
DIMENSION = (r"cm|mm|인치|inch|in\b|\"|”|m\b|미터|피트|ft", r"ml|리터|l\b|oz|온스|cc", r"kg|g\b|그램|킬로|lb|파운드")
PIECE_UNIT = r"개입|개|입|매|팩|롤|권|장|봉|캔|병|세트|박스|個|p\b|ea\b|pcs|pack|종|마리|타스|정|포|켤레|족"
NUMBER = r"\d+(?:\.\d+)?"


def _text_claims(d: dict, row: dict | None) -> list[dict]:
    none = lambda v: str(v or "none").strip().lower() in ("none", "")
    title = str((row or {}).get("title") or "")
    return [
        {"pair": "title_ota", "axis": _rating(c) or CLASS_OF[c["kind"]], "ota": c.get("stated"), "title": c.get("title_value")}
        for c in d.get("values") or []
        if isinstance(c, dict) and c.get("kind") in CLASS_OF and c.get("differs") is True
        and not none(c.get("title_value"))
        and (c["kind"] != "size" or _real_size(c.get("title_value")))
        and (c["kind"] != "count" or _real_count(c.get("stated")))
        and (row is None or not _not_comparable(c["kind"], str(c.get("stated") or ""), str(c.get("title_value") or ""), title))]


def _rating(c: dict) -> str | None:
    """Volts, watts, nanometres, hertz and channels are a rating, not a size: the labels file them under specs.
    GB and TB are a capacity and stay under size."""
    unit = r"\d\s*(w\b|v\b|nm|hz|채널|ch\b)"
    both = re.search(unit, str(c.get("stated") or ""), re.I) and re.search(unit, str(c.get("title_value") or ""), re.I)
    return "spec_model_contents" if c.get("kind") == "size" and both else None


def _real_size(text: object) -> bool:
    """The title's value is a size only when it has a number or is a named size. The model takes loose words
    ("빅사이즈", big size) and letters of a product name for sizes."""
    t = str(text or "")
    if re.search(r"빅사이즈|대용량|미니|소형|대형|중형|라지|스몰|선택", t):
        return False
    return bool(re.search(r"\d", t) or re.fullmatch(r"\s*(X{0,3}[SML]|FREE|F|소|중|대|특대)\s*", t, re.I))


def _real_count(text: object) -> bool:
    """An option count is a number of pieces with a piece unit, and not the order quantity "1개"
    (rules.md, Quantity: one counts a set, pack or box as 1)."""
    t = str(text or "").strip()
    return (re.fullmatch(r"1\s*개", t) is None
            and re.search(r"\d\s*(개|매|팩|롤|권|장|봉|캔|병|입|세트|박스|個|p\b|ea\b|pcs|pack)", t, re.I) is not None)


def _alone(value: str, title: str) -> bool:
    """The value stands in the title as its own word: not inside a code (A-L26B817), a range (~8XL) or a longer number."""
    return re.search(rf"(?:^|[\s(\[/,xX*]){re.escape(value.strip())}(?:$|[\s)\]/,xX*])", title, re.I) is not None


def _not_comparable(kind: str, stated: str, title_value: str, title: str) -> bool:
    """The model's flag does not stand when code can see the two values are not two values of one measure.
    Each case was read from wrong flags on the working set and holdout 1 to 1,000."""
    if kind == "size":
        if re.fullmatch(r"\s*\d+\s*(ea|개|p|pcs)\s*", stated, re.I):  # a count
            return True
        letter = re.fullmatch(LETTER_SIZE, title_value, re.I) is not None
        if letter != (re.fullmatch(LETTER_SIZE, stated, re.I) is not None):  # a letter size against a number: two sizing systems
            return True
        if (letter or re.fullmatch(r"\s*\d+\s*", title_value)) and not _alone(title_value, title):
            return True
        kinds = [{i for i, u in enumerate(DIMENSION) if re.search(rf"\d\s*(?:{u})", t.lower())} for t in (stated, title_value)]
        # a length against a volume, a volume against a weight: not compared unless the number is the same (rules.md 1.6)
        return bool(kinds[0] and kinds[1] and not kinds[0] & kinds[1]
                    and not set(re.findall(NUMBER, stated)) & set(re.findall(NUMBER, title_value)))
    if kind == "count":  # "5개" against "100개입": five orders of a pack of 100, the numbers multiply (rules.md, Quantity)
        same = {"팩": "pack", "個": "개", "ea": "개"}
        o, t = ({same.get(u.lower(), u.lower()) for u in re.findall(rf"\d\s*({PIECE_UNIT})", x, re.I)} for x in (stated, title_value))
        return bool(o and t and not o & t and o <= {"개", "세트"})
    if kind == "model":
        if colour.stated(stated, True):  # a colour value ("05 Black")
            return True
        no, nt = re.findall(NUMBER, stated), re.findall(NUMBER, title_value)
        if len(set(nt)) >= 2 and no and no[0] in nt and len(no[0]) <= 2 and "-" not in stated:  # title lists several models
            return True
        series = re.sub(r"\s*(시리즈|series)\s*", "", title_value, flags=re.I).lower().replace(" ", "")
        return bool(not nt and no and series and stated.lower().replace(" ", "").startswith(series))  # title names the series
    return False
