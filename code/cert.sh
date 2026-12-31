#!/bin/bash
# cert.sh CNF DRAT : solve CNF with CaDiCaL (binary DRAT proof), verify the proof with drat-trim.
# Set CADICAL and DRAT_TRIM if the two programs are not on the PATH. Prints verdicts, times, size.
C=${CADICAL:-cadical}; D=${DRAT_TRIM:-drat-trim}; cnf=$1; drat=$2
t0=$(date +%s); r=$($C -q -n "$cnf" "$drat"); t1=$(date +%s)
v=none; [ "$r" = "s UNSATISFIABLE" ] && v=$($D "$cnf" "$drat" -t 400000 2>&1 | tr '\r' '\n' | grep '^s ')
echo "$(basename "$cnf" .cnf) solver: $r $((t1-t0))s proof $(stat -c %s "$drat") B drat-trim: $v $(( $(date +%s)-t1 ))s"
