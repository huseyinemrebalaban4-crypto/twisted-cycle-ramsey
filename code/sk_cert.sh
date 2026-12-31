#!/bin/bash
# sk_cert.sh k i [dir] : CNF of the statement S^i_k -> CaDiCaL (DRAT) -> drat-trim
d=${3:-.}; b=$d/S${1}_C$2; here=$(dirname "$0")
python3 "$here/sk2.py" cnf $2 $1 $b.cnf && "$here/cert.sh" $b.cnf $b.drat
