# Projecting the outer factors

[Main results and proof index](README.md)

Use [the assumptions and harmonic sum](bands.md#1-the-scales) and [the normalized counts](terminal.md#1-a-high-mixed-integral). Here we prove (4) without a bound on $`D`$ other than $`[LD]\le\alpha`$ and conclude the mixed estimate.

## 1. The high integral

Suppose $`T_3/B\to\infty`$ uniformly on $`S`$, and

```math
\int_S H_P X_2 T_3\gtrsim P/N. \tag{7}
```

Choose such a failure with $`[D]`$ minimal, allowing both orientations of the last two positions. Keep the sequence of lists and the inner band scales $`L`$ fixed, up to subsequences. This minimum exists by the same diagonal selection as in [the least-scale argument](../prime-multipliers/projection.md#2-the-least-scale). In particular $`P^+(d)\lesssim1`$ uniformly on the outer factors after diagonal selection. By [the terminal estimate](terminal.md), $`[D]>0`$.

We may suppose $`T_3\asymp A`$ on $`S`$ for some $`[A]>0`$, passing to a subset and interchanging the last two positions if necessary. Indeed if a dyadic band of subpower $`T_3`$ gives (7), split $`X_2=T_2+C_2`$.

* A fixed positive exponent for $`T_2`$ in the first term permits the interchange using $`T_2 X_3\ge T_2 T_3`$.
* A fixed positive exponent for $`C_2`$ in the second term is negligible by (2) and the [large-center square bound](../prime-multipliers/projection.md#2-the-least-scale). This bound applies since $`[P]\le\alpha`$ and the pruning is imposed at the upper exponent $`\alpha`$.
* Subpower upper bounds for $`X_2`$ or either part suffice for a contradiction by (3). The assignment condition follows from the [many-hit test](../prime-multipliers/assignment.md#2-sources-of-the-assignment-condition) in position 3.

Here $`|S|\lesssim P/N`$ by the raw count estimate in (5), which applies unchanged at this $`P`$.

As in [the projection of pairs](../prime-multipliers/projection.md#3-projecting-across-the-lists), discard times with a common hit center of positions 2 and 3. This costs at most $`\lesssim P^2/\max(Y_2,Y_3)`$ by the cross gcd condition and the pointwise subpower times $`P`$ bound for $`H_P,X_i`$. This is negligible.

For each $`d\in\mathcal D`$ choose a divisor $`e\mid d`$ such that

```math
e\le\min(D,A/(B\log N)),\qquad
[e]=\min([D],[A])>0.
```

This is possible by multiplying prime factors of $`d`$ up to the cutoff, since all are subpower and $`d\asymp_*D`$. Retain a dyadic range $`E\le e<2E`$ preserving (7), and put

```math
D'=D/E,\qquad P'=L D',\qquad B'=2B.
```

For $`\mathcal D'`$ take all distinct values of $`d/e`$ retained, of size $`\asymp_*D'`$ and with the same prime bound. At each fixed $`e`$ the map $`d\mapsto d/e`$ is injective. Hence at $`u=et\bmod1`$ the part of $`H_P(t)`$ with this choice of $`e`$ is at most $`H_{P'}(u)`$.

In each of the two hit lists write $`t=(u+j)/e`$ in $`[0,1)`$ and project a hit $`(v,n)`$ to $`(v,en-jv)`$. All these hits belong to the primed counts at $`u`$, with distinct centers preserved. Thus $`T'_3(u)\ge T_3(t)/E\ge c B\log N`$ for an absolute constant $`c>0`$, and $`T'_3/B'\to\infty`$ uniformly on the union $`S'`$ of the images.

After a common deletion of one most populated center of the third list at $`u`$, at least $`(N/P)^2 X_2(t) T_3(t)`$ pairs at each preimage still project. Each projected pair $`(v,n'),(w,l')`$ from these has only subpower many preimages over all $`e,j`$. Indeed $`e`$ divides the nonzero determinant $`v l'-w n'`$ of polynomial size. For fixed $`e`$, the congruences $`jv\equiv -n'`$ and $`jw\equiv-l'`$ modulo $`e`$ give at most $`\gcd(e,v,w)\lesssim1`$ values in $`0\le j<e`$. Using the change of variables with weight $`1/e`$ per preimage we obtain

```math
\frac PN\lesssim
  \frac1E\left(\frac N{P'}\frac PN\right)^2
\int_{S'} H_{P'} X'_2 T'_3
  = E \int_{S'} H_{P'} X'_2 T'_3.
```

The primed data therefore still give (7), whereas $`[D']<[D]`$. This contradiction proves (4) at all the stated scales.

## 2. The trilinear estimate

Suppose $`[P]=\alpha`$. In the last two positions use smooth bands $`G_i`$ with scales $`[M_i]=\alpha`$, as in [the restricted trilinear estimate](../prime-multipliers/mixed.md). In the first position take

```math
G_1^*(t)=\sum_{d\in\mathcal D}G_L(dt).
```

Then for some fixed $`\eta>0`$

```math
\int|G_1^* G_2 G_3|\ll N^{-\eta}P/N. \tag{8}
```

Apply the cited trilinear proof with $`P`$ as the common multiplier scale in its normalizations. All individual scales $`M_i`$ differ at most by subpower factors. Here are the precise substitutions.

1. We have $`|G_1^*|\le H_P\lesssim P`$, and $`\int |G_1^*|^2\lesssim P/N`$ by Parseval. Indeed all frequencies $`d b v`$ are nonzero with subpower multiplicity by divisors, and there are $`\lesssim PN`$ summands, each with coefficient $`O(1/N)`$.
2. For any set $`S`$ with $`|S|\lesssim P/N`$ the square estimate for $`H_P`$ is (2). At a large residual in either unmasked list the assignment transfer in the cited proof therefore yields (3) on a retained half, exactly as there.
3. The high-count terms use (4) from §1 in either orientation. The tail width $`B`$ may include the subpower ratios $`P/M_i`$. No change to the center estimations on the unmasked positions is needed.

Thus all terms in that proof save a power. This proves (8).
