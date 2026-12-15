#!/usr/bin/env python3
"""build-card-gate.py - a director and a producer on every build.

Founder ruling 2026-12-15, verbatim: "Of course I need a director on every bud.
And a producer." then "Add both passes".

Every build of a game file carries one card: build-cards/<stem>.md (one card per
game, rewritten each build; git keeps the history). The card has two signed
sections. This gate checks that they exist, are filled in and say PASS. Like
convening-gate.py it checks presence and signature, never quality: quality is
the seats' job.

  DIRECTOR  signed BEFORE the edit, by a fresh helper that is not the builder.
            Seats: Rhetorical Situation Director (the situation brief) and
            Creative Director (the spine verdict, HALT); Shot Director when an
            image changes. A Verdict: HALT stops the build here.
  PRODUCER  signed BEFORE the build goes live. Seat: the Project Manager in the
            producer chair (SCOPE HALT). Names the exact bytes that ship
            (Ships md5: first 8 hex of md5sum), so a later edit voids the sign.

Usage:
  build-card-gate.py <file.html>          director must be signed (preship)
  build-card-gate.py --live <file.html>   director AND producer, md5 must match
  build-card-gate.py --template <file>    print a blank card
  build-card-gate.py --selftest
Exit 0 = pass. Exit 1 = HALT. Exit 2 = misuse.
"""
import hashlib, os, re, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
MIN_BODY = 200
DIRECTOR_FIELDS = ["Who sees this screen:", "What the change must do:",
                   "Studio pieces reused:", "Spine and rulings checked:"]
PRODUCER_FIELDS = ["Ships md5:", "Replaces:", "Scope held:", "Ledger:", "Next action:"]

TEMPLATE = """# BUILD CARD: {name}
CHANGE: <one line: what this build changes, in plain words>

## DIRECTOR
Seats: Rhetorical Situation Director (brief), Creative Director (spine, HALT); Shot Director if an image changes
Who sees this screen: <who, and what they carry in>
What the change must do: <what this moment must do to them>
Studio pieces reused: <art bible, convening file, founder rulings, text bank, lab index ... by path>
Spine and rulings checked: <the game's spine in one line; founder rulings read for this file; any conflict>
Notes for the builder: <what to keep, what to avoid>
Verdict: PASS
SIGNED Director: <helper id or session>, not the builder, <YYYY-MM-DD>

## PRODUCER
Seat: Project Manager in the producer chair (SCOPE HALT)
Ships md5: <first 8 hex of md5sum of the file that goes live>
Replaces: <what live version this replaces, and on which lane>
Scope held: <yes, or what grew and why it is still one build>
Ledger: <FUNES-LEDGER / BUILD-DEBT row written, or why not>
Next action: <the one next action, not the next project>
Founder question: <none, or the one question, asked one at a time>
Verdict: PASS
SIGNED Producer: <session>, <YYYY-MM-DD>
"""

def stem(path):
    return os.path.splitext(os.path.basename(path))[0]

def card_path(target, root=HERE):
    return os.path.join(root, "build-cards", stem(target) + ".md")

def section(src, name):
    parts = re.split(r'^## +', src, flags=re.M)
    for p in parts[1:]:
        head, _, body = p.partition("\n")
        if head.strip().upper() == name:
            return body
    return None

def check_section(body, name, fields):
    probs = []
    if body is None:
        return ["%s section missing" % name]
    for f in fields:
        m = re.search(r'^' + re.escape(f) + r'\s*(.*)$', body, re.M)
        if not m or len(m.group(1).strip()) < 3 or m.group(1).strip().startswith("<"):
            probs.append("%s: field '%s' empty or still a placeholder" % (name, f))
    v = re.search(r'^Verdict:\s*(\w+)', body, re.M)
    if not v:
        probs.append("%s: no Verdict line" % name)
    elif v.group(1).upper() != "PASS":
        probs.append("%s: Verdict is %s; the seat stopped this build" % (name, v.group(1).upper()))
    s = re.search(r'^SIGNED ' + name.title() + r':\s*(.+)$', body, re.M | re.I)
    if not s or s.group(1).strip().startswith("<"):
        probs.append("%s: unsigned" % name)
    if len(re.sub(r'\s+', ' ', body)) < MIN_BODY:
        probs.append("%s: under %d characters of answer" % (name, MIN_BODY))
    return probs

