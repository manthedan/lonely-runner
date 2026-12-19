# Finite checks

[Theorems](README.md) · [Arithmetic verifier](check.py)

From this directory use Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

* For 322,446 triples and threshold choices with frequent pair gcds the squared Möbius expressions in [the assignment](cuts.md#4-disjoint-assignment) give the exact union indicator after ordering the pairs. Of 17,934 remaining tests the assignment changes in 14,459. The verifier allows these changes only in the exceptional set.
* At 67,995 choices of label, modulus and residue it checks monotonicity under gcd relaxation. In 366,840 tests the reduced period preserves the relaxed masks. Of 622,440 nonconstant frequency combinations in [the majorant](finish.md#1-a-relation-at-the-fourier-scale), 12,886 give contributing frequencies and hence the bounded integral relations.
* Exact common-denominator time cells at $`N=9,12,17`$ give 16,110 triple occurrences. Keep times with at most nine raw hits, and test distinct centers. Check [the cross products and displacement bounds](finish.md#2-consequences-of-actual-hits), including the completion bound against each divisor of the opposite coefficient quotient. The 1,174 triples admitting short relations have unique normals and 105 other triples exhibit more than one normal.
* On 20 examples of rational maps with integral shared rows, verify the lattice index via determinants and the transfer identities on 1,347 rows. The test tracks 45 losses to the axis. The [translated progression proof](inverse.md#2-a-translated-progression-on-a-family-of-full-exponent) uses the numerator and denominator identities in 12,388 ratio tests. Shared levels and transfer identities are checked in 1,368 and 10,368 further cases.
* For [one progression position](progression.md), 10,476 tests check the uniqueness of the slope at the two larger speeds when the remaining entry is small. A further 16,500 test columns verify the triangular Hermite inverse and entry bounds in dimension three.

These are finite arithmetic checks. The limiting arguments, positive-mass extraction and the use of the cited moment and inverse theorems require the proofs.
