# Paths of short relations with unequal pair gcds

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We show that intermediate sizes of the coefficients cannot account for a positive share of the central score. The key is to sum the weights of paths with prescribed divisors at each arrival. This concerns [the branch of the argument](../long-paths/reduction.md#5-the-subpolynomial-range) with subpolynomial coefficients. The speeds have polynomial height.

## 1. The setting

Let $`N\to\infty`$. In each of three positions take at most $`N`$ distinct positive integer labels up to $`N^C`$ for fixed $`C`$. For each positive-weight ordered triple $`x,y,z`$ choose one primitive relation

```math
a_x x+a_y y+a_z z=0,\quad a_xa_ya_z\ne0,\qquad
h=\max_i|a_i|.
```

Write

```math
G=\gcd(x,y,z),\qquad u_x=\gcd(y,z)/G,\qquad a_x'=a_x/u_x,
```

and similarly for the other positions. These are integers by the equation and $`\gcd(x/G,u_x)=1`$. Each pair in use has reduced height at least $`N^{2+\nu}`$ for fixed $`\nu>0`$, for example $`\max(x,y)/\gcd(x,y)\ge N^{2+\nu}`$.

Fix $`0<\epsilon<1`$. Suppose uniformly on the positive-weight triples

```math
(\log N)^\epsilon\le\log h=o(\log N),\qquad 0\le w\le1/h.
```

Take $`K=\exp(C_1(\log\log N)^3)`$ with fixed $`C_1>0`$. For each fixed pair and integer $`d\ge1`$ impose the opposite bound

```math
\sum_{x:d\mid a_x'} w(x,y,z)\le K/d \tag{1}
```

and its two permutations. For at least two of the three pair positions assume the total load is at most one. Fixed common factors are allowed by rescaling.

**Theorem.** Under these hypotheses $`\sum w=o(N^2)`$.

The two constant pair bounds accommodate the score for one discarded hit and two retained hits used in [the central reduction](../long-paths/reduction.md#2-the-central-score). The bound (1) concerns the normalized coefficient. The unnormalized coefficient need not satisfy it.

## 2. Proof map

1. [Preparation](preparation.md) reduces to a range $`T/2\le\log h\le T`$. The normalized coefficients rarely share large factors with other labels or with each other. At a fixed pair every prescribed slope costs exponentially little, so no speed can be much smaller than both others.
2. [Freezing the pair gcds](paths.md) gives graphs in which passing to a common modulus along an arbitrarily long path costs only $`N^{o(1)}`$.
3. [Recovering normalized coefficients](recovery.md) shows that for each pair, the normalized coefficients of the two labels have lists of only $`\exp(o(T))`$ possibilities after negligible deletions. The key is to bound the weight of all paths with prescribed arriving factors using (1), even when there are many choices for the intermediate labels.
4. [Completing the count](counting.md) shows that the factors $`u_x,u_y,u_z`$ cannot account for the required number of completions of pairs. We obtain a strict saving by multiplying counts from the three different pairs.

## 3. Finite checks

The [first check](check_freeze.py) tests the freezing step and weighted paths. The [second](check_endpoints.py) checks the arithmetic of two paths with the same endpoint including noninvertible factors. The [third](check_cuts.py) tests mixed scores, longer paths and the valuation cuts. Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_freeze.py
python3 -IB check_endpoints.py
python3 -IB check_cuts.py
```
