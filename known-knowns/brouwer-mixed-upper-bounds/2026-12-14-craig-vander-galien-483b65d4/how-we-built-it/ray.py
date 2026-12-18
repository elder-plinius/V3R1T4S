"""Round the conic ray directly and use the pair-count identities to absorb rounding errors."""

from strong import ExtraSearch, np, Path, json, sys, conic
from collections import defaultdict, Counter


class Direct(ExtraSearch):
    def emit(self, z, slices):
        m = self.m
        K = len(m.D)
        scale = 10**58
        weighted = []
        for tag, w, norm, row in zip(self.tags, z[1:], self.weights, self.rows):
            if tag[0] != "E" and w <= 0:
                continue
            v = round(float(w / norm) * scale)
            if v:
                weighted.append((v, tag, abs(float(w))))
        start = 1 + len(m.T) + len(self.rows)
        for t, ii, jj, mode, G, B in slices:
            Z = np.zeros((len(G), len(G)))
            Z[ii, jj] = z[start : start + len(ii)] * np.where(ii == jj, 1.0, 1 / np.sqrt(2))
            start += len(ii)
            vals, F = np.linalg.eigh(Z, UPLO="U")
            for val, u in zip(vals, F.T):
                if val <= 0:
                    continue
                f = t * u
                h = 1.0e15 / max(abs(f))
                v = [0] * K
                for i, x in zip(G, f):
                    v[i] = round(float(x * h))
                w = round(float(val / (h * h)) * scale)
                if w:
                    weighted.append((w, ["S", *mode, v], float(val)))
        assert start == len(z)
        mult = Counter(r for r, x, y, i, j, k in m.items)
        linear = {str(tag): v for tag, v in m.linear()}
        for cutoff in [1e-9, 1e-13, 0.0]:
            total = [0] * len(m.T)
            terms = []
            blocks = defaultdict(list)
            for w, tag, a in weighted:
                if a < cutoff:
                    continue
                terms.append([w, tag])
                if tag[0] == "S":
                    blocks[tuple(tag[1:4])].append((w, tag[-1]))
                elif tag[0] == "I":
                    V = tag[1]
                    for i, v in enumerate(V):
                        total[i] -= w * v
                    blocks[0, 0, 0].append((w, V))
                else:
                    for i, v in linear[str(tag)].items():
                        total[i] += w * v
            for mode, vecs in blocks.items():
                sums = {}
                for r, i, j, c in m.block(*mode):
                    if (i, j) not in sums:
                        sums[i, j] = sum(w * v[i] * v[j] for w, v in vecs)
                    total[r] += sums[i, j] * c
            # First pay for residuals on all-distinct orbits. Then use E_0 to
            # pay for what is left at each non-zero pair distance.
            e = max([0] + [-(-total[r] // mult[r]) for r in range(K, len(total))])
            a = max(total[1:K]) + (m.M - 2) * e
            margin = -total[0] - (m.M - 1) * a
            print("round", cutoff, len(terms), margin / scale, flush=True)
            if margin > 0:
                for i, k in enumerate(m.D):
                    w = -e if i else -a
                    if w:
                        terms.append([w, ["E", *k]])
                # The stored residual rule allows negative coefficients. With
                # these exact corrections the largest off-diagonal is zero.
                return dict(exclude=m.M, margin=margin, terms=terms)


if __name__ == "__main__":
    t, M, its, path = sys.argv[1:5]
    r = conic(Direct(t, int(M)), int(its))
    if r:
        Path(path).write_text(json.dumps({t: r}, separators=(",", ":")) + "\n")
