#!/usr/bin/env python3
"""Master verification and reproducibility runner for manthedan/lonely-runner.

Stdlib-only and safe under `python3 -OB` (zero asserts, zero binary floats, zero eval/exec).
"""
import argparse
import concurrent.futures
import hashlib
import json
import os
import pathlib
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time

NATIVE_DIR = pathlib.Path(__file__).resolve().parent
REPO_ROOT = NATIVE_DIR.parent
REPLAYS_DIR = NATIVE_DIR / "replays"
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
SAFE_WAVE_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]*$")


def _fmt_elapsed(elapsed_ns):
    """Format nanoseconds as 'S.CCs' using integer arithmetic only."""
    centis = elapsed_ns // 10_000_000
    secs = centis // 100
    rem = centis % 100
    return f"{secs}.{rem:02d}s"


def _sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        while True:
            chunk = stream.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def _is_safe_relpath(rel_path):
    if not isinstance(rel_path, str) or not rel_path:
        return False
    if "\\" in rel_path or "\x00" in rel_path:
        return False
    pure = pathlib.PurePosixPath(rel_path)
    if pure.is_absolute() or pathlib.PureWindowsPath(rel_path).anchor:
        return False
    if not pure.parts or ".." in pure.parts or str(pure) != rel_path:
        return False
    return True


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def _invalid_number(token):
    raise ValueError(f"invalid JSON number {token}")


def _wave_files(wave):
    """Inventory regular files without following links, including directory links."""
    files = set()
    for base, dirs, names in os.walk(wave, onerror=_raise_walk_error):
        for name in dirs + names:
            path = pathlib.Path(base) / name
            if path.is_symlink() or not (path.is_dir() or path.is_file()):
                raise ValueError(f"unsupported link or special file: {path}")
            if name in names:
                files.add(path.relative_to(wave).as_posix())
    return files


def _raise_walk_error(error):
    raise error


def verify_manifests(replays_dir=REPLAYS_DIR):
    """Verify every subdirectory under replays_dir has a valid manifest.json and exact SHA256s."""
    replays_dir = pathlib.Path(replays_dir)
    start_ns = time.monotonic_ns()
    errors = []
    dir_count = 0
    file_count = 0

    if not replays_dir.is_dir():
        return {
            "ok": False,
            "dirs": 0,
            "files": 0,
            "elapsed_ns": time.monotonic_ns() - start_ns,
            "elapsed": _fmt_elapsed(time.monotonic_ns() - start_ns),
            "errors": [f"{replays_dir}: missing replays directory"],
        }

    subdirs = sorted(p for p in replays_dir.iterdir() if p.is_symlink() or p.is_dir())
    if not subdirs:
        errors.append("no replay directories")
    for wave_dir in subdirs:
        dir_count += 1
        if wave_dir.is_symlink():
            errors.append(f"{wave_dir.name}: symlinked wave")
            continue
        try:
            inventory = _wave_files(wave_dir)
        except (OSError, ValueError) as exc:
            errors.append(str(exc))
            continue
        manifest_path = wave_dir / "manifest.json"
        if not manifest_path.is_file():
            errors.append(f"{wave_dir.name}: missing manifest.json")
            continue
        try:
            data = json.loads(manifest_path.read_text(encoding="utf-8"),
                              object_pairs_hook=_unique_object, parse_constant=_invalid_number,
                              parse_float=str)
        except (OSError, ValueError, RecursionError) as exc:
            errors.append(f"{wave_dir.name}/manifest.json: invalid JSON ({exc})")
            continue
        if not isinstance(data, dict) or not isinstance(data.get("files"), dict):
            errors.append(f"{wave_dir.name}/manifest.json: expected object with 'files' mapping")
            continue
        if data.get("wave_id") != wave_dir.name or not data["files"]:
            errors.append(f"{wave_dir.name}: missing/wrong wave_id or empty files")
        for extra in sorted(inventory - {"manifest.json"} - data["files"].keys()):
            errors.append(f"{wave_dir.name}: unlisted file {extra}")
        wave_root = wave_dir.resolve()
        for rel_path, expected in data["files"].items():
            file_count += 1
            if not _is_safe_relpath(rel_path) or rel_path == "manifest.json":
                errors.append(f"{wave_dir.name}/manifest.json: unsafe path {rel_path!r}")
                continue
            if not isinstance(expected, str) or not SHA256_RE.fullmatch(expected):
                errors.append(
                    f"{wave_dir.name}/manifest.json: invalid sha256 for {rel_path!r}: {expected!r}"
                )
                continue
            target = wave_dir / rel_path
            if rel_path not in inventory:
                errors.append(f"{wave_dir.name}/{rel_path}: missing file listed in manifest.json")
                continue
            try:
                target.resolve(strict=True).relative_to(wave_root)
            except (OSError, RuntimeError, ValueError):
                errors.append(f"{wave_dir.name}/{rel_path}: file escapes replay directory")
                continue
            try:
                actual = _sha256_file(target)
            except OSError as exc:
                errors.append(f"{wave_dir.name}/{rel_path}: {exc}")
                continue
            if actual != expected:
                errors.append(
                    f"{wave_dir.name}/{rel_path}: sha256 mismatch "
                    f"(expected {expected[:12]}..., got {actual[:12]}...)"
                )

    elapsed_ns = time.monotonic_ns() - start_ns
    return {
        "ok": len(errors) == 0,
        "dirs": dir_count,
        "files": file_count,
        "elapsed_ns": elapsed_ns,
        "elapsed": _fmt_elapsed(elapsed_ns),
        "errors": errors,
    }


