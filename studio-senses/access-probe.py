#!/usr/bin/env python3
"""
STUDIO SENSES · ACCESS PROBE                              Tight Spiral Productions
-----------------------------------------------------------------------------
Added 2026-12-17 after a research pass on game playtesting and accessibility practice
(Matt, 2026-12-17: "working to improve my studio agentic play testing and design
capabilities"). The other senses grade one default player: a phone, a thumb, full
motion. Three players they never were:

  A5 REDUCED MOTION  the player asked the phone for reduced motion and the screen      WARN
                     still moves with no input. WCAG 2.2 SC 2.3.3 Animation from
                     Interactions; Game Accessibility Guidelines (intermediate) "option
                     to hide background movement"; XAG 117 motion settings.
  A4 DRAG ONLY       a control that is worked by dragging, with no tap or key way to   WARN
                     do the same. WCAG 2.2 SC 2.5.7 Dragging Movements (AA).
  R  REFLOW 320      at 320 CSS px wide (a phone at 200% zoom) the page scrolls        WARN
                     sideways. WCAG 2.2 SC 1.4.10 Reflow; W3C low-vision needs:
                     enlarge without losing the point of regard.

All three are WARN, never HALT: motion can be the point of a game (WCAG exempts
essential motion), a drag can have an alternative this probe cannot see, and a
fixed-board game may need two dimensions. The director's card reads them under A4/A5
(build-cards/DIRECTOR-CHECKLIST.md) and decides.

Sources (opened 2026-12-17):
  https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/
  https://w3.org/WAI/WCAG21/Understanding/animation-from-interactions
  https://gameaccessibilityguidelines.com/full-list/
  https://www.w3.org/TR/low-vision-needs

USAGE
  access-probe.py --self-test        grade the two canaries first
  access-probe.py <build.html> [--json out.json]
Exit 0 (warnings never block). Exit 2 if the self-test misgrades a canary.
"""
import sys, os, json, io

INIT = r"""
(() => {
  const L = window.__acc = new Map();
  const orig = EventTarget.prototype.addEventListener;
  EventTarget.prototype.addEventListener = function (t, f, o) {
    try { if (!L.has(this)) L.set(this, new Set()); L.get(this).add(String(t)); } catch (e) {}
    return orig.call(this, t, f, o);
  };
})();
"""

DRAG = r"""() => {
  const L = window.__acc || new Map();
  const types = el => { const s = new Set(L.get(el) || []);
    for (const a of el.getAttributeNames ? el.getAttributeNames() : []) if (a.startsWith('on')) s.add(a.slice(2));
    if (el.getAttribute && el.getAttribute('draggable') === 'true') { s.add('dragstart'); } return s; };   // images and links are draggable by default; only a draggable the page asked for counts
  const DOWN = ['pointerdown', 'touchstart', 'mousedown', 'dragstart'];
  const MOVE = ['pointermove', 'touchmove', 'mousemove', 'drag', 'dragstart'];
  const ALT = ['click', 'keydown', 'keyup', 'keypress'];
  const out = [], page = [];
  const name = el => el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') +
    (typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/)[0] : '');
  for (const [el, s0] of L) {
    if (!(el instanceof Element)) {
      const s = s0; if (DOWN.some(t => s.has(t)) && MOVE.some(t => s.has(t))) page.push(el === window ? 'window' : 'document');
      continue;
    }
  }
  document.querySelectorAll('*').forEach(el => {
    const s = types(el);
    if (!(DOWN.some(t => s.has(t)) && MOVE.some(t => s.has(t)))) return;
    if (el.matches('input,select,textarea')) return;                // native controls have keys
    // a link or button already answers a tap and a key; its move listener is a flourish
    if (el.closest('a[href],button,summary,label,[role=button],[role=link],[role=tab]')) return;
    let alt = false;
    for (let a = el; a && a !== document.documentElement; a = a.parentElement) {
      const t = types(a); if (ALT.some(x => t.has(x))) { alt = true; break; }
    }
    if (!alt && el.querySelector('button,[role=button],input,select,a[href]')) alt = true;
    const r = el.getBoundingClientRect();
    if (!alt && r.width > 4 && r.height > 4) out.push(name(el));
  });
  return {drag_only: [...new Set(out)].slice(0, 12), page_gestures: [...new Set(page)]};
}"""

