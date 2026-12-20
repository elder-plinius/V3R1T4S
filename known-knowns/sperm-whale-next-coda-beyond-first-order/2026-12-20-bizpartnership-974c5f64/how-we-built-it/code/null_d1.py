"""D1 null: rerun the full pipeline with A's adjacent coda replaced by a random same-stream coda of another whale."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import whalelib as wl

data, start, end, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
streams, fold = wl.load(data)
pos = wl.test_positions(streams)
base, _ = wl.run_models(streams, fold, pos, [p["adj"] for p in pos], models=("self",))
ce_self = wl.ce_bits(base["self"])
done = set()
if os.path.exists(out):
    done = {json.loads(l)["seed"] for l in open(out) if l.strip()}
with open(out, "a") as fh:
    for seed in range(start, end + 1):
        if seed in done:
            continue
        oc, kept = wl.control_other(streams, pos, seed)
        pc, _ = wl.run_models(streams, fold, pos, oc, models=("full",))
        fh.write(json.dumps({"seed": seed, "G": ce_self - wl.ce_bits(pc["full"]), "kept": kept}) + "\n")
        fh.flush()
