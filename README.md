# Listing conflict detector

Finds listings whose main picture, title and options contradict each other. Names each conflict: which two sources
disagree, and on what.

Runs on Gemini 3.1 Flash-Lite. Two calls per listing. USD 0.90 per 1,000 listings.

**Status.** On the listings it was tuned on, it beats the detector in use ("the bar"). On 700 unseen listings it
does not: P 86.8 / R 70.7 against the bar's P 88.7 / R 74.4. Details below.

## Result

"The bar" is the detector in use before this one: prompt v13 flags a listing, prompt v37 confirms it. Same model,
USD 1.13 per 1,000 listings.

A conflict counts only when it is named with its class. A flag for the wrong reason is a wrong flag. Numbers are
precision / recall with counts.

| Set | Listings | This detector | The bar (v13 + v37) |
|---|---|---|---|
| Holdout 1 to 1,000 | 1,000 | P 91.6 (252/275) / R 76.1 (252/331) | P 83.7 (236/282) / R 71.3 (236/331) |
| Working | 1,000 | P 90.5 (266/294) / R 78.7 (266/338) | P 81.8 (248/303) / R 73.4 (248/338) |
| Hard cases | 373 | P 71.1 (101/142) / R 49.0 (101/206) | P 50.4 (65/129) / R 31.6 (65/206) |
| All three | 2,373 | P 87.1 (619/711) / R 70.7 (619/875) | P 76.9 (549/714) / R 62.7 (549/875) |

Reproduce it. No credentials, no model call:

```bash
python -m detector.cli score
```

### What these numbers prove

- All three sets were used to build the detector. Errors were read on them and their labels were re-checked.
- They show the detector beats the bar on listings it was tuned on. They do not prove it on unseen listings.

### On unseen listings it does not beat the bar

700 listings nobody read while building: holdout 1,001 to 1,500 and the test set. Labels aligned by a blind
two-labeler read. Run once, 2026-11-29.

| | Result | USD per 1,000 |
|---|---|---|
| The bar (v13 + v37) | P 88.7 (180/203) / R 74.4 (180/242) | 1.13 |
| This detector | P 86.8 (171/197) / R 70.7 (171/242) | 0.90 |

- The lead on the tuning sets was fitting: the code rules were written from errors read there.
- The bar is better on product against the picture: 14 of 32 found, against 4.
- This detector is better on size (21 of 43, against 18) and model (18 of 27, against 13). Both come from the text call.

### The bar plus this detector's text call

Scored from stored answers. Found after the 700 were seen, so not yet proven on unseen listings.

| Set | The bar alone | The bar plus the text call |
|---|---|---|
| 700 unseen | P 88.7 (180/203) / R 74.4 (180/242) | P 87.6 (204/233) / R 84.3 (204/242) |
| Tuning sets, 2,373 | P 76.9 (549/714) / R 62.7 (549/875) | P 77.5 (648/836) / R 74.1 (648/875) |

About 10 points more recall at the same precision, for USD 0.33 more per 1,000 (USD 1.46 in all). `holdout_1501_2000`
is still sealed and is the clean test for it.

## Against the bar, class by class

All three sets, 2,373 listings.

| Class | This detector | The bar |
|---|---|---|
| Colour | P 89.0 (477/536) / R 81.8 (477/583) | P 81.2 (442/544) / R 75.8 (442/583) |
| Size and unit | P 89.2 (74/83) / R 66.7 (74/111) | P 72.9 (35/48) / R 31.5 (35/111) |
| Model and contents | P 73.4 (69/94) / R 71.1 (69/97) | P 37.3 (22/59) / R 22.7 (22/97) |
| Product | P 56.4 (22/39) / R 14.9 (22/148) | P 79.4 (50/63) / R 33.8 (50/148) |
| Quantity | P 88.9 (8/9) / R 42.1 (8/19) | finds none (0/19) |
| Brand | finds none (0/9) | finds none (0/9) |
| Packaging | finds none (0/2) | finds none (0/2) |

### Where the bar misses

Each labeled conflict, by who finds it:

| Class | Labeled | Both | Only this detector | Only the bar | Neither |
|---|---|---|---|---|---|
| Colour | 583 | 384 | 93 | 58 | 48 |
| Size and unit | 111 | 20 | 54 | 15 | 22 |
| Model and contents | 97 | 16 | 53 | 6 | 22 |
| Product | 148 | 10 | 12 | 40 | 86 |
| Quantity | 19 | 0 | 8 | 0 | 11 |
| Brand | 9 | 0 | 0 | 0 | 9 |
| Packaging | 2 | 0 | 0 | 0 | 2 |
| All classes | 969 | 430 | 220 | 119 | 200 |

```bash
python -m detector.cli gap
```

### How each gap is filled

