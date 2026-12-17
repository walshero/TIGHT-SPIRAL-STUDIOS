# EAR TRANSCRIPT — xenos-loteria.html

build xenos-loteria.html · md5 62f9e4fd47d80d0df7f6149f6877181e · crawled 2026-12-17T23:11:31+0000 · viewport 400x840

You cannot see the screen. You play with a screen reader and your ears.
You get the accessibility tree (what a screen reader would read), what was announced aloud,
and a plain description of every sound. There are no pictures in this transcript on purpose.

## Cold keyboard walk from load (Tab, Tab, Tab...)

Tab stops: Sound on -> Sit down and play -> Table settings -> How to play -> Mulberry Symbols -> (focus on page body) -> Sound on -> Sit down and play -> Table settings -> How to play -> Mulberry Symbols -> (focus on page body) -> Sound on -> Sit down and play -> Table settings -> How to play ...
The walk CYCLES every 6 stops from a cold load: only these are reachable by keyboard before any tap.

## State 0  (reached by: cold load)
```
- banner:
  - text: LOTERÍA Chips 0 Your X 0/8
  - button "Sound on" [pressed]
- main:
  - heading "Listen, find it, mark it" [level=2]
  - paragraph: Hear the clues, tap the picture on your board, and fill the orange X first.
  - button "Sit down and play"
  - group: Table settings
  - group: How to play
  - paragraph:
    - text: "Pictures:"
    - link "Mulberry Symbols":
      - /url: https://mulberrysymbols.org/
    - text: "by Steve Lee, CC BY-SA 4.0 (canoe, chef, duck, taxi, horse, cafe, bicycle, farmer, pilot, tractor, airplane). Bridge, monkey, fisherman, plumber and skateboarder drawn by Tight Spiral Studios. Game design: Xenos Loteria, Tight Spiral Studios, 2013."
- status
```

## State 1  (reached by: step 0: Sit down and play)
```
- banner:
  - text: LOTERÍA Chips 0 Your X 0/8
  - button "Sound on" [pressed]
- main:
  - region "Loteria table":
    - heading "The Caller" [level=2]
    - text: Clue 1 of 4. 60 seconds left
    - list "Clues":
      - listitem:
        - button "Clue 1. You can find this near water.": 1 You can find this near water.
      - listitem:
        - button "Clue 2, not yet" [disabled]: 2 Coming up.
      - listitem:
        - button "Clue 3, not yet" [disabled]: 3 Coming up.
      - listitem:
        - button "Clue 4, not yet" [disabled]: 4 The giveaway clue comes last.
    - text: Guess now for 4 chips
    - button "Hear again (R)"
    - button "Next clue (N)"
    - heading "Your card" [level=2]
    - paragraph: No card. Get a picture right to earn one.
    - grid "Your board. The orange squares make the X.":
      - 'gridcell "Row 1, column 1: duck, on the X"': duck
      - 'gridcell "Row 1, column 2: horse"': horse
      - 'gridcell "Row 1, column 3: airplane"': airplane
      - 'gridcell "Row 1, column 4: bridge, on the X"': bridge
      - 'gridcell "Row 2, column 1: fisherman"': fisherman
      - 'gridcell "Row 2, column 2: canoe, on the X"': canoe
      - 'gridcell "Row 2, column 3: bicycle, on the X"': bicycle
      - 'gridcell "Row 2, column 4: chef"': chef
      - 'gridcell "Row 3, column 1: farmer"': farmer
      - 'gridcell "Row 3, column 2: monkey, on the X"': monkey
      - 'gridcell "Row 3, column 3: taxi cab, on the X"': taxi cab
      - 'gridcell "Row 3, column 4: plumber"': plumber
      - 'gridcell "Row 4, column 1: skateboarder, on the X"': skateboarder
      - 'gridcell "Row 4, column 2: cafe"': cafe
      - 'gridcell "Row 4, column 3: pilot"': pilot
      - 'gridcell "Row 4, column 4: tractor, on the X"': tractor
    - paragraph: Orange squares make the X. A bean means you have that picture.
    - heading "At the table" [level=2]
    - text: Ana 0 of 8 on the X · 0 chips No card Kofi 0 of 8 on the X · 0 chips No card Mei 0 of 8 on the X · 0 chips No card
  - paragraph:
    - text: "Pictures:"
    - link "Mulberry Symbols":
      - /url: https://mulberrysymbols.org/
    - text: "by Steve Lee, CC BY-SA 4.0 (canoe, chef, duck, taxi, horse, cafe, b
```

