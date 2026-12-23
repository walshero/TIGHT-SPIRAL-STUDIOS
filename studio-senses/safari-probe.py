#!/usr/bin/env python3
"""
STUDIO SENSES · SAFARI PROBE                              Tight Spiral Productions
-----------------------------------------------------------------------------
Added 2026-12-23 after the Aleph conference on playtesting blind spots. Matt chose
"Safari and access checks first", adding "Recognizing the limits". Every other sense
launches Chromium. The founder and most students open these games on iPhones, where
every browser runs Apple's WebKit engine. This probe opens the same build in both
engines at the same phone size and reports what WebKit does differently:

  S1 SAFARI_SCRIPT_ERROR  a script error in WebKit that Chromium did not throw      WARN
  S2 SAFARI_FIRST_SCREEN  a button that is on the first screen in Chromium is       WARN
                          missing or off screen in WebKit, or the page scrolls
                          sideways only in WebKit
  S3 SAFARI_DEAD_TAP      the first button changes the screen in Chromium and       WARN
                          changes nothing in WebKit

THE LIMITS (Matt asked that they be named): Playwright's WebKit on Linux is the WebKit
engine, not Safari on an iPhone. It shares the layout, script and CSS engine, but not
iOS's toolbar, text-size settings, audio unlock or GPU. A PASS here is not a pass on
Matt's phone; a WARN here is very likely real there. All findings are WARN until a few
runs show which ones Matt's phone confirms.

Sources (opened 2026-12-23):
  https://playwright.dev/python/docs/emulation
  https://www.w3.org/WAI/WCAG22/Understanding/reflow

USAGE
  safari-probe.py --self-test        grade the two canaries first
  safari-probe.py <build.html> [--json out.json]
Exit 0 (warnings never block). Exit 2 if the self-test misgrades a canary.
"""
import sys, os, json, io

W, H = 390, 664          # iPhone 13 with Safari's toolbar showing

FIRST = r"""() => {
  const vis = e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
    return r.width > 8 && r.height > 8 && cs.visibility !== 'hidden' && +cs.opacity > 0.3; };
  const inView = e => { const r = e.getBoundingClientRect(); return r.top >= 0 && r.bottom <= innerHeight && r.left >= 0 && r.right <= innerWidth; };
  const label = e => ((e.getAttribute('aria-label') || e.textContent || e.value || '').trim().replace(/\s+/g, ' ')).slice(0, 40);
  const btns = [...document.querySelectorAll('button,[role=button],input[type=button],input[type=submit]')].filter(vis);
  return {
    inview: btns.filter(inView).map(label).filter(Boolean),
    all: btns.map(label).filter(Boolean),
    sw: Math.max(document.documentElement.scrollWidth, document.body ? document.body.scrollWidth : 0)
  };
}"""

TAP = r"""() => {
  const vis = e => { const r = e.getBoundingClientRect();
    return r.width > 8 && r.height > 8 && r.top >= 0 && r.bottom <= innerHeight && !e.disabled; };
  const b = [...document.querySelectorAll('button,[role=button]')].find(vis);
  if (!b) return null;
  const label = ((b.getAttribute('aria-label') || b.textContent || '').trim().replace(/\s+/g, ' ')).slice(0, 40);
  const r = b.getBoundingClientRect(); return {label, x: r.x + r.width / 2, y: r.y + r.height / 2};
}"""

def _changed(a, b):
    from PIL import Image, ImageChops
    A = Image.open(io.BytesIO(a)).convert('L').resize((78, 133))
    B = Image.open(io.BytesIO(b)).convert('L').resize((78, 133))
    d = ImageChops.difference(A, B).point(lambda v: 255 if v > 12 else 0)
    return d.histogram()[255] / (78 * 133)

