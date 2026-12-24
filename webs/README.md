# Webs: one thing in the middle, its ties around it

Works the way Visual Thesaurus does, for anything that can be tagged by theme.
Asked for by Matt, 2026-12-24: "I like the way visual thesaurus works, the web of all associated terms. I want to build one for literature."

    python3 webs/build.py literature      ->  lab/literature-web.html

## What is where

- `engine/` is the reusable part. It knows nothing about books.
  - `web.js` layout, ranking, search, history, keyboard, the text version under the web
  - `web.css` the three modes (Dark, Light, Sharp) and all sizes
  - `emblems.svg` 44 paper-cut emblems, one `<symbol id="e-name">` each, filled with classes `a` (paper), `b` (ink), `c` (accent)
  - `scene.py` draws the paper garden behind the web
  - `template.html` the page
- `literature/` is one set of data: `works.csv`, `themes.csv`, `prizes.csv`, `web.json`.
- `build.py` checks the data and writes one offline file.

## To make a second web

1. Copy `literature/` to a new folder, for example `webs/en195/`.
2. `web.json`: change title, version, out, start (the slug of the opening item), item words ("objective", "objectives"), families (name, colors, shape: round, petal, eight, star, six or ticket), about.
3. `themes.csv`: theme, family, meaning, emblem (any name in `emblems.svg`, or draw a new one).
4. `works.csv`: one row per item. `title, author, year, sort_year, place, language, form, about, listed_in, theme_1, why_1 ... theme_5, why_5, unsure_themes`. Author "Unknown" shows as blank. Each item needs three to five themes, each with a reason.
5. `prizes.csv` is optional. Leave the file out and the Prizes tab goes away.
6. `python3 webs/build.py en195`. It stops with a line number if anything is wrong.

`min_per_theme` (default 3) and `max_share` (default 0.15) in `web.json` set how small or broad a theme may be.
