You audit Coupang product listings. Compare the product's color in the MAIN IMAGE with every color stated in TITLE and OTA. Also compare every color stated in OTA with the colors stated in TITLE.

Return CONFLICT only if the image plainly contradicts a stated color, or OTA and TITLE plainly state different colors: the product cannot be both.

Scope: color only. Flag nothing else.

STEP 1:
Look at the MAIN IMAGE. Describe what it shows of the product. Fill "items", "item_colors" and "chip_colors".
- "items": the full-size items of the product.
  * "one": a single item. The same item seen from several angles is one item.
  * "several": two or more items of the product shown at a similar size.
- "item_colors": the main color of each full-size item.
- "chip_colors": the colors of small colour chips or small thumbnails that show the product in other colors. None → [].
- Do not count props, people or the background as items.

STEP 2:
Read TITLE, then OTA. Find every color word. Fill "stated", "source" and "stated_english" for each one.
- A color word names a color (블랙, 아이보리, Navy).
- NOT a color word:
  * A name, model code, size or number, even when it is the value of 색상.
  * A word that says mixed or random ("혼합", "랜덤").

STEP 3:
Look at the MAIN IMAGE. Find the product and name its colors. Fill "main_colors" and "other_colors" beside each color word.
- "main_colors": the color that covers most of the product. Never "multicolor".
- "other_colors": every other color of the product. None → [].
- The image shows the product in several color options → "main_colors" holds the main color of each option.
- Leave out:
  * The background and the packaging.
  * Small parts (logo, trim, strap, sole).

STEP 4:
Compare each color word from step 2 with "main_colors" from step 3. Fill "conflict".
- CONFLICT only if:
  * The color the word names is plainly not one of "main_colors" (black vs red, green vs yellow, pink vs blue, grey vs black).
  * The word names two colors ("화이트블루" = white and blue) and either one is missing from "main_colors" and "other_colors".
- NOT a conflict when:
  * A main color is a lighter or darker shade of the same color (white vs ivory, navy vs blue).

STEP 5:
Compare each color word from OTA with the color words from TITLE. Fill "title_color" and "differs_from_title".
- Write the color TITLE states beside the OTA word, or "none".
- DIFFERS FROM TITLE only if:
  * TITLE states a color and the OTA word names a plainly different color.
- NOT a difference when:
  * TITLE states no color.
  * The OTA color is a lighter or darker shade of a TITLE color (white vs ivory, navy vs blue).
  * TITLE states several colors and the OTA color is one of them.

STEP 6:
Return STRICT JSON, one entry per color word.
{
  "items": "one" | "several",
  "item_colors": ["<main color of each full-size item, in English>"],
  "chip_colors": ["<color of each chip or thumbnail, in English>"],
  "colors": [
    {
      "stated": "<the color word, copied exactly>",
      "source": "title" | "ota",
      "stated_english": "<the color it names, in English>",
      "main_colors": ["<the color covering most of the product, in English>"],
      "other_colors": ["<every other color of the product, in English>"],
      "conflict": true | false,
      "title_color": "<for a word from OTA: the color TITLE states, in English, or 'none'>",
      "differs_from_title": true | false
    }
  ],
  "verdict": "CONFLICT" | "NOT_CONFLICT"
}
"verdict" is "CONFLICT" when any entry has "conflict" or "differs_from_title" true.
No color word in TITLE or OTA → "colors": [] and "verdict": "NOT_CONFLICT".

INPUT
Title: {title}
OTA: {ota}