| Gap in the bar | The bar | This detector | What changed |
|---|---|---|---|
| Size between title and options | 35 of 111 | 74 of 111 | A text-only call lists each option size beside the title's size. Code keeps a flag only for a real number or a named size |
| Model between title and options | 22 of 97, 37% precise | 69 of 97, 73% precise | The same call lists each model code or fitted device beside the title's |
| Quantity | 0 of 19 | 8 of 19 | The same call lists counts. Code drops the order quantity "1" and any count without a piece unit |
| Colour on hard listings | 442 of 583, 81% precise | 477 of 583, 89% precise | The model writes what the picture shows before it reads the text. A table in code decides colour families |
| Flags for no real conflict | 165 of 714 | 92 of 711 | The model writes facts. Code makes the call |

### Still open

- **Product against the picture.** The bar finds 50 of 148. This detector finds 22. The bar is better here.
- **Brand and packaging.** Neither detector finds any. 11 labeled conflicts.
- **200 conflicts neither detector finds.** 86 are product.

## What counts as a conflict

A direct contradiction between two of the three sources. Seven classes: product, brand, colour, size and unit,
quantity, specs and contents, packaging.

The definitions come from a one-page human policy. A rulebook writes it out rule by rule. In nine places the rulebook
goes beyond the policy: three stricter, three that settle what the policy left open, three more lenient. Each was
decided by the owner, with a reason.

Read [rules/README.md](rules/README.md): the classes, how the labels were made, and the nine differences in one table.

## The label data

12,204 listings. Each is labeled conflict or no conflict. Each conflict is named: the two sources, the class, a short
summary, a quote from each side. 4,321 listings carry a conflict.

| Use | Listings |
|---|---|
| Scored sets (the tables above) | 2,373 |
| Sealed for proof | 1,200 |
| Free for tuning or fine-tuning | 7,924 |
| Still in dispute, in no score | 707 |

Format, sets and known defects: [data/README.md](data/README.md). Check every label:

```bash
python -m detector.cli check-labels
```

## How it works

1. **Colour call.** [prompts/colour.md](prompts/colour.md), with the picture at low resolution. The model writes
   facts: what the picture shows, each item's colour, the colour chips, each colour word in the title and options.
2. **Text call.** [prompts/text.md](prompts/text.md), no picture. The model lists every size, model, product and
   count in the options, beside the title's value of the same kind.
3. **Code decides.** [detector/decide.py](detector/decide.py). A colour flag stands only when a colour word found by
   code is in the family of none of the colours shown. Families are a table: [detector/colour.py](detector/colour.py).

Why facts and code: on this model, adding a rule to a prompt rarely changed an answer. A rule in code always applies.

The title is its wording before the first comma. What the site appends after the comma is option values, and is
treated as options.

## Run it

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

**Input.** One listing per line: `itemid`, `title`, `ota` (option name to value), `main_image_url`. Give `raw_title`
instead of `title` and the title is split at the first comma. `--images DIR` reads pictures from `DIR/<itemid>.*`
instead of downloading them.

**Output.** One line per listing: `verdict`, `conflicts` (pair, class, the stated value, what it was compared with),
the model's raw answers, the tokens used. A listing whose picture or call fails gets `verdict` `ERROR` and the reason;
the rest still finish. The command prints the cost per 1,000 listings.

**Score a run.** For listings that are in the label data:

```bash
python -m detector.cli score-run results.jsonl
```

**Settings.** Model, calls and prices: [detector/pipeline.json](detector/pipeline.json).

## Tests

```bash
python -m pytest -q
```

Eleven tests: the rules on small made-up listings, the scorer, the label check, and one that fails if the stored
answers stop beating the bar or cost more than USD 1.13.

## Layout

| Path | What |
|---|---|
| [prompts/](prompts/) | The two prompts in use. The bar's two prompts, for reference |
| [detector/](detector/) | The calls, the rules in code, the scorer, the command line |
| [rules/](rules/) | What counts as a conflict: the summary, the original policy, the rulebook, the rulings |
| [data/](data/) | 12,204 labeled listings, this detector's stored answers, the bar's stored answers |
| [tests/](tests/) | Tests |

## Cost

USD 0.88 to 0.92 per 1,000 listings, measured from the token counts of the stored answers at USD 0.25 per million
input tokens and USD 1.50 per million output tokens. Colour call about 0.57, text call about 0.33.

The picture is sent at low resolution. Colour results did not change; the cost fell.

## Limits and next steps

- **Recall.** One conflict in four is missed on ordinary listings. Half on hard cases.
- **Product against the picture.** The bar finds 50 of 148. This detector finds 22. The bar is better here.
- **Next lever.** Fine-tune Flash-Lite on the 7,924 free labels (Vertex AI supports it for this model, in preview),
  or send only the uncertain listings to a stronger model.
