# Rulings log

How Willem has ruled on cases the SOP does not spell out. These are readings of the SOP on real listings, not new rules; `gold/rules.md` is unchanged by them. Per-listing decisions with his words are in `gold/decisions_by_eye.jsonl`.

## Design detail differs (2026-11-27)

90 listings reviewed on two pages (`reviews/2026-11-27-design-detail-by-eye.html`, `reviews/2026-11-27-design-detail-earlier-54.html`). Result: 60 CONFLICT, 30 NO_CONFLICT.

**A design detail the title or option names, and the picture plainly contradicts, is a conflict.** Filed under Product.

Conflict (clear opposites):
- Hood stated, no hood pictured (28408330325, 27417267110, 20585632693, 26963811726)
- Turtleneck stated, polo, lapel or crew neck pictured (29079569480, 28950700323, 27787204014)
- Round neck against V-neck, either way (22785287602, 28759800694, 24426823333)
- Long sleeve stated, short sleeve pictured, and the reverse (25093419252, 29162213109, 26259318922)
- Sleeveless stated, sleeves pictured (25831659492, 25453566441)
- Dial closure stated, laces pictured (29015336139)
- No buttons stated, buttons pictured; pearl buttons stated, brown buttons pictured (25745020115, 27367707733)
- A stated part is missing or a count of parts differs: backrest, three doors, half-finger glove (28105804801, 28285985575, 28028012270)
- Zip-up hoodie pictured for a pullover sweatshirt (24580756038)
- Square neck stated, round collarless neckline pictured (26478973316). The title's "round" there describes the buttons ("round button"), not the neck, so the title does not name both necklines. Owner, 2026-11-28 and 2026-11-29; first filed under "not a conflict" on a wrong reading of the title.

Not a conflict (close enough, overlap, or cannot be told):
- 3/4 sleeve against long sleeve, in pictures and in text. "Both 3/4 are long." (28932962871, 25537994478, 25164227923, 21808124858)
- Short sleeve (반팔) with elbow-length sleeves (23996020858, 27786970947)
- Jogger pants with open or wide hems; "straight tube" with cuffs (27677576530, 26386387927, 29076100717, 28641056153)
- Bootcut against wide or flared leg (29232825277, 28045819167)
- Half zip-up against an open collar (29407438969)
- Sweatshirt (맨투맨) with a hood: "Sweatshirts are hoodys, but not the other way around." A hoodie title with no hood pictured is still a conflict (23766154572 against 27205446312)
- A big collar read as a hood (29328313296)
- Material that cannot be told from a picture: satin against leather, fleece lining, suede as leather (28992227115, 27804960667, 29183761317)
- The detail is on a part or variant not fully visible (21415049997, 28435474919)
- A phrase in the title that is not said to be printed on the item (28923687378, "Pinky Promise")
- The option is one of several items pictured (23919116477)

**Pattern or print** was never open: the SOP's Color line covers a stated pattern that is completely absent.

## How the models did on this pattern

- Of 70 CONFLICT calls made or kept by Claude by eye, Willem overturned 11, all in the same direction: too strict on loose style words (jogger, bootcut, 3/4 sleeve, half-zip).
- Of 54 listings both models had agreed were CONFLICT, 12 were NO_CONFLICT after review (22%). Model agreement on this pattern is not reliable on fit, cut and sleeve-length words; it was reliable on necklines and hoods.
- The models filed the same kind of conflict under three axes (product 62, spec 26, color 1). Suggestion for the prompt: say where a design detail belongs.

## Size in the picture, for things you wear (2026-11-27)

Willem: "size shouldn't matter in images for footwear or things you wear. it will look the same regardless of size. And you can't picture everyone at once."

**For clothing, footwear, hats, gloves, socks and jewellery, a size read from the picture (collar tag, shoe sole, box label) is not compared with the title or options.** Title against options is still compared. This goes beyond the SOP as written, which flags any readable size that differs; it is recorded as an owner ruling in `gold/rules.md`.

