# Conflict rules

Version 1.7, 2026-11-29 (1.7 reads a pack total in a per-unit field as not a conflict when it is the sum of the stated parts; 1.6 adds that a volume is compared with a volume and a weight with a weight; 1.0 to 1.5 are dated 2026-11-28; 1.0 approved by the owner on 2026-11-28; 1.1 adds five three-letter color codes; 1.2 says hardware does not make an item two-tone and adds colour chips; 1.3 defines two-tone as no single main colour, so an item with one main colour is compared on it; 1.4 replaces colour families with colour buckets and a five-step neutral ladder, and reads `카키` as olive; 1.5 reads `카키` as olive or sandy tan). Later rulings go to `gold/rulings.md` and are folded in as a new version, in one edit.

## 1. Terms

- Source: a part of a listing that can be compared with another part. A listing has three sources:
  - Main Image
  - Title
  - OTAs
- Pair: two sources compared with each other. There are three pairs:
  - Main Image vs. Title
  - Main Image vs. OTA
  - Title vs. OTA
- Axis: what a pair conflicts about. There are seven axes:
  - Product
  - Brand
  - Color
  - Size and Unit
  - Quantity
  - Specs and Contents
  - Packaging

## 2. Scope

### What is checked

- Every pair present in the listing.
- Each pair on every axis that both of its sources state.
- In each pair: only what its two sources contain.

### What is not checked

- Anything outside the seven axes.
- Product quality.
- Pricing.
- Attributes that are not OTA: anything on the page outside the option table / picker.

## 3. Sources

### All sources

- Korean and English translations of the same value are identical.
- Only what is written or visible counts.
- Outside knowledge cannot create a conflict.
  - Knowing what a written word means is not outside knowledge. That includes knowing that a written name is a well-known brand.
  - Example: a product model recognised from its shape, with no model text in the image.
- Not compared, in any source:
  - The seller or vendor name.
  - Promotional language.
  - Shipping words.
  - Free-gift words.
  - Placeholder values: values that state nothing.
- Examples of words that are not compared:
  - Seller or vendor names.
    - `OO몰` (mall), `OO스토어` (store), `OO샵` (shop), `OO마켓` (market)
    - `백화점` (department store), a branch such as `AK평택점` (AK Pyeongtaek branch)
  - Promotional language.
    - `특가`, `초특가` (special price)
    - `세일` (sale), `할인` (discount)
    - `이벤트` (event), `행사` (promotion)
    - `인기` (popular), `추천` (recommended)
    - `신상`, `신상품` (new arrival)
    - `정품`, `매장정품`, `공식` (genuine, store genuine, official)
  - Shipping words.
    - `무료배송`, `무배` (free shipping)
    - `당일발송`, `당일배송` (same-day shipping)
    - `빠른배송` (fast shipping), `국내배송` (domestic shipping), `매장발송` (ships from store)
  - Free-gift words.
    - `사은품` (free gift), `증정` (gift included), `선물포장` (gift wrapping)
  - Placeholder values.
    - `Random` / `랜덤발송` (random)
    - `Single product` / `단일상품` (single product)
    - `해당없음` (not applicable)
    - `상세페이지 참조` (see detail page)
    - `없음` (none)
    - `기본` (default)

### Title

- Compared: the wording before the first comma.
- Not compared:
  - Appended OTA values: the comma-separated values after the first comma.
- Multi-option title: a Title that lists several options, models, colors or product words.
  - Not a conflict when the Main Image or the OTA matches one of the listed options.

### OTA

- Compared: every option value of the listing.
  - Every value in the option table.
  - Every comma-separated value after the first comma of the title.
- Attribute names: an attribute's name does not always match its value. The value is what is compared.
  - Example: the color attribute holds `2XL`. `2XL` is a size.
  - A value under the wrong attribute name is not a conflict.
- Filler: a value that states something about the product is compared, even when it looks like filler.
  - Example: a size option holds `1cm` and the Title states `200cm`. Conflict.
