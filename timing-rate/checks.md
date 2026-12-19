# Finite checks

[Statement and proof index](README.md)

Run each check with Python 3.10 or later and assertions enabled.

* [The entropy check](check_entropy.py) uses equally weighted finite laws. It computes the exponential of sample size times each entropy using rational products. It checks the conditional information bound by the partition deficit, the chain rule used in dropping the outside observations and the unit-ball sum. It also verifies the lower median estimate for small integer mass vectors.
* [The translate check](check_slots.py) uses rational centers and times at three primes, including repeated centers at different translates. It verifies the common finite gate, the invariance of high-level hit labels, the winner rule and the multiplicity bound after the restriction on valuations.

These calculations concern finite identities. They do not test the existence of a process satisfying a covering hypothesis or prove the asymptotic assertions.
