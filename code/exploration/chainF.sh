while pgrep -f "classes.py 19" >/dev/null; do sleep 5; done
cp c7classes.txt cf18.txt
for n in 18 17 16 15 14 13; do
 python3 classes.py $n logs/c7_n$n.txt 3 900 cf$n.txt; grep '|UNSAT|' logs/c7_n$n.txt | cut -d'|' -f1 > cf$((n-1)).txt
 echo "n=$n: $(cut -d'|' -f2 logs/c7_n$n.txt | sort | uniq -c | tr -s ' \n' ' ')"
done; echo CHAIN DONE
