# Conditional events and the mass of the omitted speeds

[Main results and proof index](README.md)

Let $`V`$ contain at most $`N`$ distinct positive integer speeds. For $`L\subseteq V`$ use the [merged mass](separation.md), $`M(L)=\mathbb E X_L`$, where $`X_L`$ counts occupied real centers using only the widest interval at each. The election is inside $`L`$ throughout this chapter. Let $`Q`$ be any positive integer, $`D_v=Q/\gcd(Q,v)`$, and let $`F`$ be an arbitrary event measurable in $`Qt\bmod1`$. Write

```math
p_F(L)=\Pr_t(F,\ \|vt\|>1/N\text{ for all }v\in L),
  \qquad P_F=p_F(V), \qquad u(P)=1/\log(2+1/P),
```

with $`u(0)=0`$. In this chapter the only hypothesis besides the size of $`V`$ is

```math
M(V\setminus Q\mathbb Z)\le 1-\delta
  \qquad(0<\delta<1\text{ fixed}). \tag{7}
```

**Theorem.** For $`T=\log R`$, $`A=\log T`$ and $`B=\log A`$ with $`T`$ sufficiently large,

```math
p_F(\{v:D_v\le R\})\ll_\delta
u(P_F)+e^{-A^2/(2000B)}. \tag{8}
```

If all primes of $`Q`$ are at least $`Y\ge2`$, then for every $`0<\gamma<1/2`$,

```math
p_F(V\cap Q\mathbb Z)
  \ll_{\delta,\gamma}u(P_F)+Y^{-\gamma}. \tag{9}
```

The argument for (9) follows [the large-prime comparison](../wide-grids/rough.md) and its [coupling proof](../defect-cutoff/projections.md). The main point is to use different groups without losing the savings of the election between groups. An average over thresholds bounds the cost of that separation.

## 1. Coincidences between groups

To prove (9), put $`G=Q`$ and consider the outsiders $`V\setminus G\mathbb Z`$. Fix parameters

```math
\gamma<a<b<1/2,\qquad \lambda=Y^{-a},\qquad \sigma=Y^{-b}.
```

One can choose $`a,b`$ equally spaced between $`\gamma`$ and $`1/2`$. Assume $`Y`$ sufficiently large. With $`Y_0=Y`$ take successive prime blocks satisfying

```math
\sigma\le \sum_{Y_i\le p<Y_{i+1}}1/p
  \le\sigma+1/Y_i,\qquad
Y_{i+1}\ge (1+\sigma/2)Y_i,
```

