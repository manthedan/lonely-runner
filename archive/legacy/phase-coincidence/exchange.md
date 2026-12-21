# Profiles and surviving rows

[Results](README.md) · [Ordinary counts](returns.md) · [Comparison](comparison.md)

## 1. Two samples

Use the [data on a joint interaction](README.md#1-setup), with measure $`\alpha_S d\nu`$ in bounded windows. At such pairs we can apply [the singular pair estimates](../phase-siegel/README.md#3-short-vectors-at-a-pair) to any one participating phase with all the others disclosed. Indeed the interaction is a preserved restriction of the pair measure with phases. Its conditional law in one coordinate given the rest is singular, by singularity of the interaction and its product Haar marginal on the others. Equivalently the event is contained, up to null sets, in the singular event for this conditional law before restriction. This follows also from [the smallest singular set](../phase-joint/mixture.md). Thus probability conclusions transfer to each coordinate on our fixed interaction.

Take $`I_*`$ from [the ordinary counts](returns.md#1-all-regular-primes). Use the intersection $`I`$ of the retained lists for all the cosets in $`S`$, with slow cutoffs satisfying all the simultaneous comparisons. This is still an invariant list and the uniform reciprocal sum of the exclusions in $`I_*`$ is $`o(1)`$. All uses of [the subproduct array](../phase-lists/windows.md#1-the-array) remain valid on this sublist. For (8) the deletions from intersecting also cost $`o_{\Pr}(H)`$ by (9).

The profile of the displacement is the product of all $`p\in I`$ with $`a\in pK`$. Use the [exchange of profiles](../phase-lists/exchange.md#1-the-retained-profiles) with one sharpened cutoff. As there, we may keep only valuation vectors on $`I`$ with entries zero or one, profile size at most $`T^H`$ and at most $`2H`$ prime factors. Group the squarefree products of at most $`2H`$ factors in $`I`$ by dyadic bins $`[P,2P)`$ with $`P\le T^H`$, without any further restriction within a bin. For the set $`\mathcal D`$ of products in such a bin we may require

```math
|\mathcal D|\ge P e^{-o(H)} \tag{11}
```

with loss tending to zero. Indeed given the invariant lists the original displacement has product intensity, so each prescribed profile $`d`$ with these valuations costs

```math
\ll \frac1d\prod_{p\in I}(1-1/p)=\frac1d\exp(-H+o(H))
```

on a fixed window. There are $`O(H e^H)`$ bins. First require $`P e^{-\eta H}`$ products with $`\eta>0`$ fixed, then let $`\eta`$ tend to zero slowly.

At profile $`d`$ take a uniform replacement $`q\in\mathcal D`$ with fresh uniform residue $`b\bmod q`$. As in [the two marginal bounds](../phase-lists/exchange.md#2-exchange-and-its-two-marginals), use

```math
X_0=D_{1/d}(X-j_0),\qquad X'_q=D_q X_0+b \tag{12}
```

where $`j_0`$ is the representative of $`j\bmod d`$. Translations here and below are on finite labels only.

Before restricting windows the resulting measured experiment is symmetric between the two ends. Indeed on a fixed branch with residues $`j_0,b`$ the data map is bijective and the image measure has factor $`q/d`$ by the root clock. The forward sampling weight $`1/(q|\mathcal D|)`$ becomes $`1/(d|\mathcal D|)`$, the reverse weight. The profiles at the two ends are exactly $`d,q`$, also if some factors coincide. The singular interaction is carried to itself and its coefficients satisfy

```math
|\widehat\rho_{z'}(w')|=
  |\widehat\rho_z((q/d)w')| \tag{13}
```

by [joint transport](../phase-joint/tests.md#1-transport-with-additional-observations) and uniqueness of the decomposition. In our estimates we require $`|s'|\le R`$, so the source has $`|s|\le2R`$. In particular the target marginal is the desired measure with just the profile cut, and the source is dominated by that on the doubled window.

## 2. A common lattice

Work at one phase and omit its index. The assertions hold at every phase simultaneously. Use the common starting component

```math
X_*=D_{1/D}(X-j_*),\qquad D=\prod_{p\in I}p,
```

where $`j_*`$ represents $`j\bmod D`$. With vanishing loss all [subproduct comparisons](../phase-prefixes/quotient.md#2-simultaneous-digits) hold starting there. In particular (12) has

```math
\mathcal M=d\Gamma(X_0)\subseteq\Gamma(X),\qquad
q\Gamma(X_0)\subseteq\Gamma(X'_q),\qquad
K_\infty(X'_q)=(q/d)K_\infty(X).
```

We require the array also starting at the target component itself, with vanishing loss by ordinary absolute continuity there.

Here we require both kinds of array at **each** end. The array starting from the bottom component $`X_*`$ compares smaller windows obtained by projection of $`X`$ to the first label on any subproduct. The array starting from $`X`$ compares larger windows $`D_vX`$ for subproducts $`v`$. Use the same requirements with $`X'_q,j'`$ as the starting data. Thus no repeated prime in either array is needed.

All the primes $`p\in I`$ have a place $`l(p)\in[p/2,2p]`$ specified by the [one-label rule](../phase-lists/windows.md#1-the-array) in $`D_p X_0`$ at label zero modulo $`p`$. More explicitly

```math
l(p)=l_{X_0}(p)=
\begin{cases}
  l_X(p),&p\nmid d,\\
  l_{D_{1/p}(X-j_p)}(p),&p\mid d,
\end{cases} \tag{14}
```

where $`j_p`$ represents $`j\bmod p`$. This follows by the invariance (3) there since the right configurations are $`D_dX_0`$ or $`D_{d/p}X_0`$ up to integral translation. Existence and $`l(p)/p=1+o(1)`$ follow from the respective arrays. In particular $`p\in J_{l(p)}`$, the invariant user list of size at most the rank. The same formula using $`X'_q,j',q`$ gives exactly the same places.

## 3. Repeated places

Define

```math
C_d=\{p\in I:\exists t\mid d\text{ prime},\
t\ne p,\ l(t)=l(p)\},
```

and similarly $`C_q`$. We may require, with vanishing further loss,

```math
\#\{p\mid d:l(p)\ne p\}+|C_d|+
  \#\{p\mid q:l(p)\ne p\}+|C_q|=o(H), \tag{15}
```

where counts over divisors are over primes. Also the places of the factors of $`d`$ are distinct from each other, and likewise those of $`q`$, by the proof of [the simultaneous digit estimate](../phase-prefixes/quotient.md#2-simultaneous-digits).

To verify (15) at the source, we use [rarity](../phase-spans/rarity.md#2-removing-a-small-reciprocal-sum) as in [Short vectors §1](../phase-siegel/short.md#1-one-high-agreement). First test the primes $`p\in I`$ with $`l_{D_{1/p}(X-j_p)}(p)\ne p`$, counting undefined values too. Under ordinary law times independent Haar $`j`$ this test has reciprocal sum $`o_{\Pr}(H)`$. Indeed the component in it is ordinary at each fixed $`p`$, with the invariant $`I`$ unchanged. In the ordinary upward array the corresponding estimate follows from the regularity bound in [Returns §2](returns.md#2-fixed-changes) and the simultaneous comparison of the array, which identifies the exceptional place at a regular prime with $`p`$. Thus the expected reciprocal sum is $`o(H)`$. Rarity gives the first count in (15).

For $`C_d`$, there are at most $`r`$ users per place. It therefore suffices to handle $`t\mid d`$ with $`l(t)=t`$ for which some $`p\in I`$ outside $`d`$ has $`l_X(p)=t\ne p`$. The set of such candidate $`t`$ before requiring $`t\mid d`$, using all of $`I`$ for $`p`$, has reciprocal sum at most twice that of the irregular primes of $`I`$ on the good upward array. Apply rarity again. This proves the source claims, and the target ones follow by symmetry.
