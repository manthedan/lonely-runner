"""Run all exact proofs and controls in series, comparing every byte of output."""
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def main():
    native = next(p for root in ROOT.parents
                  for p in (root.joinpath("native"), root.joinpath("base", "native"))
                  if p.joinpath("oracle.py").is_file())
    for folder in ("bounded", "arithmetic", "geometry", "price", "small", "reduction", "audit_certificate", "audit_projection", "whole", "placement", "blindprice"):
        work = ROOT.joinpath(folder)
        result = subprocess.check_output(
            [sys.executable, "-OB", "-S", "verify.py"],
            cwd=work, env=dict(os.environ, PYTHONPATH=str(native)))
        if result != work.joinpath("results.txt").read_bytes():
            raise ArithmeticError("Unexpected replay output in " + folder)
        if folder == "audit_certificate":
            cross = subprocess.check_output(
                [sys.executable, "-OB", "-S", "compare.py"],
                cwd=work, env=dict(os.environ, PYTHONPATH=str(native)))
            if cross != work.joinpath("comparison.txt").read_bytes():
                raise ArithmeticError("Cross-check of the submitted intervals")
        print("PASS", folder, flush=True)


if __name__ == "__main__":
    main()
