"""Portable standard-library reconstruction and independent n6 certificate audit."""
import argparse
import gzip
import hashlib
import importlib
import io
import json
from pathlib import Path, PurePosixPath
import shutil
import sys
import tarfile
import tempfile

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
if not __debug__:
    raise RuntimeError('verification requires Python assertions; do not use -O')


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def checked_parts(base, metadata, logical):
    digest, total = hashlib.sha256(), 0
    for chunk in metadata:
        name = chunk['name']
        assert Path(name).name == name and '/' not in name and '\\' not in name
        packed = (base / name).read_bytes()
        assert len(packed) == chunk['compressed_bytes'] and sha(packed) == chunk['compressed_sha256']
        raw = gzip.decompress(packed)
        assert len(raw) == chunk['uncompressed_bytes'] <= 500 * 1024
        assert sha(raw) == chunk['uncompressed_sha256']
        digest.update(raw);total += len(raw)
        assert total <= logical['bytes']
        yield raw
    assert total == logical['bytes'] and digest.hexdigest() == logical['sha256']


def reconstruct_aux(root, manifest):
    raw = b''.join(checked_parts(HERE / 'aux', manifest['chunks'], manifest['logical_object']))
    expected = {member['name']: member for member in manifest['members']}
    seen = set()
    with tarfile.open(fileobj=io.BytesIO(raw), mode='r:') as archive:
        for member in archive:
            name = member.name
            pure = PurePosixPath(name)
            assert not pure.is_absolute() and '..' not in pure.parts and '\\' not in name
            assert str(pure) == name and member.isfile() and name in expected and name not in seen
            data = archive.extractfile(member).read()
            assert len(data) == expected[name]['bytes'] and sha(data) == expected[name]['sha256']
            target = root.joinpath(*pure.parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data);seen.add(name)
    assert seen == expected.keys()


class OriginalStreams:
    def __init__(self, root, base, checkpoint, prefix):
        self.root, self.base = root, base
        self.metadata = [(name, meta) for name, meta in sorted(checkpoint['streams'].items())
                         if name.startswith(prefix)]
        self.index, self.bytes, self.chain, self.handle = 0, 0, bytes(32), None

    def emit(self, record):
        assert self.index < len(self.metadata)
        name, meta = self.metadata[self.index]
        if self.handle is None:
            self.handle = (self.root / self.base / name).open('wb')
        raw = (json.dumps(record, sort_keys=True, separators=(',', ':')) + '\n').encode()
        self.bytes += len(raw)
        assert self.bytes <= meta['bytes']
        self.chain = hashlib.sha256(self.chain + raw).digest()
        self.handle.write(raw)
        if self.bytes == meta['bytes']:
            self.handle.close();self.handle = None
            assert self.chain.hex() == meta['chain_sha256']
            self.index += 1;self.bytes = 0;self.chain = bytes(32)

    def finish(self):
        assert self.index == len(self.metadata) and self.handle is None and self.bytes == 0


def expand(array):
    surface, event = array[:2]
    assert surface in (0, 1)
    if event == 0:
        if surface == 0:
            _, _, node, parent, entered, fi, used = array
            return {'event': 'open', 'node': node, 'parent': parent, 'entered_row': entered,
                    'F_index': fi, 'used': used}
        _, _, node, parent, entered, sid, am, bc, selected = array
        return {'event': 'open', 'node': node, 'parent': parent, 'entered_signature': entered,
                'skeleton_id': sid, 'A_used': am, 'B_counts': bc, 'selected_signature_ids': selected}
    if event == 1:
        _, _, node, col, candidates = array
        return ({'event': 'branch', 'node': node, 'column': col, 'candidate_row_ids': candidates}
                if surface == 0 else {'event': 'branch', 'node': node, 'A_block': col,
                                      'candidate_signature_ids': candidates})
    if event == 2:
        _, _, node, why = array
        return ({'event': 'dead', 'node': node, 'column': why} if surface == 0
                else {'event': 'dead', 'node': node, 'reason': why})
    if event == 3:
        assert surface == 0
        return {'event': 'solution', 'node': array[2], 'skeleton_id': array[3]}
    if event == 4:
        return {'event': 'close', 'node': array[2]}
    if event == 5:
        return ({'event': 'F_complete', 'F_index': array[2]} if surface == 0
                else {'event': 'skeleton_complete', 'skeleton_id': array[2]})
    raise ValueError('unknown compact semantic event')


