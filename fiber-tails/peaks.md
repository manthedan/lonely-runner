# Removing a center in a smooth Fourier sum at arbitrary height

[Conditional counts](README.md#2-a-conditional-cubic-estimate)

## 1. A periodic subtraction

Let $`V_i`$ be lists of at most $`N`$ distinct positive integer speeds. We allow arbitrary heights and arbitrary overlaps between lists. Use $`1\le M_i\le D\le N^C`$ for fixed $`C>0`$. Put $`\rho_i=|V_i|/N`$, $`\rho=\max_i\rho_i`$. Use $`\lesssim,\gtrsim,\asymp_*`$ for comparisons up to factors $`N^{o(1)}`$.

With $`|c_{i,v}|\le1`$, $`e(y)=\exp(2\pi i y)`$, and fixed smooth functions $`\psi_i`$ compactly supported away from zero, write

```math
G_i(t)=\frac1N\sum_{v\in V_i}c_{i,v}
\sum_{m\in\mathbb Z}\psi_i(m/M_i)e(mvt)
  =\frac{M_i}N\sum_{v\in V_i,n\in\mathbb Z}
c_{i,v}\widehat\psi_i(M_i(n-vt)).
\tag{1}
```

Use the transform with negative sign. The second expression groups naturally by center $`z=n/v`$ on a real lift of time. Choose a center maximizing the sum of **absolute values** there and take the least such center in a tie. Write $`Z_i`$ for the complex sum from this center, including the normalization, and $`R_i=G_i-Z_i`$. Use zero for both if all terms vanish. Absolute convergence gives existence and only finitely many ties at a positive maximum. Both functions inherit invariance under shifts by $`1/q`$ whenever all speeds in that role are divisible by $`q`$, since all centers shift by the same amount.

**Theorem 4.** With normalized integration over one period,

```math
\int (|G_i|^2+|Z_i|^2+|R_i|^2+|R_i|^3)\lesssim
\rho_i M_i/N,\qquad
\int |R_i||Z_j|^2\lesssim \rho_i\rho_j M_j/N.
\tag{2}
```

Take three roles and put $`(P_1,P_2,P_3)=(R_1,R_2,R_3)`$ or $`(R_1,R_2,Z_3)`$. Fix $`\alpha,\delta>0`$. Assume $`V_1\subset q\mathbb Z`$ and the [contracted parameter](README.md#1-counts-and-orders) $`\lambda`$ for $`V_2`$ at $`q`$ is at most $`N^{-\delta}`$. Then for some $`c>0`$ and all sufficiently large $`N`$,

```math
\int_{\max_i|P_i|\ge N^\alpha}|P_1P_2P_3|\le N^{-c}\rho D/N.
\tag{3}
```

In the second case one may instead impose $`\lambda,\Theta\le N^{-\delta}`$ on $`V_3`$ alone, keeping $`V_1\subset q\mathbb Z`$. In particular the condition on either partner holds if $`q`$ has subpower divisor count and every speed in that partner has order at least $`N^{2\delta}`$ modulo $`q`$.

The choice of center in (1) avoids any spacing hypothesis on different rational arcs. The result does not bound the part of the integral where all three factors stay bounded, or assert that the subtracted terms give an independent main term.

## 2. Square and mixed bounds

We use the [gcd estimate](../raw-center-tail/tail.md#2-the-variance-and-an-arithmetic-bound)

```math
\sum_{v,w\in V_i}\frac{\gcd(v,w)}{\max(v,w)}
  \lesssim |V_i|.
\tag{4}
```

For fixed $`v,w`$ the number of pairs of nonzero integers $`m,n`$ in the multiplier support with $`mv=nw`$ is at most $`O(M_i\gcd(v,w)/\max(v,w))`$. Thus (4) gives the $`G_i`$ square bound by orthogonality.

For fixed small $`\eta>0`$ keep hits with $`|vt-n|\le r_i=N^\eta/M_i`$ in the second expression in (1). Omitting the rest costs $`O_B(N^{-B})`$ in absolute sum for every fixed $`B`$, by rapid decay. In the following bounds use the original maximizing center. Each retained term costs $`O(M_i/N)`$.

For the $`Z_j`$ square take two labels $`v,w\in V_j`$ hitting at a common center. All such centers are $`n/g`$, $`g=\gcd(v,w)`$, and the time is within $`r_j/\max(v,w)`$ of that center. The integral of their count is $`2r_j g/\max(v,w)`$. Sum by (4) and let $`\eta`$ decrease to zero.

For the mixed bound, $`|R_i|`$ is bounded by the sum of absolute values outside **any** one center, in particular the center used by $`Z_j`$. For each pair $`v,w`$ as above, use the [distinct-center pair estimate](../ratio-root/unequal.md#2-pair-and-variance-bounds) between the speed $`g`$ with radius $`r_j g/\max(v,w)`$ and any speed in role $`i`$ with radius $`r_i`$. The joint integral for this fixed triple is at most $`4 r_i r_j g/\max(v,w)`$ before including the factors $`(M_i/N)(M_j/N)^2`$. Sum by (4) to get the mixed estimate. All truncated absolute sums are polynomially bounded, so the rapid error is harmless in these products. The square bound for $`R_i`$ follows from the other two square bounds.

## 3. Large residuals

For $`A\ge N^\gamma`$ with fixed $`\gamma>0`$,

```math
\Pr(|R_i|\ge A)\lesssim \rho_i^2 M_i/(NA^3).
\tag{5}
```

Indeed $`|R_i|\ge A`$ implies that after deletion of any center there are at least $`K=c_0 A N/M_i`$ hits of radius $`r_i`$, for a fixed small $`c_0>0`$. Use $`\eta<\gamma/2`$, so $`K/\mu_i\gg N^{\gamma/2}`$ where $`\mu_i=2|V_i|r_i`$ for a nonempty list. If $`K\ge2`$ apply [the raw residual estimate](../raw-center-tail/tail.md#1-statement). For $`K<2`$ we still have two hits at distinct centers, of probability at most $`\mu_i^2`$ by the pair bound.

In either case we get $`\lesssim\mu_i^2/K^3`$, giving (5) by taking $`\eta`$ arbitrarily small. Here $`\mu_i^{-1}`$ is polynomial and it suffices to use $`A`$ bounded by a polynomial by (1). Sum dyadically over these levels, and use the square bound below $`N^\gamma`$. Letting $`\gamma`$ decrease to zero proves (2).

## 4. Simultaneous peaks

Suppose (3) fails for every fixed power saving. Along a subsequence a dyadic box $`A_i\le|P_i|<2A_i`$ has measure $`p>0`$ with

```math
p A_1 A_2 A_3\gtrsim \rho D/N,\qquad \max_i A_i\ge N^\alpha/2.
\tag{6}
```

All three roles are nonempty. We may first omit factors of size less than $`N^{-B}`$ with a sufficiently large fixed $`B`$, by polynomial upper bounds, leaving only logarithmically many levels per factor.

For three residuals we have $`p A_i^3\lesssim\rho_i M_i/N`$ for every $`i`$. With a central third factor we have this for $`i=1,2`$ and also $`p A_i A_3^2\lesssim\rho_i\rho_3 M_3/N`$ for $`i=1,2`$. The geometric mean of the three bounds in the first case or the four in the second bounds the left side of (6). Hence all the left sides are $`\asymp_*\rho D/N`$, all $`M_i\asymp_*D`$ and all $`A_i\asymp_*A=\max_j A_j`$.

In particular (5) forces $`\rho_1^2\gtrsim\rho`$, so $`\rho\asymp_*1`$. Thus
$`p\asymp_* D/(N A^3)`$ and the invariant event
$`E=\{|R_1|\ge A_1\}`$ has probability $`\lesssim D/(N A^3)`$.

Take the partner $`j`$ with the order hypothesis. Use $`U=T`$ for $`R_j`$, or $`U=X`$ for $`Z_j`$. On the box there are at least

```math
K=\max(1,c_0 A_j N/M_j)
```

hits in this count at radii $`r_j`$, as in §3. Use [estimate (4)](README.md#3-simultaneous-high-counts) with $`b=N^{-\delta}`$ on $`E`$. That estimate holds for $`K\ge1`$ for these two choices since only $`Y`$ needs $`K\ge2`$. We have

```math
\frac{\mu_j+b}{K}\lesssim N^{\eta-\alpha}+N^{-\delta},
  \qquad
  \frac{b\mu_j^2}{K^3}\lesssim N^{2\eta-\delta}\frac{D}{NA^3}.
```

In the case $`U=X`$ we also have $`\Theta\le N^{-\delta}`$. Taking $`0<\eta<\min(\delta,\alpha)/4`$ now saves a fixed power against $`p`$, contradicting (6). This proves (3).
