# Integer directions at the sparse pair threshold

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We prove a strict power saving in a planar incidence problem arising in [the two-dimensional slice method](../slope-trim/README.md). This lowers the shape exponent $`11/6`$ for conditional sparse pairs by a positive amount. The gain is qualitative. The planar result uses restrictions on the lengths and multiplicities of primitive integer directions. Its proof uses two square decompositions, a bound for reciprocal sums and a partition of the directions.

## 1. Incidences in an integer square

For $`X\to\infty`$ and $`0\le\kappa\le1`$ put

```math
r=X^{1/3+\kappa},\qquad J=X^{7/6},\qquad D=X^{11/6+\kappa}.
```

**Theorem 1.** There is an absolute $`\eta>0`$ with the following property for all sufficiently large $`X`$ and all $`\kappa`$ in the given range. Consider at most $`X^{2+\eta}r^2`$ integer points in a square of side $`DX^\eta`$, and at most $`X^{4+\eta}r`$ distinct lines. Suppose every line has a primitive integer direction of length between $`JX^{-\eta}`$ and $`JX^\eta`$. At each direction, identified up to sign, allow at most $`X^{2+\kappa+\eta}`$ lines. Then the number of incidences is at most

```math
X^{4-\eta}r^2.
```

The [ordinary incidence bound](../slope-shift/higher.md#5-reduction-to-lines-in-a-plane) at the central sizes gives $`O(X^4r^2)`$, and the number of possible directions times the bound per direction has the full exponent of the number of lines.

We prove the theorem by contradiction along a sequence with $`\eta\downarrow0`$. We may take $`\kappa`$ fixed, by passing to convergent exponents and allowing factors $`X^{o(1)}`$. In the planar proof $`\lesssim,\gtrsim,\asymp`$ permit these factors.

1. [Neighboring triples](adjacent.md) uses the separation of integer directions to bound overlaps of strips and to subdivide the point region. In each of many small squares, two sets $`A,B`$ of size $`\asymp X^2`$ have small difference sets, and $`\gtrsim X^4`$ pairs between them have difference $`tj`$ for a single integer $`t`$ and primitive directions $`j`$.
2. [A surrounding square](meso.md) gives more points on the same lines. By iterating ordinary sumset bounds with rational dilations, this yields small sums $`A+\frac{n}{D_1-n}B`$ for many integers $`n`$ with a common $`D_1`$. Here the scalar acts by dilation.
3. [Recovering the scalar](reciprocal.md) shows that $`|A-B|\lesssim X^2`$ after taking a small parameter to zero. The key fact is that the ratios of those scalars determine one of the scalars by boundedly many field operations. Another possible value would preserve too many equalities of sums under a translated reciprocal map.
4. [A common step](common.md) uses triangle determinants and the bound on strips to select the same $`t`$ at many squares. Clusters carrying many of the same lines in a direction have large intersections after translation.
5. [The global argument](global.md) uses the point-line bound twice. The first use shows that six steps between such clusters reach a large collection. There the directions can be partitioned into sets of size $`\lesssim X^2`$ so that each reached cluster uses only subpower many sets. A second application summed over the partition gives a contradiction.

## 2. Conditional sparse pairs

Use the setting of [the previous theorem](../slope-trim/README.md#1-statement). Thus $`W_N`$ has at most $`N`$ distinct positive integer speeds, meeting each generalized arithmetic progression of bounded rank and volume $`O(N)`$ in $`o(N)`$ speeds uniformly for fixed bounds. At each center $`m/v`$ elect the smallest speed having that center, possibly in a containing list. With time $`t`$ uniform modulo $`N!`$, count ordered winning pairs from $`W_N`$ at distinct centers with errors $`N(vt-m)`$ in the respective intervals $`I_v,J_v`$ in a fixed bounded range. Write $`Y_{I,J}`$ for the count and $`m_I,m_J`$ for the limiting first means.

Take a joint limit with the ordinary observations $`Z`$ of finitely or countably many pairwise noncomparable presentations as in that theorem, including its assumptions on offsets, levels and absence of bounded relations. The horizontal dimensions $`d\ge2`$ are bounded. Each factor has underlying linear lattice

```math
\{(Bj,N((aB j)t+n)):j\in\mathbb Z^d,\ n\in\mathbb Z\},
```

where $`B`$ shrinks with determinant $`1/N`$ and $`aB`$ is integral.

**Theorem 2.** For each $`d\ge2`$ there exists $`0<\theta_d<1/12`$ with the following property. Put $`X=M/N`$. Suppose $`W_N\subset[M/C,CM]`$ for fixed $`C`$, with $`X\to\infty`$, and at every factor

```math
\|a\|\ll M,\qquad X^{11/6-\theta_d}\|B\|\ll1. \tag{1}
```

Then

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J.
```

In particular the conditional variance of the winning count at one interval family equals its ordinary mean.

For general sparse lists the conclusion also holds under the local condition at each factor separately. On every subsequence with $`M\ge\|a\|`$ and $`|W_N\cap[M/C,CM]|\gg N`$ for fixed $`C`$, require (1) at this factor. Constants may depend on the subsequence and range.

For one balanced factor with $`\|B\|\ll N^{-1/d}`$, this includes

```math
\max W_N\ll N^{1+\alpha},\qquad
\alpha\le\frac{1}{d(11/6-\theta_d)}.
```

Thus in particular the exponents $`3/11`$ at $`d=2`$ and $`2/11`$ at $`d=3`$ are included, each with a strict improvement. The result does not establish the general assertion at arbitrary relative growth.

**Proof.** Use [the proof of the previous theorem](../slope-trim/README.md#2-proof) at one factor. Its [two-frequency count](../slope-trim/two.md) and [parallel third vector count](../slope-trim/parallel.md) have strict margins even at $`s=11/6`$. These arguments remain valid for $`\|B\|\le X^{-11/6+o(1)}`$. Indeed each comparison there uses a limiting exponent. The preliminary cuts use only $`s>3/2`$, and the elementary upper bounds for the excess exponents include $`5-3s`$, $`3-2s`$ and $`3/2-s`$, all strictly negative. The [signed omissions](../slope-trim/trim.md) use the two-frequency bound with these strict margins and require no further change.

For the remaining triple count, [the equality argument](endpoint.md) proves a power saving at this limiting exponent. The only possible equality configuration would give point and line counts, directions and incidences contradicting Theorem 1.

This supplies a fixed positive margin also for sufficiently small **fixed** $`\theta_d>0`$ in (1). Indeed, if the arithmetic savings could degenerate arbitrarily close to the endpoint, choose a sequence with $`\theta_d`$ tending to zero, the allowed small exponent losses in the counts tending to zero, and the claimed power savings failing with exponents tending to zero. Take $`X`$ sufficiently large at each stage, so all fixed constants can be absorbed in subpowers. Then $`\|B\|\le X^{-11/6+o(1)}`$ and the limiting counts just treated give a contradiction. The exponents in the estimates use only the dimension and shape margin. Lower bounds on the shortest length and other fixed cutoffs can change the size threshold.

Choose $`\theta_d`$ and the exponent for the omissions first. Take the two truncation exponents in the earlier high-ratio estimate sufficiently small after these choices, and then the small-height parameters in their original order. The [averaged errors and witness deduction](../slope-shift/inputs.md#4-completion) apply exactly as in the preceding proof. All new errors vanish at fixed narrowing prime and translation distance before taking the prime averages and sending the translation distance to infinity. The same reduction to one factor and a comparable range with its original election gives the local assertion.

## 3. Finite checks

Run the independent arithmetic examples with Python 3.9 or later and assertions enabled.

```sh
python3 -IB check_adjacent.py
python3 -IB check_meso.py
python3 -IB check_global.py
```

* [Neighbors and common steps](check_adjacent.py) checks 22,356 transverse strip intersections, 10,240 step assignments, 14,416 identities for alternating walks, 52,484 triangle determinants and 6,000 translation classes.
* [Rational steps and reciprocal sums](check_meso.py) checks 184,514 cross ratios and 5,625 powered dilations. There are 41,160 reciprocal tuples and 76 scalar recovery systems with 1,872 polynomial identities.
* [Endpoint and global comparisons](check_global.py) checks 374,803 endpoint cases, 7,381 single-direction estimates, 121 six-step comparisons and 378 direction partitions with 13,407 cells.

These tests illustrate the arithmetic. The uniform estimates use the arguments above.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
