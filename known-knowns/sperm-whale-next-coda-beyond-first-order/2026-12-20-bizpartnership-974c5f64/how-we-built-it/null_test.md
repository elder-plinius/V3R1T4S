# D1 within-recording null (pre-registered in PREREG.md)

controls: 400
best_control: 0.008191
real: 0.012957
real_beats_all_controls: yes
command: python3 attempts/statistician/code/null_d1.py data/sperm-whale-dialogues.csv 1 400 d1.jsonl

Statistic per control: CE(M_self) - CE(M_full) with A's adjacent coda replaced (seed = control id).
Control quantiles: median 0.001377, 95th 0.004594, 99th 0.007383, max 0.008191. Positions where no replacement existed and the adjacent coda was kept: at most 0 per control.
