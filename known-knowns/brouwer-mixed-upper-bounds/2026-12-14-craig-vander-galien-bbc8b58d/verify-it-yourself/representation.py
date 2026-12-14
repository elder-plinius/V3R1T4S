"""Check this one cell without trusting any external index."""
import hashlib, json, lzma, sys
from pathlib import Path
import spectral as engine

cell, upper, method = 'N(8,6,3)', 8316, 'shell'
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
    assert digest == "bbc8b58dc3a1f7ffe109ce93e8802b7b57a8ee0945cfd5ed12f63b2318d0b61c"
    print("representation", cell, "<=", upper, "rows", len(obj["proof"]["terms"]), "margin", obj["proof"]["margin"])
