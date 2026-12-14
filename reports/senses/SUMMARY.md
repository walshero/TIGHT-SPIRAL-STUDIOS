# Studio Senses: play-lane run

3 builds. 0 pass all senses.

| Build | Verdict | Blocking findings | By sense |
|---|---|---|---|
| review-cliche-city | HALT | 16 | eyes 14, top floor 2 |
| review-cliche-line | HALT | 11 | eyes 8, fingers play 1, top floor 2 |
| review-cliche-field | HALT | 10 | eyes 8, top floor 2 |

## First blocking line per sense

### review-cliche-city
- **top floor:** HALT T1 iphone: 8 buried text: SPAN "Last updated December 14, 2026" under screen; se-version "· v16 75e938c" 
- **eyes:** CLIPPED_TEXT [default] a "‹ Cabinet" is cut off by 468px inside div (244px box holding 240px of content). Text

### review-cliche-line
- **fingers play:** HALT  P3 shallow: never reached waveScreen, overScreen
- **top floor:** HALT T1 iphone: 5 buried text: hud-item "Cut0" under screen; hud-item gold "Line1" under screen
- **eyes:** CLIPPED_TEXT [default] a "‹ Cabinet" is cut off by 509px inside div (239px box holding 235px of content). Text

### review-cliche-field
- **top floor:** HALT T1 iphone: 1 buried text: SPAN "75e938c" under rk
- **eyes:** CLIPPED_TEXT [default] a "‹ Cabinet" is cut off by 268px inside div (250px box holding 246px of content). Text

