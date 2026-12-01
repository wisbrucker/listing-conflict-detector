# Policy, rulebook and the bar

For each point of the [original policy](original_policy.md), this page shows:
- what [rulebook 1.9](rules.md) says;
- whether the bar's prompts ([v13](../prompts/bar_v13_flag.txt), [v37](../prompts/bar_v37_confirm.txt)) check it;
- how much of it the bar finds.

**Measured on** 3,073 labeled listings: the three tuning sets and the 700 unseen listings. The bar was never tuned on
any of them. Labels version 2. Of these listings, 1,186 have a conflict.

**The bar overall:** P 82.4 (756/917) / R 63.7 (756/1,186).

## Where the bar misses

| Gap | Labeled | Bar finds | Why |
|---|---|---|---|
| Title vs options, every topic | 424 conflict rows | 31 (7%) | v13 never compares title with options. v37 does, but only as one flag among many |
| Quantity, brand, packaging | 39 listings | 0 | Out of scope in both prompts ("DO NOT flag quantity", "DO NOT flag brand") |
| Specs and contents | 123 listings | 35 (28%), and 44% of its flags are right | Only a model code printed on the product body. Never for phone, tablet or watch accessories. Ratings, ages and included items are not checked |
| Product | 189 listings | 64 (34%) | Only a "fundamentally different category". It is told that a different form or sub-type is not a conflict |
| Size | 156 listings | 53 (34%) | Only a size printed in the picture. It is told to skip small differences and S/M/L |
| Colour, picture vs title | 113 conflict rows | 44 (39%) | v37 takes the option's colour as the stated colour and uses the title's only when the option has none |
| Colour, picture vs options | 707 conflict rows | 560 (79%) | Its strongest area |

## Point by point

**Same** = the rulebook says what the policy says. **Beyond** = the rulebook adds to or changes the policy; its section 6
gives your reason for each one.

### Scope

| Policy | Rulebook 1.9 | The bar |
|---|---|---|
| Three pairs: picture vs title, picture vs options, title vs options | Same | v13: picture vs title and picture vs options only. v37 adds title vs options. Finds 31 of 424 title vs options rows |
| Only option attributes; not quality, price or outside facts | Same | Same |
| Options empty: compare picture vs title only | Same | Same |
| Missing information on one side is never a conflict | Same | Same ("never flag on empty or silent fields") |

### Reading the sources

| Policy | Rulebook 1.9 | The bar |
|---|---|---|
| Korean, Chinese and English versions of a value are identical | Beyond: text in any language is read, including Chinese printed in the picture | Korean and English colour words only. Chinese not mentioned |
| Ignore promotional, shipping and free-gift words and seller names | Same, with word lists | Marketing text ignored. Seller names not mentioned (brand is out of scope anyway) |
| Ignore the auto-filled part after the title's comma | Same: the title is its wording before the first comma, and the rest is options | Not in its prompts |
| `Random`, `Single product`, `해당없음`, `상세페이지 참조`, `없음`, `기본` are not stated | Same | Partly: `기본`, `상세설명참조`, `단품`, `혼합`, `랜덤`, `여러가지` |
| One option contradicts and another matches: conflict | Same: each value is compared on its own | Not in its prompts |
| Blurred or unreadable parts of the picture are not stated | Same | Same ("only if the image unambiguously contradicts") |

### What is a conflict

| Policy | Rulebook 1.9 | The bar |
|---|---|---|
| **Product:** different product, form, container or flavour | Same. Beyond: a material the picture plainly contradicts; a different team, character or theme; design details (hood, neckline, sleeves); new against used | Only a "fundamentally different category" (dog food vs cat food). Told that sub-types are not a conflict (stiletto vs block heel). Flavour and scent only when the package prints them. **Finds 64 of 189** |
| **Brand:** two different brands stated | Same, with a definition of what counts as a brand | Out of scope. **Finds 0 of 14** |
| **Colour:** a different colour family, or the stated colour or pattern is absent | Beyond, stricter: colours match only when they are the same colour (teal is not blue, lime is not green). Same: a pattern that is absent | Cross-family only. Treats aqua and sky blue, and pink and rose, as one family. **Finds 604 of 814**, 87% of its flags right |
| **Size:** numbers differ after conversion; same number, different unit; a pack total in a per-unit field | Same for the first two. Beyond: a pack total that is the sum of the parts is not a conflict; volume is not compared with weight; a size printed on a worn item is not compared | Only a size printed in the picture. Skips small differences (3.29g vs 3.5g) and S/M/L. **Finds 53 of 156**; title vs options 12 of 114 |
| **Quantity:** a printed count or badge against the title or options; title against options | Same | Out of scope. **Finds 0 of 23** |
| **Specs and contents:** model codes, ratings, ages or included items contradict | Same | Model code on the product body only. Never for phone, tablet or watch accessories. Included items out of scope. **Finds 35 of 123**, 44% of its flags right |
| **Packaging:** a stated edition against the package shown | Same | Out of scope. **Finds 0 of 2** |

### What is not a conflict

| Policy | Rulebook 1.9 | The bar |
|---|---|---|
| Omitted brand, unpictured free gift, unstated colour, seller name | Same | Same |
| Same-family shades, lighting, updated packaging with no edition stated | Beyond, stricter: only shades of one colour | Same-family list is broader than the rulebook (aqua and sky blue) |
| Stated colour anywhere on a two-tone or multicolour item; an option in a multi-item picture or multi-option title | Same. Beyond: two-tone means no single main colour; a colour only on a part shared by all versions is a conflict; one item beside swatches is judged on its own colour | Close to the rulebook: a single item with swatches is judged on its main colour; a lineup of colours passes if one matches |
| Equal totals (400ml x 2 = 800ml) and set wording (set of 4 = 1 set) | Same | Same for unit conversion. Sets not mentioned |
| One item standing for a multipack; several angles; a badge matching the count | Same | Same ("bundles with a hero shot") |
| Redundant text and small typos | Same. Also: a cut-off word states nothing | Not in its prompts |

### Left open by the policy

| Policy | Rulebook 1.9 | The bar |
|---|---|---|
| Items counted in the picture with no printed number: Taiwan rule (conflict) or Korea rule (not)? | Korea rule: not a stated quantity | Quantity out of scope |

## Reproduce

```bash
python -m detector.cli compare working hard_cases holdout_1_1000 holdout_1001_1500 test
```

That prints the per-topic counts. The pair counts come from `data/labels.jsonl` against `data/answers/bar/`.
