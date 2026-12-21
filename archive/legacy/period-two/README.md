# Two approximate periods and small returning groups

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Consider at most $`N`$ distinct positive integer speeds, all at most $`N^C`$ for fixed $`C\ge1`$. Write

```math
p_N(V)=\Pr_t\big(\|vt\|>1/N\text{ for every }v\in V\big)
```

for uniform time $`t`$ modulo one. Here $`\|\cdot\|`$ denotes distance to an integer. An almost cover is a sequence with $`p_N(V)\to0`$ as $`N\to\infty`$. Keep the original $`N`$ for every sublist.

Take any common real number $`\theta`$ depending on $`N`$. Call a speed near if

```math
\|v\theta\|\le1/(NX)
```

where $`X\to\infty`$ arbitrarily slowly. Its rational direction is $`\operatorname{round}(v\theta)/v`$.

The [simultaneous return theorem](../period-grid/README.md) describes approximate periods when $`X`$ exceeds a suitable power of $`\log N`$. Here we treat scales down to arbitrary divergent $`X`$ in two settings. We also obtain a pair correlation estimate allowing translated numerator tests.

## 1. Two specified directions

**Theorem A.** Suppose $`V`$ almost covers and $`0<\epsilon<1/2`$ is fixed. Suppose there are two rational numbers $`r_1,r_2`$ for which all but at most $`(1/2-\epsilon)N`$ speeds are near with direction in $`\{r_1,r_2\}`$. Then there is a sublist $`W\subseteq V`$ and a choice of $`i\in\{1,2\}`$, possibly depending on $`N`$, satisfying

```math
p_N(W)\to0,\qquad
v r_i=\operatorname{round}(v\theta)
  \quad\text{for every near }v\in W.
```

The exceptional speeds in the hypothesis may have any return behavior. The selected list can still contain speeds that are not near.

## 2. Many directions

To state the second result, put $`X_0=\min(X,\log N)`$. For a rational number $`r`$ define

```math
U(r,Q)=\{v\in V:\ \operatorname{den}(vr)\le Q,\
|v(\theta-r)|\le 1/(N X_0^{1/2})\},\qquad
K(Q)=\#\{r\in\mathbb Q:U(r,Q)\ne\varnothing\}.
```

Here $`\operatorname{den}`$ is the positive reduced denominator. The sets are disjoint for $`Q\le N^{1/10}`$ and large $`N`$, by rational spacing. Let

```math
L_N=(1+\log N)\max_{1\le m\le N^{20(C+2)}}\tau(m)=N^{o(1)},
```

where $`\tau`$ counts the positive divisors.

**Theorem B.** Suppose $`\max_r|U(r,X_0^{1/100})|=o(N)`$. Then $`\liminf p_N(V)>0`$ under either row of the following table.

| Number of speeds that are not near | Required count of directions |
|---|---|
| At most $`(13/28+o(1))N`$ | $`K(X_0^{1/100})=o(N/L_N^4)`$ |
| At most $`(12/25+o(1))N`$ | $`K(N^{1/10})=o(N/L_N^2)`$ |

A bound of $`N^{1-\delta}`$ for any fixed $`\delta>0`$ suffices in either count. In the second row the larger sets $`U(r,N^{1/10})`$ can each carry a positive fraction of all speeds. Speeds outside the sets may be arbitrary.

## 3. A pair estimate for translated marks

**Theorem C.** At the centers $`h/v`$ of each speed take intervals of time radius $`a/(Nv)`$ weighted by numbers in $`[0,1]`$. The weight may be any function of a fixed number $`k`$ of values $`\gcd(h-\lambda_{v,j},v)`$ with arbitrary translates depending on $`v`$. Write $`\mu_v`$ for the mean of the weighted interval count.
Take a second such family with radius parameter $`b`$ and means $`\mu'_w`$. Denote the integrated product on rows $`v,w`$ contributed by distinct real centers by $`D_{vw}`$. Uniformly for $`0\le a,b\le2`$ and $`R\to\infty`$,

```math
\sum_{\max(v,w)/\gcd(v,w)>RN}|D_{vw}-\mu_v\mu'_w|
  \ll_{C,k} R^{-1/100}.
```

This statement requires neither approximate periods nor almost coverage. In particular it treats arbitrary translations of the numerator gcd data at polynomial height.

## 4. Proofs

* [Frequency separation](spectral.md) bounds a logarithmic moment of the Fourier spectrum of a hit count or its avoidance indicator.
* [Cyclic approximation](cyclic.md) keeps the average along each rational direction when averaging shifts by the actual $`\theta`$.
* [The weighted lift](lift.md) transfers almost coverage to an inequality on a two-torus. It estimates the cost of a projected hit by positive association of divisibility tests.
* [Two approximate rational directions](two.md) proves Theorem A using frequency separation for actual counts and cyclic approximation for pairs of core avoidance indicators.
* [Mixed moments](variance.md) proves intermediate fractions $`11/25`$ and $`91/200`$ for the two rows of Theorem B. A determinant divisibility argument counts the possible frequencies at three distinct directions.
* [Translated gcd masks](masks.md) controls a short shift average when a test involves a bounded family of translations.
* [The translated pair estimate](translated-pair.md) proves Theorem C. A graph extraction counts the exceptional large primes in the reduced speed ratios.
* [Joint hits](overlap.md) uses Theorem C to compare projected hits along the same orbit of shifts. The lower bound on overlaps here needs no restriction on the number of directions.
* [Transformed profiles](profiles.md) turns this overlap bound into an additive condition with an explicit variance estimate.
* [The scalar inequality](scalar.md) improves the second fraction to $`17/36`$.
* [Counting only the core directions](core-count.md) gives the first row of Theorem B.
* [Counting large centers as hits](threshold.md) proves the second row when each of the larger groups has $`o(N)`$ speeds.
* [Allowing large groups](macro.md) completes the second row. We fill in the profile on certain hit events by a conditional mean and control the resulting variance.

These results leave open the transfer of arbitrary slowly growing $`X`$ for a general majority of returning speeds.

## 5. Exact arithmetic

Run from this directory with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_period.py
python3 -IB check_marks.py
python3 -IB check_variance.py
python3 -IB check_scalar.py
python3 -IB check_core_count.py
python3 -IB check_threshold.py
python3 -IB check_macro.py
```

The [period checks](check_period.py) test 266,762 profile residues, 642,843 displacement classes and a mesh of the two-direction inequalities. The [translated mark checks](check_marks.py) include 90,000 outputs of the determinant substitution, 28,374 reduced-prime laws and 1,677 common-prime laws. These illustrate finite identities in the proofs.

The [variance certificate](check_variance.py) verifies 160 Bernstein coefficients. The [scalar certificate](check_scalar.py) verifies another 64. The [core count certificate](check_core_count.py) checks 80 coefficients. The [threshold certificate](check_threshold.py) checks six coefficients for the cost inequality and 104 for the scalar step. The [large group certificate](check_macro.py) checks another 60 and 896 respectively. These checks use exact rational arithmetic and also verify the required pointwise polynomial inequalities.
