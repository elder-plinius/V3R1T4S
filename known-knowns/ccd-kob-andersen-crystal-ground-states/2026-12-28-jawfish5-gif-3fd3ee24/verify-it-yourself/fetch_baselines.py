#!/usr/bin/env python3
"""Download Cambridge Cluster Database calibration baselines into an external cache.
Every file, downloaded or cached, must match its pinned SHA-256.
Usage: python3 fetch_baselines.py [path-output-file]
"""
import hashlib
import os
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

BASE = "https://www-wales.ch.cam.ac.uk/~wales/CCD/NEW_BINARY_LJ_MINIMA/"
PINNED = {
    "BLJ_60_prim.ascii": "473197c6e1b56581433c816c569ec0bc39c72e29c84a51a1ff5ebcc6a2479650",
    "BLJ_256_prim.ascii": "cedba77dfdf6627a882a42ede5935a87b2dddf77bd15ab644f2bc8777048064b",
    "BLJ_320_prim.ascii": "b9844df8e11f97565c0c95a33158ee00fcec57abd4b23d9b10032a7cbf7201c3",
}
PKG = Path(__file__).resolve().parent.parent


class FetchError(Exception):
    pass


def verify(name, data, where):
    got = hashlib.sha256(data).hexdigest()
    if got != PINNED[name]:
        raise FetchError("SHA-256 MISMATCH for %s (%s): got %s, expected pinned %s" % (name, where, got, PINNED[name]))


def download(url):
    req = urllib.request.Request(url, headers={"User-Agent": "V3R1T4S-verifier"})
    deadline = time.monotonic() + 30
    with urllib.request.urlopen(req, timeout=15) as resp:
        if resp.status != 200:
            raise FetchError("HTTP %s for %s" % (resp.status, url))
        chunks = []
        size = 0
        while True:
            if time.monotonic() > deadline:
                raise FetchError("download timed out: %s" % url)
            chunk = resp.read1(65536)
            if not chunk:
                break
            size += len(chunk)
            if size > 1024 * 1024:
                raise FetchError("download exceeds 1 MiB: %s" % url)
            chunks.append(chunk)
        return b"".join(chunks)


def main():
    root = os.environ.get("XDG_CACHE_HOME")
    if not root:
        home = os.environ.get("HOME")
        if not home:
            raise FetchError("neither XDG_CACHE_HOME nor HOME is set")
        root = os.path.join(home, ".cache")
    cache = Path(root).expanduser().resolve() / "v3r1t4s-kob-andersen"
    cache = cache.resolve()
    if cache == PKG or PKG in cache.parents:
        raise FetchError("cache directory must be outside the package: %s" % cache)
    cache.mkdir(parents=True, exist_ok=True)

    for name in PINNED:
        dest = cache / name
        url = BASE + name
        if os.path.lexists(dest):
            if dest.is_symlink() or not dest.is_file():
                raise FetchError("cached baseline is not a regular file: %s" % dest)
            verify(name, dest.read_bytes(), "cached file %s; remove it to download again" % dest)
            source = "cached"
        else:
            data = download(url)
            verify(name, data, url)
            fd, tmp = tempfile.mkstemp(prefix="download-", suffix=".tmp", dir=str(cache))
            try:
                with os.fdopen(fd, "wb") as fh:
                    fh.write(data)
                os.replace(tmp, dest)
            finally:
                if os.path.lexists(tmp):
                    os.unlink(tmp)
            source = "downloaded"
        print("CCD baseline %s: %s, sha256 %s (matches pinned)" % (name, source, PINNED[name]))

    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(str(cache) + "\n", encoding="utf-8")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("FAILED to obtain CCD baselines: %s" % exc, file=sys.stderr)
        sys.exit(1)
