### 2. Human-Readable Policy (Direct Point Form)

**Scope**
* We audit a single listing for direct contradictions across three pairs: Main Image vs. Title, Main Image vs. OTA, and Title vs. OTA.
* We only check OTA (Option Table / Picker) attributes.
* We do not judge product quality, pricing, external facts, or non-OTA attributes.
* If OTA is empty, we only check Main Image vs. Title.
* Missing or incomparable information on one side is never a conflict[cite: 11, 12, 14, 27].

**Preprocessing**
* Treat Korean, Chinese, and English translations as identical.
* Ignore promotional text, shipping text, free-gift text, and seller or store names in the title.
* When comparing Title vs. OTA, ignore system auto-populated suffixes after a comma at the end of the title.
* Treat `Random`, `Single product`, `해당없음`, `상세페이지 참조`, `없음`, and `기본` in OTA as not stated.
* If two OTA attributes contradict each other and only one matches the image or title, mark the listing as a conflict.
* Treat blurred, unreadable, or silent areas of the main image as not stated[cite: 7, 9, 18, 32].

**What Counts as a Conflict (Defect = 1)**
* **Product:** The product, physical form, container type, or flavor is different.
* **Brand:** Two different product brands are explicitly stated.
* **Color:** The color family or hue is different, or the stated color/pattern is completely absent from the item.
* **Size and Unit:** Numeric values differ after unit conversion, the same number uses different units (e.g., `59.7g` vs. `59.7ml`), or a combined pack total is entered into a per-unit OTA field.
* **Quantity:** Printed text or an up-bundle badge in the image contradicts Title or OTA, or Title contradicts OTA.
* **Specs and Contents:** Model codes, ratings, ages, or included components directly contradict each other.
* **Packaging:** Title or OTA specifies a version or edition that contradicts the packaging shown in the image[cite: 5, 9, 13, 15, 17, 18, 24, 25, 28, 30, 31, 40, 41].

**What Does NOT Count as a Conflict (No Defect = 0)**
* **Omissions and Store Names:** Omitted brands, unpictured free gifts (not A/B bundles), unstated colors, and seller or store names in the title are not conflicts.
* **Color and Packaging Tolerance:** Same-family color shades, lighting or screen differences, and updated packaging (when no edition is stated) are not conflicts.
* **Multi-Color and Multi-Option:** A stated color appearing anywhere on a two-tone/multicolor item, or an option included in a multi-item image or multi-option title, is not a conflict.
* **Math and Sets:** Equivalent totals or units (`400ml x 2` = `800ml`, `1000ml` = `1L`) and set framing (`Set of 4` = `1 set`) are not conflicts.
* **Representative Images:** One item representing a multipack, multiple angles or open/closed views of one item, and an up-bundle badge matching the text quantity are not conflicts.
* **Text Noise:** Redundant consistent text and minor typos that do not cause ambiguity are not conflicts[cite: 3, 4, 7, 8, 10, 11, 16, 18, 19, 20, 26, 29, 32, 33, 34, 42].

**Open Decision to Lock**
* **Visual-only quantity counts (>1 items in image with no text or badge):** Decide whether to flag visual count mismatches as a conflict (TW rule) or ignore them unless text or a badge exists in the image (KR rule)[cite: 2, 6, 15, 19, 28, 33].
