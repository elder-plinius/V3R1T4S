"""Summarize one stage: python -I report.py STAGE -> results/STAGE.md"""
import json, sys, collections, os
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = sys.argv[1]
D = [json.loads(l) for l in open(f"{B}/logs/{S}.jsonl")]; R = [d for d in D if d.get("event") == "done"]
W = [d for d in R if d["win"]]; P = [d for d in R if d["proven_opt"] and not d["win"]]
better = [d for d in R if not d["win"] and d["best"] is not None and d["prev"] not in ("", None) and d["best"] < int(d["prev"])]
none = [d for d in R if d["best"] is None]
L = [f"# Stage {S} results ({len(R)} instances)", "",
     f"- Wins (checked cost below the bar = min(MSE best, best public)): {len(W)}",
     f"- Proven optimal at the bar (closed, no win possible): {len(P)}",
     f"- Improved our own best but still not below the bar: {len(better)}",
     f"- No valid answer in this run: {len(none)}", "",
     "| instance | family | size | bar | MSE best | before | now | result |", "|---|---|---|---|---|---|---|---|"]
def res(d):
    if d["win"]: return "**WIN**"
    if d["proven_opt"]: return "proven optimal"
    if d["best"] is None: return "no answer"
    return f"+{round((d['best']-d['bar'])/max(d['bar'],1)*100,3)}%"
for d in sorted(R, key=lambda d: (not d["win"], not d["proven_opt"], d["family"])):
    L.append(f"| {d['h10']} | {d['family'][:30]} | {d['size']} | {d['bar']} | {d['B']} | {d['prev']} | {d['best']} | {res(d)} |")
os.makedirs(f"{B}/results", exist_ok=True); open(f"{B}/results/{S}.md", "w").write("\n".join(L) + "\n")
print("\n".join(L[:7])); print("wins:", [(d['h10'], d['family'], d['best'], d['bar']) for d in W]); print("proven:", collections.Counter(d['family'] for d in P))
