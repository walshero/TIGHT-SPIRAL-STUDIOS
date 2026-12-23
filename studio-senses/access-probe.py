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

2026-12-23 (Aleph conference on playtesting blind spots; Matt chose "Safari and access
checks first"). Three more players the senses never were:

  A9 FLASH           more than three flashes in any one second over a large part of   WARN
                     the screen, at rest and after the first tap. WCAG 2.2 SC 2.3.1
                     Three Flashes or Below Threshold; XAG 118 Photosensitivity. Screens
                     are sampled as fast as headless capture allows (the rate is printed),
                     so a fast strobe can be missed: this is a screen, not a Harding test.
  A2 COLOUR_ONLY     two sibling shapes of the same kind, size and words that differ  WARN
                     only by a colour that a red-green colour-blind player sees as the
                     same (Machado, Oliveira and Fernandes 2009 simulation, protan and
                     deutan, severity 1.0; difference under 18 in CIE Lab). WCAG 1.4.1
                     Use of Color; GAG basic "ensure no essential information is conveyed
                     by a colour alone". First screen only.
  T  TEXT_SPACING    with the WCAG text-spacing override (line height 1.5, letters     WARN
                     0.12 em, words 0.16 em, paragraphs 2 em) a box that hides overflow
                     now cuts its words off. WCAG 2.2 SC 1.4.12 Text Spacing. Only boxes
                     that fit before the override count, so a deliberate clip is left alone.

All of them are WARN, never HALT: motion can be the point of a game (WCAG exempts
essential motion), a drag can have an alternative this probe cannot see, and a
fixed-board game may need two dimensions. The director's card reads them under A4/A5
(build-cards/DIRECTOR-CHECKLIST.md) and decides.

Sources (opened 2026-12-17; 2026-12-23 for A9, A2, T):
  https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold
  https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118
  https://www.w3.org/WAI/WCAG22/Understanding/use-of-color
  https://www.w3.org/WAI/WCAG22/Understanding/text-spacing
  https://www.inf.ufrgs.br/~oliveira/pubs_files/CVD_Simulation/CVD_Simulation.html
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

COLOUR = r"""() => {
  // Machado, Oliveira, Fernandes 2009, severity 1.0, applied to linear RGB
  const M = {protan: [[0.152286,1.052583,-0.204868],[0.114503,0.786281,0.099216],[-0.003882,-0.048116,1.051998]],
             deutan: [[0.367322,0.860646,-0.227968],[0.280085,0.672501,0.047413],[-0.011820,0.042940,0.968881]]};
  const lin = v => { v /= 255; return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
  const parse = c => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number); if (p.length > 3 && p[3] < 0.6) return null;
    return [lin(p[0]), lin(p[1]), lin(p[2])]; };
  const lab = l => { const [r, g, b] = l;
    const X = (.4124*r + .3576*g + .1805*b) / .95047, Y = .2126*r + .7152*g + .0722*b, Z = (.0193*r + .1192*g + .9505*b) / 1.08883;
    const f = t => t > 0.008856 ? Math.cbrt(t) : 7.787 * t + 16 / 116;
    return [116 * f(Y) - 16, 500 * (f(X) - f(Y)), 200 * (f(Y) - f(Z))]; };
  const de = (a, b) => { const A = lab(a), B = lab(b); return Math.hypot(A[0]-B[0], A[1]-B[1], A[2]-B[2]); };
  const sim = (l, m) => m.map(row => Math.max(0, Math.min(1, row[0]*l[0] + row[1]*l[1] + row[2]*l[2])));
  const name = el => el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') +
    (typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/).join('.') : '');
  const seen = el => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    return r.width >= 8 && r.height >= 8 && r.bottom > 0 && r.top < innerHeight && cs.visibility !== 'hidden' && +cs.opacity > 0.5 ? r : null; };
  const out = [];
  const parents = new Set([...document.querySelectorAll('body *')].map(e => e.parentElement).filter(Boolean));
  for (const par of parents) {
    const kids = [...par.children].filter(k => !['SCRIPT','STYLE','BR','svg','path'].includes(k.tagName));
    if (kids.length < 2 || kids.length > 60) continue;
    const info = kids.map(k => { const r = seen(k); if (!r) return null; const cs = getComputedStyle(k);
      const fill = parse(cs.backgroundColor) || (k instanceof SVGElement ? parse(cs.fill) : null);
      return fill ? {k, r, fill, t: (k.textContent || '').trim().toLowerCase(), tag: k.tagName} : null; }).filter(Boolean);
    for (let i = 0; i < info.length && out.length < 8; i++) for (let j = i + 1; j < info.length; j++) {
      const a = info[i], b = info[j];
      if (a.tag !== b.tag || a.t !== b.t) continue;
      if (Math.abs(a.r.width - b.r.width) > 0.2 * Math.max(a.r.width, b.r.width) ||
          Math.abs(a.r.height - b.r.height) > 0.2 * Math.max(a.r.height, b.r.height)) continue;
      const full = de(a.fill, b.fill); if (full < 30) continue;
      const cv = Math.min(de(sim(a.fill, M.protan), sim(b.fill, M.protan)), de(sim(a.fill, M.deutan), sim(b.fill, M.deutan)));
      if (cv < 18) { out.push(`${name(a.k)} and ${name(b.k)} (difference ${Math.round(full)} in full colour, ${Math.round(cv)} for red-green colour blindness)`); break; }
    }
  }
  return [...new Set(out)].slice(0, 6);
}"""

SPACING_CSS = ("*{line-height:1.5!important;letter-spacing:0.12em!important;word-spacing:0.16em!important}"
               "p{margin-bottom:2em!important}")

CUT = r"""() => {
  const out = [];
  document.querySelectorAll('body *').forEach(el => {
    if (['SCRIPT','STYLE','CANVAS','SVG','svg','IMG','VIDEO','INPUT','TEXTAREA','SELECT'].includes(el.tagName)) return;
    const own = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 1);
    if (!own) return;
    const cs = getComputedStyle(el);
    const hides = v => v === 'hidden' || v === 'clip';
    const clamp = cs.webkitLineClamp && cs.webkitLineClamp !== 'none';
    if (!(hides(cs.overflowX) || hides(cs.overflowY) || clamp || cs.textOverflow === 'ellipsis')) return;
    const r = el.getBoundingClientRect(); if (r.width < 4 || r.height < 4) return;
    if (el.scrollHeight > el.clientHeight + 2 || el.scrollWidth > el.clientWidth + 2) {
      el.dataset.accCut = '1';
      out.push(el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') +
        (typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/)[0] : '') +
        ' "' + el.textContent.trim().slice(0, 30) + '"');
    }
  });
  return out;
}"""

def _luma(img):
    """Relative luminance (0..1) on a coarse grid, one list per frame (PNG or JPEG bytes)."""
    from PIL import Image
    im = Image.open(io.BytesIO(img)).convert('RGB').resize((78, 169))
    lin = [((v / 255) / 12.92) if v / 255 <= 0.04045 else (((v / 255) + 0.055) / 1.055) ** 2.4 for v in range(256)]
    raw = im.tobytes()
    return [0.2126 * lin[raw[i]] + 0.7152 * lin[raw[i + 1]] + 0.0722 * lin[raw[i + 2]] for i in range(0, len(raw), 3)]

def _flashes(frames, area=0.10):
    """frames: [(t_ms, luma list)]. A transition is a change of 10% or more of the maximum
    relative luminance where the darker state is below 0.80 (WCAG 2.3.1 general flash),
    over at least `area` of the screen in one direction. A flash is a pair of opposing
    transitions. Returns the most flashes found in any one-second window."""
    events = []
    for (t0, a), (t1, b) in zip(frames, frames[1:]):
        up = dn = 0
        for x, y in zip(a, b):
            if abs(y - x) >= 0.1 and min(x, y) < 0.8:
                if y > x: up += 1
                else: dn += 1
        n = len(a)
        if up / n >= area: events.append((t1, 1))
        elif dn / n >= area: events.append((t1, -1))
    flips = [t for (t, d), (_, d0) in zip(events[1:], events) if d != d0]
    best = 0
    for i, t in enumerate(flips):
        k = sum(1 for u in flips[i:] if u - t < 1000) + 1   # flips in the window, plus the first transition
        best = max(best, k // 2)
    return best

def _record(page, ms):
    """Every painted frame for `ms`, from Chromium's screencast (one frame per change, with
    the compositor's own timestamp). Screenshots in a loop were too slow in CI (2026-12-23
    run 51430174387 missed a 100 ms strobe), so they are only the fallback."""
    import base64, time
    frames = []
    try:
        cdp = page.context.new_cdp_session(page)
        def got(e):
            frames.append((e['metadata']['timestamp'] * 1000, base64.b64decode(e['data'])))
            try: cdp.send('Page.screencastFrameAck', {'sessionId': e['sessionId']})
            except Exception: pass
        cdp.on('Page.screencastFrame', got)
        cdp.send('Page.startScreencast', {'format': 'jpeg', 'quality': 60, 'maxWidth': 390,
                                          'maxHeight': 844, 'everyNthFrame': 1})
        page.wait_for_timeout(ms)
        cdp.send('Page.stopScreencast'); cdp.detach()
        src = 'screencast'
    except Exception:
        frames, t0, src = [], time.time(), 'screenshots'
        while (time.time() - t0) * 1000 < ms:
            frames.append(((time.time() - t0) * 1000, page.screenshot(type='png')))
    return [(t, _luma(b)) for t, b in frames], src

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
        ctx.close()
        # A9 + A2 + T (2026-12-23): full motion, the founder's phone width
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, has_touch=True, is_mobile=True,
                            device_scale_factor=1, reduced_motion='no-preference')
        ctx.route('**/*', keep)
        page = ctx.new_page(); page.goto(url, wait_until='load'); page.wait_for_timeout(600)
        frames, src = _record(page, 2500)
        tapped = page.evaluate("""() => { const vis = e => { const r = e.getBoundingClientRect();
            return r.width > 8 && r.height > 8 && r.top >= 0 && r.bottom <= innerHeight; };
          const b = [...document.querySelectorAll('button,[role=button]')].find(e => vis(e) && !e.disabled);
          if (!b) return ''; b.click(); return (b.textContent || '').trim().slice(0, 30); }""")
        frames2 = _record(page, 2000)[0] if tapped else []
        fps = round(len(frames) / 2.5, 1)
        info['flash_frames'] = {'source': src, 'at_rest': len(frames), 'after_tap': len(frames2)}
        worst = max(_flashes(frames), _flashes(frames2) if len(frames2) > 2 else 0)
        info['flashes_per_second_max'] = worst
        if src == 'screenshots' and fps < 6:
            info['flash_note'] = f'screens sampled at {fps} a second, too slow to judge flashing'
        elif worst > 3:
            when = 'at rest or after tapping "' + tapped + '"' if tapped else 'at rest'
            warns.append(f'A9 FLASH {worst} flashes in one second over a large part of the screen ({when}); '
                         f'WCAG 2.3.1 allows three; XAG 118')
        page.goto(url, wait_until='load'); page.wait_for_timeout(800)
        for pair in page.evaluate(COLOUR):
            warns.append(f'A2 COLOUR_ONLY {pair}: the same shape, size and words, told apart only by colour; WCAG 1.4.1')
        before = set(page.evaluate(CUT))
        page.add_style_tag(content=SPACING_CSS); page.wait_for_timeout(300)
        after = [x for x in page.evaluate(CUT) if x not in before]
        info['text_spacing_cut'] = after[:8]
        if after:
            warns.append(f'T TEXT_SPACING {len(after)} box(es) cut their words off when a reader widens text spacing: '
                         + '; '.join(after[:4]) + '; WCAG 1.4.12')
        ctx.close()
        b.close()
    return {'build': path, 'warns': warns, 'info': info}

def self_test():
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'canary')
    ok = True
    for f, want in (('access-bad.html', {'A5', 'A4', 'R', 'A9', 'A2', 'T'}), ('access-good.html', set())):
        r = probe(os.path.join(here, f))
        got = {w.split()[0] for w in r['warns']}
        good = got == want; ok &= good
        print(f"  {'ok  ' if good else 'FAIL'} {f:18} expect {sorted(want) or 'none'} got {sorted(got) or 'none'}")
        if not good:
            for w in r['warns']: print('       ' + w)
            print('       flash ' + json.dumps({k: r['info'].get(k) for k in ('flash_frames', 'flashes_per_second_max', 'flash_note')}))
    print('ACCESS SELF-TEST ' + ('PASSED' if ok else 'FAILED'))
    return 0 if ok else 2

def main():
    a = sys.argv[1:]
    if not a: print(__doc__); return 2
    if '--self-test' in a: return self_test()
    out = a[a.index('--json') + 1] if '--json' in a else None
    r = probe(a[0])
    for w in r['warns']: print('WARN ' + w)
    if not r['warns']: print('access: no warnings (reduced motion honored, no drag-only control, reflows at 320 px, no flashing, no colour-only pair, text spacing holds)')
    if r['info'].get('flash_note'): print('note: ' + r['info']['flash_note'])
    if r['info'].get('note'): print('note: ' + r['info']['note'])
    if out:
        with open(out, 'w') as f: json.dump(r, f, indent=1)
    return 0

if __name__ == '__main__':
    sys.exit(main())
