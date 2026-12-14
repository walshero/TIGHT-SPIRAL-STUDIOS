#!/usr/bin/env python3
"""Rank a folder of senses bundles (reports/senses/<stem>/run.log) into one table.
Usage: senses-summary.py <bundles-dir>   (added 2026-12-14 for the CI senses run)
Counts HALT lines per sense, so the games with the most blocking findings come first.
Arithmetic only: it judges nothing the senses did not already print."""
import sys, pathlib, re
root = pathlib.Path(sys.argv[1])
rows = []
for log in sorted(root.glob('*/run.log')):
    sense, counts, verdict, first = '?', {}, '?', {}
    for line in log.read_text(errors='replace').splitlines():
        m = re.match(r'^-- (\w[\w ]*)', line)
        if m: sense = m.group(1).strip(); continue
        if line.startswith('== SENSES:'): verdict = line.split()[2]
        t = line.strip()
        if re.match(r'^HALT (\.?/|\u2014)', t): continue   # section headers, not findings
        if t.startswith('HALT ') or t.startswith('HALT\t') or re.match(r'^(CONTRAST|CLIP\w*|NONTEXT|OBSCURED|EMOJI|ESCAPED_TEXT|FOCUS|IMAGE_FLOOR|OFFLINE|OPENING_WALL|STOP_SEPARATION|TOKEN_ROLE|TOUCH_TARGET)\b', t):
            counts[sense] = counts.get(sense, 0) + 1
            first.setdefault(sense, t[:110])
    rows.append((sum(counts.values()), log.parent.name, verdict, counts, first))
rows.sort(key=lambda r: (-r[0], r[1]))
print("# Studio Senses: play-lane run\n")
print(f"{len(rows)} builds. {sum(1 for r in rows if r[2]=='PASS')} pass all senses.\n")
print("| Build | Verdict | Blocking findings | By sense |")
print("|---|---|---|---|")
for n, stem, v, c, _ in rows:
    print(f"| {stem} | {v} | {n} | {', '.join(f'{k} {x}' for k, x in sorted(c.items())) or 'none'} |")
print("\n## First blocking line per sense\n")
for n, stem, v, c, f in rows:
    if f:
        print(f"### {stem}")
        for k, t in f.items(): print(f"- **{k}:** {t}")
        print()
