"""Exact checks for the four-contact bound and the signed gap theorem (blueprint Steps 11, 12).

Runs the programs copied from the sprint; each one executes on import and raises on any failed check.
"""
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
sys.path.insert(0, str(HERE))

PARTS = [('draft_checks', 'sprint program for report.md, arithmetic.md, strips.md, half.md, cuts.md'), ('review_checks', "the reviewer's independent controls")]

for name, what in PARTS:
    print("==", name + ".py:", what, flush=True)
    importlib.import_module(name)
    sys.stdout.flush()
print('This run establishes, exactly: the two examples of Step 11 at finite size, the four-corner cancellation of Step 4 on all tested rectangles, the determinant periods of Step 2, and conditional means for small ladders, lcm grids and mixed scales against the project oracle.')
print('It does not establish estimates (1)-(6), Step 6 or Steps 8-10, which are limiting statements with iterated limits and no rate, nor the input THM_RETAINED_GRIDS.')