- No cancellation: a value that conflicts with the Main Image or the Title is a conflict, even when another value matches.
  - Example: color attribute `Black`, another attribute `White`, image shows black. The `White` value conflicts.

### Main image

- Compared: what is plainly visible or readable in the image.
  - The product shown.
  - Readable text, numbers and badges.
- Not compared:
  - Blurred or unreadable areas.
  - Anything out of frame.

## 4. How sources are compared

### Title vs. OTA

- Two values conflict when they cannot both be true of one item.
  - Example: the Title states `round table` and the OTA states `square`.

### Title vs. Main Image, and OTA vs. Main Image

- Title and OTA values are checked against the product shown in the Main Image and the text printed in it, not against the background.
- Each value is a statement about the item. The item shown makes the statement true or false.
  - A value that is false of the item shown is a conflict, on the axis of that value.
  - Example: the Title states `blue kettle` and a red kettle is shown. `kettle` is true. `blue` is false. Color conflict.
  - How similar the stated item and the item shown are does not matter.
- When the Main Image shows several products or several options, a value is present when any one of them shows it. This holds on every axis.
  - Example: the OTA states `navy`. The image shows twelve pens and one is navy. Not a conflict.
  - Example: the Title states `500ml`. The image shows a `500ml` bottle and a `1L` bottle. Not a conflict.
- A value that is not visible in the Main Image is not compared.

### All three pairs

- Each axis in section 5 lists cases that are not a conflict.

## 5. Conflicts, by axis

### Product

- The product: what the listing sells. It is one item, or several items sold together.
  - The Title names it. The Main Image shows it. The OTA states which variant or option of it is chosen.
  - Each source describes the product only as far as it goes: narrowly, broadly, or not at all.
- The Product axis: what each source states or shows about what the product is.
  - What the product is: its type, form, shape, material, flavor, scent, and the parts built into it.
  - Anything a source states about what the product is, that belongs on no other axis, is Product.
- Conflict:
  - The product, physical form, container type, flavor, or scent is different.
    - Two sources describe what the product is, and both descriptions cannot be true of one product.
    - Example: the Title states `cordless drill` and a corded drill is shown. The Title states `3-tier shelf` and the OTA states `2-tier`.
  - A stated part is plainly absent. The Main Image shows the whole place where the part would be, and it is not there.
    - Example: the Title states `with footrest` and the whole chair is shown without one.
  - Two different materials are stated, unless one is the broader word for the other.
    - Example: the Title states `stainless steel` and the OTA states `plastic`.
  - The team, character or theme the item carries is different.
    - Example: the Title names one team and the ball shows another team's crest.
- Not a conflict:
  - Unpictured free gifts (not A/B bundles).
  - Multiple angles or open/closed views of one item.
  - One source describes the product more broadly than another. Both are true of it.
    - Example: the Title states `shelf` and a 2-tier shelf is shown.
  - The item shown in use, arranged differently, or made up into something.
    - Example: coloured paper is shown folded into shapes.
  - A stated part that may be there: the place where it would be is out of view, or something shown there could be the part.
    - Example: the Title states `collar with a bell` and a small round pendant hangs from the collar.
  - A material or property that cannot be told from a picture, unless the image prints it.
    - Example: `solid oak`, `waterproof`, `organic`.
  - A name or phrase in the Title that is not said to be printed on the item, and is not on the item shown.

### Brand

- The Brand axis: what each source states about who makes the product.
- A name is a stated brand when one of these holds:
  - The listing labels it as a brand or manufacturer.
  - It is printed on the product or its package as the maker's name or logo.
  - It is a well-known brand name.
  - A name that would have to be looked up is not a stated brand.
- Conflict:
  - Two different product brands are explicitly stated. Each must be explicitly written.
    - Both names are makers' brands, and the makers are different.
    - Example: the Title states `Samsung` and the box prints `LG`.
- Not a conflict:
  - Omitted brands.
  - Seller or store names in the title.
    - Example: a store's name in the Title and a detergent maker's brand on the bottle.
  - A sub-brand or product-line name printed on the package. It is not a second brand.
  - A word in the Title that is not clearly a maker's brand, against a name printed on the item.

