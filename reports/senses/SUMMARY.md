# Studio Senses: play-lane run

7 builds. 3 pass all senses.

| Build | Verdict | Blocking findings | By sense |
|---|---|---|---|
| kireji-pond | HALT | 4 | eyes 1, feel 3 |
| cliche-field | HALT | 1 | fingers play 1 |
| cliche-line | HALT | 1 | fingers play 1 |
| dad-energy | HALT | 1 | eyes 1 |
| cliche-city | PASS | 0 | none |
| how-an-idea-travels | PASS | 0 | none |
| reading-the-fireground | PASS | 0 | none |

## First blocking line per sense

### kireji-pond
- **feel:** HALT F5 BROKEN_MOTION escaped the page: ellipse at 813,583
- **eyes:** ESCAPED_TEXT [default x2.0] p.jp "古池や" leaves div.basho by 14px on the X axis. A word outside its box is a wor

### cliche-field
- **fingers play:** HALT  P3 shallow: never reached overScreen

### cliche-line
- **fingers play:** HALT  P3 shallow: never reached waveScreen, overScreen

### dad-energy
- **eyes:** IMAGE_FLOOR [default] first screen is 0% image (floor 50). 1 scene element(s): svg. Scene-first is a floor, no

