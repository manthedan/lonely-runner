"""Exact checks for the interval-end bound and the grid-window theorem (blueprint Steps 6, 12, 14).

Runs the programs copied from the sprint; each one executes on import and raises on any failed check.
"""
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
sys.path.insert(0, str(HERE))

PARTS = [('chair_checks', 'sprint program for terminal.md and windows.md'), ('review_checks', "the reviewer's independent controls")]

for name, what in PARTS:
    print("==", name + ".py:", what, flush=True)
    importlib.import_module(name)
    sys.stdout.flush()
print('This run establishes, exactly: the ladder contact formula of Step 6 and its masses at N=12, 24, 48; the top-half example of Step 12 at N=12 and 24; the finite window and lift identities listed above.')
print('It does not establish Steps 3, 4, 8-11 or 13, which are limiting arguments, nor the inputs THM_RETAINED_SIZE and INPUT_KMY_VARIANCE.')
