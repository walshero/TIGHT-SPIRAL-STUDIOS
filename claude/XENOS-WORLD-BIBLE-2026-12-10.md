# Xenos World Bible (2026-12-10)

source: founder verdicts 2026-11-25 to 2026-12-10 (claude/SPEC-XENOS-ISLAND-REBUILD-2026-11-24.md, Founder rulings); 2013 reference plates (tutorial clip medians, claude/xenos-pipeline); Filament "Xenos Avatar Concepts".
owner: World Art Director seat (.claude/agents/world-art-director.md). Layout numbers owned by the Level Designer seat (.claude/agents/level-designer.md) and checked by studio-eyes/world-layout.py.

## Why this exists
Twenty builds were tuned one complaint at a time. Two verdicts now bracket the target:
- v0.13 (3750 x 2500): "a shadow of the original": sparse, empty grass.
- v0.20 (2250 x 1500): "too compact and there's too much overlap."
Measured on v0.20 by world-layout.py: buildings cover 64% of land; 30 overlapping sprite pairs; a building stands within 11 to 108 px of every district centre; Lobby and University run together (3.6 s apart). The fix is a layout designed as a whole, then art, then life, in that order.

## North star
A bright, hand-painted island town seen from a high isometric angle. You stroll from square to square. Each square is an open cobbled room framed by big, characterful buildings, with one landmark you can see from the next square. Life (people, boats, gulls, lights, sound) gathers at the edges. Language learning happens at the kiosks, which face the squares.

## Three pillars
1. **Squares, not lots.** Every district is an open room. Buildings form its walls; nothing stands in the middle.
2. **One landmark per district, seen from afar.** The snail, the clock tower, the pagoda, the windmill, the palace, the fish house. Wayfinding is by landmark, never by arrows.
3. **Life at the edges.** Beds, trees, lamps, crates and palms hug walls and lane mouths. Never in a square, never against a building face.

## District sheet
| District | Role | Ground | Landmark | Frames the square | Kiosk |
|---|---|---|---|---|---|
| Market (spawn) | busy heart | ochre cobble | pagoda | fish shop, crates, train stop, string lights | Mail Drop, Loteria |
| Lobby | arrival hall | cobble, planter beds | snail-shell Lobby | lantern posts, beds on the back edge | (founder's new stations) |
| University | study court | flagstone | clock tower | fort, news stand | Triangulate (Glyphs ruin), clock |
| Pier | waterfront | boardwalk | fish house | stilt huts, boats | aquarium (tank) |
| Palace gardens | formal garden | gravel, hedges | palace | palms, beds in rows | (open) |
| Windmill Hill | lookout | grass, path | windmill | turbines along the ridge | (open) |

## Layout numbers (checked by world-layout.py; a rule that cannot be a check is a wish)
| Check | Target | v0.20 |
|---|---|---|
| L-SQUARE open radius at each centre | 170 px or more | 11 to 108 |
| L-COVER buildings over land | 30 to 45% | 64% |
| L-OVERLAP building sprites over 15% | 0 | 30 pairs |
| L-WALK nearest neighbour | 4 to 9 s | 3.6 to 9.8 s |
| L-RING buildings framing each square | 3 or more | Gardens 1 |

## Scale
Avatar 74 px. Doors about 1.2 avatars. Ordinary buildings about 3 avatars tall; landmarks 4 to 5. Dressing under 1.5 avatars.

## Process (blockout first)
1. **Blockout.** Grey footprints, squares, lanes and walk graph only. world-layout.py must SHIP.
2. **Founder approves the map** (a labelled top-down plan plus one iso view per district). Layout is the founder's call; art waits for it.
3. **Art pass.** Sprites placed on approved footprints; World Eyes and the side-by-side against the 2013 plate.
4. **Life pass.** Crowd, boats, gulls, lights, sound.
5. **Gates.** Contrast, comfort, voice, intent, World Fingers, World Eyes, World Layout.

## What to cut
- Beds against building faces (6 of the 30 overlaps).
- Trees used as fences; trees inside squares.
- Any building inside a square's 170 px radius.
