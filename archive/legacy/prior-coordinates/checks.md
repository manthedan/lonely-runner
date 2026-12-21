# Exact finite checks

[Statement and proof index](README.md)

Run the following with Python 3.10 or later and assertions enabled.

```sh
for f in check_*.py
do
    echo "$f"
    python3 -IB "$f" || exit 1
done
```


* [Comparison](check_comparison.py) tests both lines of the scale identity and the replacement error on 1,458 finite Hilbert space examples with rational arithmetic. These include 936 tests in which the covariance and pure scaling fail to commute and 576 nonzero cross terms. The block sizes here are squares to make the normalized averaging vector rational. It also checks 630 exact row sums in the extreme nested-interval example for the Gram bound.
* [Digits](check_digits.py) checks 11,880 cases of equal coordinates at shared ordinary centers and 98,586 class masses for the independent comparison.
* [Projections](check_projections.py) enumerates 95,067 coset tests, including 6,370 exterior cases. It verifies 756 norm identities and checks the witness implication for exterior intersections on 4,096 multisets indexed by three roots.
* [Transport](check_transport.py) checks 27,412 primitive contrast tests and 38,066 lifted triples, enumerating the forward and inverse local factors of the change of variables with one extra digit at the prime of division. It also checks the valuation alternatives for 756 patterns of eligible roots.

The finite examples test the algebraic identities used in the proof. They do not certify the measure arguments or passage to limits.
