set -euo pipefail
ulimit -t 180
ulimit -c 0
ulimit -f 340000
cd replay
orig=../../../claim
compare(){ cmp "$1" "$orig/$1"; echo "identical $1"; }
tools/cadical --version
for name in literal lines; do "$PY" -B "$name.py" 12 19 candidates/half19.txt; done
for path in attempts/packing/code/{rows,clique,family,pivot} attempts/cover/code/{residual,rotate} proof/B/pairs checks/overlaps; do
 c++ -std=c++17 -O3 "$path".cpp -o "${path##*/}"
done
./rows 12 8 7 8
./pivot 12 8
for k in 7 8; do
 cmp data/n12-k$k.bin data/pivot-12-$k.bin
 compare data/n12-k$k.bin
 compare data/pivot-12-$k.bin
done
./rotate 2 943 25000 19 100000 regenerated.txt
cmp candidates/half19.txt regenerated.txt
./clique 16 0 105 0 attempts/packing/A16.bin > ../clique.log
tail -1 ../clique.log
compare attempts/packing/A16.bin
./residual attempts/packing/A16.bin proof/A/supports.txt 11
compare proof/A/supports.txt
./overlaps
./family data/pivot-12-7.bin attempts/packing/tiny.txt 3 190 > ../tiny.log
compare attempts/packing/tiny.txt
"$PY" -B attempts/packing/code/compare.py
./pairs
compare proof/B/groups.txt
"$PY" -B proof/A/controls.py
compare proof/A/slice.txt
"$PY" -B proof/A/table.py whole19 slice19 20
"$PY" -B proof/B/color.py whole19 slice19 20
for m in A B; do
 if [[ $m = A ]]; then t=tree-; s=check; else t=; s=test; fi
 for tag in whole19 slice19 20; do
  base=proof/$m/$t$tag
  compare "$base.cnf"
  log="$m-$t$tag"
  status=0
  if [[ $tag = 20 ]]; then
    tools/cadical -q "$base.cnf" "../$m.new.drat" > "../$log.log" || status=$?
    echo "$log exit $status"; [[ $status = 20 ]]
    cmp "../$log.log" "jobs/$log-cert.out"
    for run in new saved; do
      proof="../$m.new.drat"
      if [[ $run = saved ]]; then proof="proof/$m/$log-cert.drat"; fi
      tools/drat-trim "$base.cnf" "$proof" > "../$m.$run.trim" 
      echo "$m $run"; tail -c 420 "../$m.$run.trim"
      grep -q 's VERIFIED' "../$m.$run.trim"
    done
    cmp "../$m.new.drat" "proof/$m/$log-cert.drat"
    echo "$m identical DRAT"
  else
    tools/cadical -q --plain --forcephase --no-phase "$base.cnf" > "../$log.log" || status=$?
    echo "$log exit $status"; [[ $status = 10 ]]
    cmp "../$log.log" "jobs/$log-$s.out"
    "$PY" -B proof/model.py "$m" "$t$tag" "../$log.log"
    compare "$base-0.txt"
    ../definition 19 "$base-0.txt"
  fi
 done
done
echo COMPLETE
