# EAR TRANSCRIPT — review-rewilder.html

build review-rewilder.html · md5 da6ebd282797b23e1df340d53e09d987 · crawled 2026-12-24T18:31:51+0000 · viewport 400x840

You cannot see the screen. You play with a screen reader and your ears.
You get the accessibility tree (what a screen reader would read), what was announced aloud,
and a plain description of every sound. There are no pictures in this transcript on purpose.

## Cold keyboard walk from load (Tab, Tab, Tab...)

Tab stops: Menu: Rewilder, Lab build -> Sound on -> Start smashing -> (focus on page body) -> Menu: Rewilder, Lab build -> Sound on -> Start smashing -> (focus on page body) -> Menu: Rewilder, Lab build -> Sound on -> Start smashing -> (focus on page body) -> Menu: Rewilder, Lab build -> Sound on -> Start smashing -> (focus on page body) ...
The walk CYCLES every 4 stops from a cold load: only these are reachable by keyboard before any tap.

## State 0  (reached by: cold load)
```
- 'img "Rewilder. A giant beaver in a hazy paper city: a parking garage, an elevated highway, a coal plant, a parking lot, and a concrete dam."'
- heading "Rewilder" [level=1]
- 'button "Menu: Rewilder, Lab build"'
- button "Sound on" [pressed]
- status
- button "Start smashing"
```

## State 1  (reached by: step 0: Menu: Rewilder, Lab build)
```
- 'img "Rewilder. A giant beaver in a hazy paper city: a parking garage, an elevated highway, a coal plant, a parking lot, and a concrete dam."'
- heading "Rewilder" [level=1]
- banner:
  - link "Cabinet":
    - /url: ../arcade.html
  - heading "Rewilder v1.25 LAB" [level=1]
  - 'button "Mode: Dark. Switch to Light."'
  - button "Field guide"
  - text: "Playtest: start at"
  - button "Level 1"
  - button "Level 2"
  - button "Level 3"
  - button "Island"
  - button "Close menu"
- 'button "Menu: Rewilder, Lab build" [expanded]'
- button "Sound on" [pressed]
- status
- button "Start smashing"
```

## State 2  (reached by: step 1: Start smashing)
```
- 'img "Rewilder. A giant beaver in a hazy paper city: a parking garage, an elevated highway, a coal plant, a parking lot, and a concrete dam."'
- banner:
  - link "Cabinet":
    - /url: ../arcade.html
  - heading "Rewilder v1.25 LAB" [level=1]
  - 'button "Mode: Dark. Switch to Light."'
  - button "Field guide"
  - text: "Playtest: start at"
  - button "Level 1"
  - button "Level 2"
  - button "Level 3"
  - button "Island"
  - button "Close menu"
- 'button "Menu: Rewilder, Lab build" [expanded]'
- 'button "Lens: show what each thing does"'
- button "Sound on" [pressed]
- status
```

## Steps: what you pressed, what you heard

- step 0: pressed "Menu: Rewilder, Lab build" -> state 1. Heard: no sound. Announced: nothing announced
- step 1: pressed "Start smashing" -> state 2. Heard: 11 short sound(s). Announced: nothing announced
- step 2: pressed "Lens: show what each thing does" -> state 2. Heard: 4 short sound(s). Announced: nothing announced
- step 3: pressed "Menu: Rewilder, Lab build" -> state 2. Heard: 5 short sound(s). Announced: nothing announced
- step 4: pressed "Lens: show what each thing does" -> state 2. Heard: 10 short sound(s). Announced: nothing announced
- step 5: pressed "Menu: Rewilder, Lab build" -> state 2. Heard: 9 short sound(s). Announced: nothing announced
- step 6: pressed "Lens: show what each thing does" -> state 2. Heard: 6 short sound(s). Announced: nothing announced
- step 7: pressed "Menu: Rewilder, Lab build" -> state 2. Heard: 12 short sound(s). Announced: nothing announced

## Studio Ears Layer 1 verdict on this build
VERDICT HALT
- HALT E2 MUTE WORKS  pressing "Sound on" left the speaker at -35.1 dBFS (floor -70). [CITED] WCAG 2.2 SC 1.4.2.
- WARN E2 MUTE RESTORE  second press gave -32.6 dBFS against -20.5 before muting.
- WARN E4 SOUND ALONE  step 2 "Lens: show what each thing does": sound, no visible change, no announcement. [CITED] XAG 104.
- WARN E4 SOUND ALONE  step 3 "Menu: Rewilder, Lab build": sound, no visible change, no announcement. [CITED] XAG 104.
- WARN E4 SOUND ALONE  step 4 "Lens: show what each thing does": sound, no visible change, no announcement. [CITED] XAG 104.
- WARN E4 SOUND ALONE  step 5 "Menu: Rewilder, Lab build": sound, no visible change, no announcement. [CITED] XAG 104.
- WARN E4 SOUND ALONE  step 6 "Lens: show what each thing does": sound, no visible change, no announcement. [CITED] XAG 104.
- WARN E4 SOUND ALONE  step 7 "Menu: Rewilder, Lab build": sound, no visible change, no announcement. [CITED] XAG 104.
- WARN E5 SIGHT ALONE  1 of 2 state changes carry no sound, vibration or announcement: step 0 "Menu: Rewilder, Lab build". [CITED] XAG 103.