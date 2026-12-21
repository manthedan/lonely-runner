# Preserving the credit of returning speeds

[Main results and proof index](README.md)

Use the definitions in [the statement](README.md). We work along sequences of almost covers, with $`N\to\infty`$. Write $`H=B/G`$. Eventually

```math
N/50<H\le N^{C_0}
```

for an absolute $`C_0`$. Indeed [polynomial normalization](../fixed-height/README.md) gives a sublist still almost covering with maximum divided by gcd at most $`N^{C_0}`$. It has at least $`m`$ speeds eventually by the [common-start bound](../torus-lines/README.md#the-direction-that-almost-covers). Thus $`B,G`$ exist with the stated upper bound. At least $`2m-N`$ multiples of $`G`$ lie at or below $`B`$, giving the lower bound.

## 1. One rational direction

Let $`b\ge1`$ be fixed. Suppose $`\rho>0`$ and $`H\rho=o(N)`$, so $`\rho=o(1)`$. At any given $`\theta`$, set

```math
S=\{v\in V:\|v\theta\|\le\rho\},\qquad
T(r)=\{v\in V:vr\in\mathbb Z,\ |v(\theta-r)|\le\rho\}.
```

Choose $`L\to\infty`$ so slowly that $`L\le N`$ and $`L^7H\rho=o(N)`$. Write $`v/G=a_v/e_v`$ in lowest terms. The list

```math
U_0=\{v\in V:v\le LB,\ e_v\le L\}
```

almost covers. Indeed the [simultaneous cut](../uniform-turnover/README.md#1-simultaneous-restrictions) applies to the original size bound $`B`$ and divisor $`G`$, each with at most $`.49N`$ failures. Use size multiplier $`L`$ and any integer $`D_N\le L`$ eventually divisible by every fixed positive integer, for instance the largest factorial not exceeding $`L`$. Multiples of $`G/\gcd(G,D_N)`$ have $`e_v\mid D_N`$.

For each $`\theta`$ there is a rational $`r`$ such that on the enlarged list

```math
U=U_0\cup T(r)
```

we have

```math
C_b(U,T(r))\le C_b(V,S)+o(1). \tag{1}
```

The choice of $`U_0`$ is common to all angles. The enlargement allows every returning speed on one line to keep giving credit, even when its denominator $`e_v`$ is large.

Apply the [strip lemma](strip.md) with $`A=bLH`$ to the list of returning speeds $`w\in S`$ with $`w\le bLB`$. All its hypotheses hold eventually. Use the rational $`r`$ it supplies. Centers charged on both sides of (1) cost no more on the left. At every newly charged center $`z`$, let $`v`$ win there in $`U`$. It belongs to $`U_0`$, since a winner in $`T(r)`$ would pay nothing. The center was free on the right, so choose one $`w\in S`$ with $`wz\in\mathbb Z`$ and $`w\le b v`$ by comparison with the original winner. Necessarily $`w\notin T(r)`$. In particular $`w\le bLB`$ and $`wr\ne\operatorname{round}(w\theta)`$.

Write $`\ell_y=2/(Ny)`$ for any speed $`y`$. The sum of $`\ell_v`$ at these centers with $`e_w\le L^2`$ is $`o(1)`$, since $`\ell_v\le b\ell_w`$ and the strip lemma bounds the number of such $`w`$ by $`O(A\rho L^6)=o(N)`$. The cases $`w\le v/L^{1/4}`$ cost at most $`2/L^{1/4}`$ since $`\ell_v\le L^{-1/4}\ell_w`$. These estimates sum all $`w`$ intervals at most once each, as there is one choice per distinct center.

For all remaining choices, let $`q`$ be the reduced denominator of $`Gz`$. With $`y=v`$ or $`w`$ we have

```math
Gz=\frac{e_y(yz)}{a_y},\qquad
h_y=\gcd(yz,a_y)=a_y/q.
```

This is the [shared-center identity](../weighted-returns/normalization.md#2-cost-of-repeating-the-election). Here $`e_v\le L`$ and $`e_w>L^2`$, hence

```math
h_w\ge\frac{h_w}{h_v}
  =\frac wv\frac{e_w}{e_v}
  >e_w/L^{5/4}> e_w^{3/8}.
```

By (2) of the strip lemma with $`\gamma=3/8`$, summing $`b\ell_w`$ over all such intervals costs $`o(1)`$. This proves (1) uniformly in $`\theta`$.

## 2. Fixed constants

By the [retained count law](../uniform-turnover/README.md#3-the-number-of-occupied-intervals) there is an absolute $`\tau>0`$ such that eventually $`M(U)\ge1+\tau`$ on every almost cover $`U`$. Indeed its retained count is at least one except on a set of measure $`o(1)`$ and equals two on a set of measure bounded below. Take

```math
0<\delta<\min(\tau/4,\delta_*/2),
```

where $`\delta_*>0`$ is the absolute allowance in [simultaneous restrictions with shared credit](../weighted-returns/README.md#3-simultaneous-restrictions).

Suppose for some fixed $`b`$ there are no constants for the upper inclusion and success bounds of the theorem. Take counterexamples with $`K=i!`$, $`c=\eta=1/i`$ and $`N>K^3`$, as $`i\to\infty`$. They almost cover and $`H\rho=o(N)`$. For positive $`\rho`$ take $`r,U`$ from §1. If $`\rho=0`$, then $`S\ne\varnothing`$ by $`C_b(V,S)\le1+\delta`$ and $`M(V)\ge1+\tau`$, so $`\theta`$ is rational. Use $`r=\theta`$ and $`U=V`$. In either case $`U`$ almost covers and

```math
C_b(U,T(r))\le1+\delta+o(1).
```

Thus

```math
b M(T(r))\ge M(U)-C_b(U,T(r))\ge\tau/2
```

eventually, since every free center has an interval in $`T(r)`$ at least $`1/b`$ as long as its winner. This gives $`|T(r)|\ge\tau N/(4b)`$.

Let $`s`$ be the reduced denominator of $`r`$. Within $`U`$ the restriction $`s\mid v`$ admits all of $`T(r)`$, as does $`v\le\rho/|\theta-r|`$ when $`\theta\ne r`$. The two charges are therefore at most $`1+\delta_*`$ eventually. The size bound is positive in this case by the success count. For $`\theta=r`$ take a vacuous size bound.

Use simultaneous restrictions on $`U`$, with size multiplier $`i`$ and divisor relaxation $`L_i=\lfloor\sqrt i\rfloor!`$. The result almost covers and hence has at least $`m`$ speeds eventually. Consequently

```math
B|\theta-r|\le i\rho,\qquad s/\gcd(s,L_i)\mid Q,
```

where $`Q`$ is the lcm of all integers dividing at least $`m`$ speeds in the original $`V`$. The [uniform ratios](../uniform-turnover/simultaneous.md#2-uniform-ratios) imply that $`Q/G`$ is a bounded integer. Hence $`s\mid L_i Q\mid KG`$ eventually, since $`K/L_i`$ is eventually divisible by each fixed positive integer. We have $`K\rho/B<1/(2KG)`$ by $`H>N/50`$ and $`N>K^3`$. Therefore $`r`$ is the unique nearest grid point and all asserted bounds hold. This contradicts the counterexamples.

The lower inclusion and measure comparison are given in [the theorem](README.md#1-the-grid).
