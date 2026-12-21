# Conditioning two fast returns on a slow marked Poisson process

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

The [pair amplification theorem](../pair-amplification/README.md) gives exact pair means after conditioning on a miss of the slower labels. Here the observation may include arbitrary counts of the slow returns in finitely many windows. In a joint limit we can condition on their entire marked process, including the multiplicities in each cluster.

## 1. A finite assertion

Use the [lists, hypotheses and period](../pair-amplification/README.md#1-the-lists) of the pair amplification theorem. In brief, $`H,Y`$ are sets of at most $`CN`$ distinct positive integer speeds each, $`N\to\infty`$. Time $`t`$ is uniform modulo a fixed positive integer $`D`$. The slow list has $`h/B`$ tight in $`(0,\infty)`$ and some positive integer $`G\le N^{C'}`$ with

```math
d_h=G/\gcd(G,h)\le N^{o(1)}\quad(h\in H),\qquad
\#\{h\in H:d_h\mid L_N\}=o(N)
  \quad\text{for every integer }1\le L_N=N^{o(1)}.
```

Assume the fast list satisfies

```math
\min_{v\in Y}v/B\longrightarrow\infty,\qquad
\#\{(v,w)\in Y^2:\max(v,w)/\gcd(v,w)\le JN\}
  =o_J(N^2)\quad(J>0\text{ fixed}).
```

Use the fast pair count $`P`$ of that theorem. Thus each role separately retains at most one label $`v`$ at a center $`n/v`$, using $`v`$, $`g=\gcd(n,v)`$ and $`n/g\bmod D`$. Only pairs at **different** centers are counted. The test is a function with values in $`[0,1]`$ applied to the two scaled errors $`N(vt-n),N(wt-n')`$, with bounded support. It can depend on both ordered labels, with a uniform modulus of continuity or using arbitrary rectangles times coefficients. One may also take a single fast count with the same assignment rules and bounded error intervals.

For a fixed $`k`$ observe the slow counts

```math
U_j(t)=\sum_{h\in H}\sum_{n\in\mathbb Z}
\mathbf1_{\{N(ht-n)\in I_{j,h,n\bmod D}\}},
  \qquad 1\le j\le k. \tag{1}
```

Each set $`I_{j,h,c}`$ may be a union of a bounded number of intervals in $`[-R,R]`$ for fixed $`R`$, including the empty set. They may vary with $`N`$. Here all slow hits count, including multiple labels at the same center.

**Theorem 1.** With $`U=(U_1,\ldots,U_k)`$ we have

```math
\left\|\mathbb E[P\mid U]-\mathbb E P\right\|_1=o(1). \tag{2}
```

The unconditional mean for pairs is given by [formula (3) of pair amplification](../pair-amplification/README.md#1-the-lists). All observations and responses use the original scale $`N`$.

**Theorem 2.** In any joint root-process limit at the slow scale and a finite or countable number of mutually separated faster scales, the conditional first and second factorial measures of the fast clusters given the **entire slow process** are the unconditional ones. In particular, writing $`\eta_i`$ for the cluster intensity at fast scale $`i`$, its conditional second factorial measure is $`\eta_i\otimes\eta_i`$. The mixed conditional second measure for two different fast scales is $`\eta_i\otimes\eta_j`$. See [the precise setting and proof](process.md).

These assertions determine the conditional covariance of linear statistics. They leave the conditional law at higher orders open.

## 2. Proof map

1. [Slow windows](windows.md) gives the one-sided input for vacancy in real and residue windows.
2. [Dilation and colors](colors.md) verifies that the amplification argument still applies and recovers counts with multiplicity from vacancy tests.
3. [The limiting processes](process.md) proves Theorem 2.
4. [Finite checks](checks.md) test the marked time changes, assignment rules and color recovery.
