#!/bin/bash
# trim_cert.sh CNF DRAT OUT : shrink a DRAT proof with drat-trim (core lemmas, binary), verify the shrunk proof again
# against the same CNF, compress it with xz to OUT.xz. Set DRAT_TRIM if drat-trim is not on the PATH.
D=${DRAT_TRIM:-drat-trim}; cnf=$1; drat=$2; out=$3
v1=$($D "$cnf" "$drat" -t 400000 -C -l "$out" 2>&1 | tr '\r' '\n' | grep -E '^s ')
v2=$($D "$cnf" "$out" -i -t 400000 2>&1 | tr '\r' '\n' | grep -E '^s ')
raw=$(stat -c%s "$drat"); tr=$(stat -c%s "$out"); h=$(sha256sum "$out" | cut -d' ' -f1); hc=$(sha256sum "$cnf" | cut -d' ' -f1)
xz -T2 -6 -f "$out"; echo "$(basename "$cnf" .cnf) original: $v1 ($raw B) trimmed: $v2 ($tr B, xz $(stat -c%s "$out.xz") B) sha256(cnf) $hc sha256(trimmed) $h"
