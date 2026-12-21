# Moment and observation estimates under the grid hypothesis

[Main results and proof index](README.md)

Use the exponents in [the main theorem](README.md#1-statement). The lists in this chapter consist of $`O(N)`$ distinct positive integers bounded by a fixed power of $`N`$. On the sparse list $`W`$ we impose

```math
\begin{aligned}
  E_+(W)&=o(N^3),&
  \sup_{g\ge1}|W\cap g[1,N^B]|&=o(N),\\
  \#\{(v,w)\in W^2:H(v,w)\le L N\}&=o_L(N^2)
  &&\text{for every fixed }L.
\end{aligned} \tag{1}
```

Here $`H(v,w)=\max(v,w)/\gcd(v,w)`$. We give the substitutions allowing this last, weaker pair assumption in the earlier conditional laws.

## 1. Fixed residues in the pair estimate

The [marked pair calculation](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) uses only the last line of (1). For a list of size a bounded multiple of $`N`$ one may split it and work on unions of two pieces with size at most $`N`$. For each ordered pair of different speeds take marks on the numerators depending on their respective gcds with the speeds. Give each hit a bounded interval test on its error $`N(vt-m)`$ or $`N(wt-n)`$, inside $`[-K,K]`$ for fixed $`K`$. Use time uniform modulo one and omit coincident centers.

We may additionally allow each mark to use the residue of its numerator modulo a fixed integer $`k`$, provided the speed is divisible by $`k`$ wherever this extra test is used. Write $`\omega_v,\omega'_w`$ for the two average marks on the respective numerator groups, with marks bounded by one in absolute value. Then the sum of the weighted pair integrals differs from

```math
\sum_{v,w} \frac{|I_v||J_w|}{N^2}\omega_v\omega'_w
```

by $`o(1)`$, even on arbitrary subsets of the ordered pairs, with the sum restricted in the same way. The overlap kernels satisfy the required variation and support bounds after scaling by $`2/(N\min(v,w))`$ in the argument and $`2/(N\max(v,w))`$ in value. Use the two signs of the separation separately. If the two lists overlap, diagonal products in the main term have sum $`O(1/N)`$ and distinct centers of the same speed cannot both contribute.

We justify the extra residue assertion. Take $`v=ga`$, $`w=gb`$, $`\gcd(a,b)=1`$, $`D=an-bm`$ modulo $`gab`$. Choose $`u,z`$ with $`az-bu=1`$. The representatives are

```math
m=uD+aj,\qquad n=zD+bj,\qquad j\bmod g.
```

At each prime $`p`$, taking $`j`$ Haar in $`\mathbb Z_p`$ gives the same local marks as taking it modulo $`p^{\nu_p(g)}`$, since the entire residues modulo the local parts of $`v,w`$ are unchanged by further digits. Averaging also over Haar $`D`$ makes $`m,n`$ independent Haar variables by unimodularity.

Conditionally on $`D`$ the local law depends only on $`\nu_p(D)`$ and, for $`p\mid k`$, on the unit part of $`D`$ modulo $`p^{\nu_p(k)}`$. Indeed simultaneous multiplication of $`D,j`$ by a unit congruent to one at that level preserves the tests. Take $`R=H(v,w)/N\to\infty`$, $`y=\lfloor\log_2 R\rfloor^2`$, so all primes of $`k`$ are eventually among the small primes $`p\le y`$. The exceptional-pair estimate and the replacement at primes $`p>y`$ in the cited proof are unchanged.

For completeness, for every $`R\le T_0\le gab`$ and $`0\le T\le T_0`$ the vector of these small-prime data over $`1\le D\le T`$ has total absolute count error $`o(T_0)`$ against $`T`$ times its independent local Haar law. Fix an integer $`l>0`$ and omit $`\nu_p(D)\ge l`$ for any $`p\mid k`$. This costs at most $`2T_0\sum_{p\mid k}p^{-l}`$ in total. All required data at the primes of $`k`$ on what remains are determined by $`D`$ modulo $`k^{l+1}`$. For the other small primes put

```math
d=\prod_{p\le y,\ p\nmid k}p^{\nu_p(D)}.
```

The part $`d>R^{1/4}`$ costs $`o(T_0)`$ under both laws by summing $`\log d`$ against the divisibility bounds and using $`\sum_{p\le y}\log p/(p-1)\ll(1+\log y)^2`$.

For smaller $`d`$, work separately in each allowed residue of $`D`$ modulo $`k^{l+1}`$. Since $`d`$ is coprime to $`k`$, $`D/d`$ must lie in one specified residue modulo $`k^{l+1}`$ and avoid all small primes outside $`k`$. In the Bonferroni calculation of [the marked estimate](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers), every divisibility test uses an integer coprime to $`k`$. Its main term therefore acquires the factor $`k^{-(l+1)}`$ by the Chinese remainder theorem, still with rounding error at most one. With $`J=\lfloor\sqrt{\log R}\rfloor`$ the two truncations give error

```math
O\left((1+y)^{J+1}
  +\frac{T}{d}\sum_{r\ge J}\frac{(\sum_{p\le y}1/p)^r}{r!}\right)
```

for each residue and $`d`$. The first term is $`R^{o(1)}`$, the series is $`o(1/\log R)`$, and the sum of errors is $`o(T_0)`$ for fixed $`k,l`$. Let $`l\to\infty`$ to finish. Pushing these counts through the conditional local laws and applying partial summation gives the claimed extension.

## 2. Conditional moments

Under (1), [the ordinary conditional moments](../joint-moments/README.md#1-statement), [the marked pair law](../marked-pairs/README.md#1-the-result) and [the residue lemma](../pair-sparse/residues.md) hold with their pair hypotheses replaced by (1). All other hypotheses, including those of the observations, stay in force. In particular for sparse winning counts $`X`$ in bounded label-dependent error intervals, the limiting observation $`Z`$ in these theorems gives

```math
\mathbb E[X\mid Z]=m,\qquad
\mathbb E[(X)_2\mid Z]=m^2,\qquad m=\mathbb E X.
```

Here are the checks on the pair and triple inputs to these arguments.

* The unconditional pair means for fixed rescalings, including Boolean combinations of rectangles, follow from §1. For a common election only distinct centers matter, because two winning hits at one center have the same label. At a single label only one numerator can be in any of the bounded windows for all large $`N`$.
* The [sparse count estimates](sparse.md#2-applications-to-sparse-lists) give uniform integrability, the $`O(q^{-3})`$ upper bound on the factorial pair contribution from counts at least three at radius $`1/(qN)`$, and the same order for a pair with an additional lattice witness. In the first bound use (4) there at $`k=1`$. They also apply by domination when retaining the masks of a containing election.
* The [prime lifting proof](../joint-moments/prime.md) treats common divisors using simultaneous shifts and a subgrid bound when the numerator is divisible by a fixed prime. That bound uses distinct centers only. For the replacement of $`1_{\{p\mid d\}}`$ by $`1/p`$ on a positive displacement $`d`$ in §3 of that proof, the Chinese remainder theorem needs $`R=H(v,w)/N`$ tending to infinity for almost all pairs, with the prime cutoff fixed first. The last line of (1) suffices. More explicitly discard $`R\le L`$ for fixed $`L`$, at cost $`o_L(1)`$ by the distinct-center bound, and send $`L`$ to infinity before increasing the prime cutoff. The unweighted equality used after lifting holds by §1 above. The centered terms use the narrow counts and the prime means also use the additional lattice window. These are exactly the estimates just verified.

* The [coefficient argument](../marked-pairs/pairs.md) uses the same prime shifts, lifted pair counts and narrow-window bounds, leaving the tests on coefficient levels unchanged. For [fixed residues](../pair-sparse/residues.md#2-conditioning), take the old level divisible by $`k`$ so the shifts preserve residues and the dilation primes act as one modulo $`k`$. Section 1 above replaces the expansion at large pair heights. The conditional first identity follows from the pair identity by adding the unrestricted count in $`[-A,A]`$, dividing by $`2A`$ and then letting $`A`$ tend to infinity, as in the residue lemma.

This establishes the conditional formulas for all the specified observations, including simultaneous use of any countable family by joint extraction. As in the original arguments, a fixed finite union of lists is handled by testing pairs of pieces with the original masks retained.

## 3. Dilations and line tests

Any union of a bounded number of **fixed** positive integer dilates of sublists of $`W`$ still satisfies (1), counting a repeated speed just once. For the energy use the triangle inequality for the $`L^4`$ norm of each Fourier sum and nonnegativity of the coefficients when bounding the energy of a sublist. For dilations by $`a,c`$ use $`H(av,cw)\ge H(v,w)/\max(a,c)`$. If $`g\mid av`$ and $`av/g\le N^B`$, then $`g/\gcd(g,a)`$ divides $`v`$ with quotient at most $`N^B`$. These facts justify the dilation operations used next. Where a fixed factor in a grid length is needed, use $`B_1`$ strictly between $`b+1`$ and $`B`$ in the sparse estimate, since $`K N^{B_1}\le N^B`$ eventually for fixed $`K`$.

The [first moment with two line observations](../pair-sparse/README.md#1-statement) therefore holds under (1). Indeed the [shift argument](../pair-sparse/shifts.md) uses the residue lemma. The [conditional deviation estimate](../pair-sparse/dilations.md) uses that lemma on sparse sublists and the union of any fixed batch of their dilates. It keeps a common election on the union of the relevant larger lists. The [comparison](../pair-sparse/comparison.md) lifts the two observed columns alone and uses the conditional deviation estimate with observation-dependent coefficients. This needs no restriction on heights between $`W`$ and the observed windows.

In a finite merger this supplies the sparse first moment after any two line indicators are observed, as in [the finite line proof](../line-probabilities/finite.md#1-columns-and-occupied-lines). The conditional second factorial moment given the ordinary and polynomial data uses §2. Structural pair and mixed cubic inputs are handled in [the mixed estimates](mixed.md). In particular, using the notation of [the common counts](common.md), the sparse common count $`H`$ with limiting mean $`h`$ satisfies

```math
\mathbb E[(H)_2\mid Z]=h^2,\qquad
\mathbb E[H\mid Z,I_i,I_j]=h\quad(i\ne j),\qquad
\mathbb E[(H)_2D]=h^2\mathbb E D,
```

where $`D`$ is the structural common count and $`Z`$ the sorted profile of its line probabilities. The first two identities pass to this conditioning as in [the limiting law](../line-probabilities/limit.md).

## 4. Sparse winning mass

Under the decomposition and almost coverage of [the main argument](README.md), the mean $`m`$ of the sparse winners at the original radius $`1/N`$ satisfies $`m\ge1`$. Use [the dilation proof](../dilation-mean/mean.md) through its non-strict conclusion. Its sparse estimate in §2 needs conditional first and second moments on the union of finitely many prime dilates, with a common election, and the first moment on each separate copy. These are available from §§2–3 here. The subsequent common absence event uses structural approximation by progressions, the exclusion of any positive fraction in a grid of length $`O(N)`$, and marginal uniformity at the fixed dilations. All are unchanged.

For clarity, let $`\sigma`$ be the limiting number of structural labels divided by $`N`$. We have $`\sigma<1`$ by the progression-only case in §1 of the dilation proof. For a suitable batch of $`k`$ fixed primes the change of measure of §3 there gives an event of probability at least $`(1-\sigma)/2`$ on which there is no structural hit at any of the $`k`$ dilations. Almost coverage forces at least one sparse hit at each of them. The mean absolute deviation estimate of §2 there holds conditionally on the data defining the change of measure. Thus if $`m<1`$,

```math
(1-m)(1-\sigma)/2 \le \sqrt{m/k}+\epsilon
```

with $`k`$ arbitrarily large and $`\epsilon`$ arbitrarily small. This is impossible.
