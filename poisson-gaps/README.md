# How small can the largest gaps be under Poisson correlations?

**AI-assisted computational preprint for independent review, 17 December 2026.** The optimal limsup gap is computable. A sequence of rational points attains it. We give explicit bounds for pairs, and for pairs and triples together. The exact values remain open.

For $`0<x_1<x_2<\cdots`$ with $`x_n/n\to1`$, ask that for every bounded interval $`I`$,

```math
\lim_{n\to\infty}\frac1n\#\{1\le i\ne j\le n:x_j-x_i\in I\}=|I|.
```

These are ordered pairs. In particular arbitrarily short nonzero differences count. Let $`\nu`$ be the infimum of $`\limsup_i(x_{i+1}-x_i)`$ over such sequences. With the additional [Poisson triple condition](finite.md) write $`G_3`$ for the corresponding infimum.

## Results

```math
\boxed{\displaystyle
  1.51004<\frac12+\sqrt{1+\frac{2023}{100224}}\le\nu\le\frac{19}{12}},
  \qquad
  \boxed{\displaystyle \frac{50}{23}<G_3<\frac{14}{5}}.
```

* [Pair lower bound](lower.md). Mark both ends of short gaps, then apply a positive semidefinite quadratic form only at the marked points. An explicit autocorrelation gives a bound on the frequency of large gaps.
* [Pair upper bound](upper.md). A shared random bit at each join allows long binary words to fit together. Their deficit in pair counts is the autocorrelation of one short vector. Sparse clusters restore precisely those pairs.
* [Computing the optimum](algorithm.md). For each integer $`q\ge2`$ a finite family of rational linear programs bounds $`\nu`$ in an interval of width at most $`8/q`$. One may also restrict to sequences with a uniform local point bound depending on the sequence without changing the infimum.
* [All finite orders](finite.md). For every finite order $`r\ge2`$ the optimal limsup under all correlations through order $`r`$ is computable uniformly in $`r`$. A computable sequence of rationals attains it. The general programs are far too large to explain the numerical bounds above. Those come from separate certificates.
* [Pairs and triples together](triple.md). A cubic inequality tests two overlapping intervals. For the construction, the errors in the joint moments of counts cancel when averaged over the starting site.
* [Finite applications](applications.md). A cyclic perfect difference set of size $`k\ge100000`$ has a cyclic step exceeding $`1.51k`$. We also give a necessary length bound in a sparse, narrow range of speeds for Lonely Runner. The latter uses [a marked pair estimate](../scale-mass/) and gives no unconditional improvement for arbitrary speeds.

## Context

[Aistleitner, Blomer and Radziwiłł, Theorem 4](https://ems.press/content/serial-article-files/42560#page=5) give $`3/2\le\nu\le2`$. We use their [sparse cluster method](https://ems.press/content/serial-article-files/42560#page=30) in the upper bound. [Altman and Chase](https://arxiv.org/pdf/2210.17466#page=2) raise the lower bound to $`3/2+10^{-9}`$. The order-three question and growth of the optimal gap with the order are also studied in the [two-cell example](https://itsdavis.com/solved-conjectures/results/poisson-correlations-bounded-gaps/proof/) and [finite-order argument](https://itsdavis.com/solved-conjectures/results/poisson-correlations-bounded-gaps/finite-order/) at Solved conjectures. We use the same normalization. These comparisons carry no claim of priority.

## Replay

From this directory use Python 3.10 or later with assertions enabled.

```sh
python3 -IB lower.py
python3 -IB upper.py
python3 -IB triple.py
```

[lower.py](lower.py) verifies the kernel and constants and tests 65,536 small lists. [upper.py](upper.py) recomputes positive rational weights for 514 codes and checks 1,083 equations. [triple.py](triple.py) verifies the cubic identities, solves the 118-word system, and checks 741 factorial moment patterns by a second calculation. The scripts use the standard library. Linear programming was used in discovery. The infinite limiting arguments, computability and attainment are written proofs. None of the results here has been formalized in a proof assistant.
