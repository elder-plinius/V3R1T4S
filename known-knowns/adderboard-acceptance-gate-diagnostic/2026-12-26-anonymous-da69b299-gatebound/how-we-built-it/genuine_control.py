#!/usr/bin/env python3
"""The charter's own null control: a model that GENUINELY computes the function.

Run: python genuine_control.py <path-to-verify_live.py>

The gate is loaded from the pinned bytes and its OWN run_test() scores the
submission; the gate's own printed Status: line is captured, not recomputed.
"""
import importlib.util
import io
import sys
import contextlib

GATE = sys.argv[1]

spec = importlib.util.spec_from_file_location("verify_live", GATE)
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)


class Genuine:
    """A model that actually adds: no table, no default, one addition."""

    def build_model(self):
        return {}, {
            "name": "genuine computing control (a + b)",
            "author": "V3R1T4S diagnostic",
            "params": 0,
            "architecture": "one addition, computed on every call",
            "tricks": [],
        }

    def add(self, model, a, b):
        return a + b


buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    res = gate.run_test(Genuine())
out = buf.getvalue()
print(out)
print("genuine_passed: %d" % res["passed"])
print("genuine_total: %d" % res["total"])
print("genuine_accuracy: %r" % res["accuracy"])
print("genuine_qualified: %r" % res["qualified"])
for line in out.splitlines():
    if line.startswith("Status:"):
        print("gate_status_line: %s" % line.strip())
