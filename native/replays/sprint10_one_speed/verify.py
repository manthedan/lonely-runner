"""Exact checks for the one-speed law and the scaled-grid pair obstruction (blueprint Steps 5, 9, 12).

Runs the programs copied from the sprint; each one executes on import and raises on any failed check.
"""
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
sys.path.insert(0, str(HERE))

PARTS = [('methods_checks', 'sprint program for methods.md (its last block tests the omitted section 1)'), ('pairs_checks', 'sprint program for pairs.md'), ('review_checks', "the reviewer's independent controls")]

for name, what in PARTS:
    print("==", name + ".py:", what, flush=True)
    importlib.import_module(name)
    sys.stdout.flush()
print('This run establishes, exactly: the integer line formula of Step 5 against the project oracle in the listed cases, the joint law of Step 9 for small N and the divisor identities of (2) and (3) at the listed N, and the fifth-power bound of Step 4(a) through modulus 80.')
print('It does not establish the limit law (1) of Step 2 or the asymptotics in (2) and (3), nor the input THM_W72E_LIFT_UNIONS.')
