#!/bin/bash
# s9_cert.sh L [dir] : not used in the paper. k=9, Case 2 with |Left|=L (4..18), |Right|=22-L -> CaDiCaL (DRAT) -> drat-trim
d=${2:-.}; b=$d/two_9_${1}_$((22-$1)); here=$(dirname "$0")
python3 "$here/s9.py" cnf2 9 $1 $((22-$1)) $b.cnf && "$here/cert.sh" $b.cnf $b.drat
