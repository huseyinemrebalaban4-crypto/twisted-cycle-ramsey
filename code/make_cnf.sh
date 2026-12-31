#!/bin/bash
# make_cnf.sh NAME OUT : regenerate one formula of the paper. NAME = k5n12 k6n15 k7n19 k8n22 k9n25 (the formula Phi_k(n))
# or S<k>_C<i> (the statement S^i_k). The output is byte-identical to certificates/cnf/NAME.cnf.xz.
here=$(dirname "$0"); n=$1
if [[ $n =~ ^k([0-9]+)n([0-9]+)$ ]]; then python3 "$here/enc.py" ${BASH_REMATCH[1]} ${BASH_REMATCH[2]} "$2"
elif [[ $n =~ ^S([0-9]+)_C([12])$ ]]; then python3 "$here/sk2.py" cnf ${BASH_REMATCH[2]} ${BASH_REMATCH[1]} "$2"
else echo "unknown name $n" >&2; exit 1; fi
