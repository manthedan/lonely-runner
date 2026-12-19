# Finite checks

[Main results and proof index](README.md)

Run with Python 3.11 or later in this directory.

```sh
for f in check_*.py; do echo "$f"; python3 -IB "$f" || exit 1; done
```

[The scoring test](check_scores.py) takes all 19,683 choices of $`W\subseteq Y\subseteq\{1,\ldots,9\}`$. It checks the mean change in (5) and scores a matching retained hit at each possible center, namely the one of highest speed in $`W`$ at that center. The toy index is the binary valuation and the digit is read modulo eight. Among 228,880 candidate centers there are 46,782 changes when the score is required to use the original winner. The test separates these into 28,527 winners outside $`W`$ and 18,255 different-index occurrences, and checks the relevant divisibility. This illustrates why both parts of the shared-hit bound are needed.

[The mixture test](check_mixture.py) checks normalized generating functions through degree seven about $`z=1`$ for 288 choices of two environments and independent Poisson classes seen by the two gates. It then uses 109 examples of a signal on $`\{0,1,2\}`$ plus an independent Poisson count. It checks the generating function cancellation and the conditional bounds of (11), using rational bounds for the exponential and a finite lower bound on the common probability mass for total variation. The case of zero signal mean gives equality directly and is omitted from the interval arithmetic.

All calculations use integers and exact rational arithmetic. They are checks of the finite formulas and do not establish the asymptotic conclusions.
