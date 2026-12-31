while pgrep -f "house.py" >/dev/null; do sleep 5; done
for e in 12,13,25,34,45 12,14,25,34,35 12,15,24,34,35 14,15,23,25,34; do
 for n in $(seq 13 24); do r=$(python3 diag.py $n 400 1 $e); echo "$r"; echo "$r" | grep -q " SAT" || break; done; done; echo IDONE
