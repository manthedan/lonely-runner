# Exact finite checks

[Statement and proof index](README.md)

Use Python 3.10 or later with assertions enabled.

```sh
for f in check_*.py
do
    echo "$f"
    python3 -IB "$f" || exit 1
done
```

[Clock actions](check_clocks.py) checks the effect of 6,480 translated observations with the three orders of the classes, including bounded positive and negative offsets and rational shifts. It also tests 2,592 addition and dilation identities with three active indices at a prime.

[Disjoint averages and completion](check_completion.py) checks 9,105 exact norm and sum comparisons with disjoint translates. It compares 1,755 coefficients of the one-cell Poisson superposition and 4,096 two-cell coefficients after removing the common exponential factor.

The arguments using conditional means, joint symmetries and limiting point processes are separate from these finite identities.
