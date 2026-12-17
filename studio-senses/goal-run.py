#!/usr/bin/env python3
"""
STUDIO SENSES · GOAL ROUTES                               Tight Spiral Productions
-----------------------------------------------------------------------------
Added 2026-12-17. Founder, choosing from the research pass: "Goal routes".

The crawl taps around. It finds dead buttons and unread screens, but it does not try to
win, so it never sees an ending it has to earn (Cliché Field's Game Over screen went
unreached on every run). A goal route is a written plan for one PERSONA with one GOAL:
play until this screen shows. Personas follow Holmgård, Green, Liapis, Togelius 2018
("Automated Playtesting with Procedural Personas", https://ar5iv.arxiv.org/html/1802.06881):
the same game played by different goals shows which play styles it supports.

ROUTE FILES  studio-senses/goal-routes/<stem>.json
  {"game": "<file>.html", "viewport": [1280, 800],
   "routes": [{"id": "lose", "persona": "Struggler", "goal": "#overScreen",
               "budget_s": 120, "steps": [ ... ]}]}

STEPS (a player's inputs only; the bot never calls the game's own functions)
  {"tap": "<selector>"}                     tap the first visible match
  {"tap_text": "<words>"}                   tap the first visible button/link whose text has the words
  {"type": "<selector>", "text": "<words>"} fill a field as a player typing (fires its input event)
  {"key": "Space", "hold_ms": 120}          press (and hold) a key
  {"wait_ms": 800}
  {"repeat": 20, "steps": [...]}            repeat a block, stopping early at the goal
  route "expect": false                     a control route: a player who does NOT play (taps Start,
                                            waits) should NOT reach the goal. If it does, WARN G3.
  spec "sense": "<js arrow fn>"             instead of window.__tspRoute, a read-only expression
                                            that maps the game's existing test hook to
                                            {player, things}. It may only READ; never call setters.
  {"seek": "<kind>", "avoid": "<kind>"}     steer with the arrow keys toward the nearest thing
                                            of that kind until the goal shows or the budget ends.
                                            Needs the game's read-only route hook:
                                            window.__tspRoute() -> {player: {x, y, angle},
                                            things: [{x, y, kind}]}  (positions in any one
                                            coordinate space; angle in radians, 0 = +x)
                                            The hook only lets the bot SEE what a player sees.

WHAT IT PRINTS (per route; the numbers are the difficulty meter, compared across builds
the way King compared agent pass rates with human ones, Gudmundsson et al. 2018)
  ROUTE <id> (<persona>) REACHED <goal> in <s> s, <n> inputs
  HALT G1 ENDING_UNREACHED  <id> (<persona>) never reached <goal> in <budget> s
  HALT G2 ROUTE_BROKEN      a step's target was not on screen (the route or the game changed)
A reached goal, and every listed screen a route passed on the way, is added to the bundle's
manifest.json screens_seen, so coverage counts it.

USAGE
  goal-run.py <build.html> --out <bundle-dir>
  goal-run.py --self-test      (canary/goal-*.html)
Exit 1 on any HALT. Exit 0 with "no goal routes yet" when the game has no route file.
"""
import sys, os, json, math, time

HERE = os.path.dirname(os.path.abspath(__file__))
VISIBLE = r"""(sel) => { const el = document.querySelector(sel); if (!el) return false;
  for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const cs = getComputedStyle(e);
    if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity < 0.05 || e.classList.contains('hidden')) return false; }
  const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; }"""
TAP_TEXT = r"""(w) => { w = w.toLowerCase();
  const vis = el => { const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
    return r.width > 4 && r.height > 4 && cs.visibility !== 'hidden' && cs.display !== 'none'; };
  const el = [...document.querySelectorAll('button,[role=button],a,summary,input[type=button],input[type=submit]')]
    .find(e => vis(e) && (e.innerText || e.value || e.getAttribute('aria-label') || '').toLowerCase().includes(w));
  if (!el) return false; el.setAttribute('data-goal-tap', '1'); return true; }"""

class Broken(Exception): pass

