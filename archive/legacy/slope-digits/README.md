# Bounds from short progressions for conditional sparse pairs

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

When one of three speed lists comes from a lattice window, an interval in that list can force a rational function of bounded degree. The argument lowers the upper exponent for a possible discrepancy in the conditional pair formula to $`17/7`$ in dimensions two and three. We also use eight short digit ranges together to obtain a strict bound below $`2.70`$ through dimension $`135`$.

## 1. Statement

Use the [conditional pair problem and reduction to a polynomial list](../slope-standard/README.md#1-statement). The list $`W_N`$ has at most $`N`$ distinct positive integer speeds and additive energy $`o(N^3)`$. Count winning hits with scaled errors in bounded intervals, allowing different intervals on different labels. At a center shared by several labels keep the least label, possibly using an election in a containing list. In a joint limit with the ordinary lattice observations $`Z`$ write $`Y_{I,J}`$ for the count of ordered pairs of winning hits at distinct centers and $`m_I,m_J`$ for the single means.

**Theorem.** Suppose

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J \tag{1}
```

fails. Take the factor, sublist and subsequence of the cited reduction. In particular the factor has horizontal dimension $`d\ge2`$, shrinking horizontal matrix $`B`$ of determinant $`1/N`$, speed row $`b=aB`$, and $`\gamma=\gcd(b)`$. For the selected sublist $`V`$ put $`G=\gcd(\gamma,\{v:v\in V\})`$. The speeds in $`V`$ are comparable to a common scale $`M\ge\|a\|`$, have positive limiting winning mean and satisfy $`M/G=N^{\mu+o(1)}`$ with $`1\le\mu<2.702`$.

Pass to limits for the exponents of the successive minima of $`B\mathbb Z^d`$, writing $`\lambda_i=N^{-\sigma_i+o(1)}`$ with $`\sigma_1\ge\cdots\ge\sigma_d`$. Then

```math
\mu\le\max(17/7,3-2\sigma_1),\qquad
\mu<2.70 \quad\text{if }\quad
\sum_{i=1}^d \lfloor \sigma_i/0.007\rfloor\ge8. \tag{2}
```

In particular, since $`\sum_i\sigma_i=1`$, we have the following unconditional restrictions on a failure.

| Horizontal dimension | Necessary upper bound |
| --- | --- |
| $`2,3`$ | $`\mu\le17/7`$ |
| $`4`$ | $`\mu\le5/2`$ |
| $`5`$ | $`\mu\le13/5`$ |
| $`6`$ | $`\mu\le8/3`$ |
| $`7`$ through $`135`$ | $`\mu<2.70`$ |

These bounds can be used in the sufficient condition in [the integral reduction](../slope-standard/README.md#1-statement). For example, if all factors have dimension two or three, it suffices that for some $`\epsilon>0`$ at each factor,

```math
\sup_{G\mid\gamma}
\#\{v\in W_N:G\mid v,\ N\le v/G\le N^{17/7+\epsilon}\}=o(N).
```

Indeed the reduced speeds on the selected sublist exceed $`N`$ eventually by that reduction. A range of intermediate exponents remains open.

## 2. The coefficient problem

Work after dividing the selected list and row by $`G`$, using the election within the resulting list. Write $`v,w`$ for its labels and $`b_*=b/G`$. Write $`z`$ for a positive structural label $`|b_*j|`$ with $`j\in\mathbb Z^d`$ and $`\|Bj\|\le R`$ at any fixed $`R\ge1`$. There are $`O_{R,d}(N)`$ structural labels by disjoint cells. The two sparse roles are comparable, with $`v,w=N^{\mu+o(1)}`$. The structural speeds are $`O_R(M/G)`$.

Suppose (2) fails. We will rule out the [weighted triples](../three-omissions/README.md#1-weighted-triples) on these lists with total weight $`N^{2-o(1)}`$, one primitive relation

```math
a'v+b'w=cz,\qquad
|a'|,\ |b'|,\ c=N^{\alpha+o(1)}
```

per triple, $`0<\alpha\le1`$, and all three pair gcds at most $`N^{o(1)}`$. In particular, the sum of weights at fixed $`v,w`$ with $`r\mid c`$ is at most $`N^{o(1)}/r`$ for every $`r\ge1`$. Also assume that the sparse labels have gcd at most $`N^{o(1)}`$ with the fixed positive steps used below. Section 3 explains how these conditions arise. The individual proof chapters use $`a,b`$ for the two coefficients.

If $`\mu>17/7`$ and $`\sigma_1>(3-\mu)/2`$, use the [one-direction argument](step.md#2-a-short-interval-in-a-progression) with a shortest lattice vector as in [its application](step.md#4-lattice-windows). It uses [repeated sums](repeat.md) to raise the effective coefficient exponent, then extends interpolation from a short subinterval to the entire chosen interval. Leading coefficients would give too many relations at a [fixed integer step](step.md#1-a-fixed-integer-right-hand-side).

For the remaining case $`\mu\ge2.70`$, the [weighted exponent inequality](../ordered-slots/README.md#1-weighted-triples) gives

```math
1-\alpha \le \frac{13.510477-5\mu}{1.510477}
  \le \frac{0.010477}{1.510477}<0.00694.
```

Indeed the maximum label divided by the triple gcd has exponent $`\mu`$, and the union of the lists has size $`O(N)`$, which does not change the limiting exponents. If the floor sum in (2) is at least eight, [the patch construction](finish.md#3-finding-the-directions) supplies eight common digit directions. We obtain a contradiction in three steps.

1. [Interpolation](interpolate.md) uses a determinant in all eight digits and then restricts to a generic line. The relations on each retained patch are given by polynomials of degrees at most two, two and one.
2. [Evaluation gcds](contents.md) control the coefficients. [Restriction to the kernel](collapse.md) of the linear polynomial gives a form of rank one. Except for too few pairs and labels, the remaining polynomial dependence is through just one linear combination of the digits.
3. [Clearing denominators in that coordinate](finish.md#2-clearing-coefficients) returns us to the same fixed-step graph bound used for one long progression.

## 3. From a discrepancy to scores

Here and in §4 assume a violation of (2), so $`\mu>17/7`$. Use uniform time and the election within the divided list. At fixed $`q,R\ge1`$, write $`I_v`$ for the indicator of a winning hit at radius $`1/(qN)`$, and $`J`$ for the event that the divided linear lattice has a nonzero point with $`\|x\|\le R`$ and vertical absolute coordinate at most $`R/q`$. It suffices to prove

```math
\limsup_N \mathbb E\!\left[J\sum_{v\ne w}I_v I_w\right]
  \ll_{R,d} q^{-3}. \tag{3}
```

Indeed the [prime argument on a rectangle](../slope-orders/README.md#2-a-bound-for-one-linear-factor) bounds the discrepancy on the whole list using the same expectation with factor $`q^2`$, taking $`N\to\infty`$ first and exhausting fixed windows after taking $`q`$ large. Thus (3) would contradict the failure on this list in [the integral reduction](../slope-standard/README.md#1-statement).

Choose one witnessing structural label at each time in $`J`$. At fixed $`q`$ impose a fixed cutoff $`K`$ on the sparse winner count. As in [the single-witness argument](../slope-orders/high.md#2-one-witnessing-row-for-every-pair), equal centers between the structural and sparse roles cost $`o(1)`$ in total. All remaining triples have distinct centers and a fixed pointwise completion cap at each pair. We can also impose pairwise gcds $`N^{o(1)}`$ and the two fixed-step gcd conditions of §2.

For the sparse pair use (3) of the integral reduction with the other label as modulus. The same bound applies to the fixed steps. Each excludes $`o(N^2)`$ relevant pairs at a slowly shrinking exponent threshold. For the structural pairs, $`b_*/\gcd(b_*)`$ is primitive and $`\gcd(v,\gcd(b_*))\le N^{o(1)}`$ uniformly by that reduction. Use [the slicing estimate](../slope-orders/high.md#1-pair-heights-with-a-structural-row) to exclude $`o(N^2)`$ sparse and structural pairs. All exclusions cost $`o(1)`$ by the distinct-center bound and the fixed cap.

Apply [the two individual charges](../central-unbounded/charge.md#1-two-charges-on-individual-triples) with a fixed error parameter $`\delta>0`$. The arguments there require only that the maximum label divided by the triple gcd be $`N^{\mu+o(1)}`$ with $`\mu>2`$, so the sum of the noncentral and long-relation contributions is at most the full product of the three means of raw hits, plus $`O_R(\delta)+o(1)`$. Indeed the short nonzero-level errors sum to at most $`N^{2-\mu+o(1)}`$. The product is $`O_{R,d}(q^{-3})`$ by the list sizes and the three radii $`1/(qN),1/(qN),R/(qN)`$.

It remains to rule out a positive limiting sum of central scores with shortest relation height $`h=O_{R,\delta}(N)`$. Section 4 proves this. Sending $`\delta`$ to zero and then removing the cap by [uniform integrability](../cluster-pairs/README.md#1-the-theorems) at fixed $`q,R`$ gives (3).

## 4. Central scores

Use the [central normalization](../central-unbounded/anchored.md#2-application-to-central-scores). The normalized weights are $`N^2`$ times the score expectations up to a fixed factor. If there were a positive limiting sum of central scores, they would have total weight $`\gg N^2`$, with $`w_0\le1/h`$ and weight sum at each pair at most one. All three coefficients are nonzero since the centers differ. One sparse role ensures that bounded heights can be discarded, by [the mixed energy argument](../xi/marked.md#2-two-kinds-of-labels).

For each fixed $`\gamma_0>0`$, positive limiting score mass with $`h\ge N^{\gamma_0}`$ would give exactly the problem in §2. Indeed use the displacement cut and the opposite divisor estimate of the central normalization. The displacement cut gives each coefficient size $`hN^{o(1)}`$ since the two largest speeds are comparable. The divisor estimate for the coefficient after division by the opposite pair gcd relative to the triple gcd implies the required one for the coefficient itself, since this gcd factor is $`N^{o(1)}`$. This is detailed for $`c`$ in [Repeated sums §3](repeat.md#3-application-to-central-scores), and applies to all positions. Pass to a dyadic band in $`h`$, retaining $`N^{2-o(1)}`$ weight and taking $`\log_N h\to\alpha\in[\gamma_0,1]`$ uniformly. This contradicts §2.

Consequently it suffices to take $`h=N^{o(1)}`$ while retaining positive limiting score mass, by slowly sending $`\gamma_0`$ to zero. We explain why the [subpower-height argument](../central-unbounded/anchored.md#2-application-to-central-scores) works here with $`\mu>17/7`$. In [the path proof](../central-unbounded/polynomial.md), every pair has reduced height at least $`N^{\mu-o(1)}`$ since two labels are comparable to the maximum and all pair gcds are $`N^{o(1)}`$. This suffices for its §2, including the comparison giving (3) there.

Use the notation of that proof through (9) in its §6. Even if the anchor label $`x`$ is small, $`X=x/(G u_yu_z)`$ there satisfies $`X L\ge N^{\mu-o(1)}`$ by the definition of the compensating real scale $`L`$, since all coefficient exponents vanish, $`G,u_y,u_z=N^{o(1)}`$, and $`\mu<3`$. Thus (7) gives the required replacement

```math
m_*=\log_N(M_*L)\ge\mu-o(1).
```

Use $`\xi=0.01`$ for the path length choice. We have $`g=1+o(1)`$ and $`R=o(1)`$ in that notation. For the least $`k\ge1`$ with $`kB_0\ge E+0.001`$, the second exponent comparison at the end of §6 satisfies

```math
E+k(2R-B_0)\le2E+0.001+2R-B_0
  \le 2g+0.001+o(1)<m_*-0.4
```

eventually. Here $`2R-B_0\le B_0`$ and minimality suffice, with $`E\ge-o(1)`$ for $`k=1`$. The first exponent comparison follows directly from the choice of $`k`$. The rest of the path and entropy proof is unchanged, excluding positive limiting score mass also in this case. This proves (2).

## 5. Finite checks

Run on Python 3.9 or later with assertions enabled.

```sh
python3 -IB check_step.py
python3 -IB check_digits.py
```

[The step checks](check_step.py) test 5,832 repeated sums, 2,182 path families, 504 five-column minors and 9,450 divisibilities in the extension argument. They also test the quadratic residue and evaluation gcd estimates.

[The digit checks](check_digits.py) evaluate the exponent margins using exact fractions. The wide determinant has 10,518,300 and 13,884,156 columns in its two blocks. The script verifies its total monomial degree by summation. It also tests 75,024 cubic congruences, 28,026 entries of the form on the linear kernel, and 8,155 residue classes for the clearing argument. These finite tests are supplementary to the proofs.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
