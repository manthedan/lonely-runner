"""Exact checks for the fixed-cutoff experiment (blueprint Steps 1a, 1b, 17, 18).

Runs the programs copied from the sprint; each one executes on import and raises on any failed check.
"""
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
sys.path.insert(0, str(HERE))

PARTS = [('model_checks', 'sprint program, with its screen cut from 106 rows to 32')]

for name, what in PARTS:
    print("==", name + ".py:", what, flush=True)
    importlib.import_module(name)
    sys.stdout.flush()
print('This run establishes, exactly: T_3<=E[Z(Z-1)]<=r_N^3 on the control races, the five-outcome law of Step 1b and the gap 8779/156250, the finite triple identities of Steps 8 and 12 in eight small cases, the rational bounds behind 53/10000, and the screen values printed above.')
print('It does not establish the limiting bounds (1) of Step 2, and the screen is a set of examples at finite N with energy bounded below: it is not evidence on OPEN_FIXED_CUTOFF_TRIPLES.')
