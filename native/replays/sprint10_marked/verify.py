"""Exact checks for primitive sampling, the marked hit law and consecutive counts (blueprint Steps 5, 11, 12).

Runs the programs copied from the sprint; each one executes on import and raises on any failed check.
"""
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
sys.path.insert(0, str(HERE))

PARTS = [('marked_checks', 'sprint program for marked.md, frames.md, polynomial.md'), ('adjacent_checks', 'sprint program for adjacent.md, shear.md'), ('review_checks', "the reviewer's independent controls and counterexamples")]

for name, what in PARTS:
    print("==", name + ".py:", what, flush=True)
    importlib.import_module(name)
    sys.stdout.flush()
print('This run establishes, exactly: finite instances of the examples of Steps 5 and 11, the cube and residue identities, and agreement with the project oracle on small races.')
print('It does not establish (P), (R), (A), (B) or the shear argument of Steps 2, 3, 6-9, which are limiting statements with no rate, nor the input THM_RETAINED_SIZE.')
