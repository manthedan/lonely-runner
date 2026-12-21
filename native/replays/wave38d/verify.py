"""Wave 38D. Exact certificates and isolated graph validation."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction as F

HERE = Path(__file__).resolve().parent
N = Path(os.environ["NATIVE"]) if "NATIVE" in os.environ else (
    HERE.parent.parent if (HERE.parent.parent / "oracle.py").is_file() else HERE.parent / "repo_ref/native"
)
sys.path.insert(0, str(N))
import oracle


def check(value, label):
    if not value:
        raise ValueError(label)


def bounds():
    check(oracle.exact_p_N(range(1, 13), 12) == 0, "grid")
    # Reuse the audited outward DP with its native locator in a temporary tree.
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        (d / "base_native").symlink_to(N.resolve())
        shutil.copy(HERE / "w36b_src/verify.py", d / "law.py")
        sys.path.insert(0, tmp)
        import law
        check(law.g_upper(F(1, 36), 40000, 4000) < F(3, 10), "whole barrier")
        check(law.g_lower(F(3, 200), 100000, 12000) > F(63, 250), "forced")
    check(F(63, 250) * (2 - F(44, 25)) / 4 > F(3, 200), "interval")
    check(1 - F(3, 2)*F(63, 250) < F(5, 8), "unit cap")
    h = F(9999, 10000)
    # All final comparisons affine on this closed interval.
    for t in (F(1, 4), F(1, 3)):
        unit, zero = F(7, 6)-t, 1-F(3, 2)*t
        check(min(h, (3-(1-h)-3*t)/2) >= unit, "unit exception")
        check(min(h, F(3, 2)-(1-h)-F(5, 8)) >= zero, "zero exception")
        price = (2*unit+zero)/3
        check(price == F(10, 9)-7*t/6 and price >= 1-t+F(1, 18), "price")
    print("Wave 38D exact bounds OK")


def graph():
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp) / "native"
        shutil.copytree(N, base)
        for name, origin in [('wave36b_fable', HERE/'w36b_src'), ('wave38d', HERE)]:
            dest = base/'replays'/name
            dest.mkdir(parents=True, exist_ok=True)
            for f in ('blueprint.md', 'reproduce.sh'):
                shutil.copy(origin/f, dest/f)
        claims = base/'claims.jsonl'
        rows = {c['id']: c for c in map(json.loads, claims.read_text().splitlines())}
        for c in map(json.loads, (HERE/'delta_claims.jsonl').read_text().splitlines()):
            rows[c['id']] = c
        claims.write_text(''.join(json.dumps(c, ensure_ascii=False)+'\n' for c in rows.values()))
        obj = base/'objects.yaml'
        data = json.loads(obj.read_text())
        for k, values in json.loads((HERE/'delta_objects.yaml').read_text()).items():
            ids = {v['id'] for v in values}
            data[k] = [v for v in data[k] if v['id'] not in ids]+values
        obj.write_text(json.dumps(data, ensure_ascii=False))
        subprocess.run([sys.executable, '-OB', 'query_graph.py', '--validate', '--assurance'],
                       cwd=base, check=True)


if __name__ == '__main__':
    bounds()
    graph()
    for key, digest in json.loads((HERE/'manifest.json').read_text())['files'].items():
        check(hashlib.sha256((HERE/key).read_bytes()).hexdigest() == digest, key)
    print("Wave 38D manifest OK")
