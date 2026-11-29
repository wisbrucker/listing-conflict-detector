"""The rules code applies, on small made-up listings, and the stored results end to end. No model call."""

import json

from detector import decide, labels, score
from detector.cli import SETS, stored
from detector.listing import normalise, option_values, split_title

ROW = normalise({"itemid": "1", "title": "면 티셔츠 블랙", "ota": {"색상": "레드"}, "ota_from_title": []})


def colour_answer(item_colors: list[str], flagged: bool) -> str:
    return json.dumps({"items": "one", "item_colors": item_colors, "chip_colors": [], "colors": [
        {"stated": "레드", "source": "ota", "stated_english": "red", "main_colors": item_colors, "other_colors": [],
         "conflict": flagged, "title_color": "black", "differs_from_title": False}]})


def test_title_is_split_at_the_first_comma():
    assert split_title("면 티셔츠, 블랙, XL") == ("면 티셔츠", ["블랙", "XL"])


def test_colour_flag_stands_when_the_stated_colour_is_not_shown():
    found = decide.claims(colour_answer(["blue"], True), option_values(ROW), ROW)
    assert [(c["pair"], c["axis"]) for c in found] == [("image_ota", "color")]


def test_colour_flag_is_dropped_when_the_picture_shows_the_stated_colour():
    assert decide.claims(colour_answer(["red"], True), option_values(ROW), ROW) == []


def test_same_family_shades_are_not_a_conflict():
    assert decide.colour.same("navy", "blue") and decide.colour.same("white", "ivory")
    assert not decide.colour.same("black", "red")


def test_order_quantity_one_is_not_a_count():
    answer = json.dumps({"values": [{"stated": "1개", "kind": "count", "title_value": "60개", "differs": True}]})
    row = normalise({"itemid": "2", "title": "배터리 60개", "ota": {"수량": "1개"}, "ota_from_title": []})
    assert decide.claims(answer, option_values(row), row) == []


def text_answer(stated: str, title_value: str) -> str:
    return json.dumps({"values": [{"stated": stated, "kind": "size", "title_value": title_value, "differs": True}]})


def test_size_flag_stands_for_two_amounts_of_one_measure():
    row = normalise({"itemid": "3", "title": "생수 500ml", "ota": {"용량": "2L"}, "ota_from_title": []})
    found = decide.claims(text_answer("2L", "500ml"), option_values(row), row)
    assert [(c["pair"], c["axis"]) for c in found] == [("title_ota", "size_weight_unit")]


def test_size_flag_is_dropped_for_a_loose_size_word():
    row = normalise({"itemid": "4", "title": "빅사이즈 티셔츠", "ota": {"사이즈": "XL"}, "ota_from_title": []})
    assert decide.claims(text_answer("XL", "빅사이즈"), option_values(row), row) == []


def test_an_unreadable_reply_is_not_an_answer():
    assert decide.claims("not json") is None


def test_a_wrong_class_is_a_wrong_flag():
    label = {"1": [{"pair": "image_ota", "axis": "color"}]}
    assert score.score(label, {"1": [{"pair": "image_ota", "axis": "product"}]}) == (0, 1, 1)
    assert score.score(label, {"1": [{"pair": "image_title", "axis": "color"}]}) == (1, 1, 1)


def test_label_check_catches_a_missing_summary():
    bad = {"itemid": "1", "verdict": "CONFLICT", "conflicts": [
        {"pair": "image_ota", "axis": "color", "conflict": True, "support": "Image: blue vs. OTA: 레드"}]}
    assert any("summary" in p for p in labels.problems(bad))


def test_stored_answers_beat_the_bar_on_every_set():
    for name in SETS:
        truth, ours, bar, cost = stored(name)
        (r, f, l), (br, bf, bl) = score.score(truth, ours), score.score(truth, bar)
        assert r / f > br / bf and r / l > br / bl, name
        assert cost < 1.13, name
