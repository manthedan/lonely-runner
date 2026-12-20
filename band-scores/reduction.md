# Reduction and the upper cutoff

[Results](README.md) · [One large divisor](divisor.md)

## 1. One reference

Suppose the upper bound (2) fails on a subsequence with fixed excess, under the assumptions of Theorem 2. By [Three Hits, Theorem 2](../central-unbounded/README.md#2-a-raw-estimate) the expected score on **any** family with $`D_0>N^3`$ is bounded by the product on that same family plus $`o(1)`$. This uses the centering of the intervals and one sparse list. There is no election requirement.

Apply the [reference rectangle argument](../relative-cuts/reference.md#2-passing-to-one-reference) with $`M=N^3`$, using this bound for the distant triples instead of (3) there. Remove a vertex and its neighbors at height at most $`M`$ whenever it still has at least $`\delta N`$ neighbors. The boundedly many rectangles of radius $`M^2`$ in pair height about the chosen vertices cover every triple of $`D_0\le M`$ meeting a removed vertex. The remaining such triples cost $`O(\delta)`$ in score by the fixed pair cap and the distinct-center bound. On the complement of the union we can therefore charge the product up to $`O(\delta)+o(1)`$. Choose $`\delta`$ sufficiently small. Subdividing the union by each role's memberships gives one rectangle with a fixed positive excess and all pair heights at most $`M^4`$.

Apply [Relative Cuts, Theorem 1](../relative-cuts/README.md#1-statement) on this rectangle with $`a=12`$. Keep the notation $`\mathcal U`$ for its disjoint products and $`\mu'`$ for its restriction of $`\mu`$. Thus

```math
\mu'(\mathcal U)>\pi(\mathcal U)+\eta_0 \tag{5}
```

for a fixed $`\eta_0>0`$, and all the conclusions on the relative gcds, height ratios and the number of exact gcds hold on the support of $`\mu'`$. In particular this support satisfies

```math
N^{1+\epsilon}< H_{\min}\le H_{\max}\le D_0\le N^{C_0},\qquad
D_0/H_{\min}=N^{o(1)} \tag{6}
```

for a fixed $`C_0`$. We write $`S'`$ for the original scores with this label restriction. All later restrictions preserve the cap and uniform integrability.

For any uniform subpower cutoff, the total $`S'`$ contribution at triples with an integral relation of height at most this cutoff is $`o(1)`$. Indeed choose a primitive relation by reduction. All coordinates are nonzero by (6). Its value on the hit numerators is zero by integrality and the error bound. Apply [Relative Harmonics, Theorem 3](../relative-harmonics/README.md#3-probability) with the pair bounds (6), one sparse list and fixed enclosing radius. The event has probability $`o(1)`$, so uniform integrability gives the claim.

## 2. Two individual charges

Write $`e(x)=(\mu'(x)-\pi(x))_+`$. We record two estimates for this positive excess. First, for arbitrarily small fixed $`\rho>0`$ there is a fixed $`L_\rho`$ such that on all triples with $`\lambda>L_\rho N`$,

```math
\mu'(x)\le\pi(x)+O_R(\rho/N^3). \tag{7}
```

Second, choose a primitive shortest relation $`a`$ on each triple with $`\lambda\le L_\rho N`$. On that triple for $`D_0>N^{2+\sigma}`$, $`\sigma>0`$ fixed, the part at $`a\cdot n\ne0`$ has mass at most

```math
\pi(x)+O_{R,\rho}(1/(N D_0)). \tag{8}
```

These are the [individual charges](../central-unbounded/charge.md#1-two-charges-on-individual-triples). The slice argument for (8) applies already in this range as explained in [One Large Divisor](../one-high-step/centered.md#1-central-levels). Its product upper bound for the nonzero levels uses that the parallel section areas of a centered box are even and decrease away from zero. The error sums to $`o(1)`$ at fixed $`\rho,\sigma`$.

## 3. Very large reduced heights

Fix $`2.70<b<2.702`$ strictly above the threshold of [the estimate for central scores](../central-unbounded/anchored.md#2-application-to-central-scores). Then

```math
\sum_{D_0\ge N^b} e(x)=o(1). \tag{9}
```

To see this, it suffices by (7)–(8) to bound the central part, where $`\lambda\le L_\rho N`$ and $`a\cdot n=0`$, at fixed $`\rho`$, and then let $`\rho`$ decrease to zero. This is exactly the cited estimate with one sparse role. Its two restrictions on the relative gcds and the ratio of the largest two speeds hold by Relative Cuts. There is a single prescribed primitive relation per triple. Zero coordinates cannot occur on a contributing central triple since they would force two centers equal. This proves (9).