as in [the block argument](../defect-cutoff/projections.md#4-remaining-outsiders). For each outsider put

```math
r_v(z)=\sum_{p\mid D_v,\ p\ge z}1/p.
```

Choose a common threshold $`\theta`$ uniformly in $`[\sigma,2\sigma]`$. Let $`L_{-1}`$ consist of the good outsiders, those with $`r_v(Y)\le\theta`$. Put each remaining outsider in $`L_i`$ for the last $`i\ge0`$ with $`r_v(Y_i)>\theta`$. We show

```math
\mathbb E_\theta\!\left[\sum_{i\ge-1}M(L_i)-M(V\setminus G\mathbb Z)\right]
  \ll \frac{1}{\sigma^2Y}. \tag{10}
```

At any one rational center the excess on the left is at most the sum of all widths other than the width of the last group present. Charge each such width to a speed $`v`$ in $`L_i`$ giving that center, with another speed $`w`$ there in a later group. At $`z=Y_{i+1}`$ these satisfy

```math
r_v(z)\le\theta<r_w(z).
```

Write the center as $`n/v`$ modulo one. Since $`v\mid nw`$, every prime dividing $`D_w`$ but not $`D_v`$ divides $`\gcd(n,v)`$. Therefore

```math
r_v(z)\le\theta<
  r_v(z)+\sum_{p\mid\gcd(n,v),\ p\ge z}1/p.
```

For each fixed $`v`$ and $`i\ge-1`$ this condition, averaged over the threshold and a uniform $`n\bmod v`$, costs at most

```math
\frac1\sigma\sum_{p\ge z}p^{-2}\ll\frac1{\sigma z}.
```

We have used an interval independent of $`w`$ and do not sum over possible later witnesses. Sum in $`i`$ by the geometric growth of $`Y_i`$, then over speeds with total raw length at most two, to prove (10).

Fix a threshold with the excess bounded by the right side of (10) up to an absolute factor. It tends to zero, so

```math
\sum_{i\ge-1}M(L_i)\le1-\delta/2 \tag{11}
```

for $`Y`$ sufficiently large in terms of $`\gamma,\delta`$.

## 2. The large-prime comparison

Follow [the coupling proof, §§2–4](../defect-cutoff/projections.md#2-a-rough-modulus-and-its-projected-counts), starting with the event in $`x=Gt\bmod1`$ imposing $`F`$ and no hit from the multiples of $`G`$. We give the changes in the estimates.

For the good group the conditional occupancy probabilities $`p_z(x)`$ at the real projected centers $`z`$ sum to the projection of $`X_{L_{-1}}`$. Thus the clipped count $`Z_0=\sum_z\min(\lambda,p_z)`$ has mean at most $`M(L_{-1})`$, and variance $`O_\gamma(Y^{-\gamma})`$ by [the sharper variance argument](../wide-grids/rough.md). Use $`1\le C\le Y^\gamma`$. Restrict the initial event to $`Z_0\le2`$ and conditional expected raw good count at most $`C`$, obtaining measure $`s`$. By Chebyshev and Markov

```math
p_F(V\cap G\mathbb Z)\le s+2/C+O_\gamma(Y^{-\gamma}).
```

At each remaining $`x`$ there are at most $`K=2/\lambda`$ heavy centers with $`p_z>\lambda`$. Avoiding all their active tests restricts a union of at most $`K`$ residues modulo each prime. Each good test uses prime reciprocals summing to at most $`2\sigma`$, and $`K\sigma=o(1)`$. As in §3 of the coupling proof the avoidance probability is at least $`e^{-4C}`$. Normalize conditional on that avoidance at each remaining $`x`$. The resulting density $`Z`$ has mass $`s`$ and norm at most $`e^{2C}\sqrt s`$ in $`L^2`$.

For group $`L_i`$ with $`i\ge0`$ use $`U_i`$ the part of $`G`$ on primes at least $`Y_i`$, taking their full powers. Here

```math
\sigma<r_v(Y_i)\le \theta+\sigma+1/Y_i\le4\sigma.
```

The support probability at $`U_i`$ is $`O(e^{-\sigma Y_i})`$ by the exponential moment in §4 of the coupling proof. Its count $`X_{L_i}`$ projects with mean $`M(L_i)`$ and centered norm

```math
O\!\left(\sqrt{|L_i|/N}\, e^{-\sigma Y_i/5}\right).
```

This is (7) there, with the exact mean rather than its raw upper bound. The conditioning on heavy centers at a fixed $`U_i t`$ still forbids at most $`K`$ residues per unexposed prime. Thus in every group the conditional union estimate has factor at most $`R_0=(1-4K\sigma)^{-1}`$.

Consequently as in (6) there and the summation after (7), the total charge for outsider hits against $`Z`$ is at most

```math
R_0 s\sum_{i\ge-1} M(L_i)+
  O_\gamma\!\left(\sqrt{s\,Y^{-\gamma}}+
  \sqrt{s}\,e^{2C-\sigma Y/5}\right).
```

Indeed the good group uses only the clipped variance against the indicator in $`x`$. The other groups use Cauchy and
$`\sum_i e^{-2\sigma Y_i/5}\ll e^{-2\sigma Y/5}`$ since $`\sigma^2Y\ge1`$. As $`1-b>\gamma`$, the last error is absorbed by the first. On $`Z`$, the mass left without outsider hits is at most $`e^{4C}P_F`$. Use (11) and $`R_0=1+o(1)`$ to deduce

```math
s\ll_{\delta,\gamma}e^{4C}P_F+Y^{-\gamma}.
```

Taking $`C=\min(Y^\gamma,\tfrac18\log(1/P_F))`$, with the logarithm infinite at zero, proves (9). When $`C<1`$ the result follows by increasing the implied constant.

## 3. Conditioning throughout the selection

Return to arbitrary $`Q`$. The identities used in [the separate comparison](separation.md) hold with $`F`$ imposed throughout the miss tests. More precisely one has

```math
\mathbb E[1_F 1_{\text{miss of }U} X_W]
  \le \frac{M(W)}{1-\eta}\, p_F(U)+O(e^{-A^2/(1000B)}). \tag{12}
```

Indeed each $`M_S`$ used there divides $`Q`$. Hence $`F`$ is measurable in $`M_S t`$, so it is constant in the prime coordinates at fixed $`x`$. The projections in [§3 of the selection proof](closure.md#3-cutting-the-number-of-shared-coordinates) therefore still give (6) there for the restricted miss. In the later comparison just multiply the majorant by $`1_F`$, without increasing its supremum norm, degree or integrated approximation error.

Use $`Y=\exp(A^2)`$ and $`G`$ the part of $`Q`$ on primes at least $`Y`$. Apply (9) at $`G`$ with $`\gamma=1/5`$. Hypothesis (7) persists by monotonicity, and $`F`$ is measurable in $`Gt`$. This bounds $`p_F(V\cap G\mathbb Z)`$. Next use [the power layers](../defect-cutoff/layers.md) with the same $`G`$. In that proof every $`H_j`$ divides $`Q`$, so adjoining $`F`$ to all miss events preserves measurability and containment. The group failing $`H_{j+1}`$ has merged mean at most $`1-\delta`$ by (7), since its labels are outside $`Q\mathbb Z`$. Thus its term in (9) there still absorbs. The intermediate bands can retain their raw masses $`m_j`$, now with $`\sum_j m_j\le2`$. This merely replaces the product bound $`(A_\delta/i)^i`$ there by $`(2A_\delta/i)^i`$. Consequently for $`V^\circ`$ of [the selection proof](closure.md#1-selection),

```math
p_F(V^\circ)\ll_\delta u(P_F)+e^{-A^2/5}.
```

Apply (12) with the selected $`U`$, with $`W=V^\circ\setminus U`$ and with $`\eta=4T^{-1/4}`$. The admissibility of $`\eta`$ follows by (2) of the selection proof. All multiples of $`Q`$ are in $`U`$, so $`M(W)\le1-\delta`$ by (7). This gives

```math
p_F(U)\le p_F(V^\circ)
  + \frac{1-\delta}{1-\eta}\,p_F(U)
  +O(e^{-A^2/(1000B)}).
```

Absorb for large $`T`$ and use the selected product bound to prove (8).
