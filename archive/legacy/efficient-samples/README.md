# Small coefficient boxes for common samples

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

A small set of speeds can generate many integer sums, even if there are many relations between the speeds. We give fixed bounds on the absolute coefficients that cover the whole set of target sums. The sum of the bounds stays linear in the number of terms allowed, and the number of coefficient vectors exceeds the number of distinct targets by at most a factor depending on the sample size and the height exponent.

## 1. An efficient box

Write $`S`$ for a nonempty list of $`m`$ positive integers, $`M=\max S/\gcd S`$, and

```math
\mathcal B_n(S)=\left\{\sum_{s\in S}a_s s:
a_s\in\mathbb Z,\quad \sum_s|a_s|\le n\right\}.
```

**Theorem.** Fix $`A,C\ge1`$. For all sufficiently large $`N`$ with $`M\le N^A`$ and

```math
m\le\frac{\log N}{2\log64},
```

there are positive integers $`H_s`$ with

```math
\begin{aligned}
  \mathcal B_{\lfloor CN\rfloor}(S)
  &\subseteq\left\{\sum_{s\in S}a_s s:
    a_s\in\mathbb Z,\quad |a_s|\le H_s\right\},\\
  \sum_s H_s&\ll_{A,C} N,\qquad
    \prod_s(2H_s+1)\le |\mathcal B_N(S)|\exp(O_{A,C}(m\log(2m))).
\end{aligned}
```

In particular the product loss over the size of the signed ball is $`N^{o(1)}`$ for $`m=o(\log N/\log\log N)`$. Since $`|\mathcal B_N(S)|\le2NM+1`$, in this range the number of coefficients with $`H_s\ge N^\theta`$ is at most $`(A+1+o(1))/\theta`$ for each fixed $`\theta>0`$.

[The box construction](box.md) first proves a bound with a loss $`\exp(O_C(m^2))`$ in a smaller size range. It projects along successive shortest vectors and rounds back one coordinate at a time. [The sharper bound](records.md) controls the product by dividing the sequence of shortest lengths into blocks, each beginning with a new record. This proves the stated theorem.

## 2. Applications to almost covers

Suppose that $`V`$ consists of at most $`N`$ distinct positive integers and

```math
\Pr_t(\|vt\|>1/N\text{ for all }v\in V)\to0
```

for uniform time modulo one, with $`\|\cdot\|`$ distance to the nearest integer. Put $`R=\log\log N`$.

In the [improved common sample theorem](../order-filter/README.md#1-results) the fixed bounds on each sample $`S`$ can be chosen to satisfy

```math
\prod_{s\in S}(2H_s+1)
  \le |\mathcal B_N(S)|\exp(O(R^2\log R)),
  \qquad \sum_{s\in S}H_s\ll N.
```

Indeed the original bounds represent every target by a sum of at most $`CN`$ signed terms from $`S`$. The samples have size $`O(R^2)`$ and polynomial normalized maximum as explained in [the application](box.md#4-almost-covers). Apply §1 to each sample separately. All targets, preliminary deletions and disjointness properties are preserved, with constants depending on the original fixed parameters.

The same conclusion applies to [the interval theorem](../rigidity/README.md#1-results) for a smaller fraction of preliminary deletions. In that theorem $`B`$ is the $`(\lfloor .51N\rfloor+1)`$th smallest speed and $`G`$ the largest integer dividing at least that many speeds. Each sample has $`\max S\asymp B`$, $`\gcd S\asymp G`$ and polynomial normalized maximum by [the common grid proof](../rigidity/interval.md#2-the-common-grid). The caps above therefore represent **all multiples of $`\gcd S`$ in $`[-NB,NB]`$**, a set of $`\asymp NB/G`$ integers, with at most

```math
(NB/G)\exp(O(R^2\log R))
```

coefficient vectors in total. This gives a bound on the average number of representations over the target interval. It does not claim a pointwise bound.

These are necessary conditions on almost covers. The Lonely Runner Conjecture remains open.

## 3. Finite checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_records.py
python3 -IB check_volume.py
```

[The record check](check_records.py) verifies the block inequalities for 647 consecutive blocks. It uses [the box checker](check_volume.py), which tests 328 lists of one through four speeds, 888 cosets and 9,512 lifted target vectors, including projections with nonintegral shortest lengths. The finite examples illustrate the lattice calculations. The proofs are independent of these checks.
