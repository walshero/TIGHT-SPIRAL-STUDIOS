#!/usr/bin/env python3
"""Build a TSP web: python3 webs/build.py literature   ->  lab/literature-web.html
Reads webs/<name>/web.json (settings), themes.csv, works.csv, prizes.csv. Checks everything, then writes one offline file."""
import csv, json, os, re, sys, unicodedata, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'engine'))
import scene
rd = lambda *p: open(os.path.join(HERE, *p), encoding='utf-8').read()
def rows(*p): return list(csv.DictReader(open(os.path.join(HERE, *p), encoding='utf-8-sig', newline='')))
def slug(s): return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()).strip('-')
def main(name):
    cfg = json.loads(rd(name, 'web.json')); err, warn = [], []
    fams = cfg['families']; fi = {f['name']: i for i, f in enumerate(fams)}
    emb = rd('engine', 'emblems.svg'); have = set(re.findall(r'id="e-(\w+)"', emb))
    themes = []; ti = {}
    for r in rows(name, 'themes.csv'):
        if r['family'] not in fi: err.append(f"theme {r['theme']}: no family {r['family']}"); continue
        if r['emblem'] not in have: err.append(f"theme {r['theme']}: no emblem {r['emblem']}")
        ti[r['theme']] = len(themes); themes.append({'n': r['theme'], 'f': fi[r['family']], 'm': r['meaning'], 'e': r['emblem']})
    items, ids, bykey, byauth = [], set(), {}, {}
    W = rows(name, 'works.csv')
    for n, r in enumerate(W, 2):
        t = r['title'].strip(); links = []
        unsure = [u.strip() for u in (r.get('unsure_themes') or '').split(';') if u.strip()]
        for u in unsure:
            if u not in [r.get(f'theme_{i}') for i in range(1, 6)]: err.append(f'line {n} {t}: unsure theme "{u}" is not one of its themes')
        for i in range(1, 6):
            th, why = (r.get(f'theme_{i}') or '').strip(), (r.get(f'why_{i}') or '').strip().rstrip('.')
            if not th: continue
            if th not in ti: err.append(f'line {n} {t}: no theme called "{th}"'); continue
            if not why: err.append(f'line {n} {t}: no reason given for "{th}"')
            if ti[th] in [l[0] for l in links]: err.append(f'line {n} {t}: "{th}" twice')
            links.append([ti[th], why, 1 if th in unsure else 0])
        if len(links) < 3: err.append(f'line {n} {t}: needs at least 3 themes')
        s = slug(t)
        if s in ids: s = slug(t + ' ' + r['author'])
        if s in ids: err.append(f'line {n} {t}: listed twice')
        ids.add(s); bykey[(t, r['author'])] = len(items); byauth.setdefault(r['author'], []).append(len(items))
        items.append({'id': s, 't': t, 'by': '' if r['author'] in ('Unknown',) else r['author'], 'k': r['form'], 'when': r['year'], 'y': int(r['sort_year']), 'about': r['about'], 'l': links, 'facts': [], '_r': r})
    groups = {}
    if os.path.exists(os.path.join(HERE, name, 'prizes.csv')):
        for p in rows(name, 'prizes.csv'):
            if not p['title']:
                if p['author'] not in byauth: err.append(f"prize: no work by {p['author']}"); continue
                for i in byauth[p['author']]: items[i].setdefault('_nob', p)
                groups.setdefault(p['prize'], []).extend([[f"{p['author']}, awarded {p['year']}. This book: {items[i]['when']}", i, int(p['year'])] for i in byauth[p['author']]])
            else:
                k = (p['title'], p['author'])
                if k not in bykey: err.append(f"prize: no work {k}"); continue
                i = bykey[k]; items[i].setdefault('_pr', []).append(p)
                y = re.search(r'\d{4}', items[i]['when'])
                if y and not p['prize'].startswith('International') and not (0 <= int(p['year']) - int(y[0]) <= 3) and not p['prize'].startswith(('Pulitzer Prize, S',)): warn.append(f"{k[0]}: published {y[0]}, {p['prize']} {p['year']}")
                groups.setdefault(p['prize'], []).append([f"{p['author']}, awarded {p['year']}", i, int(p['year'])])
    lists = cfg.get('lists', {})
    for it in items:
        r = it.pop('_r'); f = it['facts']
        pr = it.pop('_pr', []); nb = it.pop('_nob', None)
        if pr: f.append(['Prizes' if len(pr) > 1 else 'Prize', '. '.join(f"{p['prize']}, {p['year']}" for p in pr) + '.'])
        if nb: f.append(['Nobel', f"{nb['author']} was awarded the {nb['prize']} in {nb['year']}" + cfg.get('nobel_notes', {}).get(nb['author'], '') + '. It goes to the writer, not to one book.'])
        f.append(['Place', r['place']]); f.append(['Language', r['language']])
        L = [lists[c] for c in r['listed_in'].split() if c in lists]
        if L: f.append(['Also on', '; '.join(L) + '.'])
    # link checks
    N = len(items); cnt = [0] * len(themes)
    for it in items:
        for l in it['l']: cnt[l[0]] += 1
    for i, c in enumerate(cnt):
        if c < cfg.get('min_per_theme', 3): err.append(f"theme {themes[i]['n']}: only {c} items")
        if c > N * cfg.get('max_share', .15): err.append(f"theme {themes[i]['n']}: {c} of {N}, too broad")
    seen, todo = {0}, [0]
    sets = [set(l[0] for l in it['l']) for it in items]
    while todo:
        a = todo.pop()
        for b in range(N):
            if b not in seen and sets[a] & sets[b]: seen.add(b); todo.append(b)
    if len(seen) != N: err.append(f'{N-len(seen)} items cannot be reached')
    for i in range(N):
        if max(len(sets[i] & sets[j]) for j in range(N) if j != i) < 2: warn.append(f"{items[i]['t']}: shares only one theme with anything")
    for w in warn: print('note:', w)
    if err: print('\n'.join('ERROR ' + e for e in err)); sys.exit(1)
    order = cfg.get('group_order', []); G = []
    for g in sorted(groups, key=lambda g: order.index(g) if g in order else 99):
        G.append({'name': g, 'note': cfg.get('group_notes', {}).get(g, ''), 'rows': [x[:2] for x in sorted(groups[g], key=lambda x: (-x[2], x[1]))]})
    data = {'cfg': {k: cfg[k] for k in ('title', 'version', 'start', 'item', 'items', 'themeWord', 'themes')}, 'families': fams, 'themes': themes, 'items': items, 'groups': G}
    ab = cfg['about'].replace('{N}', str(N)).replace('{T}', str(len(themes)))
    out = rd('engine', 'template.html')
    rep = {'TITLE': cfg['title'], 'VERSION': cfg['version'], 'BUILT': datetime.date.today().isoformat(), 'SOURCE': f'webs/{name}/', 'BANNER': cfg.get('banner', ''), 'CSS': rd('engine', 'web.css').strip(),
           'NAME': name, 'AUDIENCE': cfg['audience'], 'STAGELABEL': cfg['stage_label'], 'SCENE': scene.scene(), 'FIND': cfg['find'], 'FINDLABEL': cfg['find_label'], 'ABOUT': ab,
           'GROUPTAB': f'<button data-m="gr">{cfg["group_tab"]}</button>' if G else '', 'EMBLEMS': ''.join(re.findall(r'<symbol.*?</symbol>', emb, re.S)),
           'JS': rd('engine', 'wordweb.js').strip() + '\n' + rd('engine', 'web.js').strip(), 'DATA': json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')}
    out = re.sub(r'\{\{(\w+)\}\}', lambda m: rep[m[1]], out)
    dest = os.path.join(HERE, '..', cfg['out']); open(dest, 'w', encoding='utf-8').write(out)
    print(f"OK {cfg['out']}: {N} items, {len(themes)} themes, {sum(cnt)} links ({sum(l[2] for it in items for l in it['l'])} looser), biggest theme {max(cnt)}, smallest {min(cnt)}, {len(out.encode())//1024} KB")
main(sys.argv[1] if len(sys.argv) > 1 else 'literature')