def reconstruct_proof(root, manifest):
    proof = root / 'attempts/reduction/state-proof'
    proof.mkdir(parents=True)
    (proof / 'proof-manifest.json').write_text(json.dumps(manifest, sort_keys=True) + '\n')
    # The independent certificate checker consumes original chunk bytes.
    for metadata in manifest['artifacts'].values():
        for chunk in metadata:
            assert Path(chunk['name']).name == chunk['name'] and '/' not in chunk['name'] and '\\' not in chunk['name']
            shutil.copyfile(HERE / 'proof' / chunk['name'], proof / chunk['name'])
    h = json.loads((root / 'attempts/reduction/result/checkpoint.json').read_bytes())
    l = json.loads((root / 'attempts/reduction/result-L/checkpoint.json').read_bytes())
    assert sha((root / 'attempts/reduction/result/checkpoint.json').read_bytes()) == manifest['H_checkpoint_sha256']
    assert sha((root / 'attempts/reduction/result-L/checkpoint.json').read_bytes()) == manifest['L_checkpoint_sha256']
    streams = {0: OriginalStreams(root, Path('attempts/reduction/result'), h, 'H-tree-'),
               1: OriginalStreams(root, Path('attempts/reduction/result-L'), l, 'L-tree-')}
    pending = b''
    for raw in checked_parts(HERE / 'proof', manifest['artifacts']['semantic-tree'],
                             manifest['logical_objects']['semantic-tree']):
        lines = (pending + raw).split(b'\n')
        pending = lines.pop()
        for line in lines:
            array = json.loads(line)
            streams[array[0]].emit(expand(array))
    assert not pending
    for stream in streams.values():stream.finish()
    for family in ('cnf', 'lrat'):
        with (proof / ('logical.' + family)).open('wb') as target:
            for raw in checked_parts(HERE / 'proof', manifest['artifacts'][family],
                                     manifest['logical_objects'][family]):target.write(raw)
    # All original auxiliary streams, including skeleton bytes, are checked.
    for base, cp in (('result', h), ('result-L', l)):
        for name, metadata in cp['streams'].items():
            count, digest = 0, bytes(32)
            with (root / 'attempts/reduction' / base / name).open('rb') as source:
                for line in source:
                    count += len(line);digest = hashlib.sha256(digest + line).digest()
            assert count == metadata['bytes'] and digest.hex() == metadata['chain_sha256']


def verify(root):
    (root / 'gates').mkdir()
    sys.path.insert(0, str(HERE / 'verify'))
    h = importlib.import_module('audit_h_projection')
    l = importlib.import_module('audit_l_signatures')
    h.R = root;h.P = root / 'attempts/reduction/result'
    l.R = root;l.H = h.P;l.P = root / 'attempts/reduction/result-L'
    graphs, graph_stats = h.graph_audit()
    h_stats = h.semantic_audit(graphs['graphs'])
    l_stats = l.audit()
    certificate = importlib.import_module('check_state_certificate')
    certificate.R = root
    certificate_stats = certificate.verify()
    return {'graphs': graph_stats, 'H': h_stats, 'L': l_stats, 'certificate': certificate_stats}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--temp-root', type=Path, default=Path.cwd())
    args = parser.parse_args()
    bundle = json.loads((HERE / 'bundle.json').read_text())
    manifest = json.loads((HERE / 'proof/proof-manifest.json').read_text())
    with tempfile.TemporaryDirectory(prefix='n6-check-', dir=args.temp_root) as temporary:
        root = Path(temporary)
        reconstruct_aux(root, bundle['aux'])
        reconstruct_proof(root, manifest)
        stats = verify(root)
    print(json.dumps({'verdict': 'PORTABLE_N6_CHECKS_PASS', 'claim_status': 'unconfirmed',
                      'scope': 'n6/G189, order 16 only', 'checks': stats}, sort_keys=True))
    print('PASS')


if __name__ == '__main__':main()
