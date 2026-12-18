#!/usr/bin/env python3
"""Stream-extract any 3-gamete Perfect Phylogeny DNA WCNF (new h-format or old p wcnf) into compact problem + meta files."""
import concurrent.futures, glob, json, lzma, os, sys

BASE = "WORKSPACE/scans/2026-12-14-charlie-xai-dna"
DNA_INST = "WORKSPACE/scans/2026-12-14-andy-dna-bin/inst"

SPECS = {
    "525bb7b659": (100, 100, 247704136203892),
    "2d655dead8": (500, 100, 822716631543200),
    "3e7323d788": (500, 100, 1074978844960238),
    "719f76d24f": (500, 100, 940717590198992),
    "a14e900d27": (500, 100, 384590591060481),
    "af8c165964": (500, 100, 1497973685335542),
    "b772801028": (500, 100, 1144513018168104),
    "26cbedb22d": (300, 300, 1547430962711202),
    "4a7a9159c6": (300, 300, 4572868207305600),
    "df6db306ef": (300, 300, 3164173709717367),
}

def extract_one(h10):
    N, M, bar = SPECS[h10]
    inst = glob.glob(f"{DNA_INST}/{h10}*.wcnf.xz")[0]
    NM = N * M
    TRI_START = NM + 1
    TRI_END = NM + 3 * (M * (M - 1) // 2)
    neg_pairs = []
    neg_to_mat = {}
    raw_softs = []
    nv = 0
    top = None
    nh = ns = 0
    first_tri_neg = None

    with lzma.open(inst, "rt") as f:
        for ln in f:
            s = ln.strip()
            if not s or s[0] == "c": continue
            if s[0] == "p":
                t = s.split()
                nv = max(nv, int(t[2]))
                if len(t) >= 5: top = int(t[4])
                continue
            toks = s.split()
            lits = [int(x) for x in toks[1:-1]]
            for x in lits:
                ax = abs(x)
                if ax > nv: nv = ax
            is_h = (toks[0] == "h") or (top is not None and int(toks[0]) >= top)
            if not is_h:
                ns += 1
                assert len(lits) == 1
                raw_softs.append((int(toks[0]), lits[0]))
            else:
                nh += 1
                if len(lits) == 2 and lits[0] > 0 and lits[1] > 0:
                    a, b = lits[0], lits[1]
                    if a <= NM and b > TRI_END:
                        neg_pairs.append((a, b))
                        neg_to_mat[b] = a
                elif len(lits) == 3 and first_tri_neg is None and lits[0] < 0 and lits[1] < 0 and lits[2] < 0:
                    first_tri_neg = lits

    assert first_tri_neg == [-(NM + 1), -(NM + 2), -(NM + 3)], f"{h10}: unexpected tri var start {first_tri_neg}"
    c0 = [[0] * M for _ in range(N)]
    c1 = [[0] * M for _ in range(N)]
    for w, lit in raw_softs:
        v = abs(lit)
        if lit > 0:
            if v <= NM:
                c = (v - 1) // M; m = (v - 1) % M
                c0[c][m] += w
            else:
                mv = neg_to_mat[v]
                c = (mv - 1) // M; m = (mv - 1) % M
                c1[c][m] += w
        else:
            assert v <= NM
            c = (v - 1) // M; m = (v - 1) % M
            c1[c][m] += w

    prob_path = f"{BASE}/tools/dna_{h10}.txt"
    with open(prob_path, "w") as out:
        out.write(f"{N} {M}\n")
        out.write(" ".join(["0"] * M) + "\n")
        for c in range(N):
            for m in range(M):
                if c0[c][m] or c1[c][m]:
                    out.write(f"{c} {m} {c0[c][m]} {c1[c][m]}\n")

    json.dump({"h10": h10, "nv": nv, "N": N, "M": M, "bar": bar, "nh": nh, "ns": ns, "TRI_START": TRI_START, "neg_pairs": neg_pairs},
              open(f"{BASE}/tools/dna_{h10}_meta.json", "w"))
    return f"[{h10}] N={N} M={M} nv={nv} nh={nh} ns={ns} neg_pairs={len(neg_pairs)} bar={bar}"

if __name__ == "__main__":
    targets = sys.argv[1:] if len(sys.argv) > 1 else list(SPECS.keys())
    with concurrent.futures.ProcessPoolExecutor(max_workers=3) as ex:
        for res in ex.map(extract_one, targets):
            print(res, flush=True)
