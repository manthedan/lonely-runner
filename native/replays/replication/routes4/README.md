# Which claims share the same risk?

The [script](check.py) reads the [earlier dependency model](../routes3/check.py) and the [opening proof closure](../routes/check.py). It adds the chair proposals in [the reading map](../chair/windowtest/sources.md), verifies [35 files](texts.sha256) in this replay, then runs 17 conditional tests. [Saved output](results.txt) lists the effects of two example withdrawals. The checks concern the declared implications. They do not verify mathematical truth.

* Withdrawing the inverse fraction estimate I loses the new claims about specified arcs. It leaves the approximation of the whole-circle minimum and its proposed limit untouched.
* Withdrawing either of the two arguments using interval colors leaves the other. Withdrawing the common orbit analysis disables both. This loses the proposed limit for the case of freely chosen positions. It preserves approximation to prescribed error by a bounded problem and the lower bound on fixed arcs. The external premise is the written general result. See [V2](../chair/windowtest/limit.md) and [O1–7](../chair/windowtest/orbits.md) for the two routes and shared risks.
* Withdrawing the prefix sieve or shell estimate loses the proposal for changes anywhere. The two special families covered by the [closing reviews](../checked4/REVISIONS.md) rely on neither. Withdrawing the placement result P loses the strict upper comparison to consecutive positions, leaving the proposed convergence claim.
* For clarity the earlier model retains its original labels for the reviewed results. The new projection W is a separate route to approximating the optimum. An attempt to recover the full stability characterization by this route would still require the comparison of exceptional sites in A7. Do not assign the earlier reviews to W.

Run at the root of this replay using Python 3.10 or later.

~~~sh
python3 -OB -S routes4/check.py --without split
python3 -OB -S routes4/check.py --without I
python3 -OB -S routes4/check.py --without table --without generic
~~~

The fingerprints in this replay cover the corrected reading pages and the corresponding reviews.
