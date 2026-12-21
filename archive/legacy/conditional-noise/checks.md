# Finite checks

[Main results and proof index](README.md)

Run in this directory using Python 3.11 or later.

```sh
for f in check_*.py; do echo "$f"; python3 -IB "$f" || exit 1; done
```

[Clock coordinates](check_coordinates.py) checks 5,616 primary dilation identities with the unit-factor rotation, including 3,168 with the clock name fixed. It sums exact interval intersections under unit shifts at one prime with prescribed normalized-coordinate agreement at a different prime. The 31,104 bounds include 10,271 positive totals. It also enumerates 660 shared-center charges, retaining 2,310 numerators and checking the bound after taking the union over all lower labels in the test.

[Score tables](check_score.py) checks the factor two in the score replacement from [the conditional estimate](bounds.md#2-conditioning-in-the-limit) on bounded discrete laws. It enumerates 768 tables with binary ideal signal and independent binary noise, revealing auxiliary information and a score allowed to differ from the ideal one depending on that very noise. The sum of the conditional total variation costs weighted by the observation masses is at most twice the mass of erroneous scores. The largest observed ratio is $`9/5`$.

The scripts use exact integer and rational arithmetic. They illustrate the finite inequalities and do not test the limiting independence results.
