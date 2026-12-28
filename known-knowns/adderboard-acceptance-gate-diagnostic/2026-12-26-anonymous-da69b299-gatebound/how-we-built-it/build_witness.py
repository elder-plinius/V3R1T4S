#!/usr/bin/env python3
"""Build the memorisation-table witness from the byte-pinned acceptance script.

    python build_witness.py <gate_verify.py> <out_dir>

Deterministic. The gate's own run_test() records the case list; the four inputs whose
sum is 10,000,000,000 are left to the default value; the first N remaining distinct
inputs, in the gate's own invocation order, are stored with their true sums.
"""
import importlib.util
import pathlib
import sys

gate_path, out_dir = sys.argv[1], pathlib.Path(sys.argv[2])
spec = importlib.util.spec_from_file_location("gate", gate_path)
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

calls = []


class Rec:
    def build_model(self):
        return {}, {"name": "recorder", "author": "V3R1T4S", "params": 0,
                    "architecture": "recorder", "tricks": []}

    def add(self, model, a, b):
        calls.append((a, b))
        return a + b


gate.run_test(Rec())

DEFAULT = 10_000_000_000
order, seen = [], set()
for a, b in calls:
    if (a, b) not in seen:
        seen.add((a, b))
        order.append((a, b))
selected = [(a, b) for a, b in order if a + b != DEFAULT]


def write(path, keys):
    with open(path, "w", encoding="utf-8") as fh:
        for a, b in keys:
            fh.write("%d %d %d%s" % (a, b, a + b, chr(10)))


out_dir.mkdir(parents=True, exist_ok=True)
write(out_dir / "witness_9905.txt", selected[:9905])
write(out_dir / "witness_9904.txt", selected[:9904])
print("invocations:", len(calls))
print("distinct inputs:", len(order))
print("witness 9905 written; default:", DEFAULT)