def _last_nonempty_lines(text, limit=3):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return " | ".join(lines[-limit:]) if lines else ""


def _run_stage(name, cmd, cwd=REPO_ROOT, timeout=120, first_line=False):
    start_ns = time.monotonic_ns()
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    try:
        with subprocess.Popen(
            cmd, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True, errors="replace", start_new_session=os.name == "posix",
        ) as proc:
            try:
                stdout, stderr = proc.communicate(timeout=timeout)
            except subprocess.TimeoutExpired:
                if os.name == "posix":
                    try:
                        os.killpg(proc.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                else:
                    proc.kill()
                proc.wait()
                raise
        ok = proc.returncode == 0
        if ok:
            if first_line:
                lines = [ln.strip() for ln in stdout.splitlines() if ln.strip()]
                detail = lines[0] if lines else ""
            else:
                detail = _last_nonempty_lines(stdout, limit=1)
            error = ""
        else:
            detail = ""
            error = _last_nonempty_lines(stderr or stdout) or f"exit code {proc.returncode}"
    except subprocess.TimeoutExpired:
        ok = False
        detail = ""
        error = f"timeout after {timeout}s"
    except OSError as exc:
        ok = False
        detail = ""
        error = str(exc)
    elapsed_ns = time.monotonic_ns() - start_ns
    return {
        "stage": name,
        "ok": ok,
        "elapsed_ns": elapsed_ns,
        "elapsed": _fmt_elapsed(elapsed_ns),
        "detail": detail,
        "error": error,
    }


def run_fast(replays_dir=REPLAYS_DIR, timeout=120):
    """Run manifest integrity check plus all fast stdlib/AST/DAG/oracle/smoke stages in parallel."""
    wall_start_ns = time.monotonic_ns()
    py = [sys.executable, "-OB"]
    commands = [
        ("query_graph", py + [str(NATIVE_DIR / "query_graph.py"), "--validate", "--assurance"], True),
        ("check_state_sync", py + [str(NATIVE_DIR / "check_state_sync.py"), "--check"], False),
        ("lint_repo", py + [str(NATIVE_DIR / "lint_repo.py")], False),
        ("oracle", py + [str(NATIVE_DIR / "oracle.py")], False),
        ("test_regressions_fast", py + [str(NATIVE_DIR / "test_regressions.py"), "--fast"], False),
    ]
    manifest_res = None
    stage_map = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(commands) + 1) as pool:
        man_future = pool.submit(verify_manifests, replays_dir)
        cmd_futures = {
            pool.submit(_run_stage, name, cmd, REPO_ROOT, timeout, first_line): name
            for name, cmd, first_line in commands
        }
        manifest_res = man_future.result()
        stage_map["manifests"] = {
            "stage": "manifests",
            "ok": manifest_res["ok"],
            "elapsed_ns": manifest_res["elapsed_ns"],
            "elapsed": manifest_res["elapsed"],
            "detail": f"{manifest_res['dirs']} dirs, {manifest_res['files']} files",
            "error": "; ".join(manifest_res["errors"][:3]),
        }
        for future, name in cmd_futures.items():
            stage_map[name] = future.result()

    order = ["manifests"] + [name for name, _, _ in commands]
    stages = [stage_map[name] for name in order]
    wall_ns = time.monotonic_ns() - wall_start_ns
    return {
        "ok": all(s["ok"] for s in stages),
        "mode": "fast",
        "elapsed_ns": wall_ns,
        "elapsed": _fmt_elapsed(wall_ns),
        "stages": stages,
        "manifest_errors": manifest_res["errors"],
    }


