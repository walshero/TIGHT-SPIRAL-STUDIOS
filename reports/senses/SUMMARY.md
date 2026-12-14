# Studio Senses: play-lane run

7 builds. 1 pass all senses.

| Build | Verdict | Blocking findings | By sense |
|---|---|---|---|
| fys_fys-treasure-trove | HALT | 14 | eyes 14 |
| kireji-pond | HALT | 8 | eyes 5, feel 3 |
| cliche-hunter | HALT | 4 | eyes 2, fingers play 2 |
| how-an-idea-travels | HALT | 4 | eyes 4 |
| table-four | HALT | 3 | eyes 3 |
| found | HALT | 2 | eyes 1, fingers play 1 |
| mail-drop | PASS | 0 | none |

## First blocking line per sense

### fys_fys-treasure-trove
- **eyes:** CONTRAST [default] text "EN090" = 1.5:1 on IMAGE/GRADIENT (floor 4.5)

### kireji-pond
- **feel:** HALT F5 BROKEN_MOTION escaped the page: ellipse at 813,583
- **eyes:** CONTRAST [default] tspan "ち" = 2.9:1 on IMAGE/GRADIENT (floor 3.0)

### cliche-hunter
- **fingers play:** HALT  P2 path in view: 'Take the impression' (s-set -> s-print) needed a scroll
- **eyes:** TOKEN_ROLE --gold is BOTH text and decoration. Light may be dim; text may not. Split it.

### how-an-idea-travels
- **eyes:** CONTRAST [default] text "?" = 2.1:1 on IMAGE/GRADIENT (floor 4.5)

### table-four
- **eyes:** CONTRAST [default] text "BAR" = 1.0:1 on IMAGE/GRADIENT (floor 4.5)

### found
- **fingers play:** HALT  P3 shallow: never reached s-table, s-poem
- **eyes:** TOKEN_ROLE --gold is BOTH text and decoration. Light may be dim; text may not. Split it.

