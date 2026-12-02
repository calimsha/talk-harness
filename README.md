# So Long, and Thanks for All the Refusals

Slides for a 45-minute talk on building an offensive-security agent harness over five months and four versions (V1 July, V2 August, V3 October: MAGI, V4 from the 6 November web front rewrite). 68 slides, speaker notes and sources on every slide.

The deck is a static [reveal.js](https://revealjs.com) site generated from JSON. Fonts, images and reveal.js are vendored, so it runs offline.

## Present

```sh
python3 build.py                                   # slides.json -> index.html
python3 -m http.server 8765 --bind 127.0.0.1
```

Open <http://127.0.0.1:8765>. **S** speaker view (notes and timer, needs HTTP), **F** fullscreen, **O** overview, **?** key help.

`PLAN.md` is the run of show: per-slide beats, time budget and where to be at the end of each act.

## Edit

| File | What it holds |
|---|---|
| `slides.json` | All slide content: type, title, body, notes, sources, minutes. |
| `comparison.json` | Data for the project-comparison slide. |
| `theme.css` | Layout and styling. |
| `build.py` | Renders `slides.json` to `index.html`. No third-party dependencies. |
| `assets/` | Images, SVG diagrams, icons, fonts. `assets/png/` holds rasters used by the PPTX export. |
| `PLAN.md` | Run of show. Update it by hand when slide titles or order change. |

Rebuild with `python3 build.py` after every content change; `index.html` is committed.

## Exports

`talk.pdf`, `talk-with-notes.pdf` and `talk.pptx` are build artifacts: git-ignored and published as release assets.

- **`talk.pptx`** (editable, native text): `uv run --with python-pptx python export_pptx.py`. Install Geist and Geist Mono for the exact look.
- **`talk.pdf`** (pixel-exact) and **`talk-with-notes.pdf`** (A4 landscape, slide left, notes and sources right): capture every slide to JPEG from the served deck, then run `python3 export.py WORKDIR` and print the generated pages from Chromium. The full procedure is in the docstring at the top of `export.py`.

## Notes

- Some source links are relative paths (`../Archived/harnessV2`, `../Archived/harnessV2-live`, `../Archived/harnessV3`, `../magi-public`) to sibling repositories that are not part of this repo.
- The comparison slide records repository self-descriptions as of 2026-10-30, not a hands-on evaluation. Recheck before presenting.
- Click reveals: slide 2 (one terminal command per click, from the `terminal` list in `slides.json`) and slides 5, 34, 62 and 66 (`"reveal": true` on a `timeline`, `table` or `numbered` slide: first item on arrival, then one step, column or lesson per click). The PPTX and PDFs show everything at once.
- Version boundaries: V3 is 7 Oct to 5 Nov (643 commits); V4 starts at 07afd6c, the web UI rewrite of 6 Nov. The V3 slides describe V3 as it was on 30 Oct; the V4 slides (56–65) are dated by their kickers.
- Transitions: every slide after the first fades in, the same in the HTML deck (Reveal `fade`, set in `build.py`) and in `talk.pptx` (`export_pptx.py`). The PDFs are static.
