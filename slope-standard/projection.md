# Pair projections with the original election

[Main results and proof index](README.md)

Use [the comparable list and single linear factor](../slope-orders/README.md#2-a-bound-for-one-linear-factor). Write $`b`$ for the integral speed row, $`\gamma=\gcd(b)>0`$, and $`v/\gamma=a_v/d_v`$ in lowest terms. We have $`|V|\le N`$, $`v\asymp M`$ on $`V`$ and $`a_v,d_v\le N^{D_0}`$ with fixed $`D_0`$. Use uniform time modulo one. Write

```math
L=\log N,\qquad l=\log L,\qquad
\sigma(m)=\sum_{p\mid m}\frac{\log p}{p-1},
```

where sums indexed by $`p`$ are over primes. Take $`N`$ large.

As in [the order estimates](../slope-orders/orders.md), at fixed $`q,R\ge1`$ let $`I_v`$ be the indicator of a winning hit $`|vt-m|\le 1/(qN)`$ with the original election. Let $`J`$ indicate that the linear lattice has a nonzero point in $`\|x\|\le R`$, $`|z|\le R/q`$. For $`s\mid\gamma`$ let $`P_s`$ be conditional expectation given $`st\bmod1`$, and put

```math
F_U=\sum_{v\in U} I_v,\quad
r_v=s/(s,v),\quad c_v=v/(s,v).
```

Thus $`J`$ is measurable given $`st`$. Uniformly in the sublist $`U`$,

```math
\mathbb E F_U\le \frac{2|U|}{qN},\qquad
\|F_U\|_2\ll1,\qquad
\mathbb E[J F_U]\ll_{R,d} q^{-2}+o_q(1). \tag{1}
```

Here $`o_q(1)`$ tends to zero as $`N\to\infty`$ at fixed $`q`$. These are [the first moment and pair estimates](../slope-orders/orders.md#1-a-projection-and-a-new-election), using the election within $`U`$ for an upper bound if needed. We will also use the bound $`4/(qN)^2`$ per pair of different labels.

## 1. Flatness from the reduced numerators

Suppose for all $`v\in U`$ that $`r_v\ge Y`$, where $`Y\to\infty`$, and

```math
\sup_{v\in U}\sigma(c_v)=o(\log Y).
```

Then

```math
\|P_s F_U-\mathbb E F_U\|_2=o_q(1). \tag{2}
```

Indeed the uniform law of $`m\bmod v`$ gives $`\mathbb E\log\gcd(m,c_v)\le\sigma(c_v)`$ by summing powers of primes. Choose $`D=Y^{o(1)}`$ tending to infinity so slowly relative to $`Y`$, but with $`\log D`$ sufficiently large relative to this uniform upper bound, that the fraction with $`\gcd(m,c_v)>D`$ is $`o(1)`$ for each $`v`$. Delete such rows. Their total retained mass in [the combined projection estimate](../wide-grids/projection.md#2-the-combined-estimate) is $`o(1)`$ and they have total weight at most one at every original center, so their projection has centered norm $`o_q(1)`$ by (3) there with frequency cutoff tending to infinity.

At a projected center of reduced denominator $`h`$ the remaining labels satisfy

```math
c_v=h\gcd(m,c_v),\qquad c_v/r_v=v/s.
```

Thus all participating $`r_v`$ lie between the least such integer $`Y_0\ge Y`$ and $`O(D)Y_0`$ by comparability. Their total weight at this center is bounded by the probability that one of them divides a uniform residue modulo $`s`$, by [the lift formula and (2)](../wide-grids/projection.md#1-two-bounds-for-the-projected-weights). We use this estimate separately at each center with its own participating set. The [thin divisor window](../projection-cuts/window.md#1-probability-of-a-divisor-in-a-thin-window) bounds this probability by $`o(1)`$ uniformly since $`\log D=o(\log Y)`$. Apply the same combined estimate to the remaining rows. This proves (2).

## 2. Conditional products

Suppose the least prime divisor of $`s`$ tends to infinity (allow $`s=1`$). Suppose for every $`v`$ in $`U\cup T`$,

```math
\sum_{p\mid r_v}1/p=o(1) \tag{3}
```

uniformly. Then

```math
\mathbb E\!\left[J\!\sum_{\substack{v\in U,w\in T,\ v\ne w\\
  (r_v,r_w)=1}} I_v I_w\right]
  \le (1+o(1))\mathbb E[J(P_s F_U)(P_s F_T)]+o_q(1). \tag{4}
```

Fix one such pair and $`x=st\bmod1`$. Write $`t=(x+j)/s`$ with $`0\le j<s`$ uniform. For $`v`$ sum over integers $`h`$ with $`|c_v x-h|\le r_v/(qN)`$. A raw occurrence indexed by $`h`$ requires

```math
r_v m=h+c_v j.
```

Thus the index pins one residue modulo $`r_v`$. The corresponding $`w`$ index $`h'`$ requires $`r_w n=h'+c_w j`$. The two pins have product probability by coprimality. Given either or both pins, the remaining digits of $`j`$ have the uniform product law over the primes of $`s`$ subject to those pins.

For a given label, the winner mask is a nonnegative decreasing function of the capped prime valuations of its numerator. Indeed any exclusion by an earlier label $`u`$ is divisibility of the numerator by $`v/(v,u)`$ for the label $`v`$. At primes outside $`s`$, the capped valuations are fixed by the index. For $`p^e\parallel s`$ let $`k=\nu_p(v)`$. If $`k<e`$ the pin fixes $`e-k`$ digits, leaving $`m`$ uniform modulo $`p^k`$. If $`k\ge e`$ there is no pin and the valuation is constant when $`p^{k-e}\nmid h`$. Otherwise the valuation capped at $`k`$ is

```math
k-e+\min(e,\nu_p(j-j_v))
```

for a single root $`j_v\bmod p^e`$. Apply these facts also to $`w`$.

Compare the joint average of the masks to the product of the separate averages, one prime at a time. At a prime with one pin replace the other mask by its maximum in that coordinate. This increases its separate expectation by a factor at most $`(1-1/p)^{-1}`$ since the minimum valuation has probability at least $`1-1/p`$. The pinned coordinate retains its own law. At an unpinned prime where both masks have roots, if the roots differ modulo $`p`$ the two deficits from the maxima have disjoint supports. Their covariance is nonpositive, so the joint average is at most the product here. When the roots agree modulo $`p`$, again replace one input by its maximum with the same factor as above. Constant inputs need no factor. These comparisons hold with all the other digits fixed and preserve decreasing dependence in the remaining coordinates on taking the separate averages. Thus the resulting factors multiply.

By (3) pinned primes cost $`1+o(1)`$. For a common root, there is an admissible $`j`$ making both $`m,n`$ divisible by $`p`$. Consequently $`p`$ divides

```math
\ell=\frac{wm-vn}{g},\qquad g=(v,w).
```

The integer $`\ell`$ is constant on the two fixed indices, since the coefficients of $`j`$ cancel. For $`\ell=0`$ the two centers agree and the original masks cannot both pass. For $`\ell\ne0`$ keep first the indices on which

```math
\sum_{p\mid(s,\ell)}1/p\le \epsilon_N.
```

They cost a factor $`1+o(1)`$ for $`\epsilon_N\to0`$. Dropping the restrictions on the product side and summing the indices yields the product bound in (4) for this part.

To dispose of the omitted indices on the original side, put $`H=\max(v,w)/g`$. Then $`0<|\ell|\le 2H/(qN)`$. For each fixed $`\ell`$ there are $`g`$ classes of solutions modulo the simultaneous translation by $`(v,w)`$, by the primitive linear equation. Each class costs at most $`2/(qN\max(v,w))`$ in time, by intersecting the two intervals on the line and periodizing. Hence

```math
\mathbb E\left[I_v I_w \sum_{p\mid(s,\ell)}\frac1p\right]
  \ll \frac1{qNH}\sum_{p\mid s}\frac1p
  \left\lfloor\frac{2H}{qNp}\right\rfloor
  \ll (qN)^{-2}\sum_{p\mid s}p^{-2}.
```

Here the integrand is read as zero off a joint hit. The sum of reciprocal squares is $`o(1)`$ uniformly as the least prime grows. Take $`\epsilon_N`$ tending to zero sufficiently slowly and sum over labels. This proves (4).

## 3. Use on rectangles

If (2) holds on $`U`$, the right side of (4) is

```math
O_{R,d}(q^{-3})+o_q(1) \tag{5}
```

by (1) and Cauchy–Schwarz, since $`\mathbb E[J P_s F_T]=\mathbb E[J F_T]`$. Pairs sharing a prime of the two defects cost $`o_q(1)`$ if their number is $`o(N^2)`$, by the elementary pair bound. If $`s`$ divides all members of $`T`$ we can dispense with both (3) and the least prime condition. Re-elect within the multiples of $`s`$ for the second count, as in [the order estimates (4)](../slope-orders/orders.md#1-a-projection-and-a-new-election), and apply (2). This last use assumes $`r_v>1`$ on $`U`$.
