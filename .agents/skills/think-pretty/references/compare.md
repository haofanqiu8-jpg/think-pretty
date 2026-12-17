# Lightweight HTML comparisons

Build a comparison when two or more directions have usable content. The current design can count as one. For a single viable option, show it and explain what the others need. Keep local choices scoped to the affected region.

Hold color constant when comparing interaction, and interaction constant when comparing color. For a broader direction, use the same goal, real content and viewport. Reorder sections when testing a narrative. Make key actions testable and motion replayable. Keep demos isolated from production writes.

## Capture the shared structure once

- From source, extract the relevant route's layout, tokens, content and changing regions.
- On a running page, [page_outline.js](../scripts/page_outline.js) can summarize layout, language and direction. Check the result against the visible page and local DOM.
- With a screenshot, reconstruct only visible structure and note unverified behavior. For new pages, derive the layout from audience needs and content.

## Write only the differences

1. Inline shared styles, media and behavior in `base.html`. Give each replaceable container a unique `data-part`. Set the prototype's own `<html lang>` and `dir` for its audience.
2. In `options.json`, provide `title` and an `options` array. Optional fields include `question` for the shared task and `width` and `height` for the viewport in pixels.
3. Each option needs a `name`. Put trade-offs in `note`, style differences in `css` and replacements in `parts`. Map each region name to an HTML file relative to the manifest. Fragments replace the region's contents. Avoid replacing both a parent and its child.
4. Build the file with Python 3. Try both views and the key interactions in a browser.

```sh
python3 "<skill-directory>/scripts/build_compare.py" base.html options.json compare.html
```

## Set the review language

Set the top-level `lang` to the reviewer's language tag. It defaults to the baseline's language, then English. Optional `dir` accepts `ltr`, `rtl` or `auto`. Write the title, question, option names and notes in the review language. The viewer preserves the prototype's own language and direction.

Controls are available in English, Simplified and Traditional Chinese, Spanish, French, German, Portuguese, Japanese, Korean and Arabic. For other languages, supply translated strings in a top-level `labels` object. Its keys are `group` (accessible name), `compare` (side-by-side button) and `actualSize` (single-view prefix). Missing labels use the language defaults or English.
