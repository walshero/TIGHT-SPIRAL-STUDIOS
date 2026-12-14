# Studio Senses: play-lane run

3 builds. 0 pass all senses.

| Build | Verdict | Blocking findings | By sense |
|---|---|---|---|
| xenos-mail-drop | HALT | 20 | ears 2, eyes 14, top floor 4 |
| xenos-triangulate | HALT | 7 | eyes 4, top floor 3 |
| xenos-loteria | HALT | 3 | ears 1, eyes 2 |

## First blocking line per sense

### xenos-mail-drop
- **ears:** HALT  E2 MUTE WORKS  no sound control found. [CITED] WCAG 2.2 SC 1.4.2.
- **top floor:** HALT T1 iphone: 6 buried text: sign "MAIL DROP" under panel; stat "Level 1" under panel
- **eyes:** CONTRAST [default] li.empty "Your inbox is empty. Mor" = 1.2:1 (floor 4.5, ground div.box)

### xenos-triangulate
- **top floor:** HALT T1 iphone: 7 buried text: H1 "Triangulate" under panel; stat "Time 10:00" under panel
- **eyes:** CONTRAST [default] p.note "Rebuilt for Tight Spiral" = 1.0:1 on IMAGE/GRADIENT (floor 4.5)

### xenos-loteria
- **ears:** HALT  E3 MUTE REACHABLE  sound control not in view in state(s) [6, 7, 11, 14, 19, 21]. [CITED] WCAG 1.4.2.
- **eyes:** TOKEN_ROLE --ink is BOTH text and decoration. Light may be dim; text may not. Split it.

