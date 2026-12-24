# Literature Web: the data

Open the CSV files in Google Sheets, Excel or Numbers. Save as CSV, then run `python3 webs/build.py literature` from the repo root.

## Add a book

One new row in `works.csv`:

- **title, author, year** as they should read on screen. `sort_year` is a plain number (negative for BCE).
- **about**: one plain sentence, our own words. No quotations from books still in copyright.
- **listed_in**: codes for the published lists the book is on (they are spelled out in `web.json` under `lists`).
- **theme_1 and why_1**, up to five pairs, strongest first. The theme must match a name in `themes.csv`. The reason is a short phrase that makes sense to someone who has not read the book and does not spoil it.
- **unsure_themes**: any of its themes you are not certain of, separated by semicolons. These draw as a dashed string and say "Looser link".

A prize goes in `prizes.csv` with the page it was checked on. A Nobel row has no title, because it goes to the writer.

## The build refuses

A theme name that does not exist, a theme with no reason, fewer than three themes, a book listed twice, a prize for a book that is not here, a theme with fewer than three books, a theme on more than 15 percent of the books, or any book that cannot be reached.

## How the books were chosen (2026-12-24)

1. Winners of the Pulitzer (fiction, drama, poetry), Booker, International Booker, National Book Award and Women's Prize, chosen from the full winner lists.
2. Books by writers who received the Nobel.
3. Prizes lean recent and English, so the rest come from published lists that range wider: Bokklubben World Library, Africa's 100 Best Books, BBC's 100 Stories That Shaped the World, Le Monde's 100 Books of the Century, the Library of Congress Books That Shaped America, The Atlantic's Great American Novels, The New York Times 100 Best Books of the 21st Century, a list of 101 plays, and The Greatest Books rankings for Asia, Africa and Latin America.
4. Twelve well-taught books on none of those lists, checked one at a time: Life Is a Dream, The Waste Land, The Lottery and Other Stories, Voss, Death of a Naturalist, Invisible Cities, The Unbearable Lightness of Being, The House on Mango Street, The New York Trilogy, The Joy Luck Club, The Things They Carried, The Book Thief.

## What was checked

- Every prize row against the prize body's own list or Wikipedia's list of winners (`checked_at` in `prizes.csv`).
- 289 publication years against the lists above (`checks/years.txt`). The other recent winners were checked against the prize year.
- Dates that sources argue about say so in the year column.

## What is a judgment

The themes, the reasons and the one-sentence descriptions were written by Claude from general knowledge of the books, not from a source for each one. They are for Matt to edit. The 55 least certain are marked in `unsure_themes`.
