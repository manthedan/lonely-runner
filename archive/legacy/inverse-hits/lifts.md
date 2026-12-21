# Pruning and prime lifts

[Theorems](README.md) · [Records](records.md)

Use one role as in Theorem 2. Put

```math
U=N/L,\qquad \sigma=L/(N A^2)=(N/M)^2/U^3.
```

In particular $`U\ge N^\epsilon`$ and $`U/(N/M)=A\ge N^\epsilon`$. The [raw tail](../raw-center-tail/tail.md#1-statement) at level $`\gtrsim U`$ after deleting one most populated center gives measure $`\lesssim\sigma`$, also with a subpower enlargement of the radius.

## 1. Few hits at each remaining center

We may retain a set of measure $`\gtrsim\sigma`$ with $`\gtrsim U`$ hits and at most $`\lesssim1`$ of these hits at each center. Indeed we show this by deleting hits at centers with many eligible labels. This argument uses the label band and the cubic tail.

Write $`c_d`$ for the number of labels divisible by $`d`$ and group denominators $`d`$ by $`c_d\in[C,2C)`$. The number of denominators in such a group is $`\lesssim N/C`$ by the divisor bound. If a hit has center of reduced denominator $`d`$ in this group, its label $`v`$ has $`v/d\ge C/2`$, since $`c_d\le Y/d`$ and $`v\ge Y/2`$. Consequently the center gives a hit of $`d`$ with radius $`\lesssim1/(M C)`$. The total mean in this denominator list is $`\lesssim N/(M C^2)`$.

Suppose some group with $`C`$ growing by a fixed power carried $`\gtrsim U`$ of the surviving hits on measure $`\gtrsim\sigma`$. If $`U/C`$ grows by a power then there are $`\gtrsim U/C`$ distinct centers there even after another single deletion. By the raw tail on this denominator list the measure is at most

```math
\lesssim (N/(M C^2))^2(C/U)^3
  =\sigma/C,
```

a contradiction.

Otherwise take a subsequence with $`C\gtrsim U`$. At least two distinct centers must have denominators with $`c_d\gtrsim U`$. If just one center from the group contributes, use also the center originally deleted, which then had $`\gtrsim U`$ actual hits. These two denominator hits in the combined list with $`c_d\gtrsim U`$ cost

```math
\lesssim (N/(M U^2))^2=\sigma/U
```

by the [distinct-center pair calculation](../raw-center-tail/tail.md#2-the-variance-and-an-arithmetic-bound) and the same divisor and radius estimates. This also contradicts the measure lower bound. Here and below a subsequence with limiting exponents suffices to disprove any fixed power violation.

For any fixed $`\eta>0`$ one can therefore discard all the groups with $`C\ge N^\eta`$ while keeping at least half the hits on at least half the initial set, for large enough $`N`$. Otherwise dyadic pigeonholing gives a forbidden group. Taking $`\eta\to0`$ slowly proves the claim.

Take a union $`E`$ of cells in a common equal partition of the circle into polynomially many cells, such that

```math
|E|\asymp_*\sigma
```

and each $`t\in E`$ has the above hits with a common radius $`R/M`$, $`1\le R\lesssim1`$. To do this use all cells meeting the retained set with mesh below $`1/(M Y)`$. The same hits persist across each cell on increasing the radius by $`1/M`$, using translated lifts where needed. The raw tail at the enlarged radius still gives the upper bound, since removing one most populated center costs $`\lesssim1`$ of our hits. We may select a fixed number $`\asymp_* U`$ of them measurably at each $`t\in E`$.

## 2. The first moment on narrow windows

Recall $`B=N^\gamma`$ and $`Q=U/B`$. Use the primes $`q\in[Q,2Q]`$. For $`z\bmod1`$ write

```math
f(z)=\sum_q1_E(qz),\qquad m=Q\sigma=\frac1{A^2 B}.
```

We have

```math
\int f\asymp_* m,\qquad
\int f^2\lesssim m. \tag{4}
```

The prime count here follows, for example, from the elementary bound in [Cluster Planes](../cluster-planes/converse.md#1-choosing-a-scale-and-prime-denominators). For the square the constant term contributes $`\lesssim m^2`$. At each nonzero integral frequency of polynomial size only $`O(1)`$ primes contribute, since any such prime divides the frequency and $`Q\ge N^{\epsilon-\gamma}`$. Thus Cauchy and Parseval bound the sum on any fixed polynomial range by $`O(Q|E|)`$. One can take a sufficiently large polynomial cutoff since $`1_E`$ has polynomially bounded variation. Indeed each dilation has the same property, so the coefficients of $`f`$ are at most a fixed polynomial divided by the frequency magnitude.

Let $`W(z)`$ be the hit count for $`V`$ at the smaller radius $`R/(M Q)`$ **after** deleting one most populated center. Then

```math
\int f(z)W(z)\,dz\gtrsim m B. \tag{5}
```

For $`t\in E`$ use its selected hits. For a prime $`q`$ each such hit $`(v,n)`$ with $`q\nmid v`$ goes to a unique $`z=(t+j)/q`$ among $`0\le j<q`$, by requiring $`n+jv`$ divisible by $`q`$. Use label $`v`$ and numerator $`(n+jv)/q`$. This is a hit at the required radius. At a fixed branch the center changes by the same injective affine map for every such hit.

In the branch average over $`j`$ the deletion therefore loses $`\lesssim1`$ selected hits. Summing over primes, each fixed label was excluded by only $`O(1)`$ primes, since $`Y`$ is polynomial. Thus the sum of the branch averages at $`t`$ is $`\gtrsim U`$ since $`U=Q B`$. Integrating over $`E`$ gives (5).

## 3. Many narrow windows

At the new scale the mean before deletion is $`\lesssim N/(M Q)=B/A`$. For any fixed $`\eta>0`$ the raw tail gives, by dyadic summation,

```math
\int_{\{W\ge B N^\eta\}}W^2
  \lesssim \frac{(B/A)^2}{B N^\eta}
  =m B^2 N^{-\eta}.
```

In using the raw tail we can take arbitrarily small fixed power losses, since all parameters are polynomial. By (4) and Cauchy this region contributes $`o(m B N^{-\eta/3})`$ to (5). Also $`W\le B N^{-\eta}`$ contributes negligibly, by the first bound of (4). The intervening band has measure $`\gtrsim m N^{-2\eta}`$, again by (4) and Cauchy. Taking $`\eta`$ slowly decreasing gives $`\gtrsim m`$ measure with $`W\asymp_* B`$.

Apply §1 again, with $`M Q`$ as multiplier length, $`B`$ as count threshold and $`m`$ as tail scale. The relative excess over the mean still grows by a power. All parameters obey the bounds there upon decreasing $`\epsilon`$. Thus at $`\gtrsim m`$ measure of times we have $`\gtrsim B`$ hits at mutually distinct centers, now taking just one per center. Split these at each time into three lists of the same integer size $`\asymp_* B`$ at most $`B`$.

## 4. Complete lists of relations

Select times separated by $`1/(Y M Q)`$ on the circle by a maximal packing. The number selected is at least

```math
\gtrsim m\,Y M Q=\frac{N^2 H}{B^3}.
```

If needed take a subset so this count is $`\asymp_*N^2H/B^3`$ when the latter quantity grows. Each triple has $`|m_i|\lesssim Y/(M Q)=H`$ by the hit inequalities, and $`m_i\ne0`$ by distinct centers.

For fixed labels $`v_j,v_k`$ and fixed $`m_i=v_j n_k-v_k n_j`$ in cyclic order there are at most $`\gcd(v_j,v_k)`$ possible residues of $`n_j`$ modulo $`v_j`$. The times for each such residue lie in an interval of length $`\lesssim1/(Y M Q)`$ on the circle. This proves the claimed bound on the number of occurrences. The same calculation with all three numerators gives $`\lesssim\gcd(v_1,v_2,v_3)`$ times for a specified triple $`v,m`$. Indeed two solutions for $`n`$ differ by an integral multiple of $`v/\gcd(v_1,v_2,v_3)`$.

At a given time and fixed first two labels, a primitive relation with no zero coefficient determines the third label. Thus at most

```math
O(B^2 N^{3\gamma/4})
```

triples at this time have primitive height below $`N^{\gamma/4}`$, a power saving even relative to the actual number of triples. This proves Theorem 2.
