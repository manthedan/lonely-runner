# Residuals for both transverse and ordinary sums

[Statements](README.md) · [Cubic bounds](cubic.md)

## 1. The split by prime divisibility

Assume (1) and (4) and use $`H_p`$ and $`R`$ as in [Theorem 2](README.md#2-a-bounded-part-of-a-cubic-integral), including the optional restriction on the first list. Take $`P/D\ge N^\epsilon`$, and suppose $`V_2\subset (Y_2/2,Y_2]`$ with $`0<Y_2\le Y`$. Use $`b_m=\psi_2(m/P)`$ with the same profile requirements as for $`\psi`$ and the full multiplier range on this support.

For a list $`W\subset (T/2,T]`$ at scale $`M`$ define

```math
G_{W,M}(z)=\frac{1}{N}\sum_{w\in W} c_w
\sum_{n\in\mathbb Z}\psi_2(n/M)e(n w z).
```

Define $`Z_{W,M}`$ and $`R_{W,M}`$ from $`G_{W,M}`$ by the same minimum rule as for $`Z,R`$ with $`Y_3,P`$ replaced by $`T,M`$, keeping $`N,\theta`$ unchanged. Use these sums for the following lists, inheriting coefficients under the given correspondences.

| Row | $`W`$ | $`T`$ | $`M`$ | $`z`$ |
|:---|:---|:---|:---|:---|
| $`0`$ | $`V_2`$ | $`Y_2`$ | $`P`$ | $`t`$ |
| $`p,1`$ | $`\{v\in V_2:p\nmid v\}`$ | $`Y_2`$ | $`P/p`$ | $`pt`$ |
| $`p,2`$ | $`\{v/p:v\in V_2,\ p\mid v\}`$ | $`Y_2/p`$ | $`P`$ | $`pt`$ |

Index the functions at the indicated arguments by the row $`i`$. Then

```math
B_p=G_0-G_{p,1}-G_{p,2}.
```

Indeed the first subtracted term selects $`p\mid m,\ p\nmid v`$, and the other selects $`p\mid v`$ without restricting $`m`$. Set

```math
S=\sum_p H_p(R_0-R_{p,1}-R_{p,2}),\qquad V_*=\max_i |R_i|.
```

**Theorem 3.** For each fixed $`\delta>0`$ there exist $`\xi,\eta>0`$ such that eventually

```math
\int_{\mathbb T\setminus\mathcal H}|S|\,|R|
  \le N^{-\xi}P/N, \tag{14}
```

where the exceptional set is

```math
\mathcal H=
  \left\{t:\min(V_*,|R|)>N^\eta,\quad
\max(V_*,|R|)\le N^\delta\min(V_*,|R|)^2\right\}.
```

Thus with the separate central subtractions above it suffices to consider simultaneous large levels subject to a comparison of their sizes. No progression hypothesis is made on $`V_1,V_2`$.

## 2. Moment estimates

For each row $`i`$, write $`\rho_i=|W|/N`$. We have

```math
\int |R_i|^2+\int |R_i|^3\lesssim \rho_i M/N,\qquad
\sum_i \rho_i M\ll P. \tag{15}
```

The second assertion uses $`\sum_{p\in\mathcal P}1/p\le2`$ and that each $`v\in V_2`$ has boundedly many prime factors from the pool. Here and below all empty rows may be ignored.

For the first assertion repeat the proof of [(10)](cubic.md#1-two-bounds-for-the-third-list). Both arguments $`t,pt`$ are uniform. The square uses $`|W|`$ in Parseval, giving $`\lesssim M |W|/N^2`$. For any level $`L`$ growing by a positive power, the necessary hit count after deleting a largest center is $`\gtrsim L N/M`$. The same count before deletion, if at least half at a single center, gives a denominator $`\lesssim T M/(L N)`$ and the appropriate part of $`G_i`$ can be removed. This reasoning needs no lower bound for $`T`$ beyond list membership. The mean in the raw tail argument is now $`\lesssim |W|/M`$, giving

```math
\Pr(|R_i|\ge L)\lesssim \rho_i^2 M/(N L^3).
```

Applying this to any purported power excess over (15) after a dyadic selection proves (15), since the square handles every subpower level. The estimates are uniform by taking a worst row.

In particular

```math
\int V_*^2+\int V_*^3\lesssim P/N,\qquad
\int |S|\lesssim P/N. \tag{16}
```

For the last estimate use Cauchy–Schwarz as in [(12)](cubic.md#2-a-common-truncation), pairing $`\sum_p H_p`$ with $`R_0`$ and $`H_p`$ with $`R_{p,j}`$ using the sum over primes.

On $`V_*\ge B\ge1`$,

```math
\int_{V_*\ge B}|S|\lesssim B^{-1/2}P/N. \tag{17}
```

Indeed keep just the terms with $`|R_i|\ge B`$ first, treating $`R_0`$ with the summed coefficient. The same Cauchy–Schwarz now saves $`B^{1/2}`$ by the cubes in (15).

The remaining terms cost at most $`3B\sum_p |H_p|`$ pointwise. Use the square estimate [(8)](levels.md#2-splitting-the-first-role) for this sum over a set of measure $`\lesssim B^{-3}P/N`$. As in [the cubic application §3](cubic.md#3-concentration-of-the-contribution), Jensen's inequality handles prime-dependent exclusions in the first list.

## 3. Removing the central terms

We first record that on any set $`E`$ satisfying (2) one has

```math
\left|E\cap\left\{\max_i|Z_i|\ge N^{-c'}\right\}\right|
  \lesssim N^{-c'}P/N \tag{18}
```

for some sufficiently small fixed $`c'>0`$. Use the pairs $`(q,U)`$ in (2) for all rows at once.

For a given row, a central term of the stated size comes from a denominator $`q`$ dividing at least $`\gtrsim N^{1-c'}/M`$ elements of $`W`$ by the trivial bound on each summand. Thus there are $`\lesssim \rho_i M N^{c'}`$ possible denominators by the divisor bound, all $`\lesssim (T/N)M N^{c'}`$. Furthermore

```math
\|z-a/q\|\lesssim N^{c'}/(T M).
```

To see this, recall that the part from $`q\mid w`$ was taken only at distances at most $`N^\theta/(T M)`$. Throughout this arc $`w(z-a/q)`$ using the closest lift has magnitude $`\le N^\theta/M=o(1)`$ since $`M\gg N^\epsilon`$. Outside the smaller radius, Poisson summation in $`n`$ and rapid transform decay yield a bound below $`N^{-c'}`$ by choosing a sufficiently high fixed order.

Let $`z=b t`$ with $`b=1`$ or $`p`$ according to the row. The preimages in $`t`$ then use the denominator $`b q`$ at radius $`N^{c'}/(b T M)`$. We have $`U=X N^{c'}/(b T M)\ge1`$ since $`b T M=Y_2 P\le X`$. Thus each selected denominator costs

```math
b q U\lesssim (X/N)N^{2c'}.
```

The total cost is $`\lesssim K N^{3c'}`$ by (15). Taking $`4c'<c`$ with the exponent in (2) proves (18).

## 4. Completing the comparison

Suppose (14) fails, and take a sequence with $`\eta\to0`$ and integral $`\gtrsim P/N`$. The part with $`V_*=0`$ vanishes. By (16) and polynomial pointwise bounds we may fix dyadic $`A,B`$ with $`|R|\asymp A`$, $`V_*\asymp B`$ retaining a contribution $`\gtrsim P/N`$. Equation (16) forces $`A\gtrsim1`$. By (17) we have $`B\lesssim A^2`$. On this band of $`|R|`$ the measure is $`\lesssim P/N`$ by (10), so (8) gives

```math
\int_{\mathrm{band}}|S|\,|R|\lesssim B
  \left(\int_{\mathrm{band}}\Big(\sum_p |H_p|\Big)^2\right)^{1/2}
  \left(\int_{\mathrm{band}}|R|^2\right)^{1/2}
  \lesssim B A^{-1/2} P/N
```

using (10) again. Therefore $`A\lesssim B^2`$. On the complement of $`\mathcal H`$ these estimates force $`A,B\asymp_*1`$, since the separation by $`N^\delta`$ is impossible.

On these remaining levels the same square estimate as for (13) now gives a set of measure $`\gtrsim P/N`$ with $`|S|\gtrsim1`$, $`|R|\asymp_*1`$, $`V_*\lesssim1`$. Restrict to a subset $`E`$ of at least half its measure satisfying (2) by [the third-list bound](cubic.md#1-two-bounds-for-the-third-list). Outside the exceptional set in (18), the difference between $`R_0-R_{p,1}-R_{p,2}`$ and $`B_p`$ is at most $`3N^{-c'}`$ simultaneously for all primes. Hence there

```math
|S|\lesssim
\sum_p |H_p|\min(1,|B_p|)+N^{-c'}\sum_p |H_p|.
```

By (3) and (8), the integral of the right side saves a power against $`P/N`$. This contradicts the pointwise lower bound on the retained subset of $`E`$, completing the proof.
