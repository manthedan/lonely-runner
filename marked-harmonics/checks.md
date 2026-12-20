# Finite calculations

[Statement](README.md)

Run [check.py](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

Expected output follows.

~~~text
cutoffs (27648, 74183, 11320)
expansion (1920, 5080, 21236)
numerators (7260, 206976)
margins 500
~~~

The first test checks denominators at projected angles and the two central cutoffs for small integer thresholds. The second recombines 1,920 coprime choices of labels and products, recovering the main coefficient and an identical signed multiplier count. The third uses exact Ramanujan sums and checks the two gcd reductions to (18). The last test checks the changed degree bounds on a rational mesh. These finite tests leave the asymptotic estimates to the proof.
