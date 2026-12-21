# Finite examples for the phase test

[Results](README.md)

Use [the integer checks](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

The three lines of output count the following tests.

* For $`D=Z-Z`$ the triangle bound for consecutive sums of dyadic dilates and the bound $`|2D+2\cdot D|\le K^8|Z|`$ pass 648 trials. This uses the smaller difference set in the same recursion as [Lemma 5](growth.md#2-enlarging-the-progression). There are 3,480 comparisons of progression sums with the dyadic representation. In 505 of these the original box is proper and the enlarged box has collisions.
* The two sums in the [moment identity](test.md#1-many-close-frequencies) agree in 2,960 examples. The frequencies consist of one or two complete classes of character orders in cyclic groups. The script sums roots of unity exactly by inclusion-exclusion on common divisors. Grouping the index pairs by their differences gives the first sum. Grouping the sample pairs by their differences gives the second. In 239 cases the diagonal terms give equality in the first lower bound.
* The total variation test gives 2,241 comparisons for 117 boxes, including 108 where several enlarged coefficient vectors give the same image.

The tests illustrate finite steps. The limiting estimates rely on the proofs.