## State 2  (reached by: step 3: Next clue (N))
```
- banner:
  - text: LOTERÍA Chips 0 Your X 0/8
  - button "Sound on" [pressed]
- main:
  - region "Loteria table":
    - heading "The Caller" [level=2]
    - text: Clue 2 of 4. 58 seconds left
    - list "Clues":
      - listitem:
        - button "Clue 1. You can find this near water.": 1 You can find this near water.
      - listitem:
        - button "Clue 2. This one uses tools.": 2 This one uses tools.
      - listitem:
        - button "Clue 3, not yet" [disabled]: 3 Coming up.
      - listitem:
        - button "Clue 4, not yet" [disabled]: 4 The giveaway clue comes last.
    - text: Guess now for 3 chips
    - button "Hear again (R)"
    - button "Next clue (N)"
    - heading "Your card" [level=2]
    - paragraph: No card. Get a picture right to earn one.
    - grid "Your board. The orange squares make the X.":
      - 'gridcell "Row 1, column 1: duck, on the X"': duck
      - 'gridcell "Row 1, column 2: horse"': horse
      - 'gridcell "Row 1, column 3: airplane"': airplane
      - 'gridcell "Row 1, column 4: bridge, on the X"': bridge
      - 'gridcell "Row 2, column 1: fisherman"': fisherman
      - 'gridcell "Row 2, column 2: canoe, on the X"': canoe
      - 'gridcell "Row 2, column 3: bicycle, on the X"': bicycle
      - 'gridcell "Row 2, column 4: chef"': chef
      - 'gridcell "Row 3, column 1: farmer"': farmer
      - 'gridcell "Row 3, column 2: monkey, on the X"': monkey
      - 'gridcell "Row 3, column 3: taxi cab, on the X"': taxi cab
      - 'gridcell "Row 3, column 4: plumber"': plumber
      - 'gridcell "Row 4, column 1: skateboarder, on the X"': skateboarder
      - 'gridcell "Row 4, column 2: cafe"': cafe
      - 'gridcell "Row 4, column 3: pilot"': pilot
      - 'gridcell "Row 4, column 4: tractor, on the X"': tractor
    - paragraph: Orange squares make the X. A bean means you have that picture.
    - heading "At the table" [level=2]
    - text: Ana 0 of 8 on the X · 0 chips No card Kofi 0 of 8 on the X · 0 chips No card Mei 0 of 8 on the X · 0 chips No card
  - paragraph:
    - text: "Pictures:"
    - link "Mulberry Symbols":
      - /url: https://mulberrysymbols.org/
    - text: "by Steve Lee, CC BY-SA 4.0 (canoe, chef, duck, taxi, ho
```

## State 3  (reached by: step 4: Clue 2. This one uses tools.)
```
- banner:
  - text: LOTERÍA Chips 0 Your X 0/8
  - button "Sound on" [pressed]
- main:
  - region "Loteria table":
    - heading "The Caller" [level=2]
    - text: Clue 4 of 4. 56 seconds left
    - list "Clues":
      - listitem:
        - button "Clue 1. You can find this near water.": 1 You can find this near water.
      - listitem:
        - button "Clue 2. This one uses tools.": 2 This one uses tools.
      - listitem:
        - button "Clue 3. When you are hungry, this one can help.": 3 When you are hungry, this one can help.
      - listitem:
        - button "Clue 4. This person casts a line into the water and waits for a bite.": 4 This person casts a line into the water and waits for a bite.
    - text: Guess now for 1 chip
    - button "Hear again (R)"
    - button "Next clue (N)" [disabled]
    - heading "Your card" [level=2]
    - paragraph: No card. Get a picture right to earn one.
    - grid "Your board. The orange squares make the X.":
      - 'gridcell "Row 1, column 1: duck, on the X"': duck
      - 'gridcell "Row 1, column 2: horse"': horse
      - 'gridcell "Row 1, column 3: airplane"': airplane
      - 'gridcell "Row 1, column 4: bridge, on the X"': bridge
      - 'gridcell "Row 2, column 1: fisherman"': fisherman
      - 'gridcell "Row 2, column 2: canoe, on the X"': canoe
      - 'gridcell "Row 2, column 3: bicycle, on the X"': bicycle
      - 'gridcell "Row 2, column 4: chef"': chef
      - 'gridcell "Row 3, column 1: farmer"': farmer
      - 'gridcell "Row 3, column 2: monkey, on the X"': monkey
      - 'gridcell "Row 3, column 3: taxi cab, on the X"': taxi cab
      - 'gridcell "Row 3, column 4: plumber"': plumber
      - 'gridcell "Row 4, column 1: skateboarder, on the X"': skateboarder
      - 'gridcell "Row 4, column 2: cafe"': cafe
      - 'gridcell "Row 4, column 3: pilot"': pilot
      - 'gridcell "Row 4, column 4: tractor, on the X"': tractor
    - paragraph: Orange squares make the X. A bean means you have that picture.
    - heading "At the table" [level=2]
    - text: Ana 0 of 8 on the X · 0 chips No card Kofi 0 of 8 on the X · 0 chips No card Mei 0 of 8 on the X · 0 chips No card
  - paragraph:
    - text: "Pictures:"
    - l
```

