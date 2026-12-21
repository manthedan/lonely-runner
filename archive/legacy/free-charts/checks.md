# Finite checks

[Theorems](README.md) · [Locality](locality.md) · [Conditional moments](moments.md) · [Reanchoring](origins.md) · [Averaging](averaging.md) · [Suppression](transfer.md)

Run [the script](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

* On cyclic groups of orders two through eight it checks all 5,913 permutations fixing zero, including 5,892 that are not homomorphisms. It verifies inversion and bijectivity under reanchoring at 46,232 output shifts and checks 362,878 compositions.
* A subgroup and an arbitrary image of the same size give 9,325 comparisons of local uniform averaging and convolution on cyclic groups. The subgroup has more than one element in 9,206 cases, the image differs from it in 9,295, and the convolution changes the distribution in 9,151.
* The exchange tests cover 280 choices of two primes and the extra rational factor. There are 75,180 residue comparisons. Of the 69,440 tests of a nonzero input, 38,978 use a contraction.
* For the two normalized prime sums the script verifies the exact mean and variance on 62 finite systems, using 2,934 residue tests. In 31 systems some unnormalized weight exceeds one.
* A test of the volume retained on local products counts 141,800 inputs in 2,300 boxes. Partial retention occurs in 1,963 cases and complete retention in 71.

These are arithmetic diagnostics. The assertions on measurable maps, conditioning, lattice laws and limiting estimates use the proofs.
