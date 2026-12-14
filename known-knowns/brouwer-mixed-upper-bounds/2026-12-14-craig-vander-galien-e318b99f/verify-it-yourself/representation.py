"""Check this one cell without trusting any external index."""
import hashlib, json, lzma, sys
from pathlib import Path
import spectral as engine

cell, upper, method = 'N(5,7,3)', 3246, 'shell'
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
    assert digest == "e318b99fe7b691e5e2771ce4aa9962c58355b8446e201baefd82c80aaf955f84"
    print("representation", cell, "<=", upper, "rows", len(obj["proof"]["terms"]), "margin", obj["proof"]["margin"])
