# One grid at all sufficiently fine tolerances

[Main results and proof index](README.md)

Put $`m=\lfloor .51N\rfloor+1`$. For any list $`V`$ with $`|V|\ge m`$ let $`B`$ be its $`m`$-th smallest speed and $`g`$ the largest integer dividing at least $`m`$ speeds. Fix $`0<\epsilon\le .01`$ and write

```math
\mathcal R_\rho=\{\theta\in\mathbb R:\#\{v\in V:\|v\theta\|>\rho\}\le(1/2-\epsilon)N\},\qquad
\mathcal M_\rho=\{\theta\in\mathbb R:\#\{v\in V:\|v\theta\|\le\rho\}\ge m\}.
```

Always $`\mathcal M_\rho\subseteq\mathcal R_\rho`$. Since at least $`2m-N`$ multiples of $`g`$ lie below or at $`B`$, we have $`B/g\ge 2m-N>N/50`$.

## 1. Upper inclusion

There are an integer $`K\ge1`$ and $`\eta>0`$ depending only on $`\epsilon`$ such that, for all sufficiently large $`N`$ with $`p_N(V)\le\eta`$ and all $`0\le\rho\le1/(N(\log N)^K)`$, every $`\theta\in\mathcal R_\rho`$ has a nearest point $`r`$ on the grid $`(K g)^{-1}\mathbb Z`$ satisfying

```math
|\theta-r|\le K\rho/B,\qquad
\#\{v\in V:v r\in\mathbb Z,\ |v(\theta-r)|\le\rho\}>(.01+\epsilon)N. \tag{1}
```

