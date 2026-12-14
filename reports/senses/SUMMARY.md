# Studio Senses: play-lane run

12 builds. 1 pass all senses.

| Build | Verdict | Blocking findings | By sense |
|---|---|---|---|
| review-fys_fys-treasure-trove | HALT | 12 | eyes 12 |
| review-kireji-pond | HALT | 4 | eyes 1, feel 3 |
| review-behind-this-door | HALT | 3 | eyes 1, fingers play 2 |
| review-cliche-line | HALT | 3 | fingers play 1, top floor 2 |
| review-cliche-city | HALT | 2 | top floor 2 |
| review-cliche-field | HALT | 2 | fingers play 1, top floor 1 |
| review-dad-energy | HALT | 2 | eyes 2 |
| review-ai-resilient-assignment | HALT | 1 | eyes 1 |
| review-how-an-idea-travels | HALT | 1 | eyes 1 |
| review-reading-the-fireground | HALT | 1 | eyes 1 |
| review-real-cost | HALT | 1 | eyes 1 |
| review-advantage-intake | PASS | 0 | none |

## First blocking line per sense

### review-fys_fys-treasure-trove
- **eyes:** NONTEXT [default] circle in "svg" = 1.4:1 against what it sits on (floor 3.0, SC 1.4.11). A line or a dot that

### review-kireji-pond
- **feel:** HALT F5 BROKEN_MOTION escaped the page: ellipse at 813,583
- **eyes:** ESCAPED_TEXT [default x2.0] p.jp "古池や" leaves div.basho by 22px on the X axis. A word outside its box is a wor

### review-behind-this-door
- **fingers play:** HALT  P2 path in view: 'Knock: World Doors' (title -> round) needed a scroll
- **eyes:** ESCAPED_TEXT [default x2.0] span.tsp-labchip "LAB" leaves header.se-chrome by 26px on the X axis. A word outsi

### review-cliche-line
- **fingers play:** HALT  P3 shallow: never reached waveScreen, overScreen
- **top floor:** HALT T1 iphone: 1 buried text: SPAN "Turn sideways for more room" under screen

### review-cliche-city
- **top floor:** HALT T1 iphone: 1 buried text: SPAN "Turn sideways for more room" under screen

### review-cliche-field
- **fingers play:** HALT  P3 shallow: never reached winScreen, overScreen
- **top floor:** HALT T1 iphone-se: 1 buried text: kicker "Tight Spiral Studios" under tsp-rot

### review-dad-energy
- **eyes:** IMAGE_FLOOR [default] first screen is 0% image (floor 50). 1 scene element(s): svg. Scene-first is a floor, no

### review-ai-resilient-assignment
- **eyes:** IMAGE_FLOOR [default] first screen is 1% image (floor 50). 2 scene element(s): svg, svg. Scene-first is a floo

### review-how-an-idea-travels
- **eyes:** ESCAPED_TEXT [default x2.0] span.tsp-labchip "LAB" leaves header.se-chrome by 26px on the X axis. A word outsi

### review-reading-the-fireground
- **eyes:** ESCAPED_TEXT [default x2.0] span.tsp-labchip "LAB" leaves header.se-chrome by 45px on the X axis. A word outsi

### review-real-cost
- **eyes:** IMAGE_FLOOR [default] first screen is 3% image (floor 50). 2 scene element(s): svg, svg. Scene-first is a floo

