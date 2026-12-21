# Four omitted positions and a weighted triple bound

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We improve the [four-prime exponent](../four-branches/README.md) using both nine and ten positions for the same six free variables. If the possible roots can have either of two different sizes in even one gap between the free positions, the additional choices improve the estimate on nine positions. If every size is forced, a determinant on ten positions works instead.

## 1. Weighted triples

Let

```math
f_6=\frac{1843278661}{619634649},\quad
f_7=\frac{2481544970831731}{879752233213599},\quad
f_8=\frac{27183}{10000},\quad C=f_6+f_7+f_8.
```

Use [the weighted hypotheses](../three-omissions/README.md#1-weighted-triples) on ordered triples of distinct elements of a set of at most $`N`$ positive integers bounded by a fixed power of $`N`$. In particular $`h`$ is the primitive relation height, $`w`$ its weight and $`D`$ the largest speed divided by the triple gcd.

**Theorem.** Write

```math
b=\frac{5+C}{5}=2.702762943771984\ldots
```

On any subfamily of total weight at least $`N^{2-o(1)}`$ with uniform limits $`\log_N h\to\alpha`$ and $`\log_N D\to\mu`$, if $`\mu\ge b-2^{-14}`$ then

```math
\mu\le b,\qquad 1-\alpha\le\frac{5(b-\mu)}{C-8}\le9.732(b-\mu).
```

For some absolute $`\zeta>0`$ and some $`\eta>0`$, eventually

```math
\sum_{D>N^{b-\zeta}}w\le N^{2-\eta}.
```

The [applications to pairs and moments](../four-branches/README.md#2-applications) carry over verbatim at this $`b`$, since those arguments use the strict power saving and $`b>2.70`$. In particular one can take a pair exponent of $`2.7028`$ in the mixed third moment application. This leaves the Lonely Runner problem open.

## 2. Proof of the comparison

Put $`t=1-\alpha`$ and $`L=1+2\alpha-\mu`$. Use the [preparations and comparison](../four-branches/recovery.md) with the additional tests in [the local argument](local.md). In particular $`L\ge0`$ and a recovery on $`m`$ labels at limiting residue cost $`S`$ requires

```math
mt+S\ge1.
```

All lists and exclusions needed for both determinant sizes in that argument are included before the auxiliary prime choices, as in the cited proof. Both sizes use at most eleven labels in the second step and the same earlier projective class there.

If $`\mu\le f_8\alpha`$, use [the same schedule](../four-branches/recovery.md#2-the-schedule) on twelve labels, with the new $`f_8`$. The initial nine-position test still applies since $`\mu/\alpha\ge b-2^{-14}>2.672`$. The other steps use the local argument at $`d=6`$ and the [previous estimates](../four-branches/local.md) at $`d=5,4`$. Each has exactly the former recovery options. The support rules and construction of the record without the missing position are unchanged. With the successive positive margins sent to zero this gives

```math
1\le12t+2L+C\alpha-3\mu=1+5(b-\mu)-(C-8)t.
```

Write $`c_6,c_7,c_8`$ for the [earlier two-omission thresholds](../three-omissions/recovery.md#5-larger-ratios-of-exponents). When $`f_8\alpha<\mu\le c_8\alpha`$ start directly at the second step, using the local argument on eleven labels with earlier modulus one. It applies since $`\mu<3\alpha`$. Use cumulative exponents $`f_7\alpha-\mu`$, $`f_6\alpha-\mu`$, $`L`$, with the same increasing margins, at respective costs of four, three and two residues. The record argument from the second step onwards uses only those eleven labels. Thus

```math
\begin{aligned}
  1&\le11t+2L+(f_6+f_7)\alpha-2\mu\\
  &\le6+f_6+f_7-4\mu+(7-f_6-f_7)(1-\mu/c_8).
\end{aligned}
```

Here $`t\le1-\mu/c_8`$. For $`\mu>c_8\alpha`$ the three shorter schedules of the same reference give respective upper bounds on $`mt+S`$ of

```math
6+c_6+c_7-4\mu,\qquad
6+c_6-3\mu+(4-c_6)(1-\mu/c_6),\qquad 9-3\mu.
```

All four upper bounds decrease in $`\mu`$ and are strictly below one at $`\mu=b-2^{-14}`$, by the [exact comparisons](check_score.py). Thus only the twelve-label case is possible, which proves the first assertion.

At $`\mu=b`$ we must have $`\alpha=1`$, impossible by [the dense estimate](../dense-shift/README.md#1-weighted-triples). The [same normalization and diagonal argument](../dense-endpoint/triples.md#6-a-uniform-strict-improvement) then gives the strict power saving, since its failure would produce such a limiting subfamily with $`\mu\ge b`$.

## 3. Exact checks

Use Python 3.10 or later with assertions enabled and a C++17 compiler available as `c++`.

```sh
python3 -IB check_placements.py
python3 -IB check_score.py
```

The [placement check](check_placements.py) builds [the integer recurrence](placements.cpp) in a temporary directory and verifies the finite bounds in [the section calculation](placements.md). The [score check](check_score.py) verifies all threshold and recovery margins.
