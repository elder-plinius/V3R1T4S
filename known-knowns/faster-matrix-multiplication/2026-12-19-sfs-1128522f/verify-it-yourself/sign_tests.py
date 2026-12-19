"""Every one-occurrence sign flip should fail. Coherent wire negations should pass.
Exercise the unpinned arithmetic verifiers, not just the file digest.
"""
from pathlib import Path
import json
import sys
import exact
import unit_pairs
from collections import Counter

def verify(z):
    exact.check(z,261,262)
    unit_pairs.verify(json.dumps(z).encode(),False)

def negatives(z):
    tested=0
    for k in "uvw":
        why=Counter()
        for row in z[k+"_fresh"]+z[k]:
            for t in row:
                t["value"]*=-1
                for method in ("symbolic","unit"):
                    try:
                        if method=="symbolic":
                            exact.check(z,261,262)
                        else:
                            unit_pairs.verify(json.dumps(z).encode(),False)
                    except ValueError as e:
                        why[method,str(e).split()[0]]+=1
                    else:
                        raise RuntimeError("Accepted a single inversion")
                tested+=1
                t["value"]*=-1
        print(k,"rejection categories",sorted(why.items()),flush=True)
    print("Sign inversions rejected by each checker",tested)
    verify(z)

def positives(z):
    tests=0
    for k,n in zip("uvw",(12,42,65)):
        for j,r in enumerate(z[k+"_fresh"]):
            uses=[t for row in z[k+"_fresh"][j+1:]+z[k] for t in row if t["index"]==n+j]
            exact.require(uses,"Unreferenced")
            group=r+uses
            for t in group:t["value"]*=-1
            verify(z)
            tests+=1
            for t in group:t["value"]*=-1
        print(k,"all register negations accepted",len(z[k+"_fresh"]),flush=True)
    for t in range(65):
        z["u"][t][0]["value"]*=-1
        z["v"][t][0]["value"]*=-1
        verify(z)
        tests+=1
        z["u"][t][0]["value"]*=-1
        z["v"][t][0]["value"]*=-1
    print("Coherent sign changes accepted by each checker",tests)
    verify(z)

if __name__=="__main__":
    z=exact.load(sys.argv[1])
    check=json.dumps(z)
    verify(z)
    negatives(z)
    positives(z)
    exact.require(check==json.dumps(z),"Test mutated original")
    print("PASS")