## State 4  (reached by: step 7: Row 1, column 1: duck, on the X)
```
- banner:
  - text: LOTERÍA Chips 0 Your X 0/8
  - button "Sound on" [pressed]
- main:
  - region "Loteria table":
    - heading "The Caller" [level=2]
    - text: Clue 1 of 4. 54 seconds left Picture 2 this turn
    - list "Clues":
      - listitem:
        - button "Clue 1. It walks around on two legs.": 1 It walks around on two legs.
      - listitem:
        - button "Clue 2, not yet" [disabled]: 2 Coming up.
      - listitem:
        - button "Clue 3, not yet" [disabled]: 3 Coming up.
      - listitem:
        - button "Clue 4, not yet" [disabled]: 4 The giveaway clue comes last.
    - text: Guess now for 4 chips
    - button "Hear again (R)"
    - button "Next clue (N)"
    - heading "Your card" [level=2]
    - paragraph: No card. Get a picture right to earn one.
    - grid "Your board. The orange squares make the X.":
      - 'gridcell "Row 1, column 1: duck, on the X"': duck
      - 'gridcell "Row 1, column 2: horse"': horse
      - 'gridcell "Row 1, column 3: airplane"': airplane
      - 'gridcell "Row 1, column 4: bridge, on the X"': bridge
      - 'gridcell "Row 2, column 1: fisherman"': fisherman
      - 'gridcell "Row 2, column 2: canoe, on the X"': canoe
      - 'gridcell "Row 2, column 3: bicycle, on the X"': bicycle
      - 'gridcell "Row 2, column 4: chef"': chef
      - 'gridcell "Row 3, column 1: farmer"': farmer
      - 'gridcell "Row 3, column 2: monkey, on the X"': monkey
      - 'gridcell "Row 3, column 3: taxi cab, on the X"': taxi cab
      - 'gridcell "Row 3, column 4: plumber"': plumber
      - 'gridcell "Row 4, column 1: skateboarder, on the X"': skateboarder
      - 'gridcell "Row 4, column 2: cafe"': cafe
      - 'gridcell "Row 4, column 3: pilot"': pilot
      - 'gridcell "Row 4, column 4: tractor, on the X"': tractor
    - paragraph: Orange squares make the X. A bean means you have that picture.
    - heading "At the table" [level=2]
    - text: Ana 0 of 8 on the X · 0 chips No card Kofi 0 of 8 on the X · 0 chips No card Mei 0 of 8 on the X · 0 chips No card
  - paragraph:
    - text: "Pictures:"
    - link "Mulberry Symbols":
      - /url: https://mulberrysymbols.org/
    - text: "by Steve Lee, CC BY-SA 4.0 (canoe, chef, duck, ta
```

