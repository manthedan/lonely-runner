# Reducing the heights while preserving winning mass

[Main results and proof index](README.md)

For a list $`V`$ elect the least speed at each rational center. If $`U\subset V`$, write

```math
M_V(U)=\frac2N\sum_{v\in U}\alpha_v(V)
```

using the fraction of centers of $`v`$ won in $`V`$. This is the sum of the lengths of its elected intervals over the indicated speeds, with the original $`N`$ throughout. Write $`M(V)=M_V(V)`$ and $`q:L=q/\gcd(q,L)`$. For fixed $`b\ge1`$, $`C_b(V,T)`$ charges the full winning length at a center with winner $`v`$ only if no $`w\in T`$ at that center satisfies $`w\le b v`$.

## 1. The reduced list

Let $`V`$ almost cover. Use $`m=\lfloor .51N\rfloor+1`$, the $`m`$-th smallest speed $`B_*`$ and the largest divisor $`g_*`$ holding on $`m`$ speeds. An almost cover has at least $`m`$ speeds eventually by the [common-start bound](../torus-lines/README.md#the-direction-that-almost-covers). Suppose $`X=N^{o(1)}\to\infty`$ and $`\log\log N=o(\log X)`$.

We obtain a positive integer $`c`$ and a list $`W`$ with $`cW\subset V`$. It has the following properties.

* $`W`$ almost covers. For all $`U\subset W`$ and $`T\subset V`$ simultaneously,

```math
\begin{aligned}
  0\le M_W(U)-M_V(cU)&\le o(1),\\
  C_b(W,(T\cap cW)/c)&\le C_b(V,T)+o(1).
\end{aligned}
```

* There are $`J=N^{o(1)}`$ and an integer $`S\le\exp(O(J))`$ with

```math
\log\log N=o(\log J),\qquad \log J=o(\log X),\qquad
u=S\,a_u/d_u,\quad 1\le a_u\le N^C,\quad 1\le d_u\le J
  \qquad(u\in W)
```

for coprime positive integers $`a_u,d_u`$ and a fixed absolute $`C`$.
* Uniformly on $`w\in cW`$,

```math
w/B_*\le N^{o(1)},\qquad g_*:\!w\le N^{o(1)}.
```

Indeed choose $`R,L\to\infty`$ with $`R,L=N^{o(1)}`$ and $`L`$ eventually divisible by every fixed positive integer. Put

```math
G=g_*:L,\qquad B=R^i B_*
```

with $`i\ge1`$ chosen so that $`RB/B_*=N^{o(1)}`$ and there are only $`o(N)`$ speeds in $`(B,RB]`$. For example take $`R=\log\log N`$ and a least populated strip over $`1\le i\le\lfloor R\rfloor`$.
By the [simultaneous count theorem](../uniform-turnover/README.md#1-simultaneous-restrictions), the multiples of $`G`$ up to $`B`$ in $`V`$ almost cover. Both original tests have at most $`.49N`$ failures. Also $`B_*/g_*\le N^{C_0}`$ for an absolute $`C_0`$ by [the polynomial height theorem](../fixed-height/README.md). Its almost-covering sublist has at least $`m`$ speeds, so its maximum is at least $`B_*`$ and its gcd at most $`g_*`$. Thus $`RB/G\le N^{C_0+1}`$ for large $`N`$.

For $`v\le RB`$ in $`V`$ write $`v/G=b_v/e_v`$ in lowest terms. Choose $`J`$ as above with just $`o(N)`$ speeds in

```math
J<e_v\le J^2.
```

In fact for $`t=\log X/\log\log N`$ use the disjoint strips given by $`\log J=2^i t^{1/3}\log\log N`$ over integers $`i\ge0`$ with $`2^i\le t^{1/3}`$. Some strip works by averaging. Set

```math
S=\operatorname{lcm}\{e_v:v\in V,\ v\le B,\ e_v\le J\},
  \qquad c=G/S,\qquad cW=\{v\in V:v\le B,\ e_v\le J\}.
```

All denominators divide $`G`$, and $`\log S\ll J`$ by the elementary Chebyshev bound. Each $`u=v/c`$ is integral and has the displayed representation with $`a_u=b_v\le J B/G`$, $`d_u=e_v`$. The list $`cW`$ contains the almost-covering multiples selected above, and $`g_*:v\le L J`$ there.

Multiplying time by $`c`$ preserves uniform measure and identifies the election on $`cW`$ with that on $`W`$. This follows on real centers by $`n/v\mapsto cn/v`$. The same identity applies to elections within sublists.

## 2. Cost of repeating the election

At a center $`z`$ modulo one let $`v`$ be the least speed in $`cW`$ giving $`z`$. For each such center one may choose **any** speed $`w\in V\setminus cW`$ giving it, if there is one. Put $`\ell_y=2/(Ny)`$ for any speed $`y`$. Uniformly in these choices,

```math
\sum_z \min(\ell_v,\ell_w)=o(1)
```

over the centers with a choice.

Indeed the cases $`w>RB`$ cost at most $`2/R`$ by bounding $`\ell_w`$ by $`\ell_v/R`$. The cases $`B<w\le RB`$ or $`w\le RB`$ with $`J<e_w\le J^2`$ cost $`o(1)`$ by summing the lengths of all their intervals, since there are $`o(N)`$ such speeds. Those with $`w\le v/J^{1/4}`$ cost at most $`2/J^{1/4}`$ because $`\ell_v\le\ell_w J^{-1/4}`$.

In all remaining cases $`e_w>J^2`$ and $`w>v/J^{1/4}`$. At our common center $`z`$, the denominator $`q`$ of $`Gz`$ is the same for the two speeds. For either speed $`y`$ with numerator $`n_y=yz`$ put

```math
h_y=\gcd(n_y,b_y)=b_y/q.
```

Indeed $`Gz=e_y n_y/b_y`$ and $`e_y`$ is coprime to $`b_y`$. Thus

```math
h_w\ge \frac{h_w}{h_v}
  =\frac{w}{v}\frac{e_w}{e_v}
  >\frac{e_w}{J^{5/4}}>e_w^{3/8}.
```

The total length of all original intervals on $`w\le RB`$ with $`e_w>J^2`$ and $`h_w>e_w^{3/8}`$ is $`o(1)`$, by the [numerator estimate and its summation](../projection-cuts/window.md#3-applying-the-window-estimate). Indeed there $`\min e_w>J^2`$, $`M_0\le N^{C_0+1}`$ and $`\sigma=o(1)`$ uniformly, since $`\log\log N=o(\log J)`$. The empty case costs zero.

For the first comparison in §1, every win in $`V`$ by a retained speed persists. Each new win of $`v`$ costs $`\ell_v=\min(\ell_v,\ell_w)`$ with $`w`$ the smaller original winner.

For the second comparison, a center charged in both lists has no greater length in the smaller one. At a center newly charged in $`cW`$ there is a speed $`w\in T`$ at that center of size at most $`b`$ times the original winner, hence $`w\le b v`$. Necessarily $`w`$ was omitted, since otherwise it would also give credit in $`cW`$. The charge $`\ell_v`$ is at most $`b\min(\ell_v,\ell_w)`$, so the same estimate proves the uniform comparison. This proves §1.

## 3. Using one rational direction

Suppose a rational $`r'`$ and a positive integer $`D=N^{o(1)}`$ satisfy, on at least $`m`$ speeds $`u`$ in $`W`$,

```math
uD r'\in\mathbb Z,\qquad |uD(c\theta-r')|\le 1/N.
```

We only require these coarse conclusions about the line. Put $`r=r'/c`$. For any $`0\le\rho\le1/(NX)`$ we claim

```math
w\in cW,\quad \|w\theta\|\le\rho
  \quad\Longrightarrow\quad
wr\in\mathbb Z,\quad |w(\theta-r)|\le\rho.
```

Indeed at least one original speed on the line is at least $`B_*`$. Hence $`B_*D|\theta-r|\le1/N`$. The reduced denominator of $`Dr`$ divides at least $`m`$ original speeds. Write $`Q`$ for the lcm of all positive integers dividing at least $`m`$ speeds. By the [uniform ratios](../uniform-turnover/simultaneous.md#2-uniform-ratios), $`Q/g_*`$ is a bounded integer, since that result allows even more divisors. Therefore on every speed $`w`$ of $`cW`$,

```math
\operatorname{den}(wr)\le D(Q/g_*)(g_*:w)\le N^{o(1)},\qquad
|w(\theta-r)|\le w/(N D B_*)\le N^{-1+o(1)}.
```

On passing the tolerance this forces $`wr`$ to be the nearest integer to $`w\theta`$, proving the claim.

## 4. The upper inclusion at fixed constants

Assume the [line conclusion](README.md) used in §3 holds on the reduced lists at angle $`\alpha=c\theta`$ whenever

```math
C_b(W,\{u\in W:\|u\alpha\|\le1/(NX)\})\le1+\delta_0
```

for some absolute $`\delta_0>0`$. We now deduce the fixed upper inclusion.

Choose $`\tau>0`$ such that $`M_W(W)\ge1+\tau`$ eventually for any almost cover. This follows from [the law of retained counts](../uniform-turnover/README.md#3-the-number-of-occupied-intervals), since the count is at least one except with probability $`o(1)`$ and equals two with probability bounded below by an absolute constant. Choose $`0<\delta<\tau/4`$ less than both $`\delta_0/2`$ and half the allowance of the [simultaneous theorem for this charge](cuts.md).

Fix $`b\ge1`$. If the upper inclusion or the claimed success bounds fail for every choice of constants, take counterexamples with $`K=i!`$, $`p_N(V)\le1/i`$, and $`\log\log N>K^2`$ as $`i\to\infty`$. Here $`X=(\log N)^K`$ satisfies the hypotheses of §1 and

```math
0\le\rho\le1/(NX),\qquad
C_b(V,T)\le1+\delta.
```

Here $`T=\{v\in V:\|v\theta\|\le\rho\}`$. Put $`T_0=T\cap cW`$. By §1,

```math
C_b(W,T_0/c)\le1+\delta+o(1).
```

Increasing the tolerance to $`1/(NX)`$ can only decrease the charge, so the line conclusion applies. Thus every $`w\in T_0`$ has $`wr`$ integral and $`|w(\theta-r)|\le\rho`$ by §3. At every center that received credit in $`cW`$ the widest interval in $`T_0`$ has length at least $`1/b`$ times the winning length there. Thus

```math
b M(T_0)=b M(T_0/c)\ge M(W)-C_b(W,T_0/c)
  \ge 1+\tau-(1+\delta)-o(1)\ge\tau/2.
```

This uses the election within $`T_0`$ and gives at least $`\tau N/(4b)`$ successful speeds.

Write $`s`$ for the denominator of $`r`$ in lowest terms. In $`cW`$ the multiples of $`s`$ contain $`T_0`$, so the charge for this restriction is at most $`1+\delta+o(1)`$. The same bound holds for the size cutoff $`\rho/|\theta-r|`$ when $`\theta\ne r`$. In this latter case $`\rho>0`$ by the success bound. Apply the simultaneous theorem for this charge to $`cW`$, with size multiplier $`i`$ and $`L_i=\lfloor\sqrt i\rfloor!`$ for the divisibility relaxation, taking a vacuous cutoff when $`\theta=r`$. At least $`m`$ speeds remain since they almost cover. In particular

```math
B_*|\theta-r|\le i\rho,\qquad s:L_i\mid Q,
```

where $`Q`$ is as in §3 for the original list. Since $`Q/g_*`$ is a bounded integer, $`s\mid L_i Q\mid K g_*`$ eventually. This gives the required approximation at the nearest grid point. Indeed $`B_*/g_*>N/50`$ by counting the at least $`2m-N`$ multiples of $`g_*`$ at or below $`B_*`$. Thus $`K\rho/B_*`$ is less than half the grid spacing. The success bounds hold there as well, contradicting the counterexamples.
