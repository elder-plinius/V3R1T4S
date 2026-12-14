"""Check this one cell without trusting any external index."""
import hashlib, json, lzma, sys
from pathlib import Path
import spectral as engine

cell, upper, method = 'N(4,9,3)', 12847, 'shell'
def check(obj):
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    assert obj["cell"] == cell and obj["method"] == method
    proof = obj["proof"]
    assert proof["exclude"] == upper + 1
    assert engine.check(cell, proof) == upper
    assert proof["margin"] > 0

if __name__ == "__main__":
    raw = Path(sys.argv[1]).read_bytes()
    obj = json.loads(lzma.decompress(raw) if False else raw)
    check(obj)
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == "e3915a0df9572a319fd18af1f873c267ee0c8db7de5232928b04956a0fd0063e"
    print("representation", cell, "<=", upper, "rows", len(obj["proof"]["terms"]), "margin", obj["proof"]["margin"])
