# Clearing the denominators of an actual triple

[Main results and proof index](README.md)

## 1. Detecting a large common displacement factor

Suppose [Theorem 2](README.md#2-transfer-to-short-normals) fails along a sequence. On any witnessing triple let $`H=\max_i|m_i|`$. By compactness, for some fixed $`\delta>0`$ and all sufficiently large $`N`$,

```math
H\le N^{1-\delta},\qquad
N^2\ge D_0\ge N^{1+2\delta}H.
```

We have $`m\cdot n=0`$ by integrality since $`|m\cdot n|\le 3HT/N<1`$. The vectors $`v,n`$ are independent as two centers differ. Therefore

```math
(v/G)\times n=l m,\qquad l\in\mathbb Z\setminus\{0\},
```

using primitivity. All centers are distinct since all components of $`m`$ are nonzero. Also $`|l|=d`$ by [Common factors (1)](../common-factors/README.md#1-the-estimates).

For each $`v,m,l`$, the possible $`n`$ form at most one class modulo integer multiples of $`v/G`$ by primitivity of the latter vector. Their probability is $`O_T(1/(N D_0))`$, using the largest coordinate at uniform time $`G t\bmod1`$. At dyadic $`H,D_0`$ the number of records $`v,m`$ is at most $`N^{2+o(1)}H`$ by [Raw normals (2)](../raw-normals/README.md#1-a-raw-count), also for lists of size $`C N`$. Thus the probability of any such hits with $`d\le N^\delta`$ is at most $`N^{-\delta+o(1)}`$, summing over all bands. In particular we can demand $`d>N^\delta`$.

## 2. A small menu of denominators

Use [Windows §1](windows.md#1-choosing-one-reference-label) with $`A=2`$ to retain probability bounded below with a common reference $`v_0`$ and (5). By Theorem 1 we can require all $`u_i\le N^{o(1)}`$, uniformly. For each $`b`$ let $`n_b`$ count labels with $`b\mid B_v`$. Then

```math
\sum_b n_b\le C N\, \tau_*,\qquad
\tau_*=\max_{a\le N^4}\tau(a)=N^{o(1)}.
```

Call $`b`$ common if $`n_b\ge N/(\tau_* \log N)`$. There are $`N^{o(1)}`$ common $`b`$. The number of ordered label pairs whose denominators share any other divisor is at most

```math
\sum_{b\ {\mathrm{not\ common}}}n_b^2\le C N^2/\log N.
```

By (4) we can exclude all such pairs at distinct hit centers with probability loss $`o(1)`$.

In particular the pair gcds of the $`B_{v_i}`$ are all common. For $`z=v_i`$, with other labels $`x,y`$,

```math
B_z\mid \operatorname{lcm}\big((B_z,B_x),(B_z,B_y)\big)
\ u_i. \tag{13}
```

Indeed at a prime $`p`$, $`\nu_p(B_v)=(\nu_p(v_0)-\nu_p(v))_+`$. Any excess for $`B_z`$ over the other two denominator exponents is at most $`(\min(\nu_p(x),\nu_p(y))-\nu_p(z))_+`$. Thus each $`B_z`$ lies in a menu of size $`N^{o(1)}`$ by (13) and the divisor bound. All entries of this menu can be restricted to divisors of $`v_0`$ of size at most $`N^4`$.

## 3. The polynomial case

Choose an ordered triple of menu entries and dyadic bands for $`H,D_0`$ retaining probability at least $`N^{-o(1)}`$. Restrict the three lists to those denominators in the respective positions. Let $`B_*`$ be the lcm of the three entries, dividing $`v_0`$. Divide all labels by $`v_0/B_*`$, giving positive integral labels

```math
A_v B_*/B_v\le N^{16}.
```

Each retained event gives hits at uniform time $`(v_0/B_*)t\bmod1`$ for the new lists. This follows with the same numerators using the corresponding real lift, with center distinctness preserved. The reduced height $`D_0`$ and the normal relation are unchanged. Consequently the **existence** event on the new lists has probability at least $`N^{-o(1)}`$. No prescribed choice rule for hits has to descend to the new time.

Pass to a subsequence along which the two dyadic exponents converge to some $`(\alpha,\beta)\in\mathcal K`$. On this event in the new time choose one witnessing triple measurably, using the first one in label order. Assign score one to it and zero elsewhere. All hypotheses of [Short primitive relations, Theorem 5](../primitive-harmonics/README.md#3-unequal-coefficients-and-actual-hits) hold, with a constant rescaling of $`N`$ and the radius parameter if necessary for list size. That theorem gives a fixed power saving, a contradiction. This proves Theorem 2.
