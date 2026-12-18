# Urban AI Harms Taxonomy site

Instructions for any AI assistant working in this repository.

## Files

- `urban-ai-harms-taxonomy.json` is the source of truth for the taxonomy data.
- `template.html` is the page with a `__TAXONOMY_DATA__` placeholder.
- `build.py` injects the data into the template and writes `index.html`. Never edit `index.html` by hand; edit the template or the JSON, then run `python3 build.py`.
- The site is one self-contained file. No framework, no npm, no build step beyond `build.py`.

## Content rules

- The author's prose is used verbatim. Do not rewrite, paraphrase, or "improve" it. The Google Doc version of the essay is the master copy of the prose.
- Do not add explanatory captions, onboarding, tooltips, or "start here" text. Do not over-explain the interface.
- Any new words on the page (UI labels, headings, button text) must be listed for the author's approval rather than added silently.
- Derived fields (`causalRole`, `timing`, `related`) are documented in the JSON's `meta`. Do not present derived judgments as the author's own.
- Draft impact ratings are parked under `parkedDraftImpact` in the JSON and are deliberately not shown on the site.
- American English in new text. Keep the author's existing spellings unless the Google Doc changed them.

## Design and code rules

- The tree is the primary interface; one detail panel swaps in place.
- Sections that also carry `.wrap` must use `padding-top` / `padding-bottom`, never the `padding` shorthand (it removes the side gutters).
- All `history` and `localStorage` calls go through try/catch.
- Category colors must keep at least 4.5:1 contrast with white text; re-measure if the palette changes.
- Spacing comes from the `--s1` to `--s8` scale only.
- No horizontal page scroll at 390px wide.

## Before publishing

Check: balanced tags, balanced CSS braces, no duplicate ids, every relation target resolves, every reference has a URL, the script parses, and the page loads without console errors on desktop and phone widths.
