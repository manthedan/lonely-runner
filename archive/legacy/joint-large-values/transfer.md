# Two primes and a shorter length

[Theorem and notation](README.md#1-theorem)

## 1. Target times

Suppose (2) fails. Thus there are no dense progressions at the fixed tolerance, and after choosing a sequence we have a measurable set $`E`$ with

```math
|E|\gtrsim L/(N A^2),\qquad
T(t)\ge K_0=N/(L B_0)\quad(t\in E),\qquad 1\le B_0\lesssim1.
```

Fix $`0<\beta<\min(\epsilon/20,10^{-4})`$ and put $`P=H^\beta`$. Choose $`B\lesssim1`$ with $`B/B_0\to\infty`$ and let

```math
D=A/B,\qquad L_*=M/(4D)=L B/4.
```

Consider the products $`d=p r`$ of primes with $`p\in[P,2P]`$, $`r\in[D/P,2D/P]`$. Their ranges are disjoint for large $`H`$, and there are $`\asymp_* D`$ choices.

**Lemma 2.** There exists a measurable set $`S`$ of measure $`\gtrsim L/N`$ of times $`s`$ with both properties below.

* At least $`K_0/2`$ hits at radius $`1/L_*`$ remain after deleting one most populated center. In particular their count divided by $`N/L_*`$ tends to infinity uniformly.
* There are $`p,r`$ as above and $`t\in E`$ with $`s=d t\bmod1`$ and $`\gtrsim N/L`$ hits at $`t`$ at radius $`1/M`$ whose labels are coprime to $`d`$.

**Proof.** This is the argument of [the prime projection and target estimates](../raw-center-tail/tail.md#3-prime-projections) at polynomial heights with two prime factors. Denote the full count at radius $`1/L_*`$ by $`X_*(s)`$ and the count after the deletion by $`T_*(s)`$. We use $`S`$ defined by the two properties with $`K_0/2`$ as lower bound also on the coprime hits.

At each $`t\in E`$ keep at most $`2\lceil K_0\rceil`$ hits with at least $`K_0`$ left after removing any one center. If some center has $`\lceil K_0\rceil`$ hits, use that many there and the same number outside it. Otherwise take any up to that total, filling the quota if possible. All choices may be made in a fixed order. For a proportion tending uniformly to one of the products $`d`$, at least $`K_0/2`$ remain after restricting to labels coprime to $`d`$ and then removing any one center. Indeed each label has only boundedly many prime factors in the two ranges. For each good product use all ordered pairs of distinct centers on the coprime hits, at least $`K_0^2/4`$ pairs.

Writing $`s=d t-j`$ with integer $`j`$, these hits map injectively to hits at radius $`1/L_*`$ by $`(v,n)\mapsto(v,d n-j v)`$. Different centers stay different. In particular $`s\in S`$. The displacement

```math
\frac{v n'-w n}{\gcd(v,w)}
```

of a pair with labels $`v,w`$ and numerators $`n,n'`$ is multiplied by $`d`$. Thus from any image pair $`d`$ can be recovered up to subpowers since the image displacement is nonzero of polynomial size. Once $`d`$ is fixed the image determines $`j\bmod d`$ by coprimality and hence the entire source pair and time modulo one. Integrating, $`ds=d\,dt`$ on each branch, so

```math
N/L\lesssim A^2 K_0^2 |E|
  \lesssim \int_S X_* T_*,
```

using the lower bound on the measure of $`E`$. Here at most $`2 X_* T_*`$ ordered pairs at the target have distinct centers.

On $`S`$, $`X_*\ge K_0/2`$ whereas its mean is $`o(K_0)`$. Thus by [the variance and raw upper tail](../raw-center-tail/tail.md#1-statement), for every fixed $`\zeta>0`$,

```math
\int_S X_*^2\lesssim N/L,\qquad
\int_{T_*\ge H^\zeta N/L} T_*^2\lesssim H^{-\zeta} N/L.
```

The second estimate uses dyadic summation. Cauchy on the last event and $`T_*/X_*\le H^{-\zeta}`$ on $`X_*>H^{2\zeta}N/L`$ outside it show that the contribution from such large $`X_*`$ is negligible. Hence $`|S|\gtrsim H^{-4\zeta} L/N`$ and letting $`\zeta`$ tend to zero proves the lemma.

## 2. A version of the row inverse

We record the following consequence of [the centered row theorem](../spectral-rows/README.md#1-statement). Suppose there are $`\gtrsim h`$ points $`u`$ at mutual distances $`\gtrsim1/Y`$ on the circle. For each $`u`$ suppose there is a positive integer $`p\asymp_* P`$ and an integer $`b`$ with

```math
\#\{v\in V:\|v(u+b)/p\|\lesssim1/P\}\gtrsim N. \tag{3}
```

This forces a centered progression of rank at most two with volume $`\lesssim N`$ containing $`\gtrsim N`$ labels of $`V`$.

For detail, in that proof take rows $`s=(u+b)/p`$ indexed by $`u`$, allowing repetitions, and multiplier bound $`P'\asymp_*P`$ at least all the chosen $`p`$. Hypothesis (2) there holds with weight $`1_V`$. We give the precise changes, since we do not require the original multiplicity hypothesis on all multiples of these rows.

* Sections 2–4 there, through their (9), use only the number of rows, the weight bounds and the return condition. All counts and restrictions can use the indices, so in particular their selected $`S_3`$ in §5 has size at least the original number times $`N^{-(3r+1)\epsilon'-o(1)}`$, with $`r,\epsilon'`$ as in that proof.
* In [§5](../spectral-rows/README.md#5-growth-through-the-multiplier-scale), each interval of length $`1/(Y P')`$ contains at most $`\lesssim P'`$ rows. Indeed for each $`p`$ their $`p`$-fold multiples lie in an interval of length at most $`1/Y`$, which contains only subpower many of the original $`u`$. Thus the measure lower bound there becomes $`|S_3|N^{-o(1)}/(qY(P')^2)`$. The original number of rows is at least $`h N^{-o(1)}`$, so the Parseval upper bound (10) there is unchanged.
* In the first case of [§6](../spectral-rows/README.md#6-the-two-possible-ranks) use just $`n=p`$ from each surviving row. This gives $`|S_3|`$ separated values up to subpowers, again the required number $`h N^{-(3r+1)\epsilon'-o(1)}`$. The remaining rank and volume argument is unchanged.

Letting the tolerance there tend slowly to zero gives the stated conclusion. The exponents of $`P'`$ in base $`N`$ stay bounded below by a positive constant as required.

## 3. A subpower remaining length

If $`L\lesssim1`$, select $`\gtrsim h`$ points of $`S`$ at mutual distances at least $`1/Y`$, possible by its measure. For each such $`u=s`$ choose a preimage from Lemma 2 and write $`s=d t-j`$. Then $`(u+j)/p=r t`$ and

```math
\|v r t\|\le r/M\lesssim 1/P
```

for $`\gtrsim N`$ labels. By §2 this case is impossible. Henceforth work on a subsequence on which $`L`$ grows by a positive power.