def run_route(page, r, sense, watch=()):
    goal, budget = r['goal'], float(r.get('budget_s', 90))
    t0 = time.time(); n = [0]; held = set(); passed = []
    WATCH = "(ids) => ids.filter(i => { const e = document.getElementById(i); if (!e) return false; for (let x = e; x && x.nodeType === 1; x = x.parentElement) { const cs = getComputedStyle(x); if (cs.display === 'none' || cs.visibility === 'hidden' || x.classList.contains('hidden')) return false; } const b = e.getBoundingClientRect(); return b.width > 0 && b.height > 0; })"
    def note():
        if watch:
            try:
                for i in page.evaluate(WATCH, list(watch)):
                    if i not in passed: passed.append(i)
            except Exception: pass
    at_goal = lambda: page.evaluate(VISIBLE, goal)
    over = lambda: at_goal() or time.time() - t0 > budget
    def press(k, ms=80):
        page.keyboard.down(k); page.wait_for_timeout(ms); page.keyboard.up(k); n[0] += 1
    def hold(k, on):
        if on and k not in held: page.keyboard.down(k); held.add(k); n[0] += 1
        if not on and k in held: page.keyboard.up(k); held.discard(k)
    def seek(kind, avoid):
        while not over():
            s = page.evaluate(sense)
            if not s or not s.get('player'): raise Broken('seek needs a sense (window.__tspRoute() or the route file\'s "sense") and it returned nothing')
            p = s['player']; things = s.get('things', [])
            tgt = [t for t in things if t.get('kind') == kind]
            bad = [t for t in things if avoid and t.get('kind') == avoid]
            d = lambda t: math.hypot(t['x'] - p['x'], t['y'] - p['y'])
            if not tgt: hold('ArrowUp', False); page.wait_for_timeout(120); continue
            t = min(tgt, key=d)
            ang = math.atan2(t['y'] - p['y'], t['x'] - p['x'])
            near = min(bad, key=d) if bad else None
            if near and d(near) < 110 and d(near) < d(t):      # a threat is closer than the goal: turn away
                ang = math.atan2(p['y'] - near['y'], p['x'] - near['x'])
            diff = (ang - p.get('angle', 0) + math.pi) % (2 * math.pi) - math.pi
            hold('ArrowLeft', diff < -0.2); hold('ArrowRight', diff > 0.2)
            hold('ArrowUp', abs(diff) < 0.7)
            page.wait_for_timeout(60)
        for k in list(held): hold(k, False)
    def do(steps):
        for st in steps:
            if over(): return
            if 'tap' in st:
                el = page.query_selector(st['tap'])
                if not el or not page.evaluate(VISIBLE, st['tap']): raise Broken(f"tap {st['tap']} not on screen")
                if not el.is_enabled(): raise Broken(f"tap {st['tap']} is on screen but disabled")
                try: el.click(timeout=5000)
                except Exception as e: raise Broken(f"tap {st['tap']} could not be clicked: {str(e).splitlines()[0][:90]}")
                n[0] += 1
            elif 'type' in st:
                if not page.evaluate(VISIBLE, st['type']): raise Broken(f"field {st['type']} not on screen")
                try: page.fill(st['type'], st.get('text', ''), timeout=5000)
                except Exception as e: raise Broken(f"field {st['type']} would not take text: {str(e).splitlines()[0][:90]}")
                n[0] += 1
            elif 'tap_text' in st:
                if not page.evaluate(TAP_TEXT, st['tap_text']): raise Broken(f"no visible control says \"{st['tap_text']}\"")
                page.click('[data-goal-tap]'); page.evaluate("()=>document.querySelectorAll('[data-goal-tap]').forEach(e=>e.removeAttribute('data-goal-tap'))"); n[0] += 1
            elif 'key' in st: press(st['key'], st.get('hold_ms', 80))
            elif 'wait_ms' in st: page.wait_for_timeout(st['wait_ms'])
            elif 'repeat' in st:
                for _ in range(int(st['repeat'])):
                    if over(): return
                    do(st['steps'])
            elif 'seek' in st: seek(st['seek'], st.get('avoid'))
            else: raise Broken(f"unknown step {json.dumps(st)[:80]}")
            page.wait_for_timeout(st.get('then_ms', 120)); note()
    try:
        do(r['steps'])
        if not at_goal(): page.wait_for_timeout(600)     # let a closing animation land
    except Exception as e:     # Broken, or a page error: this route fails, the others still run
        for k in list(held): page.keyboard.up(k)
        return {'id': r['id'], 'persona': r.get('persona', ''), 'goal': goal, 'reached': False,
                'broken': (str(e) if isinstance(e, Broken) else 'page error: ' + str(e).splitlines()[0][:100]), 'seconds': round(time.time() - t0, 1), 'inputs': n[0], 'passed': passed}
    ok = at_goal(); note()
    return {'id': r['id'], 'persona': r.get('persona', ''), 'goal': goal, 'reached': ok,
            'seconds': round(time.time() - t0, 1), 'inputs': n[0], 'passed': passed}

