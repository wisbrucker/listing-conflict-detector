# What counts as a conflict, and how the labels follow it

Three documents define the work. This page is the short version of all three.

| Document | What it is |
|---|---|
| [original_policy.md](original_policy.md) | The original human policy, one page. The labels must comply with it |
| [rules.md](rules.md) | The rulebook: the same policy written out rule by rule, with examples, so two people reach the same label |
| [rulings.md](rulings.md) | The owner's decisions on cases the policy did not cover, each with the listing that raised it |

`rules.md` and `rulings.md` are copied unchanged from the project where the labels were made, so they stay word for
word what every labeler used. Paths inside them (`gold/...`, `reviews/...`) are that project's and are not in this
repository; `gold/rules.md` there is `rules.md` here.

## 1. What is checked

One listing has three sources: the main picture, the title, and the options (the option table or picker).
Each pair of sources is compared: picture against title, picture against options, title against options.

A conflict is a direct contradiction between two sources: the product cannot be both.
Missing or incomparable information on one side is never a conflict.
Product quality, price and anything outside the options are not judged.

## 2. The seven classes

Taken from the original policy. Every label names one of these.

| Class | Conflict | Not a conflict |
|---|---|---|
| Product | The product, physical form, container type or flavour is different | One item pictured standing for a multipack; several angles of one item |
| Brand | Two different product brands are explicitly stated | An omitted brand; a seller or store name in the title |
| Colour | The colour family is different, or the stated colour or pattern is completely absent from the item | Shades of the same family; lighting; a stated colour appearing anywhere on a two-tone item; an option that is one of several pictured |
| Size and unit | Numbers differ after unit conversion, or the same number has different units (59.7g against 59.7ml) | Equal totals (400ml x 2 = 800ml, 1000ml = 1L) |
| Quantity | Printed text or a bundle badge in the picture contradicts the title or options, or title contradicts options | Set framing (set of 4 = 1 set) |
| Specs and contents | Model codes, ratings, ages or included components contradict each other | Redundant consistent text; minor typos |
| Packaging | A stated version or edition contradicts the package pictured | Updated packaging when no edition is stated |

Before comparing: Korean and English forms of a value are the same value. Promotional, shipping and free-gift words
and seller names are ignored. Placeholder values in options ("random", "none", "see detail page") state nothing.
Blurred or unreadable parts of the picture state nothing. The title is its wording before the first comma; what the
site appends after it is options.

## 3. How the labels were made

1. **Rulebook first.** The one-page policy was written out as [rules.md](rules.md): each class with its conflict
   cases, its non-conflict cases and examples. Every labeler, human or model, used that file unchanged.
2. **Judged on the listing only.** Each label was made on the original Korean title and options and on the picture.
   No search and no outside knowledge to explain a difference away.
3. **Every conflict is named.** A label is not just "conflict": it records which two sources disagree, the class,
   a short summary, and a quote from each side.
4. **Disagreements went to a person.** Where labelers disagreed, the owner decided the listing, one difference per
   screen, seeing only the two sources compared. Decisions that set a pattern were written into
   [rulings.md](rulings.md) with the listing that raised them.
5. **Blind re-read.** On holdout 1 to 1,000, 500 listings were read again by two independent labelers with the
   existing label hidden. Both confirmed the label on 433; the owner decided the rest.
6. **Second detector as a net.** A yes/no check of every stated value against the picture produced 444 candidates on
   the scored sets. Readers judged each one under the rulebook: 403 dropped, 23 became new conflict rows two readers
   agreed on, 5 went to the owner.
7. **No hand edits.** Labels are rebuilt by script from the recorded decisions, and the build stops on a label it
   cannot place or that breaks the format.

Two things that are deliberately not rules: "when in doubt, call it a conflict" and "favour recall". Each label is
the most accurate call. Something not plainly readable or plainly absent is treated as not stated.

## 4. Where the rulebook goes beyond the original policy

The rulebook follows the policy everywhere the policy speaks. It adds to it in nine places, each decided by the owner
with a reason. Three make the labels stricter than the policy, three decide something the policy left open or
undefined, and three are more lenient.

| Rule in the rulebook | The original policy | Effect |
|---|---|---|
| Several colour options are pictured and the stated colour is on them only as a part that does not differ (a black handle on red, blue and green kettles): conflict | "A stated color appearing anywhere … is not a conflict" | Stricter |
| An item with one main colour is compared on that colour. A zip, logo, strap or sole does not make it two-tone | Uses "two-tone/multicolor" without defining it | Stricter |
| One item shown beside colour chips is compared on its base colour, not the chips or the print | Does not mention colour chips | Stricter |
| Colour families are written out as buckets with a five-step ladder from white to black; Korean "khaki" is read as olive or sandy tan | Says "same-family shades" without naming the families | Defines it |
| Items that can be counted in the picture are not a stated quantity; only printed text or a badge is | Left open as a decision to make | Decides it |
| Translations cover Korean and English only | Korean, Chinese and English (it also serves another market) | Narrower scope |
| A size printed in the picture of an item worn on the body is not compared | Not mentioned | More lenient |
| A stated colour that is only on the product's own package is not a conflict | "Completely absent from the item"; silent on the package | More lenient |
| A pack total in a per-unit option field is not a conflict when it is the sum of the stated parts | Lists it as a conflict | More lenient |

The full list with the owner's reasons is section 7 of [rules.md](rules.md).

## 5. How the detector follows the same rules

The model writes facts. Code applies the rulebook to them, so a rule is applied the same way every time.

| Rulebook | In the detector |
|---|---|
| Colour buckets and the neutral ladder | A table in [detector/colour.py](../detector/colour.py); the model never decides whether two shades are the same family |
| One main colour; chips; several options pictured | The colour prompt makes the model write each item's main colour and the chip colours; code flags a stated colour only when it is in none of them |
| Title is the wording before the first comma | Split in code before any prompt sees the listing |
| Set framing is not a quantity conflict | Code drops a count flag when the option is the order quantity 1 |
| Equal totals are not a size conflict | Stated in the text prompt; a size flag also needs a real number or a named size |

Not covered by the detector yet: brand, packaging, and product against the picture.
