# Finite checks

[Statement](README.md) · [Comparison](compare.md) · [Intervals](intervals.md)

Run [the script](check.py) with Python 3.10 or newer, assertions enabled.

~~~sh
python3 -IB check.py
~~~

* For distinct primes $`p,q`$ in $`\{2,3,5\}`$, test every pair of root residues. The change in (6) from two digits at $`p`$ and one at $`q`$ to one at $`p`$ and two at $`q`$ gives 35,378 images, distinct within each branch. The test retains two digits at 7 and weights by their valuation class. With zero to three extra points in the child, 72 volume comparisons include the real Jacobians.
* For all 1,099 labeled simple graphs on one to five vertices, model links by the edges. Retain a representative per connected component, giving priority to the smaller list. There are 33,866 choices of the graph and smaller list. At 38,820 possible retained old indices the script checks the product cancellation in (5) with unequal test probabilities.
* For 20,758 interval configurations, check the overlap inequality, including 10,752 cases with roots that have close partners. There are 15,360 cases failing the two cutoff tests. The near-contact implication has its hypotheses satisfied in 702 cases. The families include all subsets of a fixed menu and perturbations of tilings with long outer intervals.

These are finite consistency tests. The estimates on the stationary process, the conditional probability laws and the limits in the proof require the mathematical arguments.
