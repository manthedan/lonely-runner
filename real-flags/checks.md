# Finite checks

[Results](README.md)

Run [the script](check.py) here with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

* At the three smallest primes, 3,684 label fibers of permuted linear rules give the expected difference spaces. The test varies the starting position and the number of discarded residues below half the alphabet in 10,956 cases.
* For the two local steps in 316 rank-two lattices, the script constructs a triangular basis, compares covolumes, tests 71,648 memberships and checks the target hyperplane on 8,666 surviving vectors.
* For the transfer weights, equal-sized cells give 47,232 images of ordered pairs in 9,184 target states. Every state in each test receives the required relative weight.
* The 140 divisibility tests compare restricting one coordinate to a fixed residue with testing the same or a different prime. All 2,310 inputs modulo the product of the five primes are used in a weighted variance comparison.

The calculations test finite identities in the arguments. The probabilistic statements for infinite systems require the proofs.