def play(build, spec, out=None):
    from playwright.sync_api import sync_playwright
    url = 'file://' + os.path.abspath(build)
    vw, vh = spec.get('viewport', [1280, 800])
    res = []; watch = []
    if out and os.path.isfile(os.path.join(out, 'manifest.json')):
        watch = json.load(open(os.path.join(out, 'manifest.json'))).get('screens_total', [])
    with sync_playwright() as p:
        b = p.chromium.launch()
        for r in spec['routes']:
            ctx = b.new_context(viewport={'width': vw, 'height': vh}, device_scale_factor=1)
            ctx.route('**/*', lambda q: q.abort() if (q.request.is_navigation_request() and
                      not q.request.url.startswith(url.split('#')[0])) else q.continue_())
            page = ctx.new_page(); page.goto(url, wait_until='load'); page.wait_for_timeout(900)
            sense = spec.get('sense') or "() => window.__tspRoute ? window.__tspRoute() : null"
            got = run_route(page, r, sense, watch)
            got['expect'] = r.get('expect', True)
            if out:
                os.makedirs(os.path.join(out, 'states'), exist_ok=True)
                try: page.screenshot(path=os.path.join(out, 'states', f"route-{r['id']}.png"))
                except Exception: pass
            res.append(got); ctx.close()
        b.close()
    return res

def report(res):
    halts = 0
    for g in res:
        if g.get('expect') is False:
            if g['reached']:
                print(f"WARN G3 GOAL_WITHOUT_PLAY {g['id']} ({g['persona']}) reached {g['goal']} in {g['seconds']} s with {g['inputs']} inputs; a player who does not play should not get there")
            else:
                print(f"ROUTE {g['id']} ({g['persona']}) held: {g['goal']} not reached in {g['seconds']} s, as it should be")
            continue
        if g['reached']:
            print(f"ROUTE {g['id']} ({g['persona']}) REACHED {g['goal']} in {g['seconds']} s, {g['inputs']} inputs")
        elif g.get('broken'):
            halts += 1; print(f"HALT G2 ROUTE_BROKEN {g['id']} ({g['persona']}): {g['broken']}")
        else:
            halts += 1; print(f"HALT G1 ENDING_UNREACHED {g['id']} ({g['persona']}) never reached {g['goal']} in {g['seconds']} s, {g['inputs']} inputs")
    return halts

def merge_coverage(out, res):
    mp = os.path.join(out, 'manifest.json')
    if not os.path.isfile(mp): return
    m = json.load(open(mp)); seen = m.setdefault('screens_seen', [])
    for g in res:
        if g.get('expect') is False: continue          # a control route proves nothing about reach
        ids = list(g.get('passed', [])) + ([g['goal'].lstrip('#')] if g['reached'] else [])
        for sid in ids:                                # every screen the route passed on its way counts
            if sid in m.get('screens_total', []) and sid not in seen:
                seen.append(sid); m.setdefault('screens_seen_by_route', []).append(sid)
    json.dump(m, open(mp, 'w'), indent=1)
    tot = m.get('screens_total', [])
    if tot:
        got = [x for x in seen if x in tot]
        print(f"coverage with routes {'FULL' if len(got) == len(tot) else 'SHALLOW'}  {len(got)}/{len(tot)}"
              + ('' if len(got) == len(tot) else f"  (never reached: {', '.join(x for x in tot if x not in got)})"))

def self_test():
    c = os.path.join(HERE, 'canary')
    spec = json.load(open(os.path.join(c, 'goal-canary.json')))
    res = play(os.path.join(c, 'goal-canary.html'), spec)
    want = {'win': True, 'lose': True, 'stale': False, 'idle': False, 'typed': True, 'gated': False}
    ok = True
    for g in res:
        good = g['reached'] == want[g['id']] and (g['id'] not in ('stale', 'gated') or bool(g.get('broken')))
        if g['id'] == 'idle': good = good and g.get('expect') is False
        ok &= good
        print(f"  {'ok  ' if good else 'FAIL'} route {g['id']:6} reached={g['reached']} {g.get('broken', '')}")
    print('GOAL SELF-TEST ' + ('PASSED' if ok else 'FAILED'))
    return 0 if ok else 2

def main():
    a = sys.argv[1:]
    if not a: print(__doc__); return 2
    if '--self-test' in a: return self_test()
    build = a[0]; out = a[a.index('--out') + 1] if '--out' in a else None
    stem = os.path.splitext(os.path.basename(build))[0]
    if stem.startswith('review-'): stem = stem[len('review-'):]
    rf = os.path.join(HERE, 'goal-routes', stem + '.json')
    if not os.path.isfile(rf):
        print('no goal routes yet (studio-senses/goal-routes/%s.json)' % stem); return 0
    spec = json.load(open(rf))
    res = play(build, spec, out)
    halts = report(res)
    if out:
        json.dump(res, open(os.path.join(out, 'routes.json'), 'w'), indent=1)
        merge_coverage(out, res)
    return 1 if halts else 0

if __name__ == '__main__':
    sys.exit(main())