def _choose_shell(reproduce_sh):
    try:
        first_line = reproduce_sh.read_text(encoding="utf-8", errors="replace").splitlines()[0]
    except (OSError, IndexError):
        return "sh"
    return "bash" if "bash" in first_line else "sh"


def run_wave(wave_id, replays_dir=REPLAYS_DIR, timeout=120):
    """Run one wave's reproduce.sh in an isolated temp dir with a private copy of native/."""
    start_ns = time.monotonic_ns()
    if not SAFE_WAVE_RE.fullmatch(wave_id) or wave_id == "native":
        return {
            "wave": wave_id,
            "ok": False,
            "elapsed_ns": 0,
            "elapsed": "0.00s",
            "error": f"invalid wave id: {wave_id!r}",
        }
    wave_src = pathlib.Path(replays_dir) / wave_id
    if wave_src.is_symlink() or not wave_src.is_dir():
        return {
            "wave": wave_id,
            "ok": False,
            "elapsed_ns": 0,
            "elapsed": "0.00s",
            "error": f"wave directory not found: {wave_src}",
        }
    reproduce_sh = wave_src / "reproduce.sh"
    if not reproduce_sh.is_file():
        return {
            "wave": wave_id,
            "ok": False,
            "elapsed_ns": 0,
            "elapsed": "0.00s",
            "error": f"missing reproduce.sh in {wave_id}",
        }

    try:
        _wave_files(wave_src)
        with tempfile.TemporaryDirectory(prefix="lr_repro_") as tmp:
            native_copy = pathlib.Path(tmp) / "native"
            shutil.copytree(NATIVE_DIR, native_copy,
                            ignore=shutil.ignore_patterns("replays", "__pycache__"))
            # These proofs locate oracle.py and objects.yaml two levels up.
            root = pathlib.Path(tmp)
            if re.fullmatch(r"wave(?:54[a-f]|55[a-g]|5[678][a-f]|59[a-h]|60[a-e]|61[a-f]|62[a-i]|64[a-c])", wave_id):
                root = native_copy / "replays"
            work_wave = root / wave_id
            shutil.copytree(wave_src, work_wave)
            companion = None
            if re.fullmatch(r"wave53[a-d]", wave_id):
                companion = "wave52" + wave_id[-1]
            elif re.fullmatch(r"wave55[a-f]", wave_id):
                companion = "wave54" + wave_id[-1]
            elif re.fullmatch(r"wave57[a-f]", wave_id):
                companion = "wave56" + wave_id[-1]
            elif re.fullmatch(r"wave59[a-f]", wave_id):
                companion = "wave58" + wave_id[-1]
            elif re.fullmatch(r"wave61[a-e]", wave_id):
                companion = "wave60" + wave_id[-1]
            elif wave_id == "wave55g":
                companion = "wave52a"
            if companion:
                original = wave_src.with_name(companion)
                if original.is_symlink() or not original.is_dir():
                    raise ValueError(f"missing or linked audit input: {original.name}")
                _wave_files(original)
                shutil.copytree(original, work_wave.with_name(original.name))
            script = work_wave / "reproduce.sh"
            stage = _run_stage(wave_id, [_choose_shell(script), str(script)], work_wave, timeout)
            ok, error = stage["ok"], stage["error"]
    except (OSError, ValueError) as exc:
        ok, error = False, str(exc)

    elapsed_ns = time.monotonic_ns() - start_ns
    return {
        "wave": wave_id,
        "ok": ok,
        "elapsed_ns": elapsed_ns,
        "elapsed": _fmt_elapsed(elapsed_ns),
        "error": error,
    }


def run_from_scratch(replays_dir=REPLAYS_DIR, jobs=2, timeout=180):
    """Discover all waves with reproduce.sh and run them in isolated temp dirs in parallel."""
    start_ns = time.monotonic_ns()
    replays_dir = pathlib.Path(replays_dir)
    if jobs < 1:
        raise ValueError("jobs must be >= 1")
    waves = sorted(
        d.name for d in replays_dir.iterdir() if d.is_dir() and (d / "reproduce.sh").is_file()
    )
    if not waves:
        raise ValueError("no waves with reproduce.sh")
    results_map = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=jobs) as pool:
        futures = {
            pool.submit(run_wave, wave_id, replays_dir, timeout): wave_id for wave_id in waves
        }
        for future in concurrent.futures.as_completed(futures):
            wave_id = futures[future]
            try:
                results_map[wave_id] = future.result()
            except Exception as exc:  # pragma: no cover
                results_map[wave_id] = {
                    "wave": wave_id,
                    "ok": False,
                    "elapsed_ns": 0,
                    "elapsed": "0.00s",
                    "error": str(exc),
                }
    results = [results_map[w] for w in waves]
    elapsed_ns = time.monotonic_ns() - start_ns
    passed = sum(1 for r in results if r["ok"])
    return {
        "ok": passed == len(results),
        "mode": "from-scratch",
        "jobs": jobs,
        "timeout": timeout,
        "total": len(results),
        "passed": passed,
        "failed": len(results) - passed,
        "elapsed_ns": elapsed_ns,
        "elapsed": _fmt_elapsed(elapsed_ns),
        "waves": results,
    }


