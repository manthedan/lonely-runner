# Finite checks

[Theorem](README.md) · [Contact](geometry.md) · [Averaging](average.md)

Run [the script](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

* The local test examines 20,592 colored configurations by integrating the three absolute errors exactly. In 29 the hypothesis holds for $`\epsilon=1/40`$, including 28 with positive error. In 255 additional tests the next half-length is covered by a consecutive run of short opposite-color intervals. The script checks the lower bound $`L/24`$ on the defect in those tests.
* In 20,349 families of five intervals a greedy deletion leaves an irredundant cover of the original union. The largest multiplicity is two in 12,791 cases and one in the rest.
* The sum over lengths is tested on 440 perturbations of an alternating tiling. In 180 cases the right side of (3) is positive. In 308 cases some length in the inner window lies outside the selected range.
* The product estimate is checked on 61,568 length pairs. At the final parameters the two sides of the proposed inequality after sending the tail to zero are $`2241/1250`$ and $`71766912009/40960000000`$, in that order.

These calculations check examples and arithmetic. The proofs for arbitrary intervals and the limits of the measures are in the two chapters.
