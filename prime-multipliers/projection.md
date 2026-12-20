# Two unmasked counts and a sum with restricted multipliers

[Main results and proof index](README.md)

In this chapter assume the following fixed data.

* There are three lists $`V_i`$ of at most $`N`$ distinct positive integers in $`(Y_i/2,Y_i]`$, for $`i=1,2,3`$. Put $`h_i=Y_i/N`$, $`[Y_i]>1`$ and $`[\max(Y_2,Y_3)]=\mu>1+\alpha`$, where $`0<\alpha<1/2`$. All scales and labels have polynomial size.
* The first list has energy $`E(V_1)\le N^{3-\xi}`$ with $`\xi>0`$ fixed. Neither of the other lists has $`\gtrsim N`$ labels in a translated progression of length $`\lesssim N`$, even on a subsequence. We have $`\gcd(v,w)\lesssim1`$ uniformly for $`v\in V_2,\ w\in V_3`$.
* Write $`\mu_{i,q}=N^{-1}\#\{v\in V_i:q\mid v\}`$. For a fixed $`\delta>0`$ assume in both positions $`i=2,3`$

```math
q\mu_{i,q}>h_i N^{-\delta}
  \quad\Longrightarrow\quad
N^\alpha\mu_{i,q}\lesssim1. \tag{4}
```

