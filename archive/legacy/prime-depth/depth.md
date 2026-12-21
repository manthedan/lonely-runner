# The directions seen at each finite place

[Results](README.md) · [Prime digits](digits.md)

## 1. The projection law

Use the [ordered marking](../prime-weyl/phases.md#2-ordering-on-the-full-extension) on the full extension, with the affine-invariant observation $`\mathcal D`$ and a chosen positive-rate coset $`C`$. Work on the event where the coset exists and its rational dimension has a given value $`r`$. In its rational direction space $`U`$, let $`u\in U_\mathbb R`$ be its drift. The map $`a\mapsto a(u)`$ is injective on the rational dual $`U^*`$.

In each real ergodic component use the subgroup

```math
S=\{a\in U^*:a(u)\text{ is an eigenfrequency
of the observation }\mathcal D\}.
```

This is a measurable countable group, as explained in [the phase dichotomy](../prime-weyl/phases.md#3-the-common-frequencies). Work on its full rational rank event. All the restrictions so far are preserved under the affine action. At each prime $`p`$ define

```math
\begin{split}
A_p&=\{t\in U_p:a t\in\mathbb Z_p\quad\text{for all }a\in S\},
  \qquad U_p=U\otimes\mathbb Q_p,\\
V_p&=\operatorname{span}_{\mathbb Q_p} A_p,\qquad
W_p=V_p^\perp\subset U_p^*,\qquad d_p=\dim_{\mathbb Q_p} W_p.
\end{split} \tag{1}
```

Thus $`A_p`$ is a compact $`\mathbb Z_p`$-module, by using any $`r`$ independent rows in $`S`$ to bound it. It is a lattice in its span. Indeed it contains the $`\mathbb Z_p`$-span of a basis for that span, so it contains an open neighborhood there. For measurability, work in coordinates given by the independent rows, chosen by enumeration. In $`\mathbb Z_p^r`$ the defining tests give a decreasing intersection of compact open subgroups. Intersections with a specified compact open set are nonempty exactly when they are so at each finite stage. Thus one may take a countable dense sequence by successive congruences, then use ordinary rank tests on it for the spaces in (1).

In the ordinary region use the [hidden coordinates](../prime-hidden/coordinates.md#2-stationary-coordinates) at a typical point of the coset in the real component. Write $`X=(X_\infty,(X_p)_p)`$ for this location, with real factor $`U_\mathbb R/\mathbb R u`$ and $`X_p\in U_p`$. Its law has a density, with respect to the product of real and restricted finite Haar measures. Write $`Y\in\widehat{\mathbb Z}`$ for the point's finite mark. This mark is Haar distributed in the component, and is a measurable function of $`X`$ by [the hidden residue partition](../prime-hidden/partitions.md#1-a-partition-by-residues).

Retain $`Y\equiv j\bmod m`$, divide the real coordinate by $`m`$ and replace the finite mark by $`(Y-j)/m`$. This is the ordinary part of a transformation of the full sample, finite translation by $`-j`$ followed by simultaneous dilation by $`1/m`$. Thus the new component has the original component law. In common coordinates the change is

```math
X'=X/m,\qquad S'=mS,\qquad
A'_p=m^{-1}A_p,\qquad V'_p=V_p. \tag{2}
```

For the first formula the distribution before dividing is conditioned on the stated residue. Hidden origins can change by translation. For the second formula the full transformation is invertible and carries the observation onto itself with real time rescaled by $`1/m`$. The direction data agree under the physical identification of $`U`$. The last two formulas follow from (1).

All statements about this typical-point law can be applied using the full real components. Indeed their ordinary marked images are ergodic and give the corresponding components by ergodic decomposition and the marking argument cited above. An ergodic extension realizing the hidden coordinates projects after the transformation to an ergodic extension, which gives the required law up to translation by uniqueness. We use only intrinsic statistics, unchanged by translations of the hidden origins and by simultaneous changes of basis.

## 2. Discrete fibers carry no additional label information

Fix a finite set $`B`$ of places and use the observed coordinates $`X_B`$. Form $`Z_B`$ by replacing $`X_p`$ by $`X_p+V_p`$ at each finite place in $`B`$, keeping the real part as it stands if present. We claim

```math
\mathcal L(Y\mid X_B)=\mathcal L(Y\mid Z_B) \tag{3}
```

within almost every component. This holds for every finite $`B`$ simultaneously.

For a positive integer $`n`$ let $`T_n`$ be the observation obtained from $`X_B`$ by reducing $`X_p`$ modulo $`p^n A_p`$ at each finite place in $`B`$. It specifies $`Z_B`$ and, given $`Z_B`$, takes at most countably many values. Indeed each $`V_p/(p^n A_p)`$ is countable. All conditional masses can be represented on countable lists, for example using a complement to each $`V_p`$ and representatives from an enumeration of a dense countable subgroup in that space $`V_p`$. These choices can be made in measurable bases.

Use the following number in the component, with probability and expectation for its typical point.

```math
I_n=\mathbb E\sum_t
\Pr(T_n=t\mid Z_B)^2.
```

The sum is over the fiber at the observed $`Z_B`$. This number is between zero and one and is invariant under relabeling the fiber by any bijection depending measurably on the base. In particular (2) identifies the fibers before and after changing coordinates, since even $`p^n A_p`$ transforms by the same linear map.

In the source coordinates, let $`I_{n,j}`$ denote this number computed in the conditional law at $`Y\equiv j\bmod m`$. The mean of $`I_{n,j}`$ over the $`m`$ residues is at least $`I_n`$. In fact after conditioning on $`Z_B`$ the distribution of $`T_n`$ is the mixture of its conditional distributions given also the residue, with the conditional residue probabilities as weights. Apply convexity of the squared $`\ell^2`$ norm to this mixture and then integrate. Now (2) and stationarity give equality in expectation over the components. Thus equality holds almost surely. Strict convexity shows that $`T_n`$ and the residue are conditionally independent given $`Z_B`$.

The tests hold simultaneously for all $`m,n`$. As $`n`$ increases, $`T_n`$ generates $`X_B`$ since the subgroups decrease to zero and their cosets inside each fiber give the Borel sets. This proves (3) by convergence of conditional expectations.

## 3. All places and a dimension bound

Take a countable exhaustion by finite sets of places. The coordinate fields generate the full field on the restricted product, by first exhausting it by regions with bounded denominators. As $`Y`$ is determined by $`X`$, (3) and increasing conditioning prove that $`Y`$ is already a measurable function of

```math
X_\infty,\qquad (X_p+V_p)_p. \tag{4}
```

Moreover, for fixed $`B`$ a prime $`q`$ can have any dependence of $`Y\bmod q^k`$, $`k\ge1`$, on $`X_B`$ only if it has such dependence on $`Z_B`$. Apply [the finite-dimensional visibility theorem](../prime-rank/README.md#1-the-theorem) to $`Z_B`$. Fix the local dimensions first, which is permitted by (2). The marginal has a density by linear projection in each of finitely many spaces. The changes of these spaces in (2) are affine isomorphisms. Thus almost surely the number of such primes is at most

```math
1_{\{\infty\in B\}}(r-1)+\sum_{p\in B,\ p<\infty} d_p.
```

This bounds the information in the original coordinates themselves. It includes primes detectable only by using several places together.
