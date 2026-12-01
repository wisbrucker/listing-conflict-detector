"""Colour comparison as a table: a stated colour word against the colours read from the picture.

The buckets, the neutral ladder and the khaki reading are those of rulebook 1.7 section 5 (Color), written as data.
The current rules (rules/rules.md, version 1.9) are stricter: colours match only when they are the same colour.
One addition that is not in the rulebook: silver matches grey and light grey (a grey laptop is read as silver).

Left unread on purpose: letter codes beyond the rulebook's list (the rulebook: not stated), and words between two
colour families (mustard, lime), which would need a matching rule the rulebook does not have. Skin and nude words are
read as "nude", which matches beige and peach (owner's ruling, 2026-11-29).
"""

import re

LADDER = {"white": 0, "ivory": 0, "beige": 1, "light grey": 1, "grey": 2, "taupe": 2, "charcoal": 3, "black": 4}
# pairs of different words that still match, beyond the ladder
SAME = [{"navy", "blue"}, {"blue", "light blue"}, {"green", "olive"}, {"green", "mint"}, {"red", "wine"}, {"purple", "lavender"},
        {"brown", "camel"}, {"khaki", "olive"}, {"khaki", "beige"}, {"khaki", "camel"}, {"coral", "pink"}, {"coral", "orange"},
        {"peach", "coral"}, {"nude", "beige"}, {"nude", "peach"}, {"silver", "grey"}, {"silver", "light grey"}] + [{"teal", c} for c in ("blue", "green", "navy", "light blue", "mint")]

# stated words, longest first within the scan. Korean words and English words; codes are matched separately.
WORDS = {
    "charcoal": ["다크그레이", "다크 그레이", "진회색", "진그레이", "딥그레이", "딥 그레이", "차콜", "챠콜", "먹색", "charcoal", "dark grey", "dark gray"],
    "light grey": ["라이트그레이", "라이트 그레이", "멜란지그레이", "멜란지 그레이", "연그레이", "연회색", "멜란지", "light grey", "light gray"],
    "light blue": ["스카이블루", "라이트블루", "아이스블루", "페일블루", "연블루", "하늘색", "소라색", "스카이", "연청", "light blue", "sky blue"],
    "white": ["오프화이트", "화이트", "하얀색", "흰색", "백색", "하양", "off white", "white"],
    "ivory": ["아이보리", "상아색", "에크루", "크림", "ivory", "cream"],
    "beige": ["베이지", "오트밀", "샌드", "beige", "sand"],
    "grey": ["그레이", "회색", "쥐색", "grey", "gray"],
    "taupe": ["토프", "taupe"],
    "black": ["블랙", "검정", "검은색", "까만색", "흑색", "흑청", "black"],
    "navy": ["네이비", "인디고", "남색", "곤색", "진청", "navy"],
    "blue": ["블루", "파랑", "파란색", "청색", "중청", "blue"],
    "teal": ["청록", "터콰이즈", "teal", "turquoise"],
    "olive": ["올리브", "국방색", "olive"],
    "khaki": ["카키", "khaki"],
    "mint": ["민트", "mint"],
    "green": ["그린", "초록", "녹색", "연두색", "green"],
    "wine": ["와인", "버건디", "wine", "burgundy"],
    "red": ["레드", "빨강", "빨간색", "붉은색", "적색", "스칼렛", "red"],
    "coral": ["코랄", "산호색", "coral"],
    "peach": ["피치", "살구", "복숭아색", "peach", "apricot"],
    "pink": ["핑크", "분홍", "더스티로즈", "pink"],
    "lavender": ["라벤더", "라일락", "연보라", "라이트퍼플", "lavender"],
    "purple": ["퍼플", "보라", "바이올렛", "purple", "violet"],
    "camel": ["카멜", "낙타색", "황토색", "camel"],
    "brown": ["브라운", "갈색", "밤색", "고동색", "커피색", "brown"],
    "yellow": ["옐로우", "옐로", "노랑", "노란색", "황색", "yellow"],
    "orange": ["오렌지", "오랜지", "주황색", "주황", "orange"],
    "gold": ["골드", "금색", "gold"],
    "silver": ["실버", "은색", "silver"],
    "clear": ["투명", "클리어", "clear"],
}
# Words that also name something that is not a colour (coffee, chocolate, the navy, a seasoning called 연두).
# They are a colour only as the value of the colour option.
OPTION_ONLY = {
    "charcoal": ["그래파이트"],
    "brown": ["커피", "초콜릿"],
    "camel": ["캐러멜", "카라멜"],
    "green": ["연두"],
    "blue": ["코발트"],
    "light blue": ["하늘", "소라"],
    "navy": ["해군"],
    "wine": ["부르고뉴"],
    # owner, 2026-11-29: skin and nude words name a pale skin tone, same family as beige and as peach
    "nude": ["스킨", "누드", "살색", "피부색", "nude"],
}
CODES = {"BK": "black", "BLK": "black", "WH": "white", "WT": "white", "WHT": "white", "IV": "ivory", "NV": "navy", "NY": "navy",
         "NVY": "navy", "GY": "grey", "GRY": "grey", "BE": "beige", "BR": "brown", "KH": "khaki", "RD": "red", "PK": "pink",
         "PNK": "pink", "YE": "yellow", "GN": "green", "OR": "orange", "PP": "purple"}
SCAN = sorted([(w, c, False) for c, ws in WORDS.items() for w in ws] + [(w, c, True) for c, ws in OPTION_ONLY.items() for w in ws],
              key=lambda x: -len(x[0]))
EDGE = r"0-9A-Za-z가-힣"
# Brand names and words that hold a colour word and state no colour (Black Yak, Black Friday, Bluetooth, Redmi)
NOT_COLOUR = ["블랙야크", "블랙 프라이데이", "블랙프라이데이", "블랙박스", "블루투스", "블루베리", "블루레이", "레드미", "핑크퐁",
              "화이트닝", "화이트보드", "오렌지다몸"]


def stated(text: str, whole: bool) -> list[str]:
    """Colour words in a title or option value. whole=True: the word must stand alone (블랙 is not found in 블랙야크)."""
    if "혼합" in text or re.fullmatch(r"\s*[A-Z]{2,3}\s*", text) and text.strip() in CODES:
        return [CODES[text.strip()]] if text.strip() in CODES else []
    if re.fullmatch(r"\s*(\S\s+)+\S\s*", text):  # a word typed with a space between every letter
        text = re.sub(r"\s+", "", text)
    found, low = [], text.lower().replace("업그레이드", " ")  # 그레이 (grey) inside "upgrade" states no colour
    for word in NOT_COLOUR:
        low = low.replace(word, " ")
    for word, colour, option_only in SCAN:
        if option_only and whole:
            continue
        # in a colour field an English word may be glued to a code that follows it (NAVYE493370)
        pattern = (rf"(?<![{EDGE}])" + re.escape(word) + rf"(?![{EDGE}])") if whole else (rf"(?<![a-z])" + re.escape(word)) if word.isascii() else re.escape(word)
        if re.search(pattern, low):
            found.append(colour)
            low = re.sub(pattern, " ", low)
    return list(dict.fromkeys(found))


def same(a: str, b: str) -> bool:
    if a == b or {a, b} in SAME:
        return True
    return a in LADDER and b in LADDER and abs(LADDER[a] - LADDER[b]) <= 1

