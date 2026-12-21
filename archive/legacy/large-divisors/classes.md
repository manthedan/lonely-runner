# Several congruence classes through one hit

[Main results and proof index](README.md)

Use [the setting of Theorem 1](README.md#1-setting). We first prove a pointwise estimate. The use of both short coordinates of a reduced center in the count below is due to the collaborator working on prime sampling.

## 1. A pointwise count

Fix $`u\in[0,1)`$ and take a subcollection of $`\lesssim N/L`$ hits

```math
|vu-n'|\le 2B/L,\qquad v\in V.
```

Suppose each center occurs at most $`N^{1-\alpha+o(1)}`$ times. A class takes a prime $`p\in[D,2D]`$ and a residue $`j\bmod p`$ and uses the hits with

```math
p\nmid v,\qquad n'+jv\equiv0\bmod p.
```

**Lemma 2.** At most $`\lesssim R`$ classes contain $`\gtrsim N A/P`$ hits each.

Suppose instead that the number of classes exceeds $`R`$ by a fixed power along a subsequence. Split the centers by dyadic ranges of multiplicity, retaining more than $`R`$ classes by a fixed power and the same lower bound up to subpowers in a common band. Denote the multiplicity by $`N^{\sigma+o(1)}`$ where $`0\le\sigma\le1-\alpha`$.

Replace each center by its primitive vector $`(w,n)`$ with $`w>0`$. Since the original label and numerator were a common multiple of this vector and at least $`N^{\sigma+o(1)}`$ different multiples occur,

```math
w\lesssim Y N^{-\sigma},\qquad
|wu-n|\lesssim N^{-\sigma}/L.
```

Every incident class gives $`p\nmid w`$ and $`n+jw\equiv0\bmod p`$. Each retained class uses at least $`\gtrsim NA/(P N^\sigma)`$ distinct vectors out of at most $`\lesssim N/(L N^\sigma)`$. No vector belongs to two different classes at one prime.

For any fixed positive integer $`k`$, some $`k`$ classes at distinct primes now share at least

```math
\gtrsim \frac{N}{L N^\sigma}R^{-k} \tag{5}
```

vectors. Indeed add zero degrees up to the indicated upper bound on the number of vectors. The average degree over these vectors is at least the number of classes divided by $`R`$, up to subpowers, hence grows by a fixed power. Apply convexity to the number of ordered $`k`$-tuples of distinct classes per vector and average over the tuples.

Choose $`k`$ the least positive integer with $`ka>\mu-1-\sigma`$. Then

```math
k(d-a)<1-\alpha+d-\sigma.
```

If $`k=1`$ this uses $`\sigma\le1-\alpha`$. Otherwise $`k(d-a)\le\mu-1-\sigma+d-a`$ by (1), and $`\mu<2-\alpha+a`$ suffices.

Thus (5) grows by a positive power. All the vectors counted there belong to a planar lattice of determinant $`\asymp_* D^k`$, since the congruences at distinct primes specify the second coordinate modulo their product given the first. There are at least two independent vectors by primitivity. Triangulate the convex hull of these vectors together with zero, using all points as vertices. Every nondegenerate triangle has area $`\gtrsim D^k`$, so the number of vectors is at most

```math
\lesssim Y N^{-2\sigma}/(L D^k)
```

by the displayed bounds for the primitive vectors. This contradicts (5) since $`ka>\mu-1-\sigma`$.

## 2. At the projected count

Put $`K_0=NA/P`$ and use primes $`p`$ and $`t\in S`$ in (3). An incidence $`(p,t)`$ maps to $`u=pt\bmod1`$ with $`t=(u+j)/p`$, $`0\le j<p`$. Hits map by

```math
(v,n)\longmapsto(v,n'=p n-j v).
```

The map preserves distinct centers. For each $`t`$ select a collection of $`\asymp_*K_0`$ hits which still has $`\gtrsim K_0`$ after deleting any one center. This is possible by capping the largest center at the count off that center. Make the choices measurably, for example using a fixed ordering.

We may restrict to $`H(u)\ge\lambda`$ as in [Bands §2](bands.md#2-saturation-on-an-assignment-free-set), where $`H`$ dominates each inner sum in (3). We show that after losing a negligible contribution to (3) compared with $`P/N`$, the number of branches $`(p,j)`$ contributing at each $`u`$ is at most $`\lesssim R`$.

**Labels divisible by the prime.** Take $`c_N\asymp_*1`$ small enough that the selection has at least $`2c_N K_0`$ hits off any one center. Require at least $`c_N K_0`$ hits in the selection to have $`p\nmid v`$. If this fails the list of multiples of $`p`$ in $`V`$ has at least $`c_N K_0`$ hits even after dropping one most populated center. For each prime the measure of these times is at most

```math
\lesssim \mu_p^2\,P/(N A^3)
```

by the [raw tail bound](../raw-center-tail/tail.md#1-statement), with mean $`O(B N\mu_p/P)`$ before normalization. The logarithmic loss there is subpower, omitting empty lists. By Cauchy, (6) and the uniform distribution of $`pt`$ this costs at most

```math
\lesssim A^2\sum_p
  \left(\frac{\mu_p^2 P}{N A^3}\frac L N\right)^{1/2}
  \lesssim\frac P N R^{-1/2}
```

in (3). Here $`\sum_p\mu_p\lesssim1`$ by the divisor bound.

**A preliminary count.** For each remaining branch take ordered pairs from the selection at distinct centers with $`p\nmid v`$ at the first hit. Their number is $`\gtrsim K_0^2`$. Each projected pair at $`u`$ receives subpower many preimages over all branches. Indeed

```math
p\mid v_1 n'_2-v_2 n'_1\ne0,
```

an integer of polynomial size, and then $`j`$ is determined by the first hit. The number of distinct-center pairs at $`u`$ is at most $`2(N/L)^2X'T'`$ by deleting one most populated center. Since $`(N/L)/K_0=R`$ this gives the preliminary branch bound $`\lesssim R^2 X'T'`$.

## 3. Centers of high multiplicity

Let $`C'`$ be the normalized largest center at $`u`$. Put $`J_0\asymp_* N/P`$ large enough that

```math
N\mu_q>J_0\quad\Longrightarrow\quad
q\mu_q\le(Y/N)N^{-\delta}
```

by (2). Write $`U_0(u)`$ for the number of hits at centers occurring more than $`J_0`$ times, normalized by $`L/N`$. We have for some fixed $`c>0`$

```math
\int U_0^2\lesssim (L/N)N^{-c}. \tag{8}
```

Indeed each such center is a reduced fraction with denominator $`q`$ in the above range. For all centers at this denominator we may use the majorant $`L\mu_q`$ on arcs of radius $`O(B/(LY))`$ at its reduced fractions.

The same-fraction terms cost $`\lesssim (L/Y)\sum_q q\mu_q^2\lesssim (L/N)N^{-\delta}`$ by $`\sum_q\mu_q\lesssim1`$. By the [unequal-fraction bound](../prime-product/terminal.md#2-intersections-of-center-arcs) the other terms cost

```math
\lesssim \left(Y^{-1}\sum_q q\mu_q\right)^2
  \lesssim (P/N)^2,
```

since $`q\le Y/J_0`$. This suffices by $`\alpha+d<1`$.

When $`C'>1`$, $`X'\lesssim C'`$ by the test on $`T'`$, and $`C'\le U_0`$ eventually. Hence the preliminary count gives $`\lesssim R^2 U_0`$ branches there. Otherwise $`X'\lesssim1`$. If at least $`c_N K_0/2`$ selected hits with $`p\nmid v`$ project to centers counted in $`U_0`$, use these as the first hits of the pairs above. This again bounds the number of such branches by $`\lesssim R^2 U_0`$.

In either case their total cost in (3), using the change of variable with Jacobian $`1/p`$, is at most

```math
\lesssim \frac{A^2 R^2}{D}
\int_{H\ge\lambda} H U_0
  \lesssim\frac P N N^{-c/2}
```

by (6) and (8). Each remaining branch has $`\gtrsim K_0`$ hits with $`p\nmid v`$ among the projected hits on centers of multiplicity at most $`J_0`$. As $`X'\lesssim1`$, Lemma 2 applies to that entire subcollection at $`u`$. This proves the required bound of $`\lesssim R`$ branches.
