# Data

12,204 labeled listings in two files, and the stored model answers for the tuning and unseen sets.

| File | One line per listing |
|---|---|
| `listings.jsonl` | `itemid`, `set`, `title` (own wording, before the first comma), `ota` (option table), `ota_from_title` (values the site appended to the title), `main_image_url`, `category` |
| `labels.jsonl` | `itemid`, `set`, `verdict`, `status`, `conflicts`, `basis` (how the label was reached) |
| `answers/ours/<set>.colour.jsonl`, `.text.jsonl` | This detector's raw reply to each call, with token counts, for the five scored sets. The score is rebuilt from these |
| `answers/bar/<set>.jsonl` | The bar's verdict and the pair and class of each conflict it named |
| `examples/three_listings.jsonl` | Three listings from the working set, to try `detect` on |

Pictures are not in the repository. `main_image_url` points at each one.

## The sets

Every listing is in exactly one set (`set` in both files).

| Set | Listings | Conflict / no conflict | Use |
|---|---|---|---|
| `working` | 1,000 | 352 / 648 | Tuning. Errors were read here while building the detector |
| `hard_cases` | 373 | 237 / 136 | Tuning. Difficult listings |
| `holdout_1_1000` | 1,000 | 349 / 651 | Tuning. First scored unseen, then read |
| `holdout_1001_1500` | 500 | 155 / 345 | Unseen. Never read while building the detector |
| `test` | 200 | 93 / 107 | Unseen. Never read while building the detector |
| `holdout_1501_2000` | 500 | 166 / 334 | Sealed for a later test. No detector has been run on it |
| `train` | 7,924 | 2,654 / 5,270 | Free to use: prompt examples, tuning, fine-tuning |
| `set_aside` | 707 | 338 / 369 | In dispute in version 1, decided in version 2. In no score |

Every label is `settled`. Labelers read every set, including the sealed one; "unseen" and "sealed" refer to the people
building the detector.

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
[rules/rules.md](../rules/rules.md). How the labels were made and checked: the main [README](../README.md), section 4.

## Known defects

`python -m detector.cli check-labels` checks every label: verdict, pair and class are valid, the verdict matches the
rows, the summary is 3 to 6 words, and the evidence line has the form "Source A: ... vs. Source B: ...". It exits with
an error while any problem remains.

- `working`, `hard_cases`, `holdout_1_1000`, `train`, `set_aside`: 0 problems.
- `holdout_1001_1500`, `test`, `holdout_1501_2000`: 144 summaries are not 3 to 6 words (one is not text). No verdict,
  pair or class is affected.
