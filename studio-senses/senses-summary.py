#!/usr/bin/env python3
"""Rank a folder of senses bundles (reports/senses/<stem>/run.log) into one table.
Usage: senses-summary.py <bundles-dir> [--previous <last-published-reports-dir>]
(added 2026-12-14 for the CI senses run)
Counts HALT lines per sense, so the games with the most blocking findings come first.
Arithmetic only: it judges nothing the senses did not already print.

2026-12-23: a Safari warnings column (WARN lines from safari-probe.py).

2026-12-17 (research pass): two more columns.
  Access warnings  WARN lines from access-probe.py (reduced motion, drag-only, reflow).
  Coverage         screens the crawl reached / screens the build has, and the change since
                   the last published run (--previous). A drop is flagged: a crawl that
                   reaches less of a game than it did last build is either a broken path or a
                   bot that got shallower, and either one hides findings. Coverage memory
                   across runs follows Gordillo et al. 2021 (EA SEED,
                   https://ar5iv.labs.arxiv.org/html/2103.13798) and TITAN (Wang et al. 2025,
                   https://arxiv.org/html/2509.22170v1)."""
import sys, pathlib, re, json

def coverage(d):
    m = d / 'manifest.json'
    if not m.is_file(): return None
    try: j = json.loads(m.read_text())
    except Exception: return None
    tot = j.get('screens_total', []) or []
    seen = [x for x in j.get('screens_seen', []) if x in tot]
    return (len(seen), len(tot), set(seen)) if tot else None

a = sys.argv[1:]
root = pathlib.Path(a[0])
prev = pathlib.Path(a[a.index('--previous') + 1]) if '--previous' in a else None
rows, drops = [], []
for log in sorted(root.glob('*/run.log')):
    sense, counts, verdict, first, warns, swarns = '?', {}, '?', {}, 0, 0
    for line in log.read_text(errors='replace').splitlines():
        m = re.match(r'^-- (\w[\w ]*)', line)
        if m: sense = m.group(1).strip(); continue
        if line.startswith('== SENSES:'): verdict = line.split()[2]
        t = line.strip()
        if sense == 'access' and t.startswith('WARN '): warns += 1
        if sense == 'safari' and t.startswith('WARN '): swarns += 1
        if re.match(r'^HALT (\.?/|\u2014)', t): continue   # section headers, not findings
        if t.startswith('HALT ') or t.startswith('HALT\t') or re.match(r'^(CONTRAST|CLIP\w*|NONTEXT|OBSCURED|EMOJI|ESCAPED_TEXT|FOCUS|IMAGE_FLOOR|OFFLINE|OPENING_WALL|STOP_SEPARATION|TOKEN_ROLE|TOUCH_TARGET)\b', t):
            counts[sense] = counts.get(sense, 0) + 1
            first.setdefault(sense, t[:110])
    stem = log.parent.name
    cov, cell = coverage(log.parent), 'not judged'
    if cov:
        cell = f'{cov[0]}/{cov[1]}'
        old = coverage(prev / stem) if prev else None
        if old:
            cell += f' (was {old[0]}/{old[1]})'
            lost = sorted(old[2] - cov[2])
            if cov[0] < old[0]:
                cell += ' DROP'
                drops.append((stem, old, cov, lost))
    rows.append((sum(counts.values()), stem, verdict, counts, first, warns, cell, swarns))
rows.sort(key=lambda r: (-r[0], r[1]))
print("# Studio Senses: play-lane run\n")
print(f"{len(rows)} builds. {sum(1 for r in rows if r[2]=='PASS')} pass all senses."
      + (f" Coverage dropped on {len(drops)}." if drops else "") + "\n")
print("| Build | Verdict | Blocking findings | Access warnings | Safari warnings | Coverage | By sense |")
print("|---|---|---|---|---|---|---|")
for n, stem, v, c, _, w, cell, sw in rows:
    print(f"| {stem} | {v} | {n} | {w} | {sw} | {cell} | {', '.join(f'{k} {x}' for k, x in sorted(c.items())) or 'none'} |")
if drops:
    print("\n## Coverage dropped since the last run\n")
    for stem, old, cov, lost in drops:
        print(f"- **{stem}:** {old[0]}/{old[1]} to {cov[0]}/{cov[1]} screens; no longer reached: {', '.join(lost) or 'see manifest'}")
print("\n## First blocking line per sense\n")
for n, stem, v, c, f, _, _, _ in rows:
    if f:
        print(f"### {stem}")
        for k, t in f.items(): print(f"- **{k}:** {t}")
        print()
