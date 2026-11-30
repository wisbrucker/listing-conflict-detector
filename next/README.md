# Next version: rulebook 1.8 and labels v2

**Status, 2026-11-30: in progress.** This folder describes the version being built. Everything else in this repository is the current version: rulebook 1.7 and the labels of 2026-11-29. When labels v2 are built, they replace `data/labels.jsonl`, both detectors are scored again on them, and the README numbers are rewritten.

| File | What it is |
|---|---|
| [rules.md](rules.md) | Rulebook 1.8, copied unchanged from the project where the labels are made |
| [rulings.md](rulings.md) | The owner's rulings in force under 1.8, current only |
| This page | What 1.8 changes, how it stands against the policy and the bar, and the label set |

## 1. What 1.8 changes from 1.7

| Change | 1.7 | 1.8 |
|---|---|---|
| Colour family | Colour buckets and a five-step neutral ladder (white = ivory = light grey = beige…) | The policy's own principle: one hue at a similar lightness. The same hue at opposite ends of light and dark is not one family. |
| Colour on the package | A stated colour on the product's own package passed | Dropped. The stated colour must be on the item. |
| Stated part absent | A separate rule | Dropped. Covered by Product: form differs. |
| New rulings | — | Design details: hood, neckline, sleeve, closure and sole stated and contradicted by the picture are conflicts. Flower-name colourways state no colour, unless the name is also a colour word (rose, lavender). An unlabelled option code is a model code. Teal is its own hue. |

These changes affect the labels. The ladder had merged colours the policy treats as different, and the first labeling passes never checked design details. Labels v2 re-reads every listing under 1.8 (section 5).

## 2. Rulebook 1.8 against the policy

The rulebook follows the policy wherever the policy speaks. It goes further in seven places, each an owner ruling with a reason (section 7 of [rules.md](rules.md)). Under 1.7 there were nine. The ladder and the package-colour rule are gone.

| Topic | Policy | Rulebook 1.8 | Reason |
|---|---|---|---|
| Languages | Korean, Chinese and English are identical | Korean and English | The Korean site has no Chinese |
| Two-tone item | A stated colour anywhere on it passes | Two-tone means no single main colour. An item with one main colour is compared on that colour. | The policy doesn't define two-tone. A zip doesn't make jeans two-tone. |
| Several colour options pictured | An option in a multi-item picture passes | Passes only if the stated colour is one of the colours that differ between the options | A shared sole or trim doesn't pick an option |
| Pack total in a per-unit field | Conflict | Not a conflict when it is the sum of the stated parts | A value in the wrong field is a non-conforming attribute, not a listing conflict |
| Volume against weight, different numbers | Numbers differ: conflict | Not compared | What a volume weighs depends on the substance |
| Size printed on a worn item | Numbers differ: conflict | Not compared | The picture shows one sample size |
| Counted items in the picture | Open: TW rule or KR rule | KR rule: not a stated quantity | Owner's choice for the Korean site |

These are definitions the policy leaves out. They add no conflict of their own:

| Topic | Rulebook 1.8 |
|---|---|
| Colour family | One hue at a similar lightness |
| Title suffix | The title is its wording before the first comma. The values after it are options, compared with the picture and with the title. |
| Colour codes | A listed code (BK, NV, GY…) is a stated colour; any other code is not |
| Khaki | Olive or sandy tan |
| Skin and nude words | A pale skin tone: beige, peach or apricot |
| Colour chips beside one item | Compared on the item's base colour |
| Named sizes (S against M) | Conflict |
| Loose size words, sizing systems | Not compared |
| Degree words (deep, thin) | True of the neighbouring degree, false of the far one |
| Product form | Includes material, scent, the team or character carried, and design details |

## 3. The bar against rulebook 1.8

The bar is v13 (picture) → v37 (confirm) on Gemini 3.1 Flash-Lite, plus a title-against-options text call. This table is read from its prompts, not measured.

| Group | Rulebook 1.8 | The bar | Gap |
|---|---|---|---|
| Pairs | All three pairs | Picture pairs; title against options only for size, model, product, count | **Title-against-options colour and flavour mostly unchecked** |
| Classes in the picture | All seven | Quantity, contents and brand "out of scope"; packaging not listed | **Quantity, brand, contents and packaging never checked against the picture** |
| Title suffix | Suffix values are options | Whole title sent as the title | **Suffix read as title** |
| Two option values | One conflicts, the other matches: conflict | No rule | **Not covered** |
| Product form | Form, material, character, design details | Only a completely different category | **Form differences pass** |
| Brand | Two makers' brands stated: conflict | Never flagged | **Not checked** |
| Colour family | One hue at a similar lightness | The model judges it | Not written down |
| Colour pattern | A stated pattern that is absent: conflict | No pattern rule | **Missing pattern unchecked** |
| Size numbers | Any difference after conversion | Small differences pass (3.29g against 3.5g) | **Misses small differences** |
| Same number, other unit | Conflict (59.7g against 59.7ml) | Passes ("500ml ≈ 500g") | **Opposite** |
| Quantity in the picture | A printed count or badge against the text: conflict | Never flagged | **Not checked** |
| Specs | Model, rating, age, component | Model only, never on accessories | **Components and ages unchecked** |
| Packaging edition | An edition contradicts the package | Never flagged | **Not checked** |
| Two-tone, missing information, gifts, store names | As the rulebook | The same | — |

## 4. The label set today (labels v1, before the relabel)

From the project's current labels, which include the 2026-11-30 colour corrections. They differ from `data/labels.jsonl` on 28 listings.