Effect on the labels: 97 CONFLICT to NO_CONFLICT, 13 unsettled to NO_CONFLICT, 10 CONFLICT to unsettled (one model has another claim left). Audit page: `reviews/2026-11-27-wearable-size-ruling.html`.

Suggestion for the prompt: this was the single largest source of conflicts that the owner does not consider conflicts (about 1 in 36 CONFLICT labels).

## Unsettled batch 1 (2026-11-27)

25 listings, page `reviews/2026-11-27-unsettled-b1.html`. Final: 3 CONFLICT, 22 NO_CONFLICT. Willem approved 20 calls as made and corrected these:

- **Charcoal against light grey is a conflict.** "charcoal would be in the darker color family" (29339974841). Grey is not one family: dark grey and light grey are different. Light neutrals (ivory, light grey, beige) stay one family.
- **A colour code that is not on the list is not stated, and Claude must not guess it.** OWT was read as off-white; "how do you know owt means off white?" (29158890684). Stays NO_CONFLICT, because the colour is not stated.
- **Hair worn up in a ponytail looks shorter;** "long hair" is not contradicted (26669319054).

Approved as made:
- Stated colour present only as trim (stripes, sole) is not a conflict, per the SOP's multi-colour line (28582021920, 29198227008, 29090881688).
- A stated part missing from a picture of the whole item is a conflict: footrest (25373091226).
- A printed colour number that differs from the selected one is a conflict: paint NO. 511 against 555 (27211732614).
- Ivory against light grey: no conflict (29227584626). Khaki against beige was no conflict here (25143830032); reversed by ruling 15, restored by ruling 16.
- A service note in the title (gift wrapping) against the buyer's option is not a conflict (29175694937).

## Unsettled batch 2 (2026-11-27)

25 listings, page `reviews/2026-11-27-unsettled-b2.html`. Final: 8 CONFLICT, 17 NO_CONFLICT. Willem approved 24 calls as made and corrected one:

- **A small part that could be the stated part is not a missing part.** Claude called a round white pendant a pearl against "collar with a bell"; "Are you SURE that couldn't be a bell?" (28487489789). Claude was not sure. A conflict on a missing part needs the part to be plainly absent.

Approved as made:
- Charcoal or dark grey stated, light grey pictured: conflict (24675841701, 13780734289). Mid-grey pictured: no conflict (29024135036). Charcoal against black: no conflict (28368000389).
- Stated colour only on a small part (cream collar, black strap, white logo) is not a conflict, per the SOP's multi-colour line (29284025964, 28710404779, 20686993949).
- Ink colour of a stamp: sample print red against "ink pad blue" is a conflict (28324756686).
- Pale gold pictured against silver stated is a conflict (24523836675).
- A stated pattern that is absent ("cartoon pattern" on a basketball jersey) is a conflict (28290118945).
- A stated tier count that differs (2 tiers, one shown) is a conflict (26767452977).
- Team named in the title against another team's logo is a conflict, filed under Product (26645698510).
- Two written brand names that differ (ALPHA OBOSUW against "Alpha Martin brand") is a conflict (27066291196).
- A title naming two variants, picture matching one: no conflict (28546795425).
- Rounded weights of the same pack (2.26 / 2.267 / 2.27 kg): no conflict (29010774392).
- Unlisted colour codes RDP and WTP: not stated (29159280138, 29162204989).
- Values sitting in the wrong option field: no conflict (18814650505).

## "Mixed colour" names no colour (2026-11-27)

Willem approved the reading on a Daks belt (29180799788, title black, option 혼합색상 = "mixed colour") and said to apply it to all labels. **A colour claim against 혼합색상 is dropped**, in code (`build_labels.mixed_colour`), for every listing. It is a reading of the SOP's "unstated colours" line, not a new rule; `gold/rules.md` is unchanged.

Effect: 20 CONFLICT to NO_CONFLICT, 3 CONFLICT to unsettled (a model has another claim left), 5 unsettled to NO_CONFLICT, and 1 listing stays CONFLICT with fewer rows. Audit page: `reviews/2026-11-27-mixed-colour-ruling.html`. Backup: `gold/history/labels.before-mixed-colour.jsonl`.

