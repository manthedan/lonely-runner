# Checks of the algebra and the row count

[Theorem](README.md) · [Free coordinates](projection.md) · [Rows](rows.md) · [Integer form](forms.md)

Run [the diagnostics](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

* Check both inequalities in (10) for ranks two, three and four, for $`\omega=1/4,1/2`$ at each rank. The row counts used are $`512,2048,3072,6144,8192,16384`$, respectively.
* For $`y^2=x^2`$ and $`z^2=(x+1)^2`$, the script uses all four branches of an affine polynomial. Of 606 tests, 38 vanish identically on at least one branch. Remove the corresponding zero factors from the characteristic polynomial before evaluating it. The restriction space on the sample has basis size three. Discarding five points suffices to verify 138 projected zeros.
* On the affine plane over the field of order five, each line now gives three cliques. Testing a determinant on triples of row labels gives 1,746 vanishing extensions of 207 records. Their 585 groups have 5,166 ordered pairs with equal columns and 1,962 with distinct columns, including self-pairs in the former.
* In rank three the script builds two balanced forms of order one on six rows each by elimination, using 21 pivots for each. To impose vanishing on planes it uses the dense family of graphs $`w=Xu+Yv`$. The product has 144 monomials and order at least two, since at most one exceptional vector leaves one full group in a plane. The script tests 1,277 modular hyperplanes with the required nonzero restrictions, including 861 tests in which the modulus is a row index. Of the evaluations, 995 are nonzero and 578 have exactly two factors of the modulus. The integral lifts require 14,989 nontrivial corrections.

These tests are exact finite calculations. The power saving and the partition estimates use the mathematical proofs.