ANIMS = r"""() => document.getAnimations().filter(a => {
  const t = a.effect && a.effect.getTiming ? a.effect.getTiming() : {};
  return a.playState === 'running' && (t.iterations === Infinity || t.iterations > 3);
}).map(a => { const el = a.effect && a.effect.target; if (!el) return 'animation';
  return el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') +
    (typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/)[0] : ''); })"""

def _diff(a, b):
    from PIL import Image, ImageChops
    A = Image.open(io.BytesIO(a)).convert('L').resize((97, 211))
    B = Image.open(io.BytesIO(b)).convert('L').resize((97, 211))
    d = ImageChops.difference(A, B).point(lambda v: 255 if v > 12 else 0)
    return d.histogram()[255] / (97 * 211)

def probe(path):
    from playwright.sync_api import sync_playwright
    url = 'file://' + os.path.abspath(path)
    warns, info = [], {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        keep = lambda r: r.abort() if (r.request.is_navigation_request() and
                         not r.request.url.startswith(url.split('#')[0])) else r.continue_()
        # A5 + A4: a phone that asked for reduced motion
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, has_touch=True, is_mobile=True,
                            device_scale_factor=1, reduced_motion='reduce')
        ctx.add_init_script(INIT); ctx.route('**/*', keep)
        page = ctx.new_page()
        page.goto(url, wait_until='load'); page.wait_for_timeout(1500)   # let the entrance settle
        s1 = page.screenshot(); page.wait_for_timeout(1500); s2 = page.screenshot()
        moved = _diff(s1, s2)
        anims = list(dict.fromkeys(page.evaluate(ANIMS)))[:8]
        info['idle_change_under_reduce'] = round(moved, 4)
        info['looping_animations_under_reduce'] = anims
        if moved > 0.003 or anims:
            what = ', '.join(anims) if anims else 'canvas or script motion'
            warns.append(f'A5 MOTION_IGNORES_REDUCE {moved*100:.1f}% of the screen moved in 1.5 s with no input '
                         f'while the phone asked for reduced motion ({what}); WCAG 2.3.3, GAG "hide background movement"')
        d = page.evaluate(DRAG)
        info.update(d)
        for el in d['drag_only']:
            warns.append(f'A4 DRAG_ONLY {el} is worked by press-and-move with no tap or key alternative found; WCAG 2.5.7')
        if d['page_gestures']:
            info['note'] = 'press-and-move listeners on the whole ' + '/'.join(d['page_gestures']) + '; check by hand'
        ctx.close()
        # R: 320 px wide, the width a 200% zoom leaves on a phone
        ctx = b.new_context(viewport={'width': 320, 'height': 640}, has_touch=True, is_mobile=True,
                            device_scale_factor=1)
        ctx.route('**/*', keep)
        page = ctx.new_page(); page.goto(url, wait_until='load'); page.wait_for_timeout(800)
        sw = page.evaluate('() => Math.max(document.documentElement.scrollWidth, document.body ? document.body.scrollWidth : 0)')
        info['scroll_width_at_320'] = sw
        if sw > 322:
            warns.append(f'R REFLOW_320 the page is {sw} px wide at a 320 px screen, so a zoomed-in reader scrolls sideways; WCAG 1.4.10')
        b.close()
    return {'build': path, 'warns': warns, 'info': info}

def self_test():
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'canary')
    ok = True
    for f, want in (('access-bad.html', {'A5', 'A4', 'R'}), ('access-good.html', set())):
        r = probe(os.path.join(here, f))
        got = {w.split()[0] for w in r['warns']}
        good = got == want; ok &= good
        print(f"  {'ok  ' if good else 'FAIL'} {f:18} expect {sorted(want) or 'none'} got {sorted(got) or 'none'}")
        if not good:
            for w in r['warns']: print('       ' + w)
    print('ACCESS SELF-TEST ' + ('PASSED' if ok else 'FAILED'))
    return 0 if ok else 2

def main():
    a = sys.argv[1:]
    if not a: print(__doc__); return 2
    if '--self-test' in a: return self_test()
    out = a[a.index('--json') + 1] if '--json' in a else None
    r = probe(a[0])
    for w in r['warns']: print('WARN ' + w)
    if not r['warns']: print('access: no warnings (reduced motion honored, no drag-only control found, reflows at 320 px)')
    if r['info'].get('note'): print('note: ' + r['info']['note'])
    if out:
        with open(out, 'w') as f: json.dump(r, f, indent=1)
    return 0

if __name__ == '__main__':
    sys.exit(main())
