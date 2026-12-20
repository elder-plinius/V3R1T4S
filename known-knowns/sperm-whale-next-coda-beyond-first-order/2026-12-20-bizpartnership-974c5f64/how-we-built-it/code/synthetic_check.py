"""Known positive / known negative for the cross-speaker test, on synthetic dialogue files in the real format."""
import csv, os, random, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__))
import whalelib as wl

def make(path, copy_prob, seed):
    rng = random.Random(seed)
    hdr = ["REC", "nClicks", "Duration"] + ["ICI%d" % i for i in range(1, 29)] + ["Whale", "TsTo"]
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(hdr)
        for r in range(150):
            rep = [(rng.randint(3, 10), rng.uniform(0.3, 1.6)) for _ in range(4)]   # recording repertoire
            ts, prev, who = 0.0, None, "1"
            for k in range(rng.randint(10, 30)):
                if prev is not None and who != prev[2] and rng.random() < copy_prob:
                    n, d = prev[0], prev[1]                                       # B echoes A
                else:
                    n, d = rng.choice(rep)
                    d *= rng.uniform(0.97, 1.03)
                ts += rng.uniform(0.5, 4.0)
                w.writerow(["sim%03d" % r, n, "%.4f" % d] + [0] * 28 + [who, "%.4f" % ts])
                prev = (n, d, who)
                who = who if rng.random() < 0.3 else ("2" if who == "1" else "1")

for name, cp in (("known_positive", 0.7), ("known_negative", 0.0)):
    path = os.path.join(tempfile.gettempdir(), "v3r1t4s_syn_%s.csv" % name)
    make(path, cp, 7)
    streams, fold = wl.load(path)
    pos = wl.test_positions(streams)
    real = [p["adj"] for p in pos]
    probs, _ = wl.run_models(streams, fold, pos, real, models=("self", "full"))
    g = wl.ce_bits(probs["self"]) - wl.ce_bits(probs["full"])
    lo, hi = wl.paired_bootstrap(pos, probs["self"], probs["full"], n=2000)
    ctrl = []
    for s in range(1, 21):
        oc, _ = wl.control_other(streams, pos, s)
        pc, _ = wl.run_models(streams, fold, pos, oc, models=("full",))
        ctrl.append(wl.ce_bits(probs["self"]) - wl.ce_bits(pc["full"]))
    print("%s: positions %d  G %.4f  CI [%.4f, %.4f]  best of 20 controls %.4f  beats all %s"
          % (name, len(pos), g, lo, hi, max(ctrl), g > max(ctrl)))
