# Finite checks

[Main results and proof index](README.md)

Run [the script](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

All inequalities in the script use integer or rational arithmetic.

* [Grid intersections](cover.md#1-shifted-labels-in-a-grid) are counted at each denominator in 65,664 examples, including signed generators and vanishing coefficients. The code compares the two divisibility conditions, determinant divisibility and the rank-one and rank-two bounds for the selected rows. The normalization tests check the new divisibility and index estimates in 12,168 cases.
* [The auxiliary pair law](mixed.md#2-the-auxiliary-pair-law-including-the-axis) uses original numerator masks on new labels. The tests verify periodicity and monotonicity on sample rows including reflected signs and axis labels. Among 5,307 pairs, 247 are on common rays. The reduced height on each independent pair is checked using the size of the kernel vector.
* [The axis calculation](cubic.md#3-at-least-two-shifted-labels) uses both within-group and cross-group subtractions. The script assigns three candidate centers to three groups in every way consistent with at most one original owner and arbitrary additional memberships after relaxation. It checks the indicator and ordered-pair inequalities on all 8,000 patterns.
* [The final correction](cubic.md#4-the-scores-and-their-combination) is tested on 1,600 pairs of winner counts and 27,405 tuples of raw and winning masses. The checks include the score lower bounds, the expansion after subtraction, and domination by the full correction.

These checks supplement the proofs and do not test the limiting laws or estimates with unspecified constants.
