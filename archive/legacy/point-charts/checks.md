# Finite checks

[Statements](README.md) · [Script](check.py)

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

Expected output

```text
graphs 1024 728 8740 1500 3620
volumes 70470 180 774
dyadic 128 28 7168 3584 57344
refinement 2280 71060
```

* On the 1,024 graphs on five numbered vertices the script finds 728 connected graphs and tests 8,740 connected pairs. Changing one edge difference preserves consistency on 1,500 bridges and fails the cycle condition in 3,620 other cases.
* In a counting-measure model of (10) an input over each of nine outputs has multiplicity one to four, fixed per experiment. The script checks transport through 70,470 choices of pair and origin, with 180 ordered pairs having zero image difference before choosing the origin. It verifies 774 weighted identities by displacement. This model checks the volume multiplier in the formula.
* On eight leaves all 128 choices of the seven permutations are used. The check averages each of 28 distances and 7,168 detours. Exactly 3,584 detours vanish. It tests 57,344 capped triangle inequalities.
* Comparing prime valuations of integer lengths checks both refinements of the entropy identity in 2,280 tests. There are 71,060 checks of the cap bound in [Distances §3](distances.md#3-refinement) on rational subdivisions.

These finite identities do not establish the limiting process, differentiation arguments or removal theorem.