### Color

- The Color axis: what each source states or shows about the colour or pattern of the product.
  - The colour of what an item produces (ink, light, paint) is a colour of the item.
  - A printed colour number is a stated colour when the listing uses the number to name the colour.
- Color codes: a standard color abbreviation sellers use is a stated color.
  - BK/BLK = black, WH/WT/WHT = white, IV = ivory, NV/NY/NVY = navy, GY/GRY = grey, BE = beige, BR = brown, KH = khaki, RD = red, PK/PNK = pink, YE = yellow, GN = green, OR = orange, PP = purple.
  - A code is a stated color when it stands as a value by itself. Letters inside a longer model code are part of that code.
  - Two codes have two possible meanings: GR = grey or green, BL = blue or black. Such a code is consistent with either meaning and conflicts only when the other source shows neither.
  - A code that is not on this list is not stated.
- Colour buckets: every colour word names one bucket.
  - Neutral ladder, five steps: White (white, off-white, ivory, cream), Pale (beige, oatmeal, sand, light grey, heather grey `멜란지`), Grey (grey, mid grey, taupe), Dark grey (dark grey, charcoal), Black.
    - A step matches itself and the step next to it. Two or more steps apart is a conflict.
  - A tinted colour is not on the ladder, however pale: peach, apricot, pink, sage, mint, lavender, light blue, pale yellow. Apricot, peach and pink are not white.
  - Blue: navy, blue, light blue. Green: green, light green, olive, sage, mint. Red: red, wine. Purple: purple, lavender. Brown: brown, camel.
  - One bucket each: pink, peach (with apricot), yellow, orange, gold, silver, clear.
  - Skin and nude words (`스킨`, `누드`, `살색`, `피부색`) name a pale skin tone. It is the same family as beige and as peach or apricot, and a different colour from everything else (owner, 2026-11-29).
  - A plain colour word (blue, green, red, purple, brown) covers every bucket of its colour. A named shade (navy, wine, olive, mint, lavender, camel) covers only its own bucket.
  - `카키` (khaki) is olive or sandy tan: it matches olive, and it matches beige, sand, stone, tan and camel. It does not match brown, taupe, grey or a pink-tinted beige.
  - In-between colours pass on either side: slate as grey or blue; teal, turquoise and aqua (one bucket) as blue or green; coral as pink or orange.
- Conflict:
  - The colour bucket is different.
  - The stated color/pattern is completely absent from the item.
    - Example: the Title states `checked` and a plain tablecloth is shown.
  - The Main Image shows the product in several colour options and the stated colour is not one of the colours that differ between them.
    - The colours that differ between the pictured options are the product's colour options. A colour that is the same on all of them, such as a sole or trim, does not select one.
    - Example: the OTA states `black`. Red, blue and green kettles are shown, each with a black handle. Conflict.
  - The item has one main colour, and the stated colour is not that colour.
    - The stated colour being on a part of it (a strap, logo, print, stripe, sole, collar, cuff, lining, handle, zip or other hardware) does not change this. Such an item is not two-tone.
    - Example: blue jeans with a white zip are blue jeans. A white shoe with a black logo is a white shoe.
  - One item is shown beside a row of colour chips, and the item's base colour is not the stated colour.
    - The chips are colourways: the base colour changes and the print stays the same. A stated colour that is only in the print does not count.
    - Example: the OTA states `red`. A purple T-shirt with red in its print is shown, with a red chip in the row.
  - The stated colour is plainly none of the chips and none of the items shown.
  - Two different colour numbers.
    - Example: the paint tin prints `511` and the OTA states `555`.