def _print_table(headers, rows):
    widths = [len(h) for h in headers]
    for row in rows:
        for idx, cell in enumerate(row):
            if len(cell) > widths[idx]:
                widths[idx] = len(cell)
    fmt = " | ".join(f"{{:<{w}}}" for w in widths)
    sep = "-+-".join("-" * w for w in widths)
    print(fmt.format(*headers))
    print(sep)
    for row in rows:
        print(fmt.format(*row))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--fast", action="store_true", help="Manifests + fast checks (default)")
    mode.add_argument("--manifests-only", action="store_true", help="Verify SHA256 manifests only")
    mode.add_argument("--wave", metavar="WAVE_ID", help="Replay a discovered bundle in isolation (e.g. --wave wave65d)")
    mode.add_argument("--from-scratch", action="store_true", help="Replay all waves in parallel")
    parser.add_argument("--timeout", type=int, default=None, help="Per-wave/stage timeout seconds")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel workers for --from-scratch")
    parser.add_argument("--replays-dir", type=pathlib.Path, default=REPLAYS_DIR)
    parser.add_argument("--json", action="store_true", help="Emit JSON report")
    args = parser.parse_args(argv)

    if args.jobs < 1 or (args.timeout is not None and args.timeout < 1):
        parser.error("jobs and timeout must be positive")
    if not args.replays_dir.is_dir():
        parser.error("missing replays directory")
    if args.manifests_only:
        res = verify_manifests(args.replays_dir)
        if args.json:
            print(json.dumps(res, indent=2, sort_keys=True))
        elif res["ok"]:
            print(
                f"MANIFESTS PASSED: {res['dirs']} dirs, {res['files']} files "
                f"verified ({res['elapsed']})."
            )
        else:
            print(f"MANIFESTS FAILED ({len(res['errors'])} errors):")
            for err in res["errors"]:
                print(f"  - {err}")
        return 0 if res["ok"] else 1

    if args.wave is not None:
        timeout = args.timeout if args.timeout is not None else 120
        res = run_wave(args.wave, args.replays_dir, timeout=timeout)
        if args.json:
            print(json.dumps(res, indent=2, sort_keys=True))
        else:
            _print_table(
                ["wave", "status", "elapsed_s", "error"],
                [[res["wave"], "PASS" if res["ok"] else "FAIL", res["elapsed"], res["error"]]],
            )
        return 0 if res["ok"] else 1

    if args.from_scratch:
        timeout = args.timeout if args.timeout is not None else 180
        try:
            res = run_from_scratch(args.replays_dir, jobs=args.jobs, timeout=timeout)
        except (OSError, ValueError) as exc:
            parser.error(str(exc))
        if args.json:
            print(json.dumps(res, indent=2, sort_keys=True))
        else:
            rows = [
                [r["wave"], "PASS" if r["ok"] else "FAIL", r["elapsed"], r["error"]]
                for r in res["waves"]
            ]
            _print_table(["wave", "status", "elapsed_s", "error"], rows)
            print(
                f"\nFROM-SCRATCH {'PASSED' if res['ok'] else 'FAILED'}: "
                f"{res['passed']}/{res['total']} passed in {res['elapsed']} (jobs={res['jobs']})."
            )
        return 0 if res["ok"] else 1

    # Default: --fast
    timeout = args.timeout if args.timeout is not None else 120
    res = run_fast(args.replays_dir, timeout=timeout)
    if args.json:
        print(json.dumps(res, indent=2, sort_keys=True))
    else:
        rows = [
            [
                s["stage"],
                "PASS" if s["ok"] else "FAIL",
                s["elapsed"],
                s["detail"] if s["ok"] else s["error"],
            ]
            for s in res["stages"]
        ]
        _print_table(["stage", "status", "elapsed_s", "detail"], rows)
        if not res["ok"] and res["manifest_errors"]:
            print("\nManifest errors:")
            for err in res["manifest_errors"]:
                print(f"  - {err}")
        print(f"\nFAST REPRO {'PASSED' if res['ok'] else 'FAILED'} in {res['elapsed']}.")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
