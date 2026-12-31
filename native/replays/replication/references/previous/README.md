# The cost of covering divisibility tests

[Typesetting source](Copies.typ) · [Exact checks](verify.py) · [Expected output](results.txt)

This draft answers the two-prime test from *Which lonely times lift?* The finite covering arguments on pages 1–3 are self-contained. The application to relative safe length on page 4 uses the earlier interval reduction H3, with its count and endpoint corrections. It concerns one family of integer races at the unchanged radius. It gives no inference about a hypothetical arbitrary first failure or a particular isolated solution. See the [subsequent audit](../../r1/audit/blueprint.md). No priority claim.

## What the copying analogy buys

In [SauersML’s project](https://github.com/SauersML/group-approximation), the [copying price](https://github.com/SauersML/group-approximation/blob/main/research/proper-actions-make-every-copying-expensive.md) measures generator word length for a homomorphism containing commuting copies. The [shared budget](https://github.com/SauersML/group-approximation/blob/main/research/one-inequality-behind-both-copying-borders.md) controls displacements in a normed space. Their [contracting example](https://github.com/SauersML/group-approximation/blob/main/research/contracting-group-that-is-not-amenable.md) uses 82 branches and length nine. The [Brin group account](https://github.com/SauersML/group-approximation/blob/main/research/brin-2v-has-kazhdan-t.md) describes both the construction and earlier work. The [locally indicable example](https://github.com/SauersML/group-approximation/blob/main/research/locally-indicable-group-that-is-not-hyperlinear.md) has separate inputs. The source pages have different evidence and attribution. This comparison does not verify all those claims or attribute them to a single model.

Our copying operation is different. Take patterns on disjoint prime sets. The Chinese remainder theorem makes their avoidance probabilities multiply. Cover costs add because a common covering divisor greater than one cannot cross between the copies. Repeating a rare pattern amplifies its cost while retaining substantial avoidance. This is the lower bound on page 3. For the upper bound it would be wrong to copy prime powers independently at full probability. Page 2 uses a coupling valid in one direction.

The [multiple averages](https://github.com/SauersML/group-approximation/blob/main/research/multiple-averages-converge-for-every-countable-group.md) result concerns averages along a generating walk on a fixed system. It does not give the uniform estimate on shrinking targets at selected times needed by the sparse approach. The [connected](https://github.com/SauersML/group-approximation/blob/main/research/continuous-mixing-actions-of-connected-lie-groups.md) and [linear](https://github.com/SauersML/group-approximation/blob/main/research/linear-groups-for-which-mixing-gives-all-orders.md) results start with a mixing action. Translation on the circle has nonconstant Fourier modes with correlations of constant modulus.

## Probability inputs

[Park and Pham, v2, equations (1)–(3)](https://arxiv.org/pdf/2203.17207v2#page=1) motivate weighted covers. The earlier project used a second moment, repeated on page 1. Pages 2–3 use the independent-event setup of [Zhao, Theorem 8.1.2](https://yufeizhao.com/pm/8.pdf#page=2) with private randomization. The proof of the needed Janson bound is included. No new claim is made about these probability inequalities or the Kahn–Kalai conjecture.

## Reproduction

Run from this directory with Python 3.12 and a POSIX shell.

~~~sh
(cd ../.. && sha256sum -c manifest.sha256)
python3 -OB -S verify.py | cmp - results.txt
~~~

The program enumerates the minimum cover by replacing a candidate divisor with the gcd of all members it covers. This preserves coverage and never increases cost. Recursion tries all such payments for the first uncovered member. Independent-level comparisons and the finite conditional probability inequalities are checked with rational arithmetic. Large exponents use inclusion–exclusion. The two base points of the full race use direct integer distances on all 9,450 lifts. The case with even modulus 72 uses the weaker per-prime factor 2. Exact experiments check finite evidence alone.

For an optional PDF rebuild, compile `Copies.typ` with Typst 0.15.2. No typesetting software is needed for the arithmetic.
