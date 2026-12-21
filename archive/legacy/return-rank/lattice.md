# Lattices of simultaneous returns

[Main results and proof index](README.md)

## 1. A common cutoff

Use [the notation of the results](README.md#1-results). We record the fixed constants needed below. All assertions hold eventually, uniformly over the indicated choices of sets and angles.

There are fixed positive integers $`D,K`$ and a fixed $`C_0`$ with

```math
\begin{gathered}
q=G/\gcd(G,D),\qquad W=\{v\in V:q\mid v,\ v\le DB\},
  \qquad u_v=v/q\quad(v\in W),\\
|W|\ge m,\qquad 2m-N\le M=B/G\le N^{C_0},\\
\rho_*=\frac1{N(\log N)^K},\qquad L_0=KG/q\le KD.
\end{gathered}
```

For every $`0\le t\le\rho_*`$ we have

```math
\#\{v\in W:\|u_v x\|>t\}\le(\beta-\epsilon/2)N
  \quad\Longrightarrow\quad
\operatorname{dist}(x,L_0^{-1}\mathbb Z)\le Kqt/B. \tag{1}
```

Here is the deduction from earlier results. By [polynomial normalization](../fixed-height/README.md), there is a sublist still almost covering with maximum divided by gcd at most $`N^{C_0}`$. It contains at least $`m`$ speeds eventually by the [common-start bound](../torus-lines/README.md#the-direction-that-almost-covers), or in the second setting by the [retained mass theorem](../scale-mass/README.md). Thus $`B,G`$ exist with $`M\le N^{C_0}`$. The first $`m`$ speeds include at least $`2m-N`$ multiples of $`G`$, giving the other inequality.

Take the avoidance threshold in the [fixed grid theorem](../period-grid/README.md) with allowance $`(\beta-\epsilon/2)N`$, using the second theorem there in the second setting. Its actual allowance in that setting is at least the required one. We may choose $`D`$ fixed so that $`p_N(W)`$ is smaller than this threshold and $`|W|\ge m`$. Otherwise pass to a sequence with $`D=i!`$ tending to infinity, for which the simultaneous cutoff with size multiplier and divisor loss $`i!`$ makes $`W`$ still almost covering. Indeed at most $`N-m`$ speeds exceed $`B`$ and at most $`N-m`$ fail divisibility by $`G`$. Use [divisor tightness](../tight-divisor/README.md#1-any-divergent-bound-on-the-loss), or the [stronger cutoff](../near-half/simultaneous.md#2-all-divisors) under the progression hypothesis, then use the same lower bound for $`|W|`$ as above. The progression hypothesis passes to all sublists. This argument gives constants independent of the sequence by taking the progression bounds up to any fixed complexity on a diagonal sequence.

The $`m`$th smallest speed in $`W`$ is at least $`B`$. Its largest divisor occurring at least $`m`$ times divides a fixed integer multiple of $`G`$ by [bounded divisor ratios](../tight-divisor/README.md#2-a-bounded-ratio), or the [corresponding stronger comparison](../near-half/simultaneous.md#3-bounded-ratios). Apply the fixed grid theorem to $`W`$ at angle $`x/q`$, taking $`K`$ sufficiently large and divisible by the fixed multipliers. This gives (1).

Write $`\delta=\epsilon/4`$. At any $`\theta\in\mathcal R_\rho`$ put

```math
U_\theta=\{v\in W:\|v\theta\|\le\rho\}.
```

Then $`|U_\theta|\ge m-(\beta-\epsilon)N\ge\delta N`$. Its normalized gcd $`\gcd\{u_v:v\in U_\theta\}`$ divides $`L_0`$ by (1) at zero. Also, for a fixed $`c_0>0`$,

```math
\#\{v\in U_\theta:v\ge c_0 B\}\ge\delta N. \tag{2}
```

Indeed use (1) with $`t=\rho_*`$ and $`x=2Kq\rho_*/B`$. The nearest grid point is zero since $`L_0`$ is bounded and $`B/q\ge M\gg N`$. More than $`(\beta-\epsilon/2)N`$ speeds of $`W`$ must fail that test and each exceeds $`B/(2K)`$. This proves (2) with $`c_0=1/(2K)`$.

For all the tolerances under consideration,

```math
\mathcal N_{\rho/(DB)}(q^{-1}\mathbb Z)
\subseteq \mathcal R_\rho.
```

All speeds of $`W`$ return in these neighborhoods and $`N-m\le(\beta-\epsilon)N`$. The arcs are disjoint for large $`N`$, and $`q`$ is comparable with $`G`$. This proves the lower bound.

## 2. An elementary rank bound

Take any $`S\subseteq W`$ and angles $`\theta_1,\dots,\theta_j`$ with all the speeds in $`S`$ returning at all these angles. Use real lifts and set $`A_i(v)=\operatorname{round}(v\theta_i)`$ on $`S`$. If the $`j+1`$ columns

```math
u,\ A_1,\ldots,A_j
```

are independent over the rationals on $`S`$, then

```math
|S|\le 3^{j+1}(j+1)!\,D^2 M\rho^j. \tag{3}
```

Indeed subtract $`q\theta_i`$ times the first column from column $`i+1`$. The entries there have size at most $`\rho`$, and $`u_v\le D^2 M`$. Thus the largest absolute determinant $`\Delta`$ on $`j+1`$ rows is at most $`(j+1)!D^2 M\rho^j`$. Take rows attaining it. Every row has coordinates of absolute value at most one in this basis by Cramer's rule and maximality. In the original integer coordinates the basis rows span a sublattice of index $`\Delta`$. In each of its cosets, basis coordinates differ by integers, so at most $`3^{j+1}`$ distinct rows occur. Distinct speeds give distinct rows. This proves (3).

In particular if $`|S|\ge aN`$ for fixed $`a>0`$, then for $`M\rho^j<c_j N`$ with a sufficiently small constant depending on $`a,j,D`$, the span of the speed column and **all** rounded return vectors on $`S`$ has dimension at most $`j`$. Otherwise one could choose $`j`$ more columns independent along with the first. In the full range $`\rho\le N^{-1/2}`$ this gives a constant bound taking $`j>2C_0`$.

## 3. Proof of Theorem 2

If $`M\rho\le cN`$ for sufficiently small $`c`$, apply (3) with $`j=1`$ and $`S=U_\theta`$. The rounded values are proportional to the speeds. In other words there is a rational $`r`$ with

```math
vr=\operatorname{round}(v\theta),\quad |v(\theta-r)|\le\rho
  \quad(v\in U_\theta).
```

Its denominator divides the gcd of the speeds in $`U_\theta`$, hence divides $`qL_0=KG`$. By (2), $`|\theta-r|\le\rho/(c_0B)`$. Take $`K_1`$ a fixed multiple of $`K`$ at least $`1/c_0`$. Then $`r`$ is the unique nearest point of $`(K_1G)^{-1}\mathbb Z`$ for large $`N`$, by $`B/G\gg N`$. This proves both the inclusion and the count, on the same $`W`$ for every return. The arc and measure bounds follow by summing over the grid.

We can also use a common sublist still almost covering. Let $`D_N\to\infty`$ through factorials with $`D_N\le\log N`$, and impose $`v\le D_N B`$ and $`G/\gcd(G,D_N)\mid v`$. This sublist is still almost covering by the same simultaneous cutoff used above. On it $`K_1D_N vr`$ is integral, while

```math
|v(\theta-r)|\le K_1D_N\rho.
```

For a returning speed on this sublist,
$`|vr-\operatorname{round}(v\theta)|\le(1+K_1D_N)\rho<1/(K_1D_N)`$, proving the same exact equality there.
