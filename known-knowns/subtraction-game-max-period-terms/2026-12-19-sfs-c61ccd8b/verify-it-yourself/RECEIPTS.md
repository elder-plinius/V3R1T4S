# Offline verification receipt

NUMERICAL. From a clean copy on 2026-12-19 UTC I ran the following command at low priority. The run started at 22:01:19 UTC and ended at 22:04:18 UTC. Elapsed time including compilation was 179.18 seconds.

```sh
sh verify-it-yourself/run_checks.sh
```

```text
witness 2 5 7 8 9 11 13 15 17 20 21 24 26 27 onset 108 period 10400 proper divisor shifts rejected 35
window through 16777216
window through 33554432
window through 50331648
window through 67108864
window sets 67108864 bins 1590 maximum 10400 multiplicity 1
replay through 16777216
replay through 33554432
replay through 50331648
replay through 67108864
replay sets 67108864 bins 1590 maximum 10400 multiplicity 1
controls: 400
best_control: 308
real: 10400
real_beats_all_controls: yes
command: python3 -B how-we-built-it/control_check.py
PASS
```
