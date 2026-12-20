# Removing rational centers in one Fourier sum

[Main results and proof index](README.md)

## 1. The estimate

Use one role from [the setup of the integral](centers.md#2-expanding-the-integral), suppressing its index. In this chapter $`Y`$ denotes that role's upper scale, $`h=Y/N`$, $`[M]=\alpha`$, $`[Y]=\nu`$, where

```math
0<\alpha<1/4,\qquad 1<\nu\le2,\qquad \nu+6\alpha<3.
```

Let $`V\subset(Y/2,Y]`$ have at most $`N`$ integer labels. Use the same $`G,Z_{a/q},Z,R=G-Z`$ and $`0<\theta<\alpha/20`$ as in the cited chapter, allowing **any** low cutoff $`0\le Q_0\le h`$. The low arcs are disjoint. On one with $`|Z_{a/q}|\ge N^{-\theta}`$ the center subtraction is mandatory. Otherwise it is chosen from zero and all available subtractions to minimize $`|R|`$.

**Lemma.** Uniformly over these choices of low cutoff we have

```math
\int |G|^2+\int |Z|^2+\int |R|^2+\int |R|^3\lesssim M/N.
\tag{14}
```

If $`E(V)\le N^{3-\xi}`$ with $`\xi>0`$ fixed, then there is some fixed $`\delta_0>0`$ such that

```math
\int |R|^3\ll N^{-\delta_0}M/N. \tag{15}
```

For $`G`$ the square bound follows by Parseval and the divisor bound on nonzero frequencies. Write $`\mu_q=N^{-1}\#\{v\in V:q\mid v\}`$. For $`Z`$ use (11) to bound the square integral by

```math
O\left(\frac M Y\sum_q q\mu_q^2\right)\lesssim M/N
```

since $`q\mu_q\le h`$ and $`\sum_q\mu_q\lesssim1`$. The square bound for $`R`$ follows immediately.

## 2. Power levels

Suppose $`1\lesssim A\ll M`$ and along a subsequence $`[A]>0`$. We claim that on the set $`|R|\ge A`$ there are at least $`c A N/M`$ hits

```math
|vt-n|\le B/M
```

left after removal of one most populated center $`n/v`$, except on a set of measure saving a fixed power over $`M/(N A^3)`$. Here $`c>0`$ is fixed and $`B=N^{o(1)}`$ can grow sufficiently slowly. We use a real lift of the time.

Indeed a label outside these hits contributes negligibly to $`G`$, also after any label deletion, by Poisson summation and rapid decay. We may take $`B\to\infty`$ subpower such that the bound summed over all such labels is $`o(1)`$, by using successively higher fixed orders of decay. Each label contributes $`O(M/N)`$. Hence there are at least $`2c A N/M`$ hits for $`c`$ small, using all labels or those remaining after the mandatory subtraction. If a most populated center leaves fewer than $`c A N/M`$ hits, it contains at least $`c A N/M`$ labels. It is some reduced $`a/q`$ with

```math
M\mu_q\ge c A,\qquad
q\le h M/(cA),\qquad
\|t-a/q\|\le2 B/(Y M).
```

This is one of the available arcs. Its hit labels are multiples of $`q`$. If no subtraction is mandatory, then $`|G-Z_{a/q}|\ge A`$ by the minimum rule. If this same center is mandatory, the same inequality holds. In either case removing multiples of $`q`$ would leave at least $`2c A N/M`$ hits, a contradiction.

In the remaining case another center is mandatory. By [the overlap bound (12) with the constant majorants](centers.md#2-expanding-the-integral) the measure of such times is

```math
\lesssim N^{5\theta} M^2/(N^2 A)
  \le \frac{M}{N A^3}N^{5\theta+3\alpha-1+o(1)}.
```

This proves the claim.

By [the raw tail bound](../raw-center-tail/tail.md#1-statement), the claimed many hits after removing one center have probability at most $`N^{o(1)}M/(N A^3)`$. Indeed their mean before removal is $`\lesssim N/M`$ and the threshold exceeds this by a fixed power. If the list is nonempty its mean is bounded below by an inverse polynomial. We have thus proved the same upper bound on the measure of $`|R|\ge A`$. This yields the cubic bound in (14) by dyadic selection, using the square estimate at subpower or smaller levels. More formally any failure by a fixed power would yield a violating dyadic band with a positive limiting exponent of $`A`$ after passing to a subsequence, since $`R=O(M)`$.

## 3. Reduction at saturation

Assume the energy saving but suppose (15) fails. By taking a diagonal sequence and then a dyadic band there is $`A`$ with

```math
1\lesssim A\ll M,\qquad \Pr(|R|\ge A)\gtrsim M/(N A^3).
\tag{16}
```

Write

```math
F(t)=\frac1N\sum_{v\in V}e(vt).
```

We obtain one of the following tests on a set $`S`$ of measure $`\gtrsim L/N`$ for a scale $`L`$ with $`0<[L]\le\alpha`$.

* **Ordinary test.** $`L=M`$ and $`|G|\gtrsim1`$ on $`S`$, with $`|G-Z_{a/q}|\gtrsim1`$ there for every available subtraction.
* **Hit test.** On $`S`$ the number of hits at radius $`1/L_*`$ left after removing one most populated center, divided by $`N/L_*`$, tends uniformly to infinity. Here $`L_*\asymp_*L`$.

Indeed if $`[A]=0`$ discard the entire mandatory set, of measure $`\lesssim N^{2\theta}/N`$ since at most $`O(N^\theta M)\cdot N^{o(1)}`$ denominators have $`M\mu_q\gg N^{-\theta}`$ and mandatory denominators are at most $`h`$. We obtain the ordinary test by the minimum rule.

If $`[A]>0`$, retain the many-hit set in §2 and put $`L=M/A`$. Apply [the projection at saturation](../raw-center-tail/tail.md#4-a-large-target-set-at-saturation) with radii $`B/M`$, threshold $`K_0=c N/L`$, and $`P=A/B^2`$. The mean times $`P`$ is $`o(K_0)`$ and the measure required there is $`\gtrsim1/(P^2 K_0)`$, valid by (16). The resulting set $`S`$ has measure $`\gtrsim L/N`$ and there are at least $`K_0/2`$ hits after removing one most populated center at radius $`1/L_*=2P B/M`$. Since $`L_*=L B/2`$, these are the required counts.

For this hit test fix an even smooth compactly supported function $`\phi`$ with Fourier transform nonnegative everywhere and at least one on $`[-1,1]`$, as in [the positive kernel proof](../joint-large-values/assignments.md#3-choosing-the-label-weights). By Poisson summation,

```math
\sum_{m\ne0}\phi(m/L_*) F(mt)\gg1 \tag{17}
```

on $`S`$. In fact the sum including zero tends uniformly to infinity and the zero term is bounded.

If $`[L]=0`$ this already contradicts the energy saving. Indeed there are then subpower many multipliers, and for one of them $`|F(mt)|\gtrsim1`$ on a set of measure $`\gtrsim1/N`$. By Haar invariance $`\int|F|^4\gtrsim1/N`$, whereas this integral is $`E(V)/N^4`$. This also covers $`L`$ bounded.

Thus $`[L]>0`$ as asserted. The energy assumption excludes any translated progression of length $`\lesssim N`$ with $`\gtrsim N`$ labels, since their sumset has size $`\lesssim N`$. The [projection argument](projection.md) and [path argument](paths.md) below rule out both tests, proving (15).
