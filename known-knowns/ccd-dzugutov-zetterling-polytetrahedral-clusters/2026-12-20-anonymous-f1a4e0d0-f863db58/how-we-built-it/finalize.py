"""Certify a points file (lib/certify.py) and write the polished object as xyz (float64 repr coordinates) plus a JSON
record. usage: finalize.py points_file out_xyz out_json"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dz, certify
X0 = dz.read_points(sys.argv[1]); res, X = certify.certify(X0)
with open(sys.argv[2], 'w') as f:
    f.write('%d\nmodified-Dzugutov N=%d E=%s (30-digit polish; coordinates as float64 repr)\n' % (len(X), len(X), res['energy']))
    for p in X: f.write('X %r %r %r\n' % (float(p[0]), float(p[1]), float(p[2])))
json.dump(res, open(sys.argv[3], 'w'), indent=1); print(json.dumps(res))
