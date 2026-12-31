"""Run the seven exact checks and compare all output bytes."""
from pathlib import Path
from subprocess import check_output
import sys

for directory in ("proof","review","degree","bridge","moments","sorted","blindorder"):
    group=Path(__file__).resolve().parent.joinpath(directory)
    out=check_output([sys.executable,"-OB","-S","verify.py"],cwd=group)
    if out!=group.joinpath("results.txt").read_bytes():
        raise ArithmeticError(directory)
    print("PASS",directory,flush=True)
