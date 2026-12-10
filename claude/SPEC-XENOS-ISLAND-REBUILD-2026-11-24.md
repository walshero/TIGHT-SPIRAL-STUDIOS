# Xenos Island rebuild: spec (updated 2026-11-25, 17:45 ET)

source: Xenos trailer (youtu.be/_Cmyn-eo4_o) + all 34 2013 LGN tutorial clips (Matt's copy: Drive 1bssnnrvJvIP9fMSVkk_nQURTUwSUbe7t, Mac ~/Downloads/Videos)
feature dossier: claude/XENOS-FLASH-REFERENCE-2026-11-25.md; games spec: claude/SPEC-XENOS-THREE-GAMES-2026-11-25.md; island map: Xenos Isle.jpg (Drive 1030PAuz2b4j6sENzP6C0AXlWbqa46M4k); inventory: claude/XENOS-DRIVE-INVENTORY-2026-11-24.md
current build: xenos-v0.12.html (repo lab/xenos.html, commit 2b27e34), 1,239,096 bytes, sha256 7c79dfd6d3190bff4322f2067a1fbc8a0933f6e66ca6ddd269efdf5b3d863461
lanes: repo walshero/TIGHT-SPIRAL-STUDIOS lab/xenos.html (blob 34fafb4c verified on origin); Drive Claude_files id 1e3ZEApsUYBBubndnZa5yfaK7ZjCY47V8 (size verified); public artifact https://claude.ai/artifact/AEwEFKBSEL12GBEk7x5Mxa version 1795646613-f2a7 (sha256 verified). Earlier: v0.11 Drive 1AXzAmLGx_XBD3gSKa5_vC9NkWicBd4-p; v0.9 1KiSHdCTQxl36eSMJJSb10CCFaW0oTM4s; v0.8 1hyaS0MsEPCKUBP_DGp3CK-i9RRWmcE-f. Project shelf FULL for builds.
audience: adult English learners (Spanish glosses), and the teachers and coaches who guide them. Carried from Xenos 2013 (LGN learning paths, coaches, Spanish glosses); founder to confirm for the rebuild.
rights: Matt holds the rights personally. direction: 2012-13 FLASH era.

## Founder rulings
- 2026-11-24: clone the art closely; original characters; crisper; fit phone and desktop, smaller characters.
- 2026-11-25: use the tutorial videos to expand; NO orange ground arrows; NO page loads or fades when travelling (ONE world); keep the player out of the outer 20% of the screen.
- 2026-11-25: reference ALL the videos.
- 2026-11-25: republish the public artifact without asking, going forward.
- 2026-11-25: next build focuses on crisp graphics and on layering; the player crosses over the setting often, so work out layers and physics.

- 2026-11-26 14:10: getting better; block walking paths behind objects or players get lost; layering still an issue; walking does not look great yet; asked what skills can be added.
- 2026-11-26 13:55: not close to the texture, vibe and movement of the original; rebuild the world from the trailer and Drive with robust texture and feel; founder adds specific new stations afterwards.
- 2026-11-26 11:09: walking is comical; the world is a shadow of the original; avatars look nothing like the game; use the reference material on Drive.
- 2026-11-26 10:09: water decent, other graphics need upgrades; players get lost behind trees, so keep trees out of walking paths and views; faded edges and imperfections everywhere; avatars not as good as the Flash ones; new Mail Drop kiosk that reads as the game (a recognizable mailbox); Glyphs is now Triangulate, reuse its art; Loteria gets tables, research Loteria art.
- 2026-11-25 23:41: "Take 1. Rec": shrink the world about 40% and fill it.
- 2026-11-25 17:45: grass, coast and water are "super lame, like no effort. This is a high art game."
- 2026-11-25 17:23: phone feels like a laptop seen through a keyhole; player way too small; world size, navigation and art all need work; compare to successful similar games. (Reconciles with 11-24 "smaller characters": that was desktop. Phone gets its own camera.)
- 2026-11-25 12:52: v0.8 landscape is blurry, glitchy, layers off, seams noticeable; wants game-design skills. 12:54: map out the whole island; needs a studio tool or skill for this.

## v0.9: the whole island, props not plates
Why: v0.8 stitched filmed screens into one picture. Seams, soft fill and objects cut at plate edges are built into that method, so it was replaced.
| Area | v0.9 | Check |
|---|---|---|
| Layout | Island shape, districts and roads traced from the original Xenos Isle map (Drive 1030PAuz2b4j6sENzP6C0AXlWbqa46M4k) at 5 world px per map px: 3750x2500. University NW, Lobby centre, Market E, Pier SW, Palace Gardens SE, Windmill Hill N. Roads routed overland (A* away from shore) | all 20 footprints on land |
| Ground | Vector shapes drawn every frame: sea, shallows, surf line, sand rim, grass, brick roads with curbs, plazas (brick Market, flagstone University, boardwalk Pier). Textures: native Market brick (period 25x10, tiles exactly), grass and sand painted procedurally from the native palette (#51cd40 family), flagstone and deck quilted from native frames; all stored 2x | no seams by construction; crisp at every zoom |
| Buildings | 17 separate sprites (15 cut from the 2x world, train and Glyphs ruin cut fresh from native video and super-resolved), 20 placed instances, contact shadows | atlas review |
| Depth | Sprites drawn back to front by footprint; a person behind a footprint's front edge gets the sprite redrawn over them | filmstrip ring around 10 props, 60 frames, all correct |
| Collision | Footprints padded 7 px; 8 px grid | 240 routes between districts and kiosk doors: all found, 0 samples inside a footprint, max 8.3 ms |
| Kiosks | Each game at its 2013 landmark: Glyphs ruin, Rails train, Empty Handed sign, In Other Words cart, Breaking News stand; Fish Tank (Week 1 mission), Market Pagoda, Fish Shop, Notice Board, Xenos University clock tower | Places and Games lists walk there |
| Gates | contrast SHIP 9.89 (repo 4f7c4ce); 0 emoji; no external hosts; 0 console errors desktop and phone 3x | Playwright |
Pipeline (workspace): /home/claude/isle (layout.py, place.py, plaza.py, props.py, cutnative.py, mktex*.py, mkproc.py), /home/claude/xenos-island/build9.py + engine-v0.9.js. Studio skill proposed: iso-world-builder.

## v0.8: crisp pass + layering + physics (superseded)
| Area | What changed | How it was checked |
|---|---|---|
| Crisp art | Pier and part of University re-composited from native 1056x720 tutorial frames (games clip holds, per-pixel median, scroll-stitched), registered onto the plates by SIFT (scale ~1.05, residual under 1 px), baked-in player masked out. Fish house now whole (roof, door, string lights) | side-by-side crops vs v0.7 |
| Resolution | Whole world super-resolved 4x (Real-ESRGAN anime6B, CPU) and stored at 2x (4800x3040 WebP q82, 867 KB). Drawn from the 2x source, so phones (3x) and retina stay sharp | desktop 2x and phone 3x screenshots |
| Layering | 31 objects, each with a ground footprint and a pixel-exact cutout (GrabCut seeded by the extruded footprint; canopy hint for trees). Player is behind an object when the feet are above the object's front edge at that x; the cutout is then redrawn over the player, clipped to the player's box | scripted test: player placed just behind and just in front of every object, 62 screenshots, all correct |
| Physics | Collision from the same footprints, padded by a 7 px player radius; path grid 8 px (was 12) so lamp posts register; old hand-drawn blockers retired | 56 cross-district routes: all found, 0 samples inside any footprint, 1-12 ms each |
| Debug | `?debug=1` draws footprints (yellow) and front edges (red) and exposes a test hook | dev only |
| Gates | contrast SHIP (worst pair 9.89, repo 4f7c4ce); no emoji; no external hosts; 0 console errors | Playwright |

Pipeline files (workspace): /home/claude/mos (frame extract, holds, composite), /home/claude/sr (super-resolution, patch), /home/claude/lay (objects.py footprints, genmask.py), /home/claude/xenos-island/build8.py, /home/claude/t8 (occlusion, physics, view tests).

## Known gaps (v0.9)
- Sparse: the island has 20 props on a lot of open grass. The Flash rooms were dense. Palace Gardens and Windmill Hill are open land with no buildings yet.
- Prop variety is small (3 copies of one tree). More props need cutting from the remaining native holds (crab-roof shop, octopus dome hut, lamps with string lights, Glyphs garden plants, shell-house Lobby from the trailer).
- Props come from 2013 video upscaled 4x: sharp at normal zoom, slightly soft at the closest phone zoom.

## Next
1. Density pass: cut 15 to 25 more props from native holds; scatter planters, lamps and benches along roads with a placement rule.
2. Missions: fish tank in the Pier; blue-roof building in the Market.
3. Glyphs as the first playable game.

## v0.12: phone-first camera (2026-11-25)
Measured on v0.11 at 390x844: the phone camera showed 540 world px across (scale 0.72) while desktop showed 1100 (scale 1.07). The phone was zoomed OUT relative to desktop. Player about 46 css px tall, 5.5% of screen height. Chrome (header, nav, say bar) took about 20% of the screen.

Benchmark (sources: Stardew Valley wiki mobile controls; TouchArcade and GameIndustry mobile reviews; Stardew sprite spec 16x32 at 4x):
| Measure | Xenos v0.11 phone | Stardew Valley (PC 1080p, 100%) | Xenos v0.12 phone |
| Player height / screen height | 5.5% | about 12% (128 of 1080 px) | about 10% |
| Movement | tap to walk | tap to walk, hold to follow finger, tap NPC to walk and talk | tap, plus hold to follow finger |
| Zoom | fixed | pinch zoom (reviewers single it out; zoom out to tap far, walk there) | fixed phone zoom |
| Screen given to UI | about 20% | small corner HUD | about 14% (header hidden on phone) |

Shipped in v0.12: phone shows 320 world px across (tablet 600; desktop unchanged); header hidden on screens 700 px and under; hold-to-follow-finger on the canvas (re-paths every 140 ms).

Plan, ranked by return:
1. World size: compress walking distances about 40% (Market to every district under 8 s of walking at phone zoom); fill or cut empty grass (W-EMPTY warns at 60% on Windmill Hill). Pocket Camp's answer to a big world on a phone is small dense areas plus a travel map; Xenos keeps one continuous world, so the answer is density, not fades.
2. Art: characters are 2013 video sprites at 2x; at phone zoom they render about 1.2x past source and read soft and thin. Redraw the six characters in house (Figma vector, 4x) with a thicker silhouette and outline so they read at 100 css px.
3. Navigation: tap an NPC or kiosk to walk there and talk (Stardew pattern); a zoom-out button (not pinch, which misfires on touch) for tapping far points; Places stays the voice and keyboard route.
4. Chrome: fold the say bar into a button that opens the keyboard on demand; the world then gets about 92% of the phone screen.

## v0.13: painted ground (2026-11-25)
Reference: the Xenos Isle map (painted turquoise shallows, deep mottled ocean, gold beaches, ink edges) and the native Pier frames (dark teal water with a cell ripple pattern, vivid painted grass, inked plants).
| Layer | v0.12 | v0.13 |
|---|---|---|
| Sea | one flat colour, two strokes | painted depth field (pale glow at the shore to deep blue, ragged reef edge, brush drag); two drifting layers of the Pier cell pattern; three foam rings that roll in one after another; broken surf line; glints |
| Coast | flat sand pattern | wet line at the water to warm dry beach, grain, ripples, shells and pebbles |
| Turf | flat green fill, thin line | raised turf: earth face and soft shadow on front edges, inked lip, darker rim, scattered tufts breaking the edge |
| Grass | flat procedural pattern | sunlit and shaded patches, blade-stroke detail, clumps of tufts, four flower colours, stones (1,022 decals, mirrored, scaled 0.55 to 1.25) |
Method: paint fields at 1 px per 3 world px (smooth by nature) give colour; grayscale 2x detail tiles composited with overlay give crisp texture; edges stay vector, so nothing blurs at phone zoom. Generator: claude/xenos-pipeline/paint.py (writes paint.json, read by build13.py). Calm mode freezes the water.
Still open: deep water shows the cell pattern everywhere (the map's open ocean is smoother); flowers are small at desktop zoom; empty grass remains on Windmill Hill.

## v0.14: smaller island, districts with their own ground (2026-11-25)
| Measure | v0.13 | v0.14 |
|---|---|---|
| World | 3750 x 2500 (5 world px per map px) | 2250 x 1500 (3 per map px), buildings full size |
| Walk from the Market (path px) | University 1012, Lobby 699, Pier 1389, Gardens 837, Windmill 1153 | 863, 596, 1046, 797, 782 (15 to 32% shorter; Gardens 5%) |
| Longest walk | about 7.5 s | about 5.7 s |
| Props | 20 | 27 (Gardens: 3 trees, 2 planters; Windmill Hill: 2 trees) |
| Empty ground (World Eyes, worst view) | 38% desktop, 45% phone | 27% desktop (Gardens), 16% phone; most views 5 to 12% |
A straight 40% shrink collided the University, Lobby and Market (plazas merged, the Market's train landed in the University). Fix: the Market moved into the empty NE lobe and the Gardens onto the south peninsula, which gave back part of the walking gain. A footprint packer (shapely) pulls each building toward its district centre and nudges it to the nearest clear spot on land, 22 px apart.
Still open: University and Windmill Hill share one view (300 px apart; Windmill Hill has no windmill sprite yet); Gardens trees clump; open grass remains on the south peninsula and NE.
Pipeline: claude/xenos-pipeline/ (layout.py, place.py, plaza.py, paint.py).

## v0.15: kiosks that read as their games, clean edges, vector avatars (2026-11-26)
| Item | Change |
|---|---|
| Mail Drop kiosk | In-house: blue collection mailbox with slot, envelope emblem and letters dropping in; behind it a sorting rack with the four Level 1 roles (chef hat, doctor's cross, briefcase, shopping bag); red MAIL DROP sign. East side of the Market. |
| Loteria kiosk | In-house: two oilcloth tables with 4x4 tablas and bean markers, stools, a bean bowl, the caller's easel showing a card in lotería layout (number top left, black frame, picture, name below), papel picado on a line, LOTERÍA sign. SW side of the Market, its own ground. |
| Triangulate | The Glyphs ruin is the Triangulate kiosk; the carved word is replaced by five carved stone triangles; ragged top instead of a straight cut. Pagoda is a building, no kiosk. |
| Trees | In-house painted trees (two variants), smaller, slender trunk, raised canopy; placement keeps them 94 px off roads, 150 px off district centres and out of the 260 px view in front of every kiosk. Anything covering the player draws at 34% opacity. |
| Edges | Every remaining video sprite: alpha hardened, edge colour defringed, 2 px ink outline. Fish house: chopped door and keyhole gap rebuilt as a side wall. Crates: tarp and ground scraps removed. Lamps and bucket replaced or dropped (new in-house lamp). |
| Avatars | Vector, drawn every frame: slim Flash-era proportions, inked, shaded torso and head, face when walking toward the viewer, hair styles (short, long, pony, bob, cap), dresses, two-joint walk cycle. Eight looks (You plus seven Marketplace NPCs). |
Loteria art language (research): 4x4 tablas, beans as markers, a caller (cantor) who reads each card, often with a verse; the iconic Don Clemente images are a brand, so the studio draws its own cards in the layout, never copies theirs.
Pipeline: claude/xenos-pipeline/inhouse-props.html (art, rendered by render-inhouse-props.py), addprops.py (repairs, cleanup, atlas), place.py (remap, tree rules), plaza.py, paint.py.
Still open: news stand, planter and clock tower still carry chopped video edges; Windmill Hill has no landmark.

## v0.16: the real Xenos avatars (2026-11-26)
Source: "Xenos Avatar Concepts" (Google Slides by Filament Games, Drive 1-BWY9X71dMXj7bziYpzJCnIzHKWfRoPJYkscdOF0KNA): 29 painted walking figures, 3/4 view, slim bodies, large heads, cel shading, all outfits in placeholder blue. Cut cleanly (thin label strokes removed by morphological reconstruction); 8 chosen, outfits, hair and skin recoloured per character so the Marketplace crowd reads as different people. Figures with label arrows or white garments (0, 6, 8, 9, 11) skipped.
Walk: the vector limb-swing walk read as comical. Now one painted stride pose; the legs close to a passing pose and reopen twice per 60 px stride, body lifts 1.6 px on the pass. Calm mode stands still.
Pipeline: claude/xenos-pipeline/cutfig.py, avatars.py.

## Next: closing the gap to the 2013 world (reference audit)
| Lead | What it could give | Status |
|---|---|---|
| Triangulate-standalone.zip (Drive 0BzBgIBbOJVsUQ3d3VTFrX0Zjakk, 24.6 MB, folder Xenos Games) | the shipped Flash build: SWF with Filament's vector art, exportable to crisp SVG (JPEXS) | too big for the Drive connector (10 MB); needs the Mac bridge or a local download |
| 34 tutorial clips, native 1056x720 | density map: plants, palms, ferns and lamps at every walkway edge; boardwalks; signage | used for layout and props so far, not yet for vegetation density |
| Xenos Guide Screenshots (2016, Unity) | later 3D era; not the target look | skipped by design |

## v0.17: planter beds from the 2013 plazas (2026-11-26)
Reference: native Lobby frame (tutorial clip): raised stone-walled beds overflowing with ferns, lavender, grasses and small flowers line the plaza edges; string lights on posts; paving edge to edge; buildings tower over avatars.
Shipped: in-house planter beds (two lengths each way, stone courses, dark soil, about 36 plants each) placed on the grass just outside each district's paving along its north-facing edges, so they frame the plaza from behind and never block a view; gaps where roads enter. 8 placed (claude/xenos-pipeline/beds.py).
Also checked this session: the Mac's connected folders hold no Flash (.swf, .fla) files; access to Documents and Desktop was refused by the permission check, so any older LGN files there stay unsearched.
Next: string lights between lamps; a snail-shell Lobby landmark (from the native frames); denser beds once district paving is widened.

## v0.18: 2013 ground and movement (2026-11-26)
Reference: clean Market plate (frame median, ch1 tutorial): the whole district is one cobbled square of iso stones in ochre-tan with pink and sage strays, dark grout, moss in the joints, stains and cracks; soft painted grass; palm sprouts by buildings.
| Layer | Change |
|---|---|
| Paving | Every district plaza and lane merged into one continuous cobbled surface with organic edges (pave.py); seamless 2x cobble tile painted to the sampled palette (cobble.py: 8 stone tones, bevels lit upper left, grout, moss, stains, cracks); mossy broken edge into the grass, soft drop at the rim. Pier boardwalk stays deck. |
| Crowd | NPCs stroll the Market (walks up to 280 px, pauses 1 to 4 s) instead of shuffling in place. |
| Trees | Canopies sway (shear about the trunk line, phase by position). |
| Bay | Sailboats circle on routes checked to be open water; wakes; bobbing. |
| Sky | Gulls circle with ground shadows; large soft cloud shadows drift across the island. Calm mode stills all of it. |
Gates: contrast, comfort, voice, intent, World Fingers SHIP (110 routes), World Eyes SHIP.

## v0.19: no hiding places, cutout walk (2026-11-26)
| Item | Change |
|---|---|
| Hidden ground | hide.py tests every 8 px ground cell behind each prop's front edge: if the prop's sprite alpha covers more than 45% of an avatar-sized box (18 x 74 px) standing there, the cell is not walkable. 7,540 cells blocked; taps there walk to the nearest open spot. Removes most layering faults, because nobody can stand behind a building. |
| Walk | Cutout rig on Filament's painted pose: legs cut just below the hands, pivoted at the hip, swing as pendulums in opposite phase (two steps per 68 px), body lifts on the pass. Skirts and robes swing less (christine 0.35, Mei 0.55, Rosa 0.9). |
Gates: contrast, comfort, voice, intent, World Fingers SHIP (5 kiosks reachable, 110 routes), World Eyes SHIP.

## v0.20: the 2013 skyline (2026-11-27)
Founder took option 5: landmarks, height, sound and density in one pass. sha256 492289fca4dd7187..., 2032635 bytes.

| Gap from 2013 | v0.20 |
|---|---|
| Landmarks | Snail-shell Lobby, University fort, windmill with turning sails, three turbines with turning rotors, palace, stilt huts off the Pier, palms. All in-house art (claude/xenos-pipeline/landmarks.js). |
| Height | Stone retaining walls under every south-facing district edge (7 walls, 2,570 px, 18 px high), coursed and capped; steps where lanes leave. Wall faces are unwalkable. |
| Lamps | Green cast-iron lantern posts after the 2013 Lobby; warm string lights between posts, only where the span is not behind a building (sprite-alpha test). |
| Sound | Synthesized, no files: sea wash, gulls, Market murmur by distance, soft pentatonic music box, footsteps (stone on paving, soft on grass), chime at a kiosk. Starts on first touch. Comfort: "Sound" checkbox. |
| Scale | Desktop camera 1100 to 900 world px across; tablets 600 to 560. Phones unchanged (320). |

Rules added as checks, not prose:
- Tree canopies may not hang over lanes or district centres; trees keep 110 px from landmarks (place.py). This removed the tree fence that sealed Windmill Hill (World Fingers caught it: 20 unreachable pairs).
- No sealed pockets: the engine floods the walk grid from the Market at load and closes ground it cannot reach (19 cells), so no tap strands a player.
- World Eyes W-SEAM now tells thin painted objects (poles, masts: paired edges or one solid side) from pasted-plate seams. Self-test against the founder-rejected v0.8 still HALTs.

Gates: contrast SHIP 10.05, v4 SHIP, comfort pass, voice SHIP, intent clean, World Fingers SHIP x3 (110 routes, 61 objects), World Eyes SHIP. Offline, no emoji.

Still open: 2013 stairs are wide and many-stepped (ours: 3 treads); Market's north lamp row sits behind the pagoda so it carries no lights; back-facing walk; speech bubbles; kiosk hover glow.

## Unlimited-SVG probe (2026-12-08)
Founder asked to use Baidu's Unlimited-SVG (MIT, released 2026-12-01, image to SVG, 3B MoE, about 0.5B active, NVIDIA BF16 GPU only) to raise fidelity. Founder approved sending one sprite (the train, 432x378) to the public Hugging Face demo (baidu-unlimited-svg.hf.space) through a Zapier code action (Drive file to /gradio_api/upload, then /gradio_api/call/generate).
Measured:
- The pipeline works: upload, call and stream all return; the model reads the sprite correctly (its title: a locomotive with a high water tank, front engine and curved rails) and writes structured SVG (named gradients for boiler, brass, green paint, chimney; grouped parts).
- Anonymous calls are capped by duration: a 400-token take finished (154 tokens); a 3,000-token take was refused ("requested GPU duration 236s is larger than the maximum allowed; PRO allows up to 40 min"). Estimated speed about 17 tokens/s.
- A full sprite needs thousands of tokens, so the free anonymous demo cannot finish even one.
Not run: the workspace has no GPU and cannot reach Hugging Face; the founder's Mac was offline and cannot run the CUDA code anyway.
Ways to scale (founder's call): Hugging Face PRO on his account, or a public duplicate of the Space on paid GPU hardware under his account. The Zapier action code_action_googledrivecliapi__drive_image_to_unlimited_svg is in place; point it at the new host.

## v0.21 layout candidate (2026-12-10), awaiting founder approval
Founder: "the world is too compact and there's too much overlap." Built per claude/XENOS-WORLD-BIBLE-2026-12-10.md, blockout first.
- World 2250 x 1500 to 2925 x 1950 (30% larger each way). Districts moved onto the broad land: Palace gardens to the east lobe, Windmill Hill to the north field; the south peninsula is an open Stations field kept for the founder's new stations (fort stands at its edge).
- New placer claude/xenos-pipeline/blockout.py replaces the accreted packer: every building has an authored position on the plan; the solver only nudges it (up to 140 px) off squares, lanes, other footprints and sprite overlaps. Beds may not touch a building face; tree groves fill open fields away from squares and lanes.
- world-layout.py: v0.20 HALT (64% covered, 30 overlaps, every centre occupied) to v0.21 SHIP (44% covered, 0 overlaps, every square open; one WARN: Lobby to Windmill Hill 3.5 s). World Fingers SHIP (33/33 taps, 110 routes); contrast SHIP 10.05, comfort, voice, intent clean.
- Candidate (private artifact): https://claude.ai/artifact/BYJ1tnJUkz92cFsmtVczzs, sha256 33659e41..., 2,118,661 bytes. The live v0.20 artifact is unchanged.
- Gate fix: world-layout.py walk lengths now include the first leg (findPath omits the start point); speed 147 px/s (engine SPEED 115 x 0.8, x1.6 on long paths).
Open for the art pass after approval: planter beds (0 placed; every candidate touched a building face), a denser dressing pass at the squares' edges, Windmill Hill reads close to the Market in its view.
