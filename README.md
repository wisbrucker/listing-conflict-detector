# Listing conflict detector

## 1. Purpose

Find listings whose main picture, title and options contradict each other, and name each conflict: which two sources
disagree, and on what topic. Runs on Gemini 3.1 Flash-Lite.

## 2. Result

- **The bar beats this detector on unseen listings.** "The bar" is the detector already in use: prompt v13 flags a
  listing, prompt v37 confirms it. On 700 listings nobody read while building, the bar scores P 89.7 / R 73.4 and this
  detector scores P 86.8 / R 69.0.
- **Only this detector's text call adds anything.** Adding it to the bar raises recall by about 10 points (R 83.1) and
  costs about 2 points of precision (P 87.7).
- **That gain is unproven.** It was found after the 700 were scored. The clean test is `holdout_1501_2000`, which is
  sealed and has not been run.

Full numbers are in section 6.

## 3. Rules

What counts as a conflict:

| File | What it is |
|---|---|
| [rules/original_policy.md](rules/original_policy.md) | The original one-page policy |
| [rules/rules.md](rules/rules.md) | The rulebook, version 1.9. The policy written out rule by rule. Section 6 lists where it goes beyond the policy, with the owner's reason for each |
| [rules/rulings.md](rules/rulings.md) | The owner's calls on cases the rulebook does not spell out |
| [rules/README.md](rules/README.md) | Policy, rulebook and the bar point by point: what the bar checks, what it finds, and where it misses |

In short: three sources (picture, title, options) give three pairs. Each pair is compared on seven topics: product,
brand, colour, size, quantity, specs and contents, packaging. A conflict is two values that cannot both be true of the
one item sold. The title is its wording before the first comma; the rest is options.

Both rule files are copied word for word from the project that made the labels. Paths inside them (`gold/...`) are
that project's.

## 4. Labels

[data/labels.jsonl](data/labels.jsonl), version 2. Format and sets: [data/README.md](data/README.md).

### Volume and mix

| | Listings |
|---|---|
| Labeled | 12,204 |
| Conflict | 4,344 (5,865 conflict rows) |
| No conflict | 7,860 |
| Undecided | 0 |

Listings with a conflict on each topic (a listing can have more than one):

| Topic | Listings |
|---|---|
| Colour | 2,923 |
| Product | 698 |
| Size | 549 |
| Specs and contents | 518 |
| Quantity | 116 |
| Brand | 61 |
| Packaging | 5 |

Conflict rows by pair: picture vs options 3,211, title vs options 1,516, picture vs title 1,138.

### How they were made

1. **Version 1.** Two Gemini Flash passes per listing. Where they disagreed, stronger passes and the owner decided.
2. **Version 2 re-read.** Every listing was read again by two independent readers (Claude Sonnet) under rulebook 1.8,
   on the original Korean text and the picture.
3. **Judge.** Where a reader disagreed with the label, a stronger model (Claude Opus) read the listing and decided:
   1,674 listings.
4. **Owner.** Cases the judge could not settle, and cases the owner wanted to see, were decided by the owner on review
   pages: 154 listings. His decisions outrank the judge.
5. **Rulebook 1.9.** It changed colour matching to "same colour only". The 222 judge colour calls made with the old
   test were re-checked against it. One label changed.

Against version 1: 506 verdicts changed (261 conflict to no conflict, 245 no conflict to conflict), and the 131
undecided listings were decided (39 conflict, 92 no conflict).

### Accuracy

- **Judge against the owner.** The owner checked a sample of judge decisions: he agreed on 51 of 53 differences, 28 of
  30 listings. Both misses were judge errors and were fixed. He saw the judge's call, so this check was not blind.
- **Not measured.** No blind check of the final labels has been run.
- **Format.** `python -m detector.cli check-labels` finds 144 summaries that are not 3 to 6 words, all in the proof
  and sealed sets. No verdict, pair or topic is affected.

## 5. Detector

Two calls per listing, then code decides:

1. **Colour call** ([prompts/colour.md](prompts/colour.md), picture at low resolution). The model writes facts: each
   item's colour in the picture, the colour chips, each colour word in the title and options.
2. **Text call** ([prompts/text.md](prompts/text.md), no picture). The model lists every size, model code, product and
   count in the options beside the title's value of the same kind.
3. **Code** ([detector/decide.py](detector/decide.py)) turns those facts into conflicts. Colour families are a table:
   [detector/colour.py](detector/colour.py). The table follows rulebook 1.7 and is looser than 1.9.