**Volume:**
- 12,204 listings.
- 4,348 labeled CONFLICT, 7,725 NO_CONFLICT, 131 undecided.
- 5,719 conflict rows.
- 499 categories.

| Set | Listings | Conflict | No conflict | Undecided | Conflict rows |
|---|---|---|---|---|---|
| working | 1,000 | 340 | 660 | 0 | 466 |
| hard_cases | 373 | 225 | 148 | 0 | 256 |
| holdout_1_1000 | 1,000 | 333 | 667 | 0 | 471 |
| holdout_1001_1500 (proof) | 500 | 149 | 351 | 0 | 214 |
| test (proof) | 200 | 93 | 107 | 0 | 133 |
| holdout_1501_2000 (sealed) | 500 | 165 | 335 | 0 | 202 |
| train | 7,924 | 2,545 | 5,379 | 0 | 3,320 |
| set_aside | 707 | 498 | 78 | 131 | 657 |

**Conflict rows by class:**

| Class | Rows | Share |
|---|---|---|
| Colour | 3,254 | 57% |
| Specs and contents | 831 | 15% |
| Product | 669 | 12% |
| Size and unit | 650 | 11% |
| Quantity | 210 | 4% |
| Brand | 96 | 2% |
| Packaging | 9 | 0.2% |

**Conflict rows by pair:**

| Pair | Rows | Share |
|---|---|---|
| Picture against options | 3,165 | 55% |
| Title against options | 1,587 | 28% |
| Picture against title | 967 | 17% |

**Rows per conflicting listing:**
- 1 row: 3,301
- 2 rows: 786
- 3 rows: 206
- 4 or more: 55

**Top categories:**

| Category | Listings | Share labeled conflict |
|---|---|---|
| Tops | 1,145 | 29% |
| Outerwear | 494 | 39% |
| Bottoms | 453 | 25% |
| Men's shoes | 310 | 29% |
| Women's shoes | 234 | 26% |
| Outdoor | 225 | 47% |
| Dresses and sets | 219 | 30% |
| Sports clothing | 187 | 43% |
| Women's underwear | 185 | 37% |
| Phones and accessories | 179 | 54% |

**Status:**
- 12,021 settled.
- 52 with the verdict settled but the pair or class open.
- 131 undecided (all in set_aside).

**Known weaknesses that v2 fixes:**
- Most first labels came from two Flash-model passes that never checked design details.
- Some colour calls rested on the 1.7 ladder.

## 5. How labels v2 are made

Every listing is read again, blind, under rulebook 1.8.

| Step | Who | What |
|---|---|---|
| 1 | Two independent readers per listing | Claude Sonnet 5.5, medium effort. They never see the label. Each writes every difference it finds: pair, class, verdict, quote, the rule line it applied. |
| 2 | Code | Each reader's verdict and rows are compared with the v1 label |
| 3 | The label stands | Both readers agree with it, verdict and rows |
| 4 | A judge with the picture | Claude Opus 5.5, high effort. It takes any listing where a reader differs from the label, plus 73 labels that rested on withdrawn colour rules. The label and both readers are claims to check; a majority decides nothing. |
| 5 | The owner | Decides what the judge leaves open, one difference per screen. Owner decisions are final and outrank the judge. A decision that sets a pattern goes into [rulings.md](rulings.md). |
| 6 | Build | Labels rebuilt by script from the recorded decisions. No hand edits. |

**Checks on the method, from a 1,000-listing trial:**

| Check | Result |
|---|---|
| Both readers agree with the v1 label (verdict) | 949 of 1,000 |
| Both readers agree with it on the exact rows | 849 of 1,000 |
| Reader errors on 18 audited disputes (36 calls) | 23 wrong, 12 after tightening the readers' colour instructions |
| Judge against the audit | 14 of 16. Both misses overturned an owner decision, so owner decisions now outrank the judge. |
| Judge outcome on 140 disputed listings | 43 label stands, 71 rows change, 19 verdicts change, 7 open |

**Expected volume** (projected from the trial, not measured):

| | Listings |
|---|---|
| Confirmed by both readers | about 10,400 |
| To the judge | about 1,900 |
| To the owner | under 100 |

**Cost:**
- About 263k tokens per 25 listings for the two readers.
- About 120M tokens for the full re-read.
- About 1.3M tokens per 140 judged listings.

## 6. How we know the labels are accurate

Two measurements on labels v2, both answered blind by the owner. He sees the listing and judges it under the rulebook without seeing the label.

| Measurement | Sample | What it tells |
|---|---|---|
| Judge decisions | 30 drawn at random from the judged listings | How often the judge's call is right. This covers the roughly 1,900 listings it decides. |
| Confirmed labels | 50 drawn at random from the listings both readers confirmed | How often a label two readers agreed on is still wrong. This covers the roughly 10,400 listings nobody else looks at. |

From the two error rates:
- Each rate is weighted by its share of the 12,204 listings.
- The weighted sum is the expected share of wrong labels in v2.
- Both numbers will be reported with their counts.

With 50 confirmed labels and no errors, the error rate among confirmed labels is below about 6% (95% confidence). More cards give a tighter bound.

Accuracy is built in at every step:
- Each label is judged from the listing only, on the original Korean and the picture, under one rulebook.
- Two independent readers who never see the label.
- A judge on every disagreement.
- The owner on every open question.
- Labels are built by script, and `check-labels` rejects any label with an invalid verdict, pair, class or quote.

## 7. After v2

- Replace `data/labels.jsonl` and `rules/` with v2 and 1.8.
- Score this detector and the bar again. Every number in the main README, the bar included, was measured on v1.
- The bar gaps in section 3 are the work list for the detector.