## Unsettled batch 3 (2026-11-27)

25 listings, page `reviews/2026-11-27-unsettled-b3.html`. Final: 6 CONFLICT, 19 NO_CONFLICT. Willem approved 23 calls as made and corrected two:

- **Apricot is a colour, not a light neutral.** White dress listed 살구색 (apricot): "Apricot is definitely not white. It's a color." Conflict (13481542442). The light-neutral family is ivory, light grey, beige, white; apricot, peach and pink are outside it.
- **Skin and nude words sit in two families.** `스킨`, `누드`, `살색`, `피부색` (skin, nude, flesh colour, skin colour) name a pale skin tone: no conflict against beige, and none against peach or apricot; a conflict against any other colour. The original policy says only that same-family shades are not conflicts; sellers' skin-tone items are read as beige in the picture (owner approved, 2026-11-29). No label changed: the one labeled conflict on such a value is black against skin colour.
- **A stated colour on the package counts as shown.** Silver hearing-aid batteries on a blue card, title says `파란색` (blue): "the SOP does include the package, so it's not a conflict." No conflict (20686196136). General ruling (owner, 2026-11-29): a stated colour that is on the product's own package shown in the picture is not absent. The original policy says "completely absent from the item" and is silent on the package; recorded in rules.md section 7. Earlier labels where the stated colour is only on the package are to be re-read.
- **A tiny mark that is not plainly readable states nothing.** Claude and two models read "14K" in a mark inside a ring band; "It's some Chinese symbol, so it doesn't say anything." No conflict (26652566027). Same lesson as the bell: do not read a claim into something that is not plainly legible.

Approved as made:
- **First word of the title against a different name printed on the product is not a brand conflict** when the listing does not say that word is a brand: YAPOGI / JINNIAN BAGS, Angel / OLEVS, Aiseo / Post-it (15362969695, 24371933272, 27778777234). It is a conflict when the title says "brand" (27066291196, batch 2).
- Several colourways pictured and the selected one not among them is a conflict, even if that colour appears as trim (25833948337).
- Picture caption states a set (desk + 4 chairs), option is the item alone: conflict (25730700755).
- Pink print against "purple": conflict (29252741148). Round wheel against D-cut: conflict (9604777127). Pin buckle against automatic buckle: conflict (21181591900).
- Light neutrals: oatmeal against melange grey, light grey against white: no conflict (29339974447, 28454242934). Charcoal against dark navy was no conflict here (29144544789); reversed by ruling 15.
- A quantity badge with no quantity stated in the listing: no conflict (28154468491).
- A full sales code within the same model family: no conflict (25788037668).

## Trailing title parts are option values (2026-11-27)

Willem checked the live page for the Zebra pencil (21731400124): the page has two option pickers, "0.5mm" and "Neon green", but our options table held only lead thickness 0.5. **The comma-separated parts at the end of a title are the selected options, even when our options table is only partly filled.** A conflict against such a part is a conflict against the options too. Only empty tables were repaired earlier (r3); partly filled ones were not. Open: apply this to all listings (rough upper bound 1,591 with a trailing part missing from the table).

## Not a ruling: where a conflict is cited (2026-11-27)

This is the SOP, so it lives in `gold/rules.md`, not here. Recorded only because the labels were wrong until today: an earlier line in `gold/rules.md` ("For Image vs. Title the whole title counts") contradicted the owner's prompt, and the models cited option values as title. Corrected line, effect and diffs are in `gold/corrections_manifest.json` (kind `cite_pairs`). Effect: no verdict moved; 2,864 Picture vs Title rows removed (the value was an appended option, already cited as Picture vs Options), 140 Picture vs Options rows added.

Open gap: the title's own wording was never compared with an option that exists only as an appended part (the options table is partly filled on up to 1,591 listings).

## Unsettled batch 4 (2026-11-27)

25 listings. 10 close calls shown on `reviews/2026-11-27-unsettled-b4.html`; Willem approved all 10 (5 CONFLICT, 5 NO_CONFLICT). 12 settled under earlier rulings without showing. 3 re-checked and shown on `reviews/2026-11-27-unsettled-b4b.html`, not yet reviewed.

