# Aligning the short vectors at one prime

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A short-vector test can force many recurrence blocks to miss a given window. We add the requirement that all the selected short vectors survive a common prime projection. This permits one change of scale for all of them together. The comparison for almost touching intervals then has an absolute constant independent of the number of blocks and their dimensions.

## 1. The test

Take the [covering model and notation of Mixed Neighbors](../mixed-neighbors/README.md#1-the-result), with finite $`m`$. Let $`A`$ be a finite selection of blocks. Use a positive invariant event $`E`$ on which

```math
z\le1+d,\qquad w(Y\setminus Y_A)\le\tau,
  \qquad d,\tau\ge0.
```

Use the [joint measure](../mixed-neighbors/measure.md#1-a-restricted-measure) with both lists equal to $`A`$. Fix one positive piece, with integration $`\langle\cdot\rangle`$ and retained tuple $`I`$ of size $`n`$. The width $`h`$ has measure $`dh/h`$. For $`i\in I`$ use $`\Lambda_i`$ for the compensated lattice of covolume one and $`r_i\ge2`$ for its rank. Put

```math
B=\prod_{i\in I}c_{r_i}\delta^{r_i},\qquad
c_r=\frac{\operatorname{vol}(\text{unit ball in }\mathbb R^r)}{2\zeta(r)}.
```

For a prime $`l`$ let $`E_l`$ require the following for every $`i\in I`$.

* There is a primitive vector of length below $`\delta`$ in $`\Lambda_i`$ and up to sign it is the only primitive vector of length below $`2\delta`$.
* The hyperplane at $`l`$ is defined and contains the reduction of this vector.

For $`N>2`$ let $`\mathcal P_N`$ consist of primes in $`[N,\exp((\log N)^2)]`$, and let $`A_N=\sum_{l\in\mathcal P_N}1/l`$. Use the positive measure

```math
\Psi(R)=\frac1{A_N B}\sum_{l\in\mathcal P_N}
l^{n-1}\left\langle 1_{\{H\le h\le2H\}}1_{E_l}R\right\rangle. \tag{1}
```

Empty tuples use the same convention, testing the entire piece. Write $`\limsup_*`$ for $`\limsup_{H\to\infty}\limsup_{\delta\downarrow0}\limsup_{N\to\infty}`$ with $`H`$ taken through positive integers, and similarly for $`\liminf_*`$.

For $`Z`$ alone let $`N_1(s)`$ count intervals covering $`s`$ in the ordinary cell $`K`$. For $`j=0,1`$ let $`N_{2,j}(s)`$ count covering intervals from $`j+2K`$ with **doubled** lengths. Each count uses all lengths.

**Theorem 1.** The mass $`\Psi(1)`$ tends to $`\log 2`$ in these limits. For any of the three counts $`N'`$ above and any bounded time interval $`W`$,

```math
\limsup_* \Psi\left(\int_W|N'(s)-1|\,ds\right)
  \le |W|(\log 2)(d+2\tau). \tag{2}
```

The marked first intensities on the tests (1) are the same as for the joint measure, with the actual rates inside the integral.

Fix $`0<a<b\le M`$ and $`0<\epsilon<1/4`$. In the ordinary cell let $`R_\epsilon`$ sum the **lengths** $`L_x`$ of roots $`x\in Z`$ with $`|s_x|\le M`$ having some distinct $`y\in Z`$ with

```math
a\le L_x,L_y\le b,\qquad L_y\ge L_x/8,\qquad
  \left|s_y-s_x-(L_x+L_y)/2\right|\le\epsilon L_x.
```

Here $`s_x,s_y`$ are center times. Write $`P_\epsilon`$ for the sum of $`L_x`$ over ordered pairs in $`Z`$ in this cell with the same conditions except that the tolerance is $`2\epsilon(L_x+L_y)`$.

**Theorem 2.** With the same limits,

```math
\liminf_* \Psi(R_\epsilon)
  \le 16\liminf_{H\to\infty}
  \left\langle 1_{\{H/2\le h\le2H\}}P_\epsilon\right\rangle
  +512 M(d+\tau). \tag{3}
```

Indeed the bound holds with lower limits replaced by upper limits in the two inner parameters $`\delta,N`$ on the left.

## 2. The two prime choices

A direction in a lattice can account for a positive fraction of prime agreements of a pair. [Alignment](alignment.md) shows that in any weak limit this fraction is either zero or one. Otherwise replacing an agreement prime by a fresh prime often makes the primitive generator of the direction arbitrarily long while preserving its positive fraction.

We apply this observation first to a **missing** agreement. Suppose the pair of near neighbors in (3) disagrees at $`l`$, the prime common to all the short vectors. Replace a much larger prime and count the possible origins of the pair in reverse. If no old vector could survive, [the fresh estimate](fresh.md) bounds the cost by the ordinary pair count. If an old vector could survive, it must be associated with a line agreeing both at that larger prime and at $`l`$. [The comparison](comparison.md) makes this contribution vanish by the zero-or-one property.

For the remaining pairs we can replace $`l`$ itself. The [tilted count estimates](tilts.md) give (2) and control exceptional real directions. In [one common compression](compression.md) all short vectors can survive, and the intervals in the pair overlap substantially. The normalization in (1) pays for the second short-vector test after compression. Each root needs to be counted only once.

## 3. Finite checks

Run the [script](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

* In 5,099 changes of prime the script checks primitive scaling, including 2,007 survivors and 2,800 cases with multiplier $`p`$. It verifies 140,533 transports of a separate congruence.
* In 720 rank-two tests it tests the two congruence cases of (12), with 382 vector visits and 204 primitive visits. There are 114 cases with no constraint on the first coefficient.
* It treats 1,820 products of hyperplane factors at up to five indices, 8,205 omissions of a single index, and 1,280 residue permutations with the exact reverse weight.
* Across 129,200 interval tests it checks the overlap loss, attaining equality in 425 cases.

These are finite calculations. The weak limits, conditional observation laws and normalized comparison use the proofs above.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