This is [the pruning conclusion](../relative-heights/centers.md#1-deleting-highly-populated-progressions). By counting multiples and by the divisor bound respectively,

```math
q\mu_{i,q}\le h_i,\qquad \sum_q\mu_{i,q}\lesssim1.
```

## 1. The mixed estimate

Use any $`P\ge1`$ with $`0\le[P]\le\alpha`$, and set

```math
H_P(t)=\sum_{m\in\mathcal M}|F(mt)|,\qquad
F(u)=\frac1N\sum_{v\in V_1} b_v e(vu),\qquad |b_v|\le1,
```

where $`\mathcal M`$ is any set of nonzero integer multipliers of absolute size $`\asymp_*P`$, all of whose prime factors are subpower, uniformly. The weights can be arbitrary.

For $`i=2,3`$ let $`X_i`$ count hits

```math
|vt-n|\le B/P,\qquad v\in V_i
```

on a real lift of $`t`$, **multiplied by $`P/N`$**. Use $`B\ge1`$ subpower. Write $`C_i`$ for the largest count at a single center $`n/v`$, with the same normalization, and $`T_i=X_i-C_i`$.

**Lemma 3.** If $`S`$ is a measurable set on which $`T_3/B`$ tends uniformly to infinity, then for some fixed $`\eta>0`$

```math
\int_S H_P X_2 T_3\ll N^{-\eta}P/N. \tag{5}
```

The same holds with the roles of $`2,3`$ interchanged.

In particular no balance condition between the two unmasked hit counts is required. To project pairs we will use a divisor of the masked multiplier. The choice of divisor can depend on the summand.

## 2. The least scale

Suppose (5) fails. On a subsequence the integral is $`\gtrsim P/N`$. Among all such examples on further subsequences of the fixed data, including both orientations, choose one with $`[P]`$ minimal. Indeed in taking a diagonal sequence toward the infimum we may take all subpower losses bounded by powers with exponents tending to zero, and $`T_3/B`$ bounded below by a sequence tending to infinity.

We have $`|S|\lesssim P/N`$ by [the raw tail bound](../raw-center-tail/tail.md#1-statement), since the expected number of raw hits is at most $`2B N/P`$ before normalization. If $`[P]=0`$, both normalized counts have subpower upper bounds directly since at most $`1+2B/P`$ numerators are possible per label. Then Hölder and energy give

```math
\int_S H_P \lesssim
P |S|^{3/4} (E(V_1)/N^4)^{1/4}
  \lesssim N^{-1-\xi/4}
```

which suffices. Hence $`[P]>0`$, and there is at most one hit per label. Also

```math
\int_S H_P^2\lesssim P/N. \tag{6}
```

Indeed the proof of [the absolute sum estimate](tests.md#1-counting-the-large-values) gives the weak square bound at every level $`D\ge1`$. In (3) restrict to a set where $`H_P\ge D`$. If its relative measure is $`\theta`$ there is a dyadic band with $`\ell/L\gtrsim D`$ on a subset of comparable measure up to subpowers. The projection estimate there thus gives $`\theta D^2\lesssim1`$. Sum dyadic levels up to the polynomial upper bound.

We may discard times at which any hits in positions $`2,3`$ have a common center. Such a center has subpower denominator by the cross gcd assumption. The total measure is $`\lesssim 1/(P\max(Y_2,Y_3))`$ so the cost is $`\lesssim P^2/\max(Y_2,Y_3)`$, saving a fixed power against $`P/N`$.

Choose a dyadic level $`A\le T_3<2A`$ retaining the lower bound. Suppose first $`[A]=0`$. If $`T_2`$ grows by a fixed power on a further dyadic restriction still retaining the bound, interchange the positions $`2,3`$, since $`T_2 X_3\ge T_2 T_3`$. To use this last comparison split $`X_2=T_2+C_2`$ first, and interchange only if the term with $`T_2`$ has the stated lower bound there.

To handle the term with $`C_2`$, its restriction to $`C_2`$ growing by a fixed power is negligible. In fact, for fixed $`\rho>0`$,

```math
\int_{\{C_2\ge N^\rho\}} C_2^2
  \lesssim\frac{P}{Y_2}
\sum_{q:\ P\mu_{2,q}\ge N^\rho} q\mu_{2,q}^2
  \lesssim\frac P N N^{-\delta}.
```

A center of denominator $`q`$ contributes at most $`P\mu_{2,q}`$ on arcs of total measure $`O(B q/(P Y_2))`$. Apply (4) and the divisor sum. Now use Cauchy with (6).

A subpower factor in place of $`X_2`$ is also impossible. By [the many-hit assignment](assignment.md#2-sources-of-the-assignment-condition) at $`P_0=P/B`$ on the third list, $`S`$ satisfies the assignment bound at $`X=Y_1 P`$, $`K=h_1 P^2`$. [Theorem 2](README.md#2-absolute-harmonic-tests) gives a power saving on $`\int_S H_P`$.

Thus by dyadic restriction and, if necessary, the interchange above, we may suppose $`[A]>0`$. We still denote the level set by $`S`$.

## 3. Projecting across the lists

For each $`m`$ choose a positive divisor $`d`$ of $`|m|`$ with

```math
d\asymp_* A,\qquad d\le A/(B\log N).
```

Indeed $`A\le P`$, so $`\min(|m|,A/(B\log N))\asymp_*A`$. Multiply prime factors in order until the next would exceed this quantity. The losses are subpower by hypothesis. Keep a dyadic range $`D\le d<2D`$ of these choices retaining the lower bound and put

```math
P'=P/D,\qquad B'=2B,\qquad
\mathcal M'=\{m/d: m\text{ retained}\}.
```

Here $`P'\ge1`$ and $`[P']=[P]-[A]`$. Define $`H_{P'}`$ with this set of multipliers, and $`X'_i,T'_i`$ using $`P',B'`$.

Make the change $`u=d t\bmod1`$, so $`t=(u+b)/d`$ for $`0\le b<d`$, with integration weight $`1/d`$ per preimage. A hit $`(v,n)`$ at $`t`$ gives the hit $`(v,d n-b v)`$ at $`u`$. This map is injective and sends distinct centers to distinct centers. Thus

```math
T'_3(u)\ge T_3(t)/D\ge A/D
```

for these preimages. In particular on their image $`S'`$ we have $`T'_3/B'\to\infty`$ uniformly.

At each $`u`$, delete one fixed most populated center in the projected third list. For a preimage from $`S`$, at most one original third center is lost. So there are at least $`(N/P)^2 X_2(t)T_3(t)`$ projected pairs from this preimage, counting all hits of position $`2`$ and those remaining from position $`3`$. They use distinct centers across the two positions by the earlier deletion.

Fix any such projected pair $`(v,n'),(w,l')`$. It has only subpower many preimages over all $`d,b`$. Indeed $`d`$ divides the nonzero polynomially bounded integer $`v l'-w n'`$. At each such $`d`$ the conditions

```math
b v\equiv-n',\qquad b w\equiv-l'\pmod d
```

give at most $`\gcd(d,v,w)\lesssim1`$ choices for $`b`$, fixing both original numerators.

For each fixed $`d`$ the contributing sum in $`H_P(t)`$ is at most $`H_{P'}(u)`$, as $`m\mapsto m/d`$ is injective for this $`d`$. Thus with $`H_P^{\mathrm{sel}}`$ restricted to the retained multipliers, the preimage count gives

```math
\begin{aligned}
  P/N
  &\lesssim \int_S H_P^{\mathrm{sel}} X_2 T_3\\
  &\lesssim \frac1D \left(\frac{P}{N}\right)^2
    \left(\frac{N}{P'}\right)^2
    \int_{S'} H_{P'} X'_2 T'_3
    =D\int_{S'} H_{P'} X'_2 T'_3.
\end{aligned}
```

The new integral is therefore $`\gtrsim P'/N`$. All assumptions persist, contradicting minimality and proving Lemma 3.