**Correction to how Claude calls close cases.** Claude first called the cardstock listing (28075846617) NO_CONFLICT: title "50 kinds of paper" against option and pack label "20 colors". Willem: "Follow the fucking rules and sop yourself. What does it say the output should be?" The SOP: "when in doubt between conflicting and consistent, lean conflicting." Three shown calls were changed to CONFLICT before he approved them, and two unshown ones after:

- Readable values that differ, where the only doubt is what one of them means, are a conflict: 50 kinds against 20 colors (28075846617); correction tape against "3M Scotch tape (1652)" (448685954); title 30 cm against an option of 1cm, whatever field it sits in (24696262178).
- Re-checked, shown on `reviews/2026-11-27-unsettled-b4c.html` with the three above, and all six approved by Willem: "short" in a keyword title against "long" in the option is a conflict (14790629267); "small" in the title against size M is a conflict (26982632414); folded paper butterflies shown for coloured paper is not (28549209321).

Approved as made:
- Several colours pictured and the selected one not among them: conflict, cited on the option (21731400124). Six cans in a fridge with capacity option 1L: conflict (27566195365).
- Stated colour present as a contrast line: no conflict (19371967797). A swatch that may be the stated colour: no conflict (20084371603); withdrawn 2026-11-28, see ruling 12(b).
- 700C on the rims against 26 inch: no conflict, different sizing systems (25410017672).
- A box that says both toner and ink against "ink": no conflict (28284221629).

Pattern for the suggestions: Claude by eye leaned NO_CONFLICT on doubt, the opposite of the SOP, and the models split on exactly these listings. The prompt's lean line is easy to lose among the whitelists.

## Rules review, one at a time (2026-11-27)

Page: `reviews/2026-11-27-rules-review.html`.

- **Rule 1a, "Prioritize recall": not a rule.** Willem: "prioritized recall is not something that should be in the SOP. This was just guidance that was contained in a prompt, so we can get rid of that as it's not a rule. We just want to make sure what we're doing here is creating a labeled dataset." It stays out of `gold/rules.md` and out of any labeling prompt. Each label is the most accurate call.
- **Rule 1b, "when in doubt, lean conflicting": not a rule either.** Willem: "Recall and precision: we just want it to be whatever conflict there exists. We want it to be present in the labels, and we want it to be accurate, and we don't want things that don't exist." A label is the most accurate call; a doubt is resolved by looking, not by a default. This replaces the "lean" correction logged under batch 4. The five calls made under the lean (28075846617, 448685954, 24696262178, 14790629267, 26982632414) were each approved by him on a card that named the doubt; to be shown again once the rules are settled.
- **The prompt is separate from the rules.** Willem: "I don't want to edit the prompt right now. You can make note of it for follow-ups afterwards." The review is of what defines a conflict and whether the labels follow it.

### Follow-ups for the prompt and output format (not now)
- Recall and lean lines are detector guidance; a labeling prompt should not carry them.
- The conflict entry's 3 to 6 word summary is `true` on 5,457 entries.
- `cannot_tell` is not used in this set.
- Policy document 02 words the title-suffix rule more weakly than prompt 01; `gold/rules.md` line 11 repeats the weak wording and contradicts line 38.

## Preprocessing before a model sees a listing (owner agreed 2026-11-27, corrected by the owner 2026-11-28)

- Code only splits the stored title string at its first comma. It removes nothing and classifies nothing (no code decides what is a colour, a size or a model code).
- Title given to the model = the wording before the first comma. Nothing else is removed from it.
- Options given to the model = option-table values plus the appended title parts, one list, each with its attribute name when it has one. Placeholder values stay.
- The model does not sort values into axes and nothing is assigned to "other". It reads the title, the options and the picture, as the SOP does. Owner: "It doesn't have to sort it, or we don't have to do model sorting. Look at how the SOP is... It's simple. We don't have to overcomplicate it."
- No separate model pass over pictures.
- Scent is listed under Product (added to `gold/rules.md` the same day).
- Built 2026-11-28: `dataset/v1` stores the title split (`title`, `ota`, `ota_from_title`) and `gold/passes/v2_read/PROMPT.md` reads it.
- Withdrawn by the owner, 2026-11-28: removing the seller name from the title ("we decided not to do"), removing placeholder values ("we couldn't do so programmatically"), and assigning a value to "other" ("I also don't want to assign a value to `other`").