## State 5  (reached by: step 19: Row 4, column 1: skateboarder, on the X)
```
- banner:
  - text: LOTERÍA Chips 4 Your X 1/8
  - button "Sound on" [pressed]
- main:
  - region "Loteria table":
    - heading "The Caller" [level=2]
    - text: Clue 1 of 4. 48 seconds left Picture 13 this turn
    - list "Clues":
      - listitem:
        - button "Clue 1. My friend says this one can get up off the ground.": 1 My friend says this one can get up off the ground.
      - listitem:
        - button "Clue 2, not yet" [disabled]: 2 Coming up.
      - listitem:
        - button "Clue 3, not yet" [disabled]: 3 Coming up.
      - listitem:
        - button "Clue 4, not yet" [disabled]: 4 The giveaway clue comes last.
    - text: Guess now for 4 chips
    - button "Hear again (R)"
    - button "Next clue (N)"
    - heading "Your card" [level=2]
    - text: "Wipe Out: Random Take a random bean off another player's board."
    - button "Use card (C)"
    - grid "Your board. The orange squares make the X.":
      - 'gridcell "Row 1, column 1: duck, on the X"': duck
      - 'gridcell "Row 1, column 2: horse"': horse
      - 'gridcell "Row 1, column 3: airplane"': airplane
      - 'gridcell "Row 1, column 4: bridge, on the X"': bridge
      - 'gridcell "Row 2, column 1: fisherman"': fisherman
      - 'gridcell "Row 2, column 2: canoe, on the X"': canoe
      - 'gridcell "Row 2, column 3: bicycle, on the X"': bicycle
      - 'gridcell "Row 2, column 4: chef"': chef
      - 'gridcell "Row 3, column 1: farmer"': farmer
      - 'gridcell "Row 3, column 2: monkey, on the X"': monkey
      - 'gridcell "Row 3, column 3: taxi cab, on the X"': taxi cab
      - 'gridcell "Row 3, column 4: plumber"': plumber
      - 'gridcell "Row 4, column 1: skateboarder, on the X, bean placed"': skateboarder
      - 'gridcell "Row 4, column 2: cafe"': cafe
      - 'gridcell "Row 4, column 3: pilot"': pilot
      - 'gridcell "Row 4, column 4: tractor, on the X"': tractor
    - paragraph: Orange squares make the X. A bean means you have that picture.
    - heading "At the table" [level=2]
    - text: Ana 0 of 8 on the X · 0 chips No card Kofi 0 of 8 on the X · 0 chips No card Mei 0 of 8 on the X · 0 chips No card
  - paragraph:
    - text: "Pictures:"
    - link "Mulberry Symbols":

```

## State 6  (reached by: step 26: Clue 1. My friend says this one can get up off the ground.)
```
- banner:
  - text: LOTERÍA Chips 4 Your X 1/8
  - button "Sound on" [pressed]
- main:
  - region "Loteria table":
    - heading "The Caller" [level=2]
    - text: Clue 1 of 4. 48 seconds left Picture 13 this turn
    - list "Clues":
      - listitem:
        - button "Clue 1. My friend says this one can get up off the ground.": 1 My friend says this one can get up off the ground.
      - listitem:
        - button "Clue 2, not yet" [disabled]: 2 Coming up.
      - listitem:
        - button "Clue 3, not yet" [disabled]: 3 Coming up.
      - listitem:
        - button "Clue 4, not yet" [disabled]: 4 The giveaway clue comes last.
    - text: Guess now for 4 chips
    - button "Hear again (R)"
    - button "Next clue (N)"
    - heading "Your card" [level=2]
    - text: "Wipe Out: Random Take a random bean off another player's board."
    - button "Use card (C)"
    - grid "Your board. The orange squares make the X.":
      - 'gridcell "Row 1, column 1: duck, on the X"': duck
      - 'gridcell "Row 1, column 2: horse"': horse
      - 'gridcell "Row 1, column 3: airplane"': airplane
      - 'gridcell "Row 1, column 4: bridge, on the X"': bridge
      - 'gridcell "Row 2, column 1: fisherman"': fisherman
      - 'gridcell "Row 2, column 2: canoe, on the X"': canoe
      - 'gridcell "Row 2, column 3: bicycle, on the X"': bicycle
      - 'gridcell "Row 2, column 4: chef"': chef
      - 'gridcell "Row 3, column 1: farmer"': farmer
      - 'gridcell "Row 3, column 2: monkey, on the X"': monkey
      - 'gridcell "Row 3, column 3: taxi cab, on the X"': taxi cab
      - 'gridcell "Row 3, column 4: plumber"': plumber
      - 'gridcell "Row 4, column 1: skateboarder, on the X, bean placed"': skateboarder
      - 'gridcell "Row 4, column 2: cafe"': cafe
      - 'gridcell "Row 4, column 3: pilot"': pilot
      - 'gridcell "Row 4, column 4: tractor, on the X"': tractor
    - paragraph: Orange squares make the X. A bean means you have that picture.
    - heading "At the table" [level=2]
    - text: Ana 0 of 8 on the X · 0 chips No card Kofi 0 of 8 on the X · 0 chips No card Mei 0 of 8 on the X · 0 chips No card
  - paragraph:
    - text: "Pictures:"
    - link "Mulberry Symbols":

```

## Steps: what you pressed, what you heard

