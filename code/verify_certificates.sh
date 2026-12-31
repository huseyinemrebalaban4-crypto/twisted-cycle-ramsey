#!/bin/bash
# verify_certificates.sh [NAME...] : end-to-end check of the shipped certificates (default: all that are present).
# For each NAME: regenerate the CNF with the shipped programs, compare it byte by byte with the shipped CNF,
# unpack the shrunk DRAT proof and verify it with drat-trim against the REGENERATED CNF.
# Needs python3, xz, drat-trim (set DRAT_TRIM if it is not on the PATH). Exit code 0 iff everything is verified.
here=$(cd "$(dirname "$0")" && pwd); C=$here/../certificates; D=${DRAT_TRIM:-drat-trim}; w=$(mktemp -d); bad=0; ok=0
[ $# -eq 0 ] && set -- $(ls "$C"/drat/*.drat.xz | xargs -n1 basename | sed 's/\.drat\.xz//' | sort -V)
for n in "$@"; do
  "$here/make_cnf.sh" $n $w/$n.cnf > /dev/null; xz -dc "$C/cnf/$n.cnf.xz" > $w/shipped.cnf; xz -dc "$C/drat/$n.drat.xz" > $w/$n.drat
  same=DIFFERENT; cmp -s $w/$n.cnf $w/shipped.cnf && same=identical
  t=$(date +%s); v=$($D $w/$n.cnf $w/$n.drat -i -t 400000 2>&1 | tr '\r' '\n' | grep -E '^s '); 
  echo "$n CNF $same, drat-trim: ${v:-no verdict} ($(( $(date +%s)-t )) s)"
  if [ $same = identical ] && [ "$v" = "s VERIFIED" ]; then ok=$((ok+1)); else bad=$((bad+1)); fi; rm -f $w/*
done; rmdir $w; echo "verified $ok, failed $bad"; [ $bad -eq 0 ]
