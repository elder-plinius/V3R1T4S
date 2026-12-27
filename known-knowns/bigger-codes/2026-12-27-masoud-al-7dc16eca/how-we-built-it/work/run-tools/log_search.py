"""Run one search from the repository root and record its reproducibility files."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import platform
import resource
import shlex
import shutil
import subprocess
import sys
import time


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def checksum(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def repository_path(path):
    actual = path.resolve()
    try:
        return str(actual.relative_to(Path.cwd().resolve()))
    except ValueError:
        return str(actual)


def write_manifest(path, details):
    partial = path.with_suffix(".json.tmp")
    partial.write_text(json.dumps(details, indent=2) + "\n")
    partial.replace(path)


def snapshot(path, run_path, folder):
    dest = run_path / folder / path.name
    dest.parent.mkdir(exist_ok=True)
    shutil.copy2(path, dest)
    return {"path": repository_path(path), "sha256": checksum(dest), "snapshot": str(dest.relative_to(run_path))}


def record(args, argv, log):
    executable = Path(shutil.which(argv[0]) or argv[0])
    settings = {
        "cell": dict(zip(("n", "d", "w"), args.cell)),
        "method": args.method,
        "parameters": args.parameters,
        "command": argv,
        "shell_command": shlex.join(["env", *args.env, *argv]) if args.env else shlex.join(argv),
        "environment_overrides": dict(pair.split("=", 1) for pair in args.env),
        "working_directory": str(Path.cwd()),
        "repository_revision": args.revision or subprocess.check_output(
            ["git", "rev-parse", "HEAD"], text=True
        ).strip(),
        "platform": platform.platform(),
        "cpu_model": next((line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                           if line.startswith("model name")), platform.machine()),
        "hardware_threads_available": len(os.sched_getaffinity(0)),
        "input": snapshot(args.input, args.run_dir, "inputs"),
        "other_inputs": [snapshot(path, args.run_dir, "inputs") for path in args.extra_input],
        "output": repository_path(args.output),
        "executable": {"path": repository_path(executable), "sha256": checksum(executable)},
        "sources": [snapshot(path, args.run_dir, "sources") for path in args.source],
        "compile_command": args.compile_command,
        "log": repository_path(log),
        "status": "running",
    }
    return settings


def finish(args, manifest_path, details, exit_code):
    details.update(status="finished", ended_at=now(), exit_code=exit_code)
    measure_path = Path(details["log"])
    details["log_sha256"] = checksum(measure_path)
    if measure_path.resolve().parent != args.run_dir.resolve():
        copied_log = args.run_dir / "search.log"
        shutil.copy2(measure_path, copied_log)
        details["log_snapshot"] = copied_log.name
    details["candidate_generated"] = args.output.exists()
    if details["candidate_generated"]:
        details["output_sha256"] = checksum(args.output)
        verification_path = args.run_dir / "verification.log"
        with verification_path.open("w") as target:
            verify = subprocess.run(
                [sys.executable, "verify.py", str(args.output), *(str(value) for value in args.cell)],
                stdout=target,
                stderr=subprocess.STDOUT,
            )
        result = verification_path.read_text().strip()
        print(result, flush=True)
        details.update(verified=verify.returncode == 0 and result.startswith("OK"), verification=result)
        if details["verified"]:
            details["verified_output_snapshot"] = snapshot(args.output, args.run_dir, "outputs")
    write_manifest(manifest_path, details)
    return details.get("verified", True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--cell", nargs=3, type=int, required=True)
    parser.add_argument("--method", required=True)
    parser.add_argument("--parameter", dest="parameters", action="append", default=[])
    parser.add_argument("--env", action="append", default=[])
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--extra-input", type=Path, action="append", default=[])
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--source", type=Path, action="append", default=[])
    parser.add_argument("--compile-command")
    parser.add_argument("--adopt-log", type=Path)
    parser.add_argument("--started-at")
    parser.add_argument("--revision")
    parser.add_argument("--finish", type=int)
    parser.add_argument("--timeout", type=float)
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()

    manifest_path = args.run_dir / "run.json"
    if args.finish is not None:
        data = json.loads(manifest_path.read_text())
        verified = finish(args, manifest_path, data, args.finish)
        sys.exit(args.finish or (0 if verified else 2))

    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not command:
        parser.error("supply the search command after --")
    if args.adopt_log is None and args.output.exists():
        parser.error("output already exists, use a new path")
    args.run_dir.mkdir(parents=True)
    log = args.adopt_log or args.run_dir / "search.log"
    data = record(args, command, log)
    data["started_at"] = args.started_at or now()
    if args.adopt_log:
        write_manifest(manifest_path, data)
        return

    total_memory_kib = int(Path("/proc/meminfo").read_text().splitlines()[0].split()[1])
    limit_bytes = (total_memory_kib * 9 // 10) * 1024
    resource.setrlimit(resource.RLIMIT_AS, (limit_bytes, limit_bytes))
    data["memory_address_space_limit_bytes"] = limit_bytes
    if args.timeout:
        data["timeout_seconds"] = args.timeout
    write_manifest(manifest_path, data)
    start = time.monotonic()
    outside = ["/usr/bin/time", "-v"]
    if args.timeout:
        outside.extend(["timeout", "--kill-after=5s", f"{args.timeout}s"])
    with log.open("w") as target:
        environment = dict(os.environ) | data["environment_overrides"]
        result = subprocess.run(
            [*outside, *command], stdout=target, stderr=subprocess.STDOUT, env=environment
        )
    data["elapsed_seconds"] = round(time.monotonic() - start, 3)
    verified = finish(args, manifest_path, data, result.returncode)
    sys.exit(result.returncode or (0 if verified else 2))


if __name__ == "__main__":
    main()