- step 0: pressed "Sit down and play" -> state 1. Heard: no sound. Announced: nothing announced
- step 1: pressed "Clue 1. You can find this near water." -> state 1. Heard: no sound. Announced: nothing announced
- step 2: pressed "Hear again (R)" -> state 1. Heard: no sound. Announced: nothing announced
- step 3: pressed "Next clue (N)" -> state 2. Heard: 1 short sound(s). Announced: nothing announced
- step 4: pressed "Clue 2. This one uses tools." -> state 3. Heard: no sound. Announced: nothing announced
- step 5: pressed "Clue 3. When you are hungry, this one can help." -> state 3. Heard: no sound. Announced: nothing announced
- step 6: pressed "Clue 4. This person casts a line into the water and waits fo" -> state 3. Heard: no sound. Announced: nothing announced
- step 7: pressed "Row 1, column 1: duck, on the X" -> state 4. Heard: 1 short sound(s). Announced: Not that one. Here are clues for a different picture. | Not that one. Here are clues for a different picture.
- step 8: pressed "Row 1, column 2: horse" -> state 4. Heard: 1 short sound(s). Announced: nothing announced
- step 9: pressed "Row 1, column 3: airplane" -> state 4. Heard: 1 short sound(s). Announced: nothing announced
- step 10: pressed "Row 1, column 4: bridge, on the X" -> state 4. Heard: 1 short sound(s). Announced: nothing announced
- step 11: pressed "Row 2, column 1: fisherman" -> state 4. Heard: 1 short sound(s). Announced: nothing announced
- step 12: pressed "Row 2, column 2: canoe, on the X" -> state 4. Heard: 1 short sound(s). Announced: nothing announced
- step 13: pressed "Row 2, column 3: bicycle, on the X" -> state 4. Heard: 1 short sound(s). Announced: nothing announced
- step 14: pressed "Row 2, column 4: chef" -> state 4. Heard: 1 short sound(s). Announced: nothing announced
- step 15: pressed "Row 3, column 1: farmer" -> state 4. Heard: 1 short sound(s). Announced: nothing announced
- step 16: pressed "Row 3, column 2: monkey, on the X" -> state 4. Heard: 1 short sound(s). Announced: nothing announced
- step 17: pressed "Row 3, column 3: taxi cab, on the X" -> state 4. Heard: 1 short sound(s). Announced: nothing announced
- step 18: pressed "Row 3, column 4: plumber" -> state 4. Heard: 1 short sound(s). Announced: nothing announced
- step 19: pressed "Row 4, column 1: skateboarder, on the X" -> state 5. Heard: 3 short sound(s). Announced: nothing announced
- step 20: pressed "Use card (C)" -> state 5. Heard: no sound. Announced: nothing announced
- step 21: pressed "Next picture" -> state 5. Heard: no sound. Announced: nothing announced
- step 22: pressed "Row 4, column 1: skateboarder, on the X, bean placed" -> state 5. Heard: no sound. Announced: nothing announced
- step 23: pressed "Row 4, column 2: cafe" -> state 5. Heard: no sound. Announced: nothing announced
- step 24: pressed "Row 4, column 3: pilot" -> state 5. Heard: no sound. Announced: nothing announced
- step 25: pressed "Row 4, column 4: tractor, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 26: pressed "Clue 1. My friend says this one can get up off the ground." -> state 6. Heard: no sound. Announced: nothing announced
- step 27: pressed "Next clue (N)" -> state 6. Heard: no sound. Announced: nothing announced
- step 28: pressed "Row 1, column 1: duck, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 29: pressed "Row 1, column 2: horse" -> state 5. Heard: no sound. Announced: nothing announced
- step 30: pressed "Row 1, column 3: airplane" -> state 5. Heard: no sound. Announced: nothing announced
- step 31: pressed "Row 1, column 4: bridge, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 32: pressed "Row 2, column 1: fisherman" -> state 5. Heard: no sound. Announced: nothing announced
- step 33: pressed "Row 2, column 2: canoe, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 34: pressed "Row 2, column 3: bicycle, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 35: pressed "Row 2, column 4: chef" -> state 5. Heard: no sound. Announced: nothing announced
- step 36: pressed "Row 3, column 1: farmer" -> state 5. Heard: no sound. Announced: nothing announced
- step 37: pressed "Row 3, column 2: monkey, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 38: pressed "Row 3, column 3: taxi cab, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 39: pressed "Row 3, column 4: plumber" -> state 5. Heard: no sound. Announced: nothing announced
- step 40: pressed "Hear again (R)" -> state 5. Heard: no sound. Announced: nothing announced
- step 41: pressed "Use card (C)" -> state 5. Heard: no sound. Announced: nothing announced
- step 42: pressed "Row 4, column 1: skateboarder, on the X, bean placed" -> state 5. Heard: no sound. Announced: nothing announced
- step 43: pressed "Row 4, column 2: cafe" -> state 5. Heard: no sound. Announced: nothing announced
- step 44: pressed "Row 4, column 3: pilot" -> state 5. Heard: no sound. Announced: nothing announced
- step 45: pressed "Row 4, column 4: tractor, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 46: pressed "Next picture" -> state 5. Heard: no sound. Announced: nothing announced
- step 47: pressed "Clue 1. My friend says this one can get up off the ground." -> state 6. Heard: no sound. Announced: nothing announced
- step 48: pressed "Next clue (N)" -> state 6. Heard: no sound. Announced: nothing announced
- step 49: pressed "Row 1, column 1: duck, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 50: pressed "Row 1, column 2: horse" -> state 5. Heard: no sound. Announced: nothing announced
- step 51: pressed "Row 1, column 3: airplane" -> state 5. Heard: no sound. Announced: nothing announced
- step 52: pressed "Row 1, column 4: bridge, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 53: pressed "Row 2, column 1: fisherman" -> state 5. Heard: no sound. Announced: nothing announced
- step 54: pressed "Row 2, column 2: canoe, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 55: pressed "Row 2, column 3: bicycle, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 56: pressed "Row 2, column 4: chef" -> state 5. Heard: no sound. Announced: nothing announced
- step 57: pressed "Row 3, column 1: farmer" -> state 5. Heard: no sound. Announced: nothing announced
- step 58: pressed "Row 3, column 2: monkey, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 59: pressed "Row 3, column 3: taxi cab, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 60: pressed "Row 3, column 4: plumber" -> state 5. Heard: no sound. Announced: nothing announced
- step 61: pressed "Hear again (R)" -> state 5. Heard: no sound. Announced: nothing announced
- step 62: pressed "Use card (C)" -> state 5. Heard: no sound. Announced: nothing announced
- step 63: pressed "Row 4, column 1: skateboarder, on the X, bean placed" -> state 5. Heard: no sound. Announced: nothing announced
- step 64: pressed "Row 4, column 2: cafe" -> state 5. Heard: no sound. Announced: nothing announced
- step 65: pressed "Row 4, column 3: pilot" -> state 5. Heard: no sound. Announced: nothing announced
- step 66: pressed "Row 4, column 4: tractor, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 67: pressed "Next picture" -> state 5. Heard: no sound. Announced: nothing announced
- step 68: pressed "Clue 1. My friend says this one can get up off the ground." -> state 6. Heard: no sound. Announced: nothing announced
- step 69: pressed "Next clue (N)" -> state 6. Heard: no sound. Announced: nothing announced
- step 70: pressed "Row 1, column 1: duck, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 71: pressed "Row 1, column 2: horse" -> state 5. Heard: no sound. Announced: nothing announced
- step 72: pressed "Row 1, column 3: airplane" -> state 5. Heard: no sound. Announced: nothing announced
- step 73: pressed "Row 1, column 4: bridge, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 74: pressed "Row 2, column 1: fisherman" -> state 5. Heard: no sound. Announced: nothing announced
- step 75: pressed "Row 2, column 2: canoe, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 76: pressed "Row 2, column 3: bicycle, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 77: pressed "Row 2, column 4: chef" -> state 5. Heard: no sound. Announced: nothing announced
- step 78: pressed "Row 3, column 1: farmer" -> state 5. Heard: no sound. Announced: nothing announced
- step 79: pressed "Row 3, column 2: monkey, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 80: pressed "Row 3, column 3: taxi cab, on the X" -> state 5. Heard: no sound. Announced: nothing announced
- step 81: pressed "Row 3, column 4: plumber" -> state 5. Heard: no sound. Announced: nothing announced

## Studio Ears Layer 1 verdict on this build
VERDICT PASS
- WARN E2 MUTE RESTORE UNTESTED  "Next clue (N)" was used up before the last press, so turning sound back on could not be heard.
- WARN E5 SIGHT ALONE  3 of 6 state changes carry no sound, vibration or announcement: step 0 "Sit down and play"; step 4 "Clue 2. This one uses tools."; step 26 "Clue 1. My friend says this ". [CITED] XAG 103.