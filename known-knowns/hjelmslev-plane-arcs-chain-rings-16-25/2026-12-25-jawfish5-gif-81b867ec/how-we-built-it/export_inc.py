#!/usr/bin/env python3
import json
for name in ["G4", "S4", "T4", "Z25", "S5"]:
    with open(f"planes/{name}.json") as f:
        d = json.load(f)
    P = len(d["points"])
    L = len(d["lines"])
    deg = len(d["line_pts"][0])
    with open(f"planes/{name}.inc", "w") as out:
        out.write(f"{P} {L} {deg}\n")
        for lp in d["line_pts"]:
            out.write(" ".join(map(str, lp)) + "\n")
print("Exported .inc files OK")
