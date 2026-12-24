# Webs: one thing in the middle, its ties around it

Works the way Visual Thesaurus does, for anything that can be tagged by theme.
First layer: the word web. Second layer, below it: the jacket, the facts and the reason for every tie.
Asked for by Matt, 2026-12-24: "I like the way visual thesaurus works, the web of all associated terms. I want to build one for literature."
And the same day, on v0.1: "I'm really looking for the first layer to look like visual thesaurus the product web."

    python3 webs/build.py literature      ->  lab/literature-web.html

## What is where

- `engine/` is the reusable part. It knows nothing about books.
  - `wordweb.js` the first layer, on its own: plain words on thin lines, small dots where the lines branch, and the glide when a new word is picked. It takes any middle and any list of ties (see the comment at its top), so another page can use this one file without the rest. People who set reduced motion get the finished web with no glide.
  - `web.js` what feeds it: ranking, how many words fit the screen, search, history, keyboard, the second layer and the text version
  - `web.css` the three modes (Light, Dark, Sharp) and all sizes
  - `emblems.svg` 44 paper-cut emblems, one `<symbol id="e-name">` each, filled with classes `a` (paper), `b` (ink), `c` (accent)
  - `scene.py` draws the paper trees in the second layer
  - `template.html` the page
- `literature/` is one set of data: `works.csv`, `themes.csv`, `prizes.csv`, `web.json`.
- `build.py` checks the data and writes one offline file.

## To make a second web

1. Copy `literature/` to a new folder, for example `webs/en195/`.
2. `web.json`: change title, version, out, start (the slug of the opening item), item words ("objective", "objectives"), families (name, ground and string colors, an optional darker `text` color for the Light mode, shape: round, petal, eight, star, six or ticket), about.
3. `themes.csv`: theme, family, meaning, emblem (any name in `emblems.svg`, or draw a new one).
4. `works.csv`: one row per item. `title, author, year, sort_year, place, language, form, about, listed_in, theme_1, why_1 ... theme_5, why_5, unsure_themes`. Author "Unknown" shows as blank. Each item needs three to five themes, each with a reason.
5. `prizes.csv` is optional. Leave the file out and the Prizes tab goes away.
6. `python3 webs/build.py en195`. It stops with a line number if anything is wrong.

`min_per_theme` (default 3) and `max_share` (default 0.15) in `web.json` set how small or broad a theme may be.
