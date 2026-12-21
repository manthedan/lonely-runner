# Normal vectors for the remaining scores

[Theorem](README.md#1-the-estimate) · [Pair gcds](divisors.md) · [Integrals](integrals.md)

## 1. A pair

For two hits at distinct centers put

```math
A=\frac{\max(v,w)}{(v,w)},\qquad
l=\frac{v n_w-w n_v}{(v,w)}\ne0.
```

Then $`|l|\ll_R A/N`$. The probability for a specified $`l`$ and simultaneous hits is $`O_R(1/(NA))`$. Indeed after dividing the speeds by their gcd via uniform time, the two numerators are prescribed modulo the reduced speeds by this equation. The interval at the larger reduced speed has length $`O_R(1/(NA))`$. Thus the pair probability is $`O_R(N^{-2})`$. The same proof gives $`O_R(1/(dN^2))`$ with $`d\mid l`$ imposed, and $`O_R(\eta/N^2)`$ when $`0<|l|\le 2\eta A/N`$.

## 2. Three scales

Use blocks satisfying (6) of [Pair gcds](divisors.md#2-a-large-pair-gcd) and put

```math
g_0=G/(G,D_N),\quad g=G/g_0\lesssim1,\qquad
y_i=v_i/g_0,\quad Y_i=T_i/g_0,\quad
\mathbf x=y/(NH),
```

where

```math
H=\max_i Y_i/N,\qquad H_i=\max_{j\ne i} Y_j/N,\qquad
r_i=H_i/H.
```

Then $`(y_j,y_k)=D_i/g_0\lesssim1`$ for the two indices other than $`i`$, and $`d_{v_i}=(v_i,D_N)`$ divides $`y_i`$. We have

```math
N^\epsilon/2\le H\le 2N^{\alpha_0},\qquad
H_i\asymp_*H,\qquad 1/2\le\max_i x_i\le1. \tag{7}
```

Indeed (1) of the [theorem](README.md#1-the-estimate) is attained somewhere in each block, and the two largest original label scales are comparable up to subpowers. In each list restrict to labels divisible by $`g_0`$ before imposing the exact gcds. We may assume $`Y_i\gtrsim N`$ for each $`i`$. Blocks with $`Y_i<N^{1-\delta}`$ for any fixed $`\delta>0`$ allow fewer than $`N^{1-\delta}`$ labels in that list, since the $`y_i`$ are distinct integers. They cost $`o(1)`$ in total by the cap, §1 and the subpower number of blocks. Use a sufficiently slow diagonal decrease of $`\delta`$ to zero.

For a scored triple at time $`t`$ with numerator vector $`n`$ set

```math
m=(v/G)\times n,\qquad A=g m/H.
```

Its $`i`$-th coordinate before scaling is $`m_i=\pm(D_i/G)l`$ with $`l`$ from the opposite pair. Thus $`|A_i|\ll_R r_i`$. We may also impose

```math
|A_i|\ge\eta r_i\quad(i=1,2,3) \tag{8}
```

at total cost $`O_R(\eta)`$ for any fixed $`\eta>0`$. Indeed the excluded pairs have $`0<|l|<\eta\max(T_j,T_k)/(N D_i)\le2\eta H(v_j,v_k)/N`$. This condition now depends only on the pair, and §1 with the cap on the original scores permits summation over the **full** lists only once.

## 3. The normal cutoff

We may require, at further expected cost $`o(1)`$,

```math
(m_1,m_2,m_3)\le H^{1/10}. \tag{9}
```

If the cutoff removes positive limiting weight, write $`a`$ for the primitive vector obtained from $`m`$, choosing sign with $`a_1>0`$, and put $`h=\max|a_i|`$. Each entry is nonzero by distinct centers. By (7)–(8), $`|a_i|\asymp_* h`$ and $`h\ll_R H^{9/10}`$. We have $`a\cdot v=0`$. Two independent such primitive vectors at a triple are impossible for large $`N`$. Their cross product would have sup norm $`O_R(H^2)`$ and be a nonzero integer multiple of $`v/G`$, whose sup norm is $`\asymp_*N H`$.

By [Harmonic Projections Theorem 2](../harmonic-projections/README.md#2-hits-and-the-single-grid-question) the part at $`h=N^{o(1)}`$ costs $`o(1)`$ on the full lists by the energy assumption on one list, (1) on positive scores and the pair cap. In this use, split lists into boundedly many parts if needed, keeping the scores unchanged on their support. Thus one may retain positive limiting weight with $`h\ge N^\nu`$ for some fixed $`\nu>0`$. Otherwise a diagonal choice of upper cutoffs with exponent tending to zero contradicts the estimate just used.

Give the records $`(v,a)`$ weights $`N^2`$ times the expected scores on this retained event. For each fixed opposite pair $`v_j,v_k`$ and integer $`d\ge1`$, the total weight with $`d\mid a_i`$ is $`\lesssim1/d`$. Indeed this requires

```math
d/(d,u)\mid l,\qquad u=D_i/G\lesssim1.
```

Here $`D_i`$ is fixed by the opposite pair, so summing the cap estimate of §1 over all possible $`u\mid D_i`$ costs only a subpower.

Take dyadic $`H,h`$ ranges with total record weight $`\gtrsim N^2`$ and pass to limits of exponents, writing $`[z]=\lim\log_N|z|`$. The common height exponent is

```math
[\max_i v_i/G]=1+[H]\le1+\alpha_0,\qquad
0<[a_i]=[h]\le.9[H].
```

Together with (6) and the divisor bound on weights this contradicts [Active Lifts Corollary 3](../active-lifts/README.md#1-results). This proves (9).

## 4. Dividing the speeds

For the majorization that follows, use the product of modified marks, intervals and conditions (8)–(9), retaining the blocks. Discard all other score restrictions. We may work with the speeds $`y_i`$ and uniform time $`s=g_0t\bmod1`$, using $`(y/g)\times n`$ for $`m`$ on this new lift and keeping the same marks as functions on the numerators. Indeed the original hit has numerator vector shifted by an integral multiple of $`y`$. This preserves the normal and each modified mark since $`d_{v_i}\mid y_i`$. The normalized real errors $`N(v_i t-n_i)`$ are unchanged under the corresponding choice of numerator lift.