- Not a conflict:
  - Shades in the same bucket, and neighbouring steps of the neutral ladder.
    - Example: ivory and cream. Charcoal and black.
  - Lighting or screen differences.
  - Unstated colors.
  - A catch-all color term that names no specific color, such as `혼합색상` (mixed colour).
  - A stated color appearing anywhere on a two-tone/multicolor item.
    - A two-tone or multicolour item is one with no single main colour: half and half, or an all-over pattern.
    - A colour name made of two or more colours is one colourway and is compared as a whole. It matches an item that has all of them, main colour and trim.
    - Example: the Title states `black pearl white` and black boots with a white logo outline are shown.
  - Several items are shown with a row of colour chips, and the stated colour is one of the chips.
  - The stated colour is on the product's own package shown in the Main Image (box, card, wrapper, label). The package is part of what is sold and shown (owner, 2026-11-29).
    - Example: the Title states `blue`. Silver button batteries on a blue card are shown.

### Size and Unit

- The Size and Unit axis: what each source states about how big the product is, or how much one unit holds.
  - Length, weight, volume, capacity, and named sizes such as `S`, `M`, `L`, `AA`, `King`.
- Conflict:
  - Numeric values differ after unit conversion.
    - Example: `1.5kg` vs. `1.58kg`. `22cm` vs. `1220mm`.
  - The same number uses different units (e.g., `59.7g` vs. `59.7ml`).
  - Two different named sizes are explicitly stated.
    - Example: the Title states `size S` and the OTA states `Medium`.
- Not a conflict:
  - Equivalent totals or units (`400ml x 2` = `800ml`, `1000ml` = `1L`).
  - A combined pack total entered into a per-unit OTA field, when the number is the sum of the parts the listing states. The total is true of the pack; it sits in the wrong field, and a value under the wrong attribute name is not a conflict (section 3).
    - Example: a `150ml+50ml` pack and a per-unit field of `200ml`. Two bowls printed `92g` and `90g` and a per-unit field of `182g`.
    - A per-unit number that is not the sum of the stated parts is compared as usual.
  - A volume against a weight with different numbers. A volume is compared with a volume and a weight with a weight; what a volume weighs depends on the substance.
    - Example: the Title states `75ml` and the OTA states a weight of `1g`.
    - The same number in both units stays a conflict (`59.7g` vs. `59.7ml`, above).
  - Values in two sizing systems that have no fixed conversion.
    - Example: `700C` on a bicycle rim and `26 inch` in the Title.
  - A letter that is part of a model or product name. It is not a size.
  - A loose size word such as `mini` or `big` against a named size or a number.
  - How big the item looks in the Main Image. Only a size printed in the image is compared.
  - For an item worn on the body, a size printed in the Main Image. The picture shows one sample, and the item looks the same in every size. Title vs. OTA size is still compared.

### Quantity

- The Quantity axis: what each source states about how many units the listing sells.
  - A count of parts built into one item is Product.
  - In the Main Image, a quantity is stated only by printed text or a badge. The number of items that can be counted in the picture is not a stated quantity.
- Stated numbers are fitted together before they are compared: units x pieces per unit = total.
  - Only numbers the listing states are used. A missing multiplier is not assumed.
- Conflict:
  - Printed text or an up-bundle badge in the image contradicts Title or OTA.
  - Title contradicts OTA.
  - In both cases: no reading fits the stated numbers to one purchase.
    - Example: `4 packs of 50` and `300`. `12ea` and `24ea`.
- Not a conflict:
  - Set framing (`Set of 4` = `1 set`). The same holds for a pack, box or bag.
    - Example: `pack of 200` and a quantity of `1`.
  - Numbers that fit together.
    - Example: `4 packs of 50` and `200`.
  - One item representing a multipack: the image shows exactly one unit with no quantity text or badge and the Title or OTA states a multipack.
  - Multi-option group shot: the image shows a multi-color or multi-option lineup (e.g., 12 colors) and the Title or OTA states no conflicting quantity.
  - An up-bundle badge matching the text quantity.
  - A counted number of items in the picture against a stated quantity.

### Specs and Contents

- The Specs and Contents axis: what each source states about the codes, ratings and standards the product carries, and the separate things that come with it.
  - A part built into the item is Product. A separate thing that comes with the item is Specs and Contents.