Cost per 1,000 listings: this detector USD 0.90, the bar USD 1.13, the bar plus the text call USD 1.47.

The bar's two prompts are in [prompts/](prompts/) for reference.

## 6. Scores

All scored on labels version 2. A conflict counts only when it is named with its topic; a flag for the wrong reason is
a wrong flag. Precision / recall, with counts.

### 700 unseen listings (`holdout_1001_1500` and `test`)

Nobody read these listings while building. 248 have a conflict.

| Topic | The bar | This detector | The bar plus the text call |
|---|---|---|---|
| **Whole** | **P 89.7 (182/203) / R 73.4 (182/248)** | **P 86.8 (171/197) / R 69.0 (171/248)** | **P 87.7 (206/235) / R 83.1 (206/248)** |
| Colour | P 93.2 (137/147) / R 78.3 (137/175) | P 90.3 (140/155) / R 80.0 (140/175) | P 93.2 (137/147) / R 78.3 (137/175) |
| Size | P 94.7 (18/19) / R 41.9 (18/43) | P 87.5 (21/24) / R 48.8 (21/43) | P 89.5 (34/38) / R 79.1 (34/43) |
| Specs and contents | P 65.0 (13/20) / R 50.0 (13/26) | P 70.8 (17/24) / R 65.4 (17/26) | P 64.9 (24/37) / R 92.3 (24/26) |
| Product | P 82.4 (14/17) / R 41.2 (14/34) | P 40.0 (4/10) / R 11.8 (4/34) | P 65.4 (17/26) / R 50.0 (17/34) |
| Quantity | none / R 0.0 (0/3) | P 50.0 (1/2) / R 33.3 (1/3) | P 50.0 (1/2) / R 33.3 (1/3) |
| Brand | none / R 0.0 (0/4) | none / R 0.0 (0/4) | none / R 0.0 (0/4) |

```bash
python -m detector.cli compare
```

### Tuning sets (`working`, `hard_cases`, `holdout_1_1000`, 2,373 listings)

| | The bar | This detector | The bar plus the text call |
|---|---|---|---|
| Whole | P 80.4 (574/714) / R 61.2 (574/938) | P 89.3 (635/711) / R 67.7 (635/938) | P 80.4 (672/836) / R 71.6 (672/938) |

This detector leads here only because its code rules were written from errors read on these listings. The lead does
not carry over to unseen listings.

```bash
python -m detector.cli compare working hard_cases holdout_1_1000
python -m detector.cli score
```

## 7. Open gaps

- **Product against the picture.** The bar finds 14 of 34 on unseen listings; this detector finds 4.
- **Brand and packaging.** No detector finds any.
- **The text call's gain is unproven.** It needs a run on the sealed `holdout_1501_2000`.
- **Label accuracy is not measured blind.** Only the judge was checked, and not blind.
- **Rulebook 1.9 is not fully applied to the labels.** The readers and judge worked under 1.8. Only colour matching
  was re-checked against 1.9. The other changes (text in any language, a size or colour inside a code, materials, new
  against used) apply only where the owner decided a listing himself.
- **The detector's colour table is older than the rules.** It follows rulebook 1.7.

## Appendix

### Run it

```bash
python3.13 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
```

```bash
cp .env.example .env
```

Put the Vertex AI project in `.env`. Then:

```bash
python -m detector.cli detect data/examples/three_listings.jsonl --out results.jsonl
```

- **Input:** one listing per line: `itemid`, `title`, `ota` (option name to value), `main_image_url`. Give
  `raw_title` instead of `title` and the title is split at the first comma. `--images DIR` reads pictures from
  `DIR/<itemid>.*` instead of downloading them.
- **Output:** one line per listing: `verdict`, `conflicts` (pair, topic, the stated value, what it was compared
  with), the model's raw answers and the tokens used. A listing whose picture or call fails gets verdict `ERROR`.
- **Score a run:** `python -m detector.cli score-run results.jsonl`.
- **Settings:** model, calls and prices are in [detector/pipeline.json](detector/pipeline.json).
- **Tests:** `python -m pytest -q`.

The scores in section 6 need no credentials and make no model call. They are rebuilt from the stored answers in
`data/answers/`.

### Layout

| Path | What |
|---|---|
| [rules/](rules/) | The policy, the rulebook (1.9), the rulings |
| [data/](data/) | 12,204 labeled listings and the stored answers of both detectors |
| [prompts/](prompts/) | This detector's two prompts; the bar's two prompts |
| [detector/](detector/) | The calls, the rules in code, the scorer, the command line |
| [tests/](tests/) | Tests |
