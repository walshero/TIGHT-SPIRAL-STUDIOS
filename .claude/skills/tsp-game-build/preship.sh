#!/usr/bin/env bash
# TSP-GAME-BUILD PRESHIP — one command, every gate, in order.
# Owns no gates. Calls the hub's own scripts so there is one canon for each check.
#   1. studio-belt.sh <file>         ticks 1-14, one-file preflight mode
#   2. preship-contrast-gate.py      text-token contrast arithmetic (not in the belt)
#   3. studio-senses/player-clear.py no text over the moving character (founder rule 2026-11-10);
#      NOT ARMED (exit 0, named) for a game with no window.__tspPlayer hook yet
#   4. build-card-gate.py            a director signed this build's card (founder rule 2026-12-15:
#      "a director on every bud. And a producer."). The producer's --live check runs at promotion.
#   5. art-gate.py                   art lane (founder ruling 2026-08-01): no unprovenanced scene SVG.
#      Added 2026-12-15: it ran only in safe-push.sh, so a direct push shipped 7 panels that fail it.
# Exit 0 = SHIP. Exit 1 = HALT, does not ship. Exit 2 = refused (bad input / gate missing).
# A gate that is missing is a HALT, never a skip: a blind gate must not read as clean.
set -uo pipefail

HUB="$(git -C "$(dirname "${BASH_SOURCE[0]}")" rev-parse --show-toplevel 2>/dev/null)"
if [ -z "${HUB}" ] || [ ! -f "${HUB}/studio-belt.sh" ]; then
  echo "PRESHIP: cannot find the hub (studio-belt.sh). REFUSING. Exit 2."; exit 2
fi
if [ $# -lt 1 ]; then
  echo "usage: preship.sh <file.html> [more.html ...]"; exit 2
fi

cd "${HUB}"
verdict=0
for f in "$@"; do
  if [ ! -f "$f" ]; then
    echo "PRESHIP: $f does not exist. REFUSING. Exit 2."; exit 2
  fi
  md5=$(md5sum "$f" | cut -c1-8); bytes=$(wc -c < "$f" | tr -d ' ')
  echo "======================================================================"
  echo "PRESHIP  $f   md5 ${md5}   ${bytes} B"
  echo "======================================================================"

  echo "-- 1/5 belt, one-file mode --"
  bash studio-belt.sh "$f" > /tmp/preship-belt.$$ 2>&1; belt=$?
  # One line per tick: HALT or pass. Tick 12 STALE-HALT is "reported, not armed" per the
  # belt's own arming rule, so it is shown as REPORT, not counted as a refusal.
  awk '
    function emit() { if (t!="") print (h ? "  HALT    " : (r ? "  REPORT  " : "  pass    ")) t }
    /^-- tick/   { emit(); t=$0; sub(/^-- /,"",t); sub(/ --$/,"",t); h=0; r=0; next }
    /^BELT:/     { emit(); t=""; print "  " $0; next }
    /STALE-HALT/ { r=1; next }
    /HALT/       { h=1 }
  ' /tmp/preship-belt.$$
  echo "  (full belt detail: bash studio-belt.sh $f)"
  rm -f /tmp/preship-belt.$$

  echo "-- 2/5 preship-contrast-gate --"
  python3 preship-contrast-gate.py "$f" 2>&1 | tail -4; contrast=${PIPESTATUS[0]}

  echo "-- 3/5 player-clear (messages never cover the moving character) --"
  python3 studio-senses/player-clear.py "$f" 2>&1 | tail -8; clear=${PIPESTATUS[0]}

  echo "-- 4/5 build card (director signed before the edit) --"
  python3 build-card-gate.py "$f" 2>&1 | tail -8; card=${PIPESTATUS[0]}

  echo "-- 5/5 art-gate (MJ lane, legal photo, or studio-cut proved; never bare scene SVG) --"
  python3 art-gate.py "$f" 2>&1 | tail -6; art=${PIPESTATUS[0]}

  if [ $belt -ne 0 ] || [ $contrast -ne 0 ] || [ $clear -ne 0 ] || [ $card -ne 0 ] || [ $art -ne 0 ]; then
    echo "VERDICT  HALT  $f  (belt=$belt contrast=$contrast player-clear=$clear card=$card art=$art). Does not ship."
    verdict=1
  else
    echo "VERDICT  SHIP  $f  md5 ${md5}"
  fi
done
exit $verdict
