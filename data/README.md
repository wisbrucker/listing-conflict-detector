# Data

12,204 labeled listings in two files, and the stored model answers for the three scored sets.

| File | One line per listing |
|---|---|
| `listings.jsonl` | `itemid`, `set`, `title` (own wording, before the first comma), `ota` (option table), `ota_from_title` (values the site appended to the title), `main_image_url`, `category` |
| `labels.jsonl` | `itemid`, `set`, `verdict`, `status`, `conflicts`, `basis` (how the label was reached) |
| `answers/ours/<set>.colour.jsonl`, `.text.jsonl` | This detector's raw reply to each call, with token counts. The score is rebuilt from these |
| `answers/bar/<set>.jsonl` | The bar's verdict and the pair and class of each conflict it named |
| `examples/three_listings.jsonl` | Three listings from the working set, to try `detect` on |

Pictures are not in the repository. `main_image_url` points at each one.

## The sets

Every listing is in exactly one set (`set` in both files).

| Set | Listings | Conflict / no conflict | Use |
|---|---|---|---|
| `working` | 1,000 | 338 / 662 | Scored. Errors were read here while building the detector |
| `hard_cases` | 373 | 206 / 167 | Scored. Difficult listings the owner decided one by one |
| `holdout_1_1000` | 1,000 | 331 / 669 | Scored. First scored unseen, then read and re-labeled |
| `holdout_1001_1500` | 500 | 149 / 351 | Proof set. Never read while building |
| `test` | 200 | 93 / 107 | Proof set. Never read while building |
| `holdout_1501_2000` | 500 | 165 / 335 | Sealed for a later test. Do not tune on it |
| `train` | 7,924 | 2,541 / 5,383 | Free to use: prompt examples, tuning, fine-tuning |
| `set_aside` | 707 | 498 / 78, and 131 undecided | Still in dispute. In no score |

`status` is `settled` for 12,021 labels. In `set_aside`, 52 have a settled verdict with the pair or class still open,
and 131 are undecided (`verdict` is `UNSETTLED`).

## Label format

```json
{"itemid": "123", "set": "working", "verdict": "CONFLICT", "status": "settled", "basis": "both Flash models agree",
 "conflicts": [
  {"pair": "image_ota", "axis": "color",
   "conflict": "Green stated, white toothbrush shown",
   "support": "Image: white toothbrush with a teal button panel vs. OTA: 01 Green"}]}
```

- `verdict`: `CONFLICT` or `NO_CONFLICT`. It is `CONFLICT` exactly when `conflicts` is not empty.
- `pair`: `image_title`, `image_ota` or `title_ota`. A conflict is recorded on the pair where the value sits. The same
  value in the title and in an option is recorded on both pairs.
- `axis`: the class. `color`, `size_weight_unit`, `spec_model_contents`, `product`, `quantity`, `brand`, `packaging`.
- `conflict`: a summary in English, 3 to 6 words.
- `support`: "Source A: exact quote or what is seen vs. Source B: exact quote". Quotes are the original Korean.
- `basis`: the label's history, in the words of the project that made it. File paths in it (`gold/...`) are that
  project's and are not in this repository.

Every label was judged on the original Korean title and options and on the picture, from the listing only, under
[rules/rules.md](../rules/rules.md). How the labels were made: [rules/README.md](../rules/README.md), section 3.

## How much checking each set has had

| Set | Checks beyond the first labeling |
|---|---|
| `holdout_1_1000` | 500 listings re-read blind by two labelers. Classes refiled to the current rulebook. Claim-check candidates reviewed |
| `working`, `hard_cases` | Disputed listings re-read and decided by the owner. Classes refiled. Claim-check candidates reviewed |
| `holdout_1001_1500`, `test` | 179 disputed listings re-read blind by two labelers; 52 labels changed. The people building the detector saw counts only |
| `holdout_1501_2000` | None since the first labeling. It is sealed, so nobody has read it |
| `train`, `set_aside` | Disputes decided by the owner. No blind re-read |

`holdout_1501_2000` therefore carries older labels: a few conflicts may be filed under an older class (for example a
character difference under model, where the rulebook now says product).

## Known defects

`python -m detector.cli check-labels` checks every label: verdict, pair and class are valid, the verdict matches the
rows, the summary is 3 to 6 words, and the evidence line has the form "Source A: ... vs. Source B: ...". It exits with
an error while any problem remains.

- The five open sets (working, hard cases, holdout 1 to 1,000, train, set aside): 0 problems.
- The two proof sets and the sealed set: 176 summaries are missing or longer than 6 words. They were left untouched on purpose, so
  nobody reads sealed listings. No verdict, pair or class is affected.
