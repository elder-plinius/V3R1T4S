#!/bin/sh
# Download the three Sutton-Chen table pages and the three points/all.tar archives outside the package.
# Run from the package folder. Cache: V3R_CACHE, default $HOME/.cache/v3r1t4s-sc-p2.
# Existing cached files are verified and reused; a mismatching cached file is an error and is not replaced.
# --offline: verify and prepare from the cache only, with no network access.
# --cache-dir: print the absolute cache directory (used by the checker).
set -u
export PYTHONDONTWRITEBYTECODE=1
case "${V3R_CACHE:-}" in
  "") ;;
  /*) ;;
  *) V3R_CACHE="$PWD/$V3R_CACHE"; export V3R_CACHE ;;
esac
cd "$(dirname "$0")/.." || exit 1
command -v python3 >/dev/null 2>&1 || { echo "FETCH CHECK FAILED: python3 is required" >&2; exit 1; }
exec python3 - "$@" <<'PY'
import datetime, fcntl, hashlib, os, re, shutil, subprocess, sys, tarfile, tempfile, time

PKG = os.path.realpath(os.getcwd())
BASE_URL = "https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/SC"
SOURCES = [
    ("12-6", "table.12-6.html", "12-6/table.12-6.html", "d30f405535fc02a94df4817b57b34566172f9f13746dd07ee19f690d8a1b225f"),
    ("12-6", "all_12-6.tar", "12-6/points/all.tar", "c04ef5ed5a4e942c583a62f5b2d7feea063b437cd76d41249a7dabf50bee5630"),
    ("9-6", "table.9-6.html", "9-6/table.9-6.html", "4c528a7d92090ff0b192c73110c062aae1661e837389076218dc93b0f185c138"),
    ("9-6", "all_9-6.tar", "9-6/points/all.tar", "dbf789d3ec82e7359de24b45f3588f961679507e2cbba21a85b096e118bd95d3"),
    ("10-8", "table.10-8.html", "10-8/table.10-8.html", "d85a6071b0d9751d003544de25fb9e249d192d8df86ad1f444759db2bde8c952"),
    ("10-8", "all_10-8.tar", "10-8/points/all.tar", "4f9ebbaab0deb87cb4a867209af3768c2459cba45cc649582a814bfeeb781f0c"),
]

def fail(msg):
    sys.stdout.flush()
    print("FETCH CHECK FAILED: " + msg, file=sys.stderr, flush=True)
    raise SystemExit(1)

def inside(path, parent):
    return path == parent or path.startswith(parent + os.sep)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def read_regular(path):
    if os.path.islink(path) or not os.path.isfile(path):
        fail("not a regular file: " + os.path.basename(path))
    with open(path, "rb") as f:
        return f.read()

def verify(data, name, want, origin):
    got = sha(data)
    if got != want:
        fail("%s %s sha256 %s differs from pinned %s" % (origin, name, got, want))

def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def atomic_write(path, data):
    d = os.path.dirname(path)
    fd, tmp = tempfile.mkstemp(prefix=".write-", dir=d)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)

def ensure_dir(path):
    if os.path.islink(path):
        fail("cache subdirectory is a symlink: " + os.path.basename(path))
    os.makedirs(path, exist_ok=True)

def main():
    args = sys.argv[1:]
    if args not in ([], ["--offline"], ["--cache-dir"]):
        fail("unknown arguments")
    cache = os.environ.get("V3R_CACHE")
    if not cache:
        home = os.environ.get("HOME")
        if not home or not os.path.isabs(home):
            fail("HOME is unavailable; set V3R_CACHE to a directory outside the package")
        cache = os.path.join(home, ".cache", "v3r1t4s-sc-p2")
    cache = os.path.realpath(cache)
    if inside(cache, PKG):
        fail("cache directory must be outside the package")
    if args == ["--cache-dir"]:
        print(cache)
        return 0
    offline = args == ["--offline"]
    if offline and not os.path.isdir(cache):
        fail("cache directory is missing; offline check cannot download")
    os.makedirs(cache, exist_ok=True)

    lockpath = os.path.join(cache, ".lock")
    fd = os.open(lockpath, os.O_CREAT | os.O_RDWR | getattr(os, "O_NOFOLLOW", 0), 0o600)
    with os.fdopen(fd, "r+") as lock:
        deadline = time.monotonic() + 60
        while True:
            try:
                fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except OSError:
                if time.monotonic() >= deadline:
                    fail("timed out waiting for another process using the cache")
                time.sleep(0.2)
        prepare(cache, offline)
    print("FETCH CHECK: OK")
    return 0

def download(cache, name, url, want, tmp):
    blocked = os.path.join(cache, "blocked.txt")
    if os.path.lexists(blocked):
        fail("an earlier request from this cache was blocked; PENDING TABLE CHECK. "
             "No request was made. Remove blocked.txt from the cache only after a human has checked the source")
    out = os.path.join(tmp, "download")
    hdr = os.path.join(tmp, "headers")
    for p in (out, hdr):
        if os.path.exists(p):
            os.unlink(p)
    cmd = ["curl", "-q", "-sS", "--fail", "--retry", "0", "--connect-timeout", "20", "--max-time", "60",
           "--proto", "=https", "-A", "V3R1T4S-verifier", "-D", hdr, "-o", out,
           "-w", "%{http_code}", url]
    try:
        r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=65)
    except subprocess.TimeoutExpired:
        fail("request timed out: " + url + "; not retried")
    except OSError as e:
        fail("cannot run curl: " + str(e))
    code = r.stdout.decode("ascii", "replace").strip()
    body = open(out, "rb").read() if os.path.isfile(out) else b""
    headers = open(hdr, "rb").read().decode("latin-1").lower() if os.path.isfile(hdr) else ""
    print("%s HTTP %s %s sha256 %s" % (now(), code or "000", url, sha(body)), flush=True)
    challenge = "cf-mitigated: challenge" in headers
    if sha(body) != want:
        low = body[:200000].decode("latin-1").lower()
        challenge = challenge or any(s in low for s in (
            "cf-chl-", "challenge-platform", "just a moment...", "<title>attention required",
            "captcha", "verify you are human", "checking your browser"))
    if code in ("401", "403", "429", "503") or challenge:
        atomic_write(os.path.join(cache, "blocked.txt"),
                     ("%s blocked request: HTTP %s %s\n" % (now(), code, url)).encode())
        fail("blocked request or challenge page (HTTP %s): %s; stopped without retry; PENDING TABLE CHECK"
             % (code or "000", url))
    if r.returncode != 0 or code != "200":
        detail = r.stderr.decode("utf-8", "replace").strip()
        fail("unsuccessful request: HTTP %s, curl exit %d, %s%s; stopped without retry"
             % (code or "000", r.returncode, url, (": " + detail) if detail else ""))
    verify(body, name, want, "downloaded")
    atomic_write(os.path.join(cache, name), body)
    return body

def prepare(cache, offline):
    start = time.monotonic()
    downloaded = 0
    data = {}
    # Check every existing cached download before making any network request.
    for v, name, suffix, want in SOURCES:
        path = os.path.join(cache, name)
        if os.path.lexists(path):
            body = read_regular(path)
            verify(body, name, want, "cached")
            data[name] = body
    missing = [s[1] for s in SOURCES if s[1] not in data]
    if missing and offline:
        fail("cached files missing: " + ", ".join(missing) + "; offline check cannot download")

    blocked = os.path.join(cache, "blocked.txt")
    if missing and os.path.lexists(blocked):
        fail("an earlier request from this cache was blocked; PENDING TABLE CHECK. "
             "No request was made. Remove blocked.txt from the cache only after a human has checked the source")

    tmp = tempfile.mkdtemp(prefix=".fetch-", dir=cache)
    try:
        for v, name, suffix, want in SOURCES:
            if name not in data:
                data[name] = download(cache, name, BASE_URL + "/" + suffix, want, tmp)
                downloaded += 1
            else:
                print("cached %s" % name, flush=True)
            print("  %s sha256 %s (matches pinned)" % (name, want), flush=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    fetched_time = time.monotonic() - start

    dest = os.path.join(cache, "data")
    ensure_dir(dest)
    ensure_dir(os.path.join(dest, "points"))
    expected = set()

    def place(rel, content):
        expected.add(rel)
        path = os.path.join(dest, rel)
        if os.path.lexists(path):
            if read_regular(path) != content:
                fail("extracted cached file data/%s differs from the verified download" % rel)
        else:
            if offline:
                fail("extracted cached file data/%s is missing" % rel)
            atomic_write(path, content)

    for v in ("12-6", "9-6", "10-8"):
        ensure_dir(os.path.join(dest, "points", v))
        place("table.%s.html" % v, data["table.%s.html" % v])
        wanted = {"points/%d" % n for n in range(3, 81)}
        seen = set()
        with tarfile.open(os.path.join(cache, "all_%s.tar" % v), "r:") as archive:
            for m in archive.getmembers():
                if m.isdir() and m.name.rstrip("/") == "points":
                    continue
                if not m.isfile() or m.name not in wanted or m.name in seen:
                    fail("unexpected member in all_%s.tar: %s" % (v, m.name))
                seen.add(m.name)
                f = archive.extractfile(m)
                if f is None:
                    fail("unreadable member in all_%s.tar: %s" % (v, m.name))
                place("points/%s/%s" % (v, m.name.split("/")[1]), f.read())
        if seen != wanted:
            fail("all_%s.tar does not contain exactly points/3 through points/80" % v)

    actual = set()
    for d, dirs, fs in os.walk(dest):
        for name in dirs:
            if os.path.islink(os.path.join(d, name)):
                fail("symlink in extracted cache")
        for name in fs:
            actual.add(os.path.relpath(os.path.join(d, name), dest))
    if actual != expected:
        fail("extracted cache contains unexpected or missing files")
    print("baseline preparation: %d downloaded, %d reused from cache; 234 point files ready" %
          (downloaded, 6 - downloaded))
    print("timing: fetch and verify %.2f seconds; extract and verify %.2f seconds" %
          (fetched_time if downloaded else 0.0, time.monotonic() - start - (fetched_time if downloaded else 0.0)),
          flush=True)

if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, tarfile.TarError) as e:
        # Do not print absolute cache paths into verification receipts.
        fail("%s%s" % (type(e).__name__, (": " + str(e.strerror)) if getattr(e, "strerror", None) else ": " + str(e)))
PY
