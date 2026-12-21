# Applying the comparison to approximate periods

[Main results and proof index](README.md)

Continue with $`b=1/2+\kappa`$ from [the comparison lemma](transfer.md#1-a-common-comparison). We work with almost covers of at most $`N`$ distinct positive integers.

## 1. Transfer to a single line

Suppose the speeds are at most $`N^{C_0}`$ for a fixed $`C_0`$. Assume $`X=N^{o(1)}`$, $`\log X/\log\log N\to\infty`$, and

```math
\#\{v\in V:\|v\theta\|>1/(NX)\}\le bN.
```

Then there are a rational $`r`$ and a sublist $`U`$ still almost covering such that

```math
v\in U,\quad \|v\theta\|\le1/(NX)
  \quad\Longrightarrow\quad vr=\operatorname{round}(v\theta).
\tag{1}
```

We apply [the projected center argument](../period-grid/sparse.md#1-the-core-and-the-avoided-tests) and [the narrowing of far intervals](../period-grid/sparse.md#2-narrowing-the-far-intervals) on the original list, without the preliminary pair pruning. Here is the verification of the inputs.

* Use [the three classes of speeds](../period-grid/transfer.md#1-three-classes-of-speeds) and the same resonant approximations. They require the indicated size of $`X`$ and polynomial height. The tolerance bound is used to bound the number of speeds outside the core, which contains every surviving speed passing the tolerance. The discarded $`o(N)`$ speeds cost $`o(1)`$ in coverage. Write $`W`$ for the remaining speeds outside the core. We have $`\beta=2|W|/N\le1+2\kappa`$.
* Take $`t`$ uniform on the circle and $`m'`$ independently uniform on the interval of integer shifts from that argument. Actual time is $`T=t+m'\vartheta`$ with its chosen angle $`\vartheta`$. Use translations of $`t`$, keeping $`m'`$ fixed. The approximated core tests depend only on $`t`$. Write $`F`$ for their miss set, of probability $`P`$. Almost coverage and the $`o(1)`$ cost of the approximations imply that on $`F`$ some outside speed hits at the actual time except on a set of probability $`o(1)`$.

* Suppose along a subsequence that $`P`$ is bounded below by a fixed positive number. Use the event called $`\mathcal A`$ in the projected center argument as $`E`$. It imposes the same restrictions on $`t\in F`$ and avoids the heavy congruences of the first resonant group. The estimate (4) there gives, for the integrated heavy weight $`0\le h_*\le\beta`$,

```math
\Pr(E)\ge P e^{-h_*/P}-o(1),\qquad
\Pr(E,\ \text{a hit from }W)\le(\beta-h_*)\Pr(E)+o(1).
```

The [conditional congruence estimate](../period-grid/transfer.md#3-conditioning-and-the-far-speeds), [interval sieve](../period-grid/sieve.md), [far estimate](../period-grid/far.md) and clipped profile bound used here hold for general polynomial-height lists. They need no sparsity of pairs in $`V`$. Thus $`h_*\le\beta-1+o(1)\le2\kappa+o(1)`$. In particular the core has at most $`(1/2+o(1))N`$ speeds. Its tests are the ordinary tests $`\|vt\|\le1/N`$ at the base time. The common-start bound gives $`P\ge p_*`$, hence $`\Pr(E)\ge P-h_*-o(1)\ge p_*/2-o(1)`$.
* The narrowed estimate (6) there is exactly (1) in the comparison lemma. The permitted phase radius at the midpoint for $`v\in W`$ is $`(1-Nvu/2)_+/N`$ for the displacement $`u`$. The resonant tests keep the same congruences at reduced radii. The far tests use the same sieve and far estimate after rounding the contracted radii upward on a fixed mesh and then letting its width tend to zero. As in the cited proof, this gives the bound uniformly for $`0\le u\le4/N`$. The restriction on pairs in that proof only enters the earlier lower bound for $`P`$ and the subsequent estimate for a departure and an arrival, both replaced here.

The comparison lemma excludes such a subsequence, so $`P\to0`$. The [integer lift](../period-grid/transfer.md#4-the-integer-lift) now gives (1) without further changes. In fact the core lifts to integral linear forms on a two-torus with covered fraction $`1-o(1)`$. One line of forms alone retains almost coverage by the [torus theorem](../torus-lines/README.md#the-direction-that-almost-covers). Its slope after undoing the multiplier gives the desired rational.

## 2. One fixed grid

Now allow arbitrary integer speeds. Use $`m=\lfloor .51N\rfloor+1`$, with $`B`$ the $`m`$-th smallest speed and $`g`$ the largest integer dividing at least $`m`$ speeds. These exist for large $`N`$ when $`p_N(V)`$ is sufficiently small. At least $`2m-N`$ multiples of $`g`$ lie at or below $`B`$, so $`B/g>N/50`$.

The [fixed grid argument](../period-grid/grid.md#1-upper-inclusion) applies with (1) and the [simultaneous cut](simultaneous.md#1-combining-the-conditions). We include the details to track the exception count. There exist an absolute integer $`K>0`$ and $`\eta>0`$ such that for all sufficiently large $`N`$ with $`p_N(V)\le\eta`$, if

```math
0\le\rho\le1/(N(\log N)^K),\qquad
\#\{v:\|v\theta\|>\rho\}\le bN,
```

then the nearest point $`r`$ to $`\theta`$ on $`(Kg)^{-1}\mathbb Z`$ is unique and

```math
|\theta-r|\le K\rho/B,\qquad
\#\{v\in V:vr\in\mathbb Z,\ |v(\theta-r)|\le\rho\}>(.01-\kappa)N.
\tag{2}
```

Otherwise take counterexamples with $`K=i!`$, $`\eta=1/i`$, and $`\log\log N>K^2`$ as $`i\to\infty`$. These lists almost cover. By the [polynomial height reduction](../fixed-height/README.md), take a sublist still almost covering whose speeds after division by their gcd $`a`$ are bounded by a fixed power of $`N`$. Use (1) on the divided list at angle $`a\theta`$ with $`X=(\log N)^K`$. Our size condition gives $`X=N^{o(1)}`$, and removing speeds cannot increase the number of failures.

Undo the division, dividing the rational in (1) by $`a`$. We obtain an almost-covering sublist $`U`$ and rational $`r`$ for which every $`v\in U`$ satisfying $`\|v\theta\|\le\rho`$ has $`vr\in\mathbb Z`$ and $`|v(\theta-r)|\le\rho`$. This already gives the count in (2), since $`|U|\ge m`$ eventually. Write $`s`$ for the reduced denominator of $`r`$. On $`U`$ at most $`bN`$ speeds fail divisibility by $`s`$. When $`\theta\ne r`$, at most $`bN`$ exceed $`\rho/|\theta-r|`$, and $`\rho>0`$.

Apply the simultaneous cut to $`U`$, imposing this size bound with multiplier $`i`$ when applicable and divisibility by $`s:L_i`$ with $`L_i=\lfloor\sqrt i\rfloor!`$. At least $`m`$ speeds remain. Hence $`B|\theta-r|\le i\rho`$. The divisor $`s:L_i`$ divides the lcm $`Q`$ of all divisors having at most $`bN`$ nonmultiples in $`V`$. By [the uniform ratios](simultaneous.md#2-uniform-ratios), $`Q/g`$ is a bounded integer. Thus $`s\mid L_iQ\mid Kg`$ eventually since $`K/L_i`$ is eventually divisible by every fixed positive integer. The estimate $`|\theta-r|\le K\rho/B`$ is smaller than half a grid spacing for large $`N`$. This proves (2) by contradiction.

## 3. The reverse inclusion

For any fixed $`\tau>0`$ there is an integer $`D\ge1`$ and a possibly smaller positive avoidance threshold such that for every sufficiently large $`N`$ with $`p_N(V)`$ below that threshold,

```math
U=\{v\in V:v\le D B,\ (g:D)\mid v\}
  \quad\text{has}\quad p_N(U)<\tau,\quad |U|\ge m.
```

Indeed decrease $`\tau`$ if necessary to ensure the cardinality by the common-start bound. Failure would give a sequence violating the simultaneous cut with $`D=i!`$ and $`p_N(V)\le1/i`$, since at most $`.49N`$ speeds individually violate each condition before relaxation.

At every time within $`\rho/(DB)`$ of $`(g:D)^{-1}\mathbb Z`$, all speeds in $`U`$ return with tolerance $`\rho`$. Conversely the same $`U`$ works for every $`\theta`$ in (2) in the sense that

```math
vKD r\in\mathbb Z,\qquad v KD|\theta-r|\le K^2D^2\rho
  \quad(v\in U).
```

The first claim uses $`g\mid D v`$. The lower and upper measure bounds in the main statement follow by counting intervals around the two grids. The lower intervals are disjoint for large $`N`$ by $`B/g>N/50`$.
