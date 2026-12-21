# From phase independence to the full conditional intensity

[Main results](README.md) · [Local decoding](decoding.md) · [Gaps](gaps.md)

## 1. A density on rooted observations

Keep the marked component notation of [the setting](setting.md). Fix a measurable set $`E`$ of the extra marks $`x`$ and write $`T_s D`$ for translating the other processes by subtracting $`s`$ from their times. In each typical component let $`Q`$ be the law of $`D`$. Define $`h(y,D)`$ by

```math
\mathbb E_\omega \sum_{i\in C:\,x_i\in E}
\psi(s_i,y_i,T_{s_i}D)
  =\int \psi(s,y,D)\,h(y,D)\,ds\,dy\,dQ(D). \tag{10}
```

Here $`\psi`$ is any nonnegative measurable test. This density exists and satisfies $`0\le h\le1`$. Indeed replace the sum by the sum over all candidates on the lattice translate of $`C`$. The phase of that translate is independent of $`D`$ by [local decoding](decoding.md#4-too-many-independent-characters). Haar integration and stationarity of $`Q`$ therefore give the product measure on the right with density one. Stationarity makes the actual density independent of $`s`$ in the displayed rooted convention. Integrating in $`y,D`$ gives the component rate of $`C`$ on $`E`$. The density is measurable with the component by the usual differentiation on generating finite partitions in finite windows.

Project to $`j\bmod p`$. Write $`D'=P_{p,j}D`$ for the projected tuple and $`Q'`$ for its law. Use the corresponding extension with $`y'=y/p`$. Then the density of (10) for the new observation is

```math
h'(y/p,D')=1_{\{F(y)\equiv j\bmod p\}}
\mathbb E_Q[h(y,D)\mid D']. \tag{11}
```

Indeed on the left of (10) one retains just this residue and $`T_{s/p}D'=P_{p,j}(T_s D)`$. On the right the map $`(s,y)\mapsto(s/p,y/p)`$ preserves volume. The residue restriction uses only the hidden position, by [the deterministic label](setting.md#3-lists-of-candidates).


## 2. No variation under real translations

The statistic $`B=\int h(y,D)^2\,dy\,dQ(D)`$ is bounded by $`c`$ and intrinsic to the marked component, since translations or basis changes in $`y`$ preserve its volume. Averaging its projected versions in (11) gives

```math
\frac1p\sum_{j\bmod p} B'_{p,j}\le B.
```

The factor $`p`$ from the change of volume in $`y`$ cancels the averaging denominator. As each projected statistic has the original law, equality holds almost surely. Thus at almost every $`y`$ with $`F(y)\equiv j\bmod p`$, the conditional expectation in (11) equals $`h(y,D)`$ itself $`Q`$-almost surely.

For real $`t`$ define

```math
A(t)=\int |h(y,T_t D)-h(y,D)|^2\,dy\,dQ(D).
```

This is again an intrinsic statistic bounded by $`4c`$. The equality just proved and the time rescaling give

```math
\frac1p\sum_{j\bmod p} A'_{p,j}(t)=A(pt).
```

It follows that $`\mathbb E A(t)=\mathbb E A(t/p^n)`$ for every positive integer $`n`$. Translations are strongly continuous in $`L^2(dy\,dQ)`$ by measurability of the action, so dominated convergence gives $`\mathbb E A(t)=0`$. Taking rational $`t`$ and using continuity gives $`A(t)=0`$ identically for almost every component. Since $`Q`$ is ergodic, $`h(y,D)`$ depends only on $`y`$. One can use just the rational translations and Fubini for this conclusion.

Consequently the conditional first intensity of $`C`$ given $`D`$ is its unconditional component first intensity, with all marks. Indeed use (10), insert any test of the label $`F(y)`$, and undo the rooting by testing the $`D`$ argument at translation $`-s`$. The extra marks are included by taking $`E`$ from a countable generating algebra.


## 3. Passing to all the blocks

Order the occupied cosets by decreasing positive rate, ordering ties uniformly independently between ties on a stationary extension. This ordering can be realized measurably by their enumeration and independent auxiliary uniforms. Each tie is finite by the rate bound. Take real components of this ordered law.

Any fixed finite list of positions, on the event that these are defined, projects to a marked component of the type used above. More explicitly, require first a positive lower rate threshold on the list. Its marginal is dominated by a multiple of the corresponding sum over all choices, and the ordering is stationary. The [component argument](setting.md#1-the-component-data) applies, including on the invariant events prescribing which of these classes are in different blocks. Block membership and linkage among the indexed cosets are invariant, hence fixed within a component. Exhausting thresholds and taking a countable intersection, all the finite-list conclusions hold simultaneously. This reasoning uses only ergodicity of the image and does not require forgetting the other indices to preserve all invariant information.

For each coset, conditional on any finite tuple of cosets outside its block, its first intensity is the unconditional component intensity. Increasing these finite lists gives the same identity conditional on **all** the outside occupied cosets, by martingale convergence or measure determination on cylinder events. Here outside refers only to other positive blocks. Summing over the cosets in the block gives the assertion for its entire process. This proves [Theorem 1](README.md#2-conditional-intensities).