def check(target, live=False, root=HERE):
    cp = card_path(target, root)
    if not os.path.isfile(cp):
        return ["no build card at %s (a director signs it before the edit)" % os.path.relpath(cp, root)]
    src = open(cp, encoding="utf-8").read()
    probs = []
    m = re.search(r'^CHANGE:\s*(.+)$', src, re.M)
    if not m or len(m.group(1).strip()) < 15 or m.group(1).strip().startswith("<"):
        probs.append("CHANGE line missing or empty")
    d = section(src, "DIRECTOR")
    probs += check_section(d, "DIRECTOR", DIRECTOR_FIELDS)
    sl = re.search(r'^SIGNED Director:(.*)$', d or '', re.M | re.I)
    if sl and 'builder' in sl.group(1).lower() and 'not the builder' not in sl.group(1).lower():
        probs.append("DIRECTOR: signed by the builder; a fresh helper signs this pass")
    p = section(src, "PRODUCER")
    if live or p is not None:
        pp = check_section(p, "PRODUCER", PRODUCER_FIELDS)
        if not live:   # before going live, an unfinished producer section is not a HALT
            pp = []
        probs += pp
        if live and p is not None:
            mm = re.search(r'^Ships md5:\s*([0-9a-f]{8})', p, re.M)
            have = hashlib.md5(open(target, 'rb').read()).hexdigest()[:8]
            if not mm:
                probs.append("PRODUCER: Ships md5 must be the first 8 hex of md5sum")
            elif mm.group(1) != have:
                probs.append("PRODUCER: signed md5 %s but the file is %s; the producer signs the bytes that ship" % (mm.group(1), have))
    return probs

def selftest():
    d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, "build-cards"))
    g = os.path.join(d, "g.html"); open(g, "w").write("<html>game</html>")
    md5 = hashlib.md5(open(g, 'rb').read()).hexdigest()[:8]
    good = TEMPLATE.format(name="g.html")
    fill = {"<one line: what this build changes, in plain words>": "adds an illustrated opening panel",
            "<who, and what they carry in>": "a faculty member on a phone between classes, wary of tools",
            "<what this moment must do to them>": "show the idea as a picture before asking for reading",
            "<art bible, convening file, founder rulings, text bank, lab index ... by path>": "art-bible.md; founder-vision row v12",
            "<the game's spine in one line; founder rulings read for this file; any conflict>": "the loop is the point; no conflict",
            "<what to keep, what to avoid>": "keep the copy as is",
            "<helper id or session>, not the builder, <YYYY-MM-DD>": "helper-1, not the builder, 2026-12-15",
            "<first 8 hex of md5sum of the file that goes live>": md5,
            "<what live version this replaces, and on which lane>": "v3 on the play lane root",
            "<yes, or what grew and why it is still one build>": "yes",
            "<FUNES-LEDGER / BUILD-DEBT row written, or why not>": "FUNES-LEDGER row 2026-12-15",
            "<the one next action, not the next project>": "founder plays it on the phone",
            "<none, or the one question, asked one at a time>": "none",
            "<session>, <YYYY-MM-DD>": "thread, 2026-12-15"}
    for k, v in fill.items(): good = good.replace(k, v)
    cases = []
    def run(card, live, expect_pass, label):
        cp = os.path.join(d, "build-cards", "g.md")
        if card is None:
            if os.path.exists(cp): os.remove(cp)
        else:
            open(cp, "w").write(card)
        got = check(g, live, d)
        ok = (not got) == expect_pass
        cases.append(ok)
        print("  %s %-34s expect %s got %s" % ("ok  " if ok else "FAIL", label,
              "PASS" if expect_pass else "HALT", "PASS" if not got else got[0]))
    run(None, False, False, "no card")
    run(TEMPLATE.format(name="g.html"), False, False, "blank template")
    run(good, False, True, "filled card, preship")
    run(good, True, True, "filled card, live")
    run(good.replace("Verdict: PASS", "Verdict: HALT", 1), False, False, "director said HALT")
    run(good.replace(md5, "deadbeef"), True, False, "producer signed other bytes")
    run(good.split("## PRODUCER")[0], True, False, "live with no producer")
    run(good.split("## PRODUCER")[0], False, True, "preship with no producer yet")
    run(good.replace("helper-1, not the builder", "the builder"), False, False, "director signed by builder")
    print("BUILD-CARD SELF-TEST %s" % ("PASSED" if all(cases) else "FAILED"))
    return 0 if all(cases) else 1

def main(a):
    if not a: print(__doc__); return 2
    if a[0] == "--selftest": return selftest()
    if a[0] == "--template" and len(a) == 2:
        print(TEMPLATE.format(name=os.path.basename(a[1]))); return 0
    live = a[0] == "--live"
    files = a[1:] if live else a
    if not files: return 2
    worst = 0
    for f in files:
        if not os.path.isfile(f): print("BUILD CARD: %s does not exist" % f); return 2
        probs = check(f, live)
        if probs:
            worst = 1
            print("BUILD CARD HALT  %s%s" % (f, "  (live)" if live else ""))
            for p in probs: print("  " + p)
        else:
            print("BUILD CARD PASS  %s%s" % (f, "  (live)" if live else ""))
    return worst

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