- Conflict:
  - Model codes, ratings, ages, or included components directly contradict each other.
    - Example: `ZC551KL` vs. `ZC553KL`. `PA+++` vs. `PA++++`. `15+` vs. `3+`. `with tray` vs. `without tray`.
    - Example: a caption in the image states `desk + 4 chairs` and the OTA states the desk alone.
- Not a conflict:
  - One code is a longer form of the other, within the same model.
    - Example: `AB-200` and the full sales code `AB-200KR/S`.

### Packaging

- The Packaging axis: what each source states or shows about which version or edition of the package the product comes in.
  - The kind of container (bottle, pouch, refill) is Product.
- Conflict:
  - Title or OTA specifies a version or edition that contradicts the packaging shown in the image.
    - Example: the Title states `2023 Edition` or `Renewal` and the package of another edition is shown.
- Not a conflict:
  - Updated packaging (when no edition is stated).

### Any axis

- A word for a degree is true of the neighbouring degree and false of the far one.
  - Applies to words for length, width, depth and thickness, and to lightness of colour as the neutral ladder in section 5 sets it out.
  - Example: the Title states `deep` and a medium-depth pan is shown. Not a conflict. A flat griddle is shown. Conflict.
  - Does not apply to numbers, codes, names or counts. Those are exact.
- Not a conflict:
  - Missing or incomparable information on one side.
  - A package or image text that states several values, one of which is the stated one.
    - Example: the box prints `toner and ink` and the OTA states `ink`.
  - Redundant consistent text.
  - Minor typos that do not cause ambiguity.

## 6. Label

### Verdict

- A pair conflicts when its two sources conflict on at least one axis.
- Any pair conflicts: the listing is CONFLICT.
- No pair conflicts: the listing is NO_CONFLICT.
- All three pairs can conflict concurrently.
- One pair can conflict on more than one axis concurrently.

### Where a conflict is recorded

- Cite a conflict on the pair where the value sits.
- If the same value is in the title's own wording and in OTA, cite both pairs.

## 7. Rules that go beyond the original policy

- For an item worn on the body, a size printed in the Main Image is not compared (section 5, Size and Unit).
- The number of items that can be counted in the Main Image is not a stated quantity (section 5, Quantity). The original policy left this open.
- Several colour options pictured, and the stated colour is on them only as a part that does not differ: conflict (section 5, Color). The original policy says a stated color appearing anywhere is not a conflict.
- One item shown beside colour chips is compared on its base colour (section 5, Color). The original policy does not mention colour chips.
- Two-tone or multicolour means an item with no single main colour (section 5, Color). The original policy uses the term without defining it. An item with one main colour is compared on that colour (owner, 2026-11-28: "You don't say you have two-tone jeans on because you have a zipper").
- Colour families are written out as buckets with a five-step neutral ladder, and `카키` is read as olive or sandy tan (section 5, Color). The original policy says same-family shades without naming the families (owner, 2026-11-28: "line it up so we can bucket it and have a consistent rule"). Sellers use `카키` for both colours: of 89 khaki listings read again, 27 pictures were olive and 28 beige, tan or brown.
- Translations cover Korean and English only (section 3). The original policy says Korean, Chinese and English because it is a parent document for teams that audit both Korea and Taiwan. The Korean site has no Chinese (owner, 2026-11-28: "the Korea team doesn't look at Chinese, so you shouldn't have to. It doesn't need to be there").
- A stated colour that is only on the product's package is not a conflict (section 5, Color). The original policy says "completely absent from the item" and does not mention the package for colour. Owner, 2026-11-29, on silver hearing-aid batteries sold on a blue card with `blue` in the title (20686196136): the package is included, so it is not a conflict; made a general ruling the same day.
- A combined pack total in a per-unit OTA field is not a conflict when it is the sum of the stated parts (section 5, Size and Unit). The original policy lists it as a conflict. Owner, 2026-11-29: values sit in the wrong field all the time, and a number that equals the sum of the two parts is their sum ("what are the odds of the sum of those two numbers being anywhere in a field? It's probably their sum").
