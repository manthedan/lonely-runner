# Independence of marked speed grids

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For a finite set of positive integers $`V`$ let

```math
p_N(V)=\Pr_t(\|vt\|>1/N\ \text{for all }v\in V)
```

with $`t`$ uniform modulo one and $`\|\cdot\|`$ denoting distance to the integers. We call a sequence of lists almost covering if $`p_N(V)\to0`$. A grid is a list $`gS`$ with positive integer step $`g`$ and an arbitrary set $`S\subseteq[1,CN]\cap\mathbb N`$ for fixed $`C`$. All steps and sets can vary with $`N`$.

## 1. The grid formula

For a fixed finite number of grids suppose

```math
\frac{\max(g_i,g_j)}{\gcd(g_i,g_j)}\to\infty
  \qquad(i\ne j).
```

Then

```math
p_N\left(\bigcup_i g_i S_i\right)
  =\prod_i p_N(S_i)+o(1).
```

The constants $`C_i`$ bounding the separate grids can be arbitrarily large and need not be equal. No upper bound on the steps is imposed.

One may include an arbitrary additional list $`G U`$ if $`G/\gcd(G,g_i)\to\infty`$ for every $`i`$. Its factor in the product is $`p_N(U)`$. In fact the other grids together are asymptotically independent of every bounded test of $`Gt`$. This includes any growing prime $`G`$ when the other steps are eventually coprime to it. The condition is one-sided because an arbitrary test of $`Gt`$ can already detect any speed divisible by $`G`$.

The formula extends to countably many grids if

```math
\lim_{K\to\infty}\limsup_N\sum_{i>K}|S_i|/N=0.
```

Additional $`o(N)`$ speeds do not affect it. Suppose the resulting list consists of at most $`N`$ distinct speeds, with disjoint assignments to the blocks. If it almost covers, a largest block alone almost covers and its size divided by $`N`$ has lower limit strictly greater than $`1/2`$. The [core and tail argument](core.md#2-a-countable-family-and-a-core) uses the original $`N`$ throughout.

## 2. The marked theorem

Take fixed finitely many steps with real phases $`\alpha_i`$. Set $`a=g_i/\gcd(g_i,g_j)`$ and $`b=g_j/\gcd(g_i,g_j)`$ at each pair. Assume

```math
\max(a,b)+N^2\|l(b\alpha_i-a\alpha_j)\|\longrightarrow\infty
  \quad\text{for each fixed positive integer }l.
```

This permits equal steps if the phase differences escape every fixed rational at scale $`N^{-2}`$. At uniform time modulo $`N!`$ observe in grid $`i`$ the linear lattice

```math
(j,n)\longmapsto (j/N,N((g_i t+\alpha_i)j+n))
```

with original residues at all fixed principal levels. At any fixed columns in local frame charts observe arbitrary bounded functions of their original horizontal indices $`j`$. These functions may vary with $`N`$.

The [separation theorem](separate.md#1-phases-and-observations) gives mutual independence of the marked systems in different grids in every joint limit. It allows any fixed number of columns, including several in a single grid. The theorem makes no assertion of unconditional independence of the marks within that grid. For example a test at twice a column can read the same horizontal bit as at the original column.

The hit event for $`S_i`$ is the existence of a selected point in the window $`(0,C_i]\times[-1,1]`$. Compact chart exhaustion reads the event from boundedly many columns up to arbitrarily small error. This yields the grid formula at zero phases, and the analogous product for events at all phases above.

## 3. Proof map

1. [Rational shifts](rational.md) develops the one-grid tools. A coprime frame sum and Gowers uniformity control fixed systems of horizontal linear forms. A common approximation by nilsequences gives a mixing statement for rational shifts with the denominators taken large after the limit in $`N`$.
2. [Separating marked grids](separate.md) proves the phased theorem for nilsequence marks. It also shows that after conditioning on suitable structured observations within a single grid, arbitrary indicator marks on distinct rational lines are mutually independent.
3. [Entropy under shifts](entropy-shifts.md) completes the proof for arbitrary marks. At a product $`P`$ of high primes we arrange $`P`$ conditionally independent observations of one bit. On a positive-probability set, the other bits repeat under many shifts. Together with the ordinary frame data they can be recorded with arbitrarily little information per trial. The entropy inequality then controls the correlation with the centered bit.
4. [Conditioning on a common divisor](core.md) applies the phased theorem to two translates of the full system. This gives the projection estimate for unrestricted growing divisors and proves the stated consequences for almost covers.

## 4. Finite examples

The proofs are independent of the scripts. Run these with Python 3.10 or later.

```sh
python3 -IB check_core.py
python3 -IB check_shifts.py
```

[Projection checks](check_core.py) compare 6,600 phase counts and 1,620 translated counts, then check 36 conditional projections over 1,232,928 ordered pairs. [Shift checks](check_shifts.py) test 10,908 changes of frame lift, 6,660 repetition counts, 14,454 directions with unit indices, 91,109 parallel pairs and 42 prime orientation calculations. The final 45 examples check entropy subadditivity and an average bias bound on finite records of independent bits.
