# The averaging law

[Results](README.md) · [Different residues](distinct.md) · [Common residues](common.md)

## 1. The finite pieces

Take a finite list $`A`$ of blocks as in [Aligned Neighbors](../aligned-neighbors/README.md#1-the-test), allowing indices in the real family and any of the countably many finite families. The union $`Y_A`$ of their selected points can omit a part of $`Y`$. Use the [joint measure construction](../mixed-neighbors/measure.md#1-a-restricted-measure) on $`E`$ with both lists equal to $`A`$. Use the extra base coordinates of [Aligned Neighbors, Counts §3](../aligned-neighbors/tilts.md#3-local-tests-at-a-residue) and include the invariant data in the base. All the lattice results and conditional first intensities there apply without any hypothesis of coverage. Indeed they concern the [stationary frame hypotheses](../mixed-frames/README.md#1-setting) and [the projection of the first intensity](../real-flags/observations.md#2-a-class-of-observations). Neither requires lengths. One can use a constant length for the notation of the earlier proofs.

Fix one positive piece, with integration $`\langle\cdot\rangle`$, width measure $`dh/h`$ and a retained tuple $`I`$ of size $`n`$, with ranks $`r_i`$. We will use the product Haar conclusion in this piece. Its weight in the final sum is $`\pi`$ of [the joint measure](../mixed-neighbors/measure.md#1-a-restricted-measure). On the ordered sample and width the projected density is bounded, with the dilation and translation invariances there. The weighted sum over pieces on these variables gives the original law conditional on $`E`$ times $`dh/h`$.

Use the retained ordinary lattices and their hyperplanes and lines. Change the short radius to

```math
\delta_i=e^{-\lambda/r_i},\qquad w_i=c_{r_i}e^{-\lambda},\qquad
B(\lambda)=\prod_{i\in I}w_i,
  \qquad c_r=\frac{\operatorname{vol}(\text{unit ball in }\mathbb R^r)}{2\zeta(r)}.
```

Thus one shift of $`\lambda`$ allows a common multiplier on the volumes of all short balls. Empty tuples use empty products and vacuous tests.

For a prime $`l`$ let $`E_l(\lambda)`$ require in every factor a primitive vector shorter than $`\delta_i`$, unique up to sign among primitive vectors shorter than $`2\delta_i`$, with reduction in the **defined** hyperplane at $`l`$. Use $`F_l(\lambda)`$ when merely requiring some nonzero vector shorter than $`\delta_i`$ in the preimage of that hyperplane, allowing multiples. Given the base $`\Theta`$ and $`h`$ we have

```math
\begin{aligned}
  \Pr(E_l(\lambda)\mid\Theta,h)&\le B(\lambda)/l^n,\\
  \Pr(F_l(\lambda)\mid\Theta,h)&\le (1+1/l)^n B(\lambda)/l^n.
\end{aligned} \tag{2}
```

The first probability has ratio tending to one to its bound when all the hyperplanes are defined and $`l,\lambda\to\infty`$, uniformly on these parameters for the fixed tuple. These are [the primitive estimates](../aligned-neighbors/tilts.md#1-cost-of-the-test) with the indicated radius in each factor.

## 2. Three logarithmic averages

Write

```math
\mathcal P_N=[N,\exp((\log N)^2)]\cap\{\text{primes}\},\qquad
A_N=\sum_{l\in\mathcal P_N}1/l.
```

Use $`R,J>1`$, and write

```math
\mathcal D_{R,J}=
  \{3R\le\log h\le 4R,\quad R\le \log V\le 2R,\quad J\le\lambda\le 2J\}.
```

For a test $`U`$ on samples take

```math
\begin{aligned}
  {\mathcal M}_{N,J,R}(U)
    =\frac{1}{A_N J R^2}
    \sum_{l\in\mathcal P_N}\frac1l
    \int \left\langle
    1_{\mathcal D_{R,J}}\frac{l^n}{B(\lambda)}1_{E_l(\lambda)}
    \frac1{2V}\int_{-V}^V U(T_u X)\,du
    \right\rangle\, d\lambda\,\frac{dV}{V}.
\end{aligned} \tag{3}
```

Here $`T_u`$ subtracts $`u`$ from all times and acts by that translation on the extension. Use the same convention for tests indexed by the prime $`l`$.

Take limits first in $`N`$, then in $`J`$, then in $`R`$, all tending to infinity. In each piece we fix a subsequence for $`N`$ giving [the weak limits of Aligned Neighbors](../aligned-neighbors/alignment.md#2-a-weak-limit) on all bounded pair boxes simultaneously. It is independent of $`J,R`$ and of the tests in (1). We use $`\limsup_*`$ for the resulting iterated upper limit.

We can take the same subsequence for all pieces by countability. Let $`\overline{\mathcal M}`$ denote the sum with weights $`\pi`$. These finite measures are absolutely continuous on the event $`E`$ by construction and translation invariance of the original law. They have mass at most one by (2). On each piece this mass tends to one. Indeed omissions of domains have vanishing harmonic probability as in [the proof of (2)](../aligned-neighbors/tilts.md#1-cost-of-the-test), with fixed compact width range first. This proves convergence of total mass for $`\overline{\mathcal M}`$. Its restriction to $`\mathcal I`$ is dominated by the original invariant distribution given $`E`$ by (2), since all the shifts preserve these data. Thus normalization gives convergence there in total variation.

The conditional first intensities given $`\mathcal I`$, including marks on the whole space, are unchanged. To check this integrate first on one piece at each choice of the parameters in (3). The tilt is intrinsic in the conditioning of [the first intensity formula](../aligned-neighbors/tilts.md#1-cost-of-the-test), which can include all invariant data by countable generation up to null sets. Translation of the points does not change their conditional intensity. Integrating and adding the pieces proves the claim.

For fixed $`D`$ the probability cost of $`Y_A(W_0)>0`$ tends to zero on each piece. For large fixed $`R`$ the box even after the shift is within $`[-h/2,h/2]\times K`$. Use [the disappearance in a box](../mixed-neighbors/measure.md#3-disappearance-in-a-box) with the fixed time range $`[-e^{2R}-D,e^{2R}+D]`$. In that proof every upper bound on base cuts is valid here after division by $`B(\lambda)/l^n`$ by (2).

On the retained cuts the candidate bound uses only that all the radii tend to zero, as in [Aligned Neighbors, Counts §2](../aligned-neighbors/tilts.md#2-interval-counts). One may enlarge the fixed time radius to an integer throughout. This proves the assertion uniformly in $`l`$ after normalization, uniformly also as $`J\to\infty`$ at fixed large $`R`$.

## 3. Completion from two bounds

Write $`S_{f,L}^-`$ and $`S_{f,L}^+`$ for the sums clipped as in [the statement](README.md#1-finite-tests), using respectively only pairs with different or with equal labels modulo $`l`$. We prove

```math
\begin{aligned}
  \limsup_*\overline{\mathcal M}(S_{f,L}^-)
  &\le \mathbb E_E\int f\,d(\mu_Z\otimes\mu_Z),\\
  \limsup_*\overline{\mathcal M}(S_{f,L}^+)&=0.
\end{aligned} \tag{4}
```

The [different-residue proof](distinct.md) uses the chosen weak limits. The [common-residue proof](common.md) uses the averaging ranges.

These bounds suffice. Choose the finite list $`A`$ so that

```math
\mathbb E_E\,\mu_{Y\setminus Y_A}(W_0)<\epsilon/4
```

by exhaustion of the countable blocks. Its omitted weight in this box under $`\overline{\mathcal M}`$ is bounded by the same quantity by the first intensity and domination on $`\mathcal I`$. Take $`R,J,N`$ successively sufficiently large in that order and normalize $`\overline{\mathcal M}`$ to a probability. The inequality $`S_{f,L}\le S_{f,L}^-+S_{f,L}^+`$ and (4) give (1), with the other assertions from §2. This proves Theorem 1 subject to (4).
