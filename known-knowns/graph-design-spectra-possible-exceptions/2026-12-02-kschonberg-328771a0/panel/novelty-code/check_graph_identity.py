"""Independent literal Table 1 identity and neighboring-cell comparison.

Source: Forbes--Griggs, Designs for graphs with six vertices and ten edges II,
Table 1, published page 113, https://oro.open.ac.uk/88005/1/88005VOR.pdf .
This checks graph identity, not the candidate nonexistence certificate.
"""
import itertools
import json
from pathlib import Path

TABLE = {
    "n3/G177": [(5,3),(5,2),(5,1),(4,3),(4,2),(4,1),(6,1),(3,2),(3,1),(2,1)],
    "n6/G189": [(6,2),(6,3),(6,1),(5,2),(5,3),(5,1),(4,2),(4,3),(4,1),(2,1)],
    "n8/G190": [(6,4),(6,2),(6,1),(5,3),(5,2),(5,1),(4,2),(4,1),(3,2),(3,1)],
    "n10/G178": [(4,3),(4,2),(4,5),(4,1),(6,1),(3,2),(3,5),(3,1),(2,5),(2,1)],
    "n13/G187": [(6,4),(6,3),(6,1),(5,3),(5,2),(5,1),(4,2),(4,1),(3,1),(2,1)],
}
CLAIM = {(0,1),(0,3),(0,4),(0,5),(1,3),(1,4),(1,5),(2,3),(2,4),(2,5)}

def normalized(edges):
    return {tuple(sorted((a-1,b-1))) for a,b in edges}

def degree(edges):
    return [sum(v in edge for edge in edges) for v in range(6)]

def iso_maps(edges):
    maps = []
    for p in itertools.permutations(range(6)):
        mapped = {tuple(sorted((p[a],p[b]))) for a,b in edges}
        if mapped == CLAIM:
            maps.append(list(p))
    return maps

records = []
for name, literal in TABLE.items():
    edges = normalized(literal)
    maps = iso_maps(edges)
    d = degree(edges)
    low = {v for v in range(6) if d[v] == 3}
    records.append({"graph": name, "edges_zero_based": sorted(edges), "degree_sequence": sorted(d, reverse=True),
                    "isomorphisms_to_claim": len(maps), "first_isomorphism": maps[0] if maps else None,
                    "edges_between_degree3_vertices": sum(a in low and b in low for a,b in edges)})
assert normalized(TABLE["n6/G189"]) == CLAIM
assert all((r["isomorphisms_to_claim"] > 0) == (r["graph"] == "n6/G189") for r in records)
assert CLAIM == {(a,b) for a in (0,1,2) for b in (3,4,5)} | {(0,1)}
result = {"source": "https://oro.open.ac.uk/88005/1/88005VOR.pdf", "table": "Table 1, page 113",
          "claimed_host_order": 16, "host_edges": 16*15//2, "graph_edges": len(CLAIM),
          "required_blocks": (16*15//2)//len(CLAIM), "comparisons": records,
          "result": "PASS: exact n6/G189 identity; neighboring graphs are not isomorphic"}
output = Path(__file__).with_name("graph-identity-output.json")
output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, sort_keys=True))