## 2026-11-28: calls answered to finish the rulebook (version 1.0)

1. **Stated colour present only as trim, sole or logo.** Not a conflict when one item is pictured and the stated colour is on it anywhere: the listing does not show the colour is wrong, and knowing which part varies across the product line is outside knowledge. Conflict when the picture shows several colourways and none of them is the stated colour, even if that colour appears as trim: the listing itself shows the product's colours. Owner: "Yeah, let's just do that." This replaces the 2026-11-20 decision in `archive/2026-11-20-detector-experiments/audit/decision-accent-colour.md` (accent-only colour is a conflict).
2. **Brand.** A brand conflict needs two names that are both clearly the brand of a product's maker, and the makers are different (Nike against Adidas, Samsung against LG). A seller or store name against a maker's brand is not a conflict. A name is a stated brand when the listing labels it as one, when it is printed on the product or package as a logo, or when the reader already knows it as a well-known brand. A name the reader would have to research is not stated. Owner: "Brand should only be what's being sold and then a competing manufacturing brand." / "Yeah, that's the rule."
3. **Quantity: numbers are fitted together.** Units x pieces per unit = total. If the stated numbers fit one purchase it is not a conflict ("4 packs of 50" and "200"; "pack of 200" and "1"); if no reading fits it is a conflict ("4 packs of 50" and "300"). The fitting uses only numbers the listing states: "12ea" against "24ea" stays a conflict. The SOP's set framing (`Set of 4` = `1 set`) covers packs, boxes and bags too. Owner: "You have to piece it together. That's what you have to do every time." / "Yeah, it's the same situation."
4. **Sizes with no number.** An explicit size in the Title against a different explicit size in the OTA is a conflict ("size S" against "Medium"). A letter that is part of a model or product name is not a size. Loose size words (mini, big) are not compared with a size. On an item worn on the body, a size printed in the picture is not compared (earlier ruling); on anything else, a size printed in the picture is compared like other printed text. This ruling replaces the batch 4 call that 'small' in the title against size M is a conflict, which was made under the withdrawn 'lean conflicting' line. Owner: "If it's explicit in the title and explicit in the OTA, it'd be a conflict, yes. And I don't think you can compare mini and stuff like that."
5. **Junk option values.** A value that states something about the product is compared like any value, even when it looks like filler (a size of "1cm" against "200cm" is a conflict). A value that states nothing (a thank-you message) is a placeholder and is not compared. Owner: "I'm with the SOP here... It's junk, and it is contradicting, and it is a conflicting listing." Idea for later, not in version 1: a severity score per conflict.
6. **Six small cases, accepted together.** (a) Two different materials stated in Title and OTA conflict, unless one is the broader word. (b) A package that prints several values, one of which is the stated one, is not a conflict. (c) A claim a picture cannot show (waterproof, organic) is not checked against the picture unless the picture prints it; it is still compared between Title and OTA. (d) A printed colour number that differs from the selected one is a conflict under Color, when the listing uses the number to name the colour; a printed number whose meaning is unclear is not compared. (e) A caption stating a set against an option for the item alone is a conflict under Specs and Contents. (f) A row of colour chips in the picture counts as options shown. Owner: "Yeah, I agree, and I agree with the others."
7. **Several colour options pictured.** The colours that differ between the pictured options are the product's colour options. A stated colour that is one of them is not a conflict. A stated colour that is the same on all of them (a sole, trim) does not select one: conflict. With one product pictured nothing differentiates, so the stated colour anywhere on it counts. Owner: "If black is present and that's one of the differentiators, then it's not a conflict. When black doesn't differentiate, then it's a conflict. If there's only one product present, you can't differentiate, so it counts as trim."
8. **Rounded values: follow the SOP.** A numeric mismatch is a conflict, also when one value looks like the other rounded (2.267 kg against 2.27 kg); the SOP exempts only exact equivalence. This withdraws the batch 2 call on 29010774392. Owner: "do numeric mismatch... will be stricter." Standing instruction, same day: "It's imperative that we defensibly align with the SOP. We need to be very justified in deviating from the SOP."
9. **Worn items, size printed in the picture: exception kept.** A size printed in the picture of something worn (a shoe box printed 270) is not compared with the Title or OTA. A justified deviation from the SOP's printed-number rule: sellers do not photograph every size of the same item. Owner: "I don't care if you see a 270 in the picture. No one's going to take a picture of every size of the same shoe."
10. **Three-letter colour codes.** BLK = black, WHT = white, NVY = navy, PNK = pink, GRY = grey are added to the code list (rulebook 1.1). Owner: "BLK would be black, WHT would probably be white, NVY would be navy, and PNK would probably be pink... GRY, too, would be gray... depending on how it's present, it could be." A code counts when it stands as a value by itself; letters inside or at the end of a longer model code are not a stated colour. Owner, asked about a code at the end of a model code: "It could be color. It could be coincidence." Something that could be coincidence is not plainly stated, so it is not compared (lead's application of his words).
11. **Hardware does not count.** A stated colour that shows only on small hardware (a ring, rivet, zip, buckle) is not on the item: conflict. Ivory anorak listed black with black only on one small ring (28803699914). Owner: "hardware doesn't count, like one little tiny loop. No, that's not part of the thing." A logo still counts (ruling 1). The scarf 29277533358 is a conflict for a different reason: the owner could not see any black on it, and a colour not plainly visible is not there.
12. **Colour chips in the picture.** (a) One item pictured beside a row of chips: the chips show the stated colour is its own option, so the pictured item must be that colour. A differently coloured item is a conflict, also when the stated colour appears in its print. Purple T-shirt listed red, with red in the print and a red chip in the row (28472897176). Owner: "I also see a color swatch, which means that there actually is a red T-shirt." (b) A stated colour that is plainly none of the chips and none of the pictured items is a conflict. Strapless top listed mint, worn in white and black, chips cream, beige, grey-beige, pale blue-grey, black (20084371603). Owner: "I don't see mint." This replaces the batch 4 call on that listing ("a swatch that may be the stated colour: no conflict"). Ruling 7 stays as written for several whole products pictured.
13. **Rulebook 1.2: what two-tone means.** Rulings 11 and 12 are folded into `gold/rules.md` as version 1.2. Hardware is written as a reading of the SOP's own words, not a deviation: the SOP's "anywhere, however small the part" line is about two-tone and multicolour items, and hardware does not make an item two-tone. Owner: "You don't say you have two-tone jeans on because you have a zipper, a metal zipper, on jeans, right? They're just blue jeans." A contrast swoosh, sole, collar or stripe still counts under the SOP line. The owner thinks that is wrong ("It's so clearly not a black shoe") and chose to follow the SOP anyway: "Okay, we'll follow the SOP, but I'm sticking with the hardware." Labels that rest on this line can be found by the rule line their basis cites, if the SOP is ever changed.
14. **Rulebook 1.3: two-tone means no single main colour.** Supersedes ruling 1 of this section, the 2026-11-26 line "Stated colour present only as trim (stripes, sole) is not a conflict", and the swoosh, sole, collar and stripe part of ruling 13. The SOP says a colour "present anywhere on a two-tone/multicolor item" is not a conflict and does not define two-tone; "however small the part" was our wording, not the SOP's. An item with one main colour is compared on that colour; a strap, logo, sole, cuff or zip in the stated colour does not make it that colour. A colour name made of several colours is one colourway, compared as a whole (boxing boots 24816633439: "black pearl white" on black boots with a white logo outline is not a conflict). Owner, after labeling 54 trim-colour listings (43 conflict): "We're using two-tone to mean what it means." Earlier: "You don't say you have two-tone jeans on because you have a zipper."
15. **Colour buckets; khaki is olive.** Owner, 2026-11-28: "I forgot that khaki in Korean meant olive... we can flip those ones for sure", and on the bucket proposal (`reviews/2026-11-28-colour-buckets.html`): "I reviewed it. Good to go." Folded into rulebook 1.4. Reversed: khaki against beige or tan is a conflict (25143830032, 26852268717), and so is dark navy against charcoal (29144544789). His earlier "Yes, both pass" on khaki (olive and tan) no longer holds. Left as he answered, against the bucket rule: a very pale pink listed white (29283312501) and heather grey listed dark grey (29024135036).
16. **Khaki is olive or sandy tan.** Replaces the khaki part of ruling 15. The lead session had told the owner that the Korean khaki means olive only; that was too absolute. Of 89 khaki listings read again, 27 pictures were olive and 28 beige, tan or brown, so sellers use the word for both colours. Owner, 2026-11-28, on the khaki page (`reviews/2026-11-28-khaki-flips.html`): "I feel like those aren't olive", then on the proposal that khaki fits both: "pinkish beige - I feel like pinkish is a stretch perhaps brown too, at least from the olive side of the spectrum", and on the rule line: "Yes, use it". Khaki matches olive, and it matches beige, sand, stone, tan and camel. It does not match brown, taupe, grey or a pink-tinted beige. Folded into rulebook 1.5. Khaki against beige is again not a conflict (25143830032, 26852268717). Dark navy against charcoal stays a conflict (29144544789).

## 2026-11-29: readings from the one-by-one labeling, set 3

1. **A volume is compared with a volume, a weight with a weight.** A stated volume against a stated weight is not a conflict: they are two different measures, and how much a volume weighs depends on the substance. Reasoning about what a filled container must weigh is not a comparison. Case: 28513178629, a paint tube with 75ml in the Title and "weight per item: 1g" in the OTA, No conflict on that pair of values. Owner: "you should compare a volume with the volume and a weight with a weight. Depending on the substance, the weight won't be the same for the same volume"; "You shouldn't be doing logic in conflict. You're making a statement: can two things exist simultaneously?" Same listing: the OTA field "volume per item" says 124 with no unit, against 75ml in the Title. The field is a volume, so the two are compared: conflict (owner: "I think conflict"). Folded into `gold/rules.md` as version 1.6 (Size and Unit, not a conflict). The SOP's own line, the same number in different units (`59.7g` vs. `59.7ml`) is a conflict, is kept unchanged.

2. **Open, owner to validate: the SOP's "same number with different unit" line.** The SOP lists as a Size and Unit conflict the same number in different units (`59.7g` vs. `59.7ml`), in both `notes/reference-writing/01-prompt-example-listing-conflicts.md` and `02-human-readable-policy.md`. The owner doubts it, 2026-11-29: "What if you're selling water? 1 L of water is 1 kg of weight, not a defect... Is that a typo?" It also sits badly with ruling 1 above (a volume is not compared with a weight). He will check whether the SOP line is meant as written. Until he answers, the line stays in `gold/rules.md` unchanged and is not removed as a deviation.

## 2026-11-29: reading from the one-by-one labeling, set 5

1. **A pack total in a per-unit field is not a conflict when it is the sum of the stated parts.** Reverses the SOP line "A combined pack total is entered into a per-unit OTA field" (conflict). The owner answered two such cards differently on set 5: a toothpaste set of four 60g and four 15g tubes with "weight per item: 300g" (17860087531, Conflict) and two noodle bowls printed 92g and 90g with "weight per item: 182g" (29325263034, No conflict, note: "they've summed the two numbers, and they've just put it in the wrong field"). Asked which reading holds, 2026-11-29: "that's where it should be entered, and color should be entered in color, but you see it in other fields, don't you? ... what are the odds of the sum of those two numbers being anywhere in a field? It's probably their sum." Both listings are No conflict. Folded into rulebook 1.7, with the deviation listed in its section 7. A per-unit number that is not the sum of the stated parts is still compared.