Existence of $`m`$ speeds holds by [the common-start measure bound](../torus-lines/README.md#the-direction-that-almost-covers) once $`\eta`$ is small. The error bound is eventually less than half the grid spacing since $`B/g>N/50`$.

Suppose no such constants exist. For $`i\to\infty`$ take counterexamples with $`K=i!`$, $`\eta=1/i`$ and $`N=N_i`$ arbitrarily large, say $`N>K^3`$ and $`\log\log N>K^2`$. Thus $`V`$ is an almost cover. Use

```math
X=(\log N)^K,\qquad \log X/\log\log N\to\infty,\qquad X=N^{o(1)}.
```

By the [polynomial-height reduction](../fixed-height/README.md), take a sublist still almost covering with speeds at most $`N^{C_0}`$ after division by their gcd $`a`$. Apply the [line proposition](transfer.md) to that normalized list at angle $`a\theta`$. The outside bound in (1) of that proposition holds because $`\rho\le1/(NX)`$, and removing speeds never increases the number of failures. Undoing the division gives a sublist $`W`$ of the original speeds, still almost covering, and a rational $`r`$ (divide the rational from the proposition by $`a`$) such that

```math
v\in W,\quad \|v\theta\|\le\rho
  \quad\Longrightarrow\quad
vr\in\mathbb Z,\qquad |v(\theta-r)|\le\rho.
```

Indeed the approximation within $`1/(NX)<1/2`$ must use the same nearest integer as the approximation within $`\rho`$. Thus the count in (1) holds since $`|W|\ge m`$ eventually.

Write $`s`$ for the reduced denominator of $`r`$. At most $`(1/2-\epsilon)N`$ speeds in $`W`$ fail divisibility by $`s`$. Also, if $`\theta\ne r`$, at most that many exceed $`\rho/|\theta-r|`$. In this latter case $`\rho>0`$ by the positive count just shown. Apply [simultaneous tightness](../tight-divisor/strength.md#2-arbitrarily-many-divisors) on $`W`$ with $`L_i=\lfloor\sqrt i\rfloor!`$ and size multiplier $`i`$, omitting the size restriction when $`\theta=r`$. We get an almost cover of multiples of $`s/\gcd(s,L_i)`$, each with $`v|\theta-r|\le i\rho`$.

There are eventually at least $`m`$ such speeds, so $`B|\theta-r|\le i\rho`$. Let $`Q`$ be the lcm of all divisors occurring at least $`m`$ times in $`V`$. Then $`s/\gcd(s,L_i)\mid Q`$. By [bounded divisor ratios](../tight-divisor/strength.md#3-bounded-ratios-at-fixed-quantiles), $`Q/g`$ is a bounded integer. Thus $`s\mid L_i Q\mid K g`$ eventually, since $`K/L_i`$ is eventually divisible by every fixed positive integer. The spacing condition holds along our sequence. This proves (1) by contradiction.

## 2. Lower inclusion and a common list

For each fixed $`\tau>0`$ there are an integer $`D`$ and $`\eta'>0`$ such that for all sufficiently large $`N`$ with $`p_N(V)\le\eta'`$, the list

```math
U=\{v\in V:v\le D B,\ h\mid v\},\qquad h=g/\gcd(g,D) \tag{2}
```

has $`p_N(U)<\tau`$ and $`|U|\ge m`$. Indeed we may decrease $`\tau`$ so that the cardinality follows by the common-start measure bound. Failure would give a sequence with $`D=i!`$, $`p_N(V)\le1/i`$ and $`p_N(U)\ge\tau`$, contradicting [simultaneous tightness](../tight-divisor/strength.md#2-arbitrarily-many-divisors) with $`R_i=L_i=i!`$, since at most $`.49N`$ speeds exceed $`B`$ and at most $`.49N`$ fail divisibility by $`g`$.

At every time within $`\rho/(DB)`$ of $`h^{-1}\mathbb Z`$, all speeds of $`U`$ are within $`\rho`$ of integral phase. This gives a lower inclusion in $`\mathcal M_\rho`$. Together with (1), taking the smaller avoidance threshold, we get

```math
\frac{2\rho g}{D^2 B}\le
  |\mathcal M_\rho|\le|\mathcal R_\rho|
  \le\frac{2K^2\rho g}{B}, \tag{3}
```

where measures refer to one period. The intervals about the lower grid are disjoint since $`B/g>N/50`$.

This same $`U`$ works simultaneously for every return in (1). Indeed, for $`v\in U`$,

```math
v KD r\in\mathbb Z,\qquad v KD|\theta-r|\le K^2 D^2 \rho. \tag{4}
```

The first assertion uses $`g\mid D v`$. Along any sequence of almost covers one can let $`D=D_N`$ tend to infinity arbitrarily slowly through factorials in (2), obtaining $`p_N(U)\to0`$ by simultaneous tightness. Equations (1) and (4) continue to hold with the original fixed $`K`$ and this growing $`D`$.

## 3. Further consequences

**Preserving relations.** For $`\theta_i\in\mathcal R_{\rho_i}`$ in the stated range, put $`r_i`$ equal to their rounded points. If $`a_i`$ are integers with

```math
\sum_i a_i\theta_i\in\mathbb Z,\qquad
\sum_i |a_i|\rho_i < B/(K^2 g),
```

then $`\sum_i a_i r_i=\sum_i a_i\theta_i`$. Multiply the difference by $`K g`$ and use (1) to get an integer of magnitude less than one.

**A test for linear height.** In an almost cover take any sequence of positive tolerances in the stated range. By (3) and $`B/g>N/50`$,

```math
|\mathcal R_\rho|\gg \rho/N
  \quad\Longleftrightarrow\quad
|\mathcal M_\rho|\gg \rho/N
  \quad\Longleftrightarrow\quad B/g=O(N).
```

In this case, for every $`W_N\to\infty`$ there is a sublist still almost covering with maximum speed divided by its gcd at most $`W_N N`$, by [the normalized height consequence](../tight-divisor/strength.md#3-bounded-ratios-at-fixed-quantiles). For the reverse direction, a sublist still almost covering with normalized height at most $`C_1 N`$ for a fixed constant $`C_1`$ forces $`B/g\le C_1 N`$, since it eventually contains at least $`m`$ speeds.