def _look(engine, url):
    """Open the build in one engine; return the first screen, script errors and one tap."""
    errs = []
    ctx_kw = dict(viewport={'width': W, 'height': H}, device_scale_factor=2, has_touch=True, is_mobile=True)
    b = engine.launch()
    ctx = b.new_context(**ctx_kw)
    keep = lambda r: r.abort() if (r.request.is_navigation_request() and
                     not r.request.url.startswith(url.split('#')[0])) else r.continue_()
    ctx.route('**/*', keep)
    page = ctx.new_page()
    page.on('pageerror', lambda e: errs.append(str(e).splitlines()[0][:140]))
    page.goto(url, wait_until='load'); page.wait_for_timeout(1200)
    first = page.evaluate(FIRST)
    tap = page.evaluate(TAP)
    moved = None
    if tap:
        s1 = page.screenshot()
        try:
            page.touchscreen.tap(tap['x'], tap['y'])
        except Exception:
            page.mouse.click(tap['x'], tap['y'])
        page.wait_for_timeout(900)
        moved = _changed(s1, page.screenshot())
    b.close()
    return {'first': first, 'errors': list(dict.fromkeys(errs))[:6], 'tap': tap, 'moved': moved}

def probe(path):
    from playwright.sync_api import sync_playwright
    url = 'file://' + os.path.abspath(path)
    warns = []
    with sync_playwright() as p:
        c = _look(p.chromium, url)
        w = _look(p.webkit, url)
    new_errs = [e for e in w['errors'] if e not in c['errors']]
    for e in new_errs:
        warns.append(f'S1 SAFARI_SCRIPT_ERROR WebKit threw "{e}", Chromium did not')
    lost = [x for x in c['first']['inview'] if x not in w['first']['inview']]
    if lost:
        where = 'off screen' if all(x in w['first']['all'] for x in lost) else 'missing'
        warns.append(f'S2 SAFARI_FIRST_SCREEN {len(lost)} button(s) on the first screen in Chromium are {where} '
                     f'in WebKit at {W}x{H}: ' + ', '.join(f'"{x}"' for x in lost[:5]))
    if w['first']['sw'] > W + 2 and c['first']['sw'] <= W + 2:
        warns.append(f'S2 SAFARI_FIRST_SCREEN the page is {w["first"]["sw"]} px wide in WebKit and fits in Chromium, '
                     f'so it scrolls sideways only on an iPhone')
    if c['tap'] and c['moved'] is not None and c['moved'] > 0.01:
        if not w['tap']:
            pass   # already reported by S2 (the button is not on WebKit's first screen)
        elif w['moved'] is not None and w['moved'] < 0.002:
            warns.append(f'S3 SAFARI_DEAD_TAP tapping "{w["tap"]["label"]}" changed {c["moved"]*100:.0f}% of the '
                         f'screen in Chromium and nothing in WebKit')
    info = {'chromium': c, 'webkit': w, 'size': [W, H]}
    return {'build': path, 'warns': warns, 'info': info}

def self_test():
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'canary')
    ok = True
    for f, want in (('safari-bad.html', {'S1', 'S2', 'S3'}), ('safari-good.html', set())):
        r = probe(os.path.join(here, f))
        got = {x.split()[0] for x in r['warns']}
        good = got == want; ok &= good
        print(f"  {'ok  ' if good else 'FAIL'} {f:18} expect {sorted(want) or 'none'} got {sorted(got) or 'none'}")
        if not good:
            for x in r['warns']: print('       ' + x)
            print('       chromium ' + json.dumps({k: r['info']['chromium'][k] for k in ('first', 'errors', 'moved')})[:300])
            print('       webkit   ' + json.dumps({k: r['info']['webkit'][k] for k in ('first', 'errors', 'moved')})[:300])
    print('SAFARI SELF-TEST ' + ('PASSED' if ok else 'FAILED'))
    return 0 if ok else 2

def main():
    a = sys.argv[1:]
    if not a: print(__doc__); return 2
    if '--self-test' in a: return self_test()
    out = a[a.index('--json') + 1] if '--json' in a else None
    try:
        r = probe(a[0])
    except Exception as e:
        print(f'note: Safari probe could not run ({str(e).splitlines()[0][:120]}); WebKit not judged')
        return 0
    for x in r['warns']: print('WARN ' + x)
    if not r['warns']:
        print(f'safari: no warnings in WebKit at {W}x{H} (same first screen, no new script errors, first tap answers)'
              ' -- WebKit engine on Linux, not an iPhone')
    if out:
        with open(out, 'w') as f: json.dump(r, f, indent=1, default=str)
    return 0

if __name__ == '__main__':
    sys.exit(main())
