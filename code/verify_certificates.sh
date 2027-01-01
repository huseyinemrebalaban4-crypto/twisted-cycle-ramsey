#!/bin/bash
# verify_certificates.sh [--present] [NAME...] : end-to-end check of the shipped certificates.
# For each NAME: regenerate the CNF with the shipped programs, compare it byte by byte with the shipped CNF,
# unpack the shrunk DRAT proof and verify it with drat-trim against the REGENERATED CNF.
#
# Without arguments the script checks the complete list of 32 certificates of the package. A certificate or formula
# that is missing counts as a failure, so an incomplete package cannot pass.
# With --present it checks only the certificates that are present (for a package without the k=9 proof).
# With names it checks exactly those names.
# Needs python3, xz, drat-trim (set DRAT_TRIM if it is not on the PATH). Exit code 0 iff everything is verified.
here=$(cd "$(dirname "$0")" && pwd); C=$here/../certificates; D=${DRAT_TRIM:-drat-trim}
expected="S9_C1"; for k in $(seq 10 22); do expected="$expected S${k}_C1 S${k}_C2"; done
expected="$expected k5n12 k6n15 k7n19 k8n22 k9n25"                      # 1 + 26 + 5 = 32 names
mode=names
if [ "$1" = "--present" ]; then mode=present; shift; fi
if [ $# -eq 0 ]; then
  if [ $mode = present ]; then set -- $(ls "$C"/drat/*.drat.xz 2>/dev/null | xargs -n1 basename | sed 's/\.drat\.xz//' | sort -V)
  else mode=complete; set -- $expected; fi
fi
if ! command -v "$D" > /dev/null 2>&1; then echo "drat-trim not found (looked for '$D'); set DRAT_TRIM" >&2; exit 2; fi
if [ $# -eq 0 ]; then echo "no certificates found" >&2; echo "verified 0, failed 0"; exit 1; fi
w=$(mktemp -d); bad=0; ok=0
for n in "$@"; do
  if [ ! -f "$C/cnf/$n.cnf.xz" ] || [ ! -f "$C/drat/$n.drat.xz" ]; then
    echo "$n MISSING (certificates/cnf/$n.cnf.xz or certificates/drat/$n.drat.xz)"; bad=$((bad+1)); continue
  fi
  "$here/make_cnf.sh" $n $w/$n.cnf > /dev/null; xz -dc "$C/cnf/$n.cnf.xz" > $w/shipped.cnf; xz -dc "$C/drat/$n.drat.xz" > $w/$n.drat
  same=DIFFERENT; [ -s $w/$n.cnf ] && cmp -s $w/$n.cnf $w/shipped.cnf && same=identical
  t=$(date +%s); v=$($D $w/$n.cnf $w/$n.drat -i -t 400000 2>&1 | tr '\r' '\n' | grep -E '^s ')
  echo "$n CNF $same, drat-trim: ${v:-no verdict} ($(( $(date +%s)-t )) s)"
  if [ $same = identical ] && [ "$v" = "s VERIFIED" ]; then ok=$((ok+1)); else bad=$((bad+1)); fi; rm -f $w/*
done; rmdir $w; echo "verified $ok, failed $bad"
if [ $mode = complete ] && [ $ok -ne 32 ]; then echo "incomplete: expected 32 verified certificates"; exit 1; fi
[ $bad -eq 0 ]
