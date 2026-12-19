# Arithmetic masks and one arbitrary mark

[Main results and proof index](README.md)

In [the conditional estimate](conditional.md) keep the energy condition and replace the disjoint selection condition as follows. Give every row $`X=\pm k_X P_X`$ a mask $`0\le f_X(m)\le1`$ depending only on $`\gcd(m,k_X)`$, with mean $`\alpha_X`$ modulo $`k_X`$. Impose an election in at least one list. At every center $`m/k_X`$ modulo one on each line at most one row of that list may have a positive mask. The elected list and the sparse list may differ. For each hit multiply by the mask of the nearest integer.

**Theorem.** With both hits weighted this way in $`J`$,

```math
\left\|\mathbb E[J(t)\mid u]-
  \sum_{X,Y}4c_{XY}r_{XY}s_{XY}\alpha_X\alpha_Y/N^2
\right\|_1=o(1). \tag{8}
```

In particular the estimate also applies to hits on centered shells by expanding them into intervals. The conditioning allows one arbitrary measurable test of the phase $`u`$ with values in $`[-1,1]`$, varying with $`N`$.

Indeed discard rows of the elected list with $`\alpha_X<\delta`$. By independence of the primitive phases of a tested pair, the total cost in (8) is $`O_K(\delta)`$, including the subtracted means. The remaining rows satisfy the disjoint selection condition. It suffices to work with these for fixed $`\delta>0`$ and then let $`\delta\downarrow0`$.

## 1. Projection of the masks

Use the notation of [the projected interval](conditional.md#1-the-projected-interval), so $`X=(x,v), Y=(y,w)`$ with $`v,w`$ positive, $`w/v=a/b`$ reduced, and $`S=|ax-by|>0`$. For the kernel at integer $`m`$, average the product of the masks over solutions

```math
a m_X-b m_Y=m,\qquad m_X,m_Y\in\mathbb Z
\tag{9}
```

taken modulo the contents $`k_X,k_Y`$. When $`ax-by<0`$, one can negate $`m`$ and use the evenness of the masks. To check this weighting, take the second torus coordinate real over a full period. For fixed $`u`$ and fixed signed error of the first phase, a solution of (9) gives a unique lift of this coordinate and fixes the second signed error. Other solutions increment $`m_X,m_Y`$ by integer multiples of $`(b,a)`$, incrementing the real lift by multiples of $`1/\gcd(v,w)`$. There are exactly $`\gcd(v,w)`$ such solutions per period. They give the uniform distribution of the residue pairs since $`k_X\mid v,\ k_Y\mid w`$. This proves the weighting of the kernel, whose unmasked prefactor is $`\gcd(v,w)/v=1/b`$.

Let $`d=\gcd(a k_X,b k_Y)`$, a divisor of $`S`$. The possible residue pairs are precisely the solutions of (9) modulo $`d`$, since Bézout then lifts to equality. Multiplication of both residues by a common unit modulo $`\operatorname{lcm}(k_X,k_Y,d)`$ preserves the masks. Its reduction ranges over all units modulo $`d`$. Thus the weight in $`[0,1]`$ depends only on $`\gcd(m,d)`$, hence only on $`\gcd(m,S)`$. Averaged in $`m\bmod S`$ the weight is $`\alpha_X\alpha_Y`$ since all the congruence fibers have the same size. In (2) of the conditional proof each edge therefore carries a gcd mask on the integer $`m`$ of its interval train.

## 2. Weighted selected differences

In [the selected difference estimate](conditional.md#2-selected-differences) let the indicator at $`m`$ have any weight in $`[0,1]`$ depending on the edge $`e`$ and $`\gcd(m,d_e)`$. Write $`\nu`$ for the number of selected edges divided by $`L^2`$. Put

```math
B=\sqrt H\big(e^{-10T}+\zeta^{7/16}(1+T)^{17}\big).
```

We replace (3) by

```math
\|Z-\mathbb E Z\|_1\ll H e^{-10T}+ B+\sqrt{H\nu B}.
\tag{10}
```

Use exactly the same mark deletion. The deletions can always be made invariant on gcd classes. Indeed for each specified comparison with a second difference the marks sharing a center are precisely those divisible by $`d_e/\gcd(d_e,d_{e'})`$, so the required deletions are unions of such sets. Equivalently, keep only the deletions forced by (4) of [the mark lemma](../pair-concentration/progressions.md) for the prescribed nonexceptional pairs.

This leaves a sum $`Z_*`$ of weighted primitive grids, by grouping each numerator set according to the reduced denominator. Its mean is $`O(H\nu)`$ and its exact same-real-center contribution to the second moment is $`O(B^2)`$ by the proof of (3), since the weights only decrease it. These centered intervals have nonnegative weights, so $`H`$ and $`J_*`$ in [the square-sum theorem](../wide-grids/README.md#1-a-square-sum-estimate) are half the mean and half this contribution, respectively. Its variance estimate at exponent $`1/2`$ gives

```math
\operatorname{Var} Z_* \ll B^2+H\nu B.
```

The expected deleted count is still $`O(H e^{-100T})`$, proving (10).

## 3. Application

In [the dyadic ranges](conditional.md#3-transverse-coordinates), the estimate (4) holds unchanged. In the range $`U>V^{3/8}`$ take $`\nu\ll1/V`$, $`H\asymp_K U`$, $`T=\log(e UV)`$ as before. At the scale of (5) we multiply (10) by $`O_K(p_M q_D V/U)`$. The first two terms in (10) are then bounded by (5), and since $`H\nu V/U\ll_K1`$ the third term contributes at most

```math
O_K\left(p_M q_D
  \big(V(UV)^{-10}+V^{1/8}U^{-1/2}\log^{17}(eUV)\big)^{1/2}
\right).
```

The geometric sums still converge. Thus a failure would again give a range (6) with discrepancy bounded below.

In [the sampling argument](conditional.md#4-pooling-the-selected-edges), we have $`\nu\ll 1/k`$ and $`H\asymp_K k`$. We transport the weights unchanged on translating a sample, since every selected difference is unchanged. By (7) and Jensen,

```math
\limsup_{N\to\infty}\mathbb E B
  \ll_K k^{-3/8}\log^{17}(e k).
```

Consequently every term of (10) tends to zero in the iterated limits. This proves (8).
