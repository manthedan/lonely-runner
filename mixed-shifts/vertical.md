# Frequencies on constant offset columns

[Main results and proof index](README.md)

## 1. The exceptional set

Use [the notation for the zero representatives](classes.md#1-different-prime-dilations). Only these representatives remain after [removing the other classes](classes.md#2-removing-the-nonzero-classes). For now keep all the added linear marks needed at zero representatives, writing $`\mathcal B'`$ for these grid observations. Write $`\mathcal W`$ for the additional constant offset columns in the factors of horizontal dimension $`d\ge2`$. Thus

```math
\mathcal A=(Z,\mathcal B',\mathcal W).
```

We show that for either count under discussion,

```math
\mathbb E[X\mid\mathcal A,\Omega]
  =\mathbb E[X\mid Z,\mathcal B',\Omega]. \tag{1}
```

Fix a common principal level $`m`$. By [the observation law](laws.md#1-separated-copies), the added constant columns are independent Haar torus points given $`Z,\mathcal B',\Omega`$, each in its own $`\mathbb R^{d+1}/mL`$, where $`L`$ is the linear lattice of its factor. This assertion at every finite collection of levels uses the torus of the common refinement. In particular it applies to all prime lifts of a fixed level at a fixed prime cutoff. The torus assertion follows also directly from the ordinary Haar fibers. The offset periods at level $`m`$ are $`mL`$ irrespective of the chosen principal frame, including under refinement of the linear level.

Use compact linear frame charts at level $`m`$. Approximate in the constant columns by finite Fourier sums there. One may take products with tests of the other observations and bounded weights in $`Gt\bmod1`$. Since all full-window counts are uniformly integrable, bounded approximation suffices. We need only prove cancellation for a nonzero Fourier mode in one constant column. Before multiplication by a bounded coefficient and the other factors this has the form

```math
e(\langle \nu',W'\rangle/m),\qquad
0\ne\nu'\in(L')^*,\quad|\nu'|\le C
```

at the target, with $`e(x)=\exp(2\pi\mathrm i x)`$. Here the frequency has fixed coordinates in the target frame and the bound holds on the compact support.

At prime $`p\equiv1\bmod m`$ the target uses $`J_pL\subset L'`$ and $`W'=J_pW/p`$ as in [the prime reading](classes.md#1-different-prime-dilations). Fix the original level of $`W`$ and the other data, including the prime line. Changing the lift of $`W`$ by $`mv`$, $`v\in L/pL`$, multiplies the character by

```math
e(\langle J_p^T\nu',v\rangle/p).
```

As $`J_p^T\nu'\in L^*`$, averaging over the lifts kills the mode unless $`J_p^T\nu'\in pL^*`$. Consequently the average is supported on

```math
E_p(L)=
  \{\exists\,(\xi,z)\in L^*\setminus\{0\}:\
|\xi|\le C/p,\ |z|\le C\}. \tag{2}
```

By Siegel this event has probability $`O_C(p^{-d})`$ in the limiting unmarked law. It has null boundary at each fixed prime.

The lift average is a finite arithmetic operation at the original level of this column, so it can be subtracted at finite $`N`$. For a block of primes the resulting centered remainders are bounded, conditionally independent and centered in the **limiting** law. Indeed, condition on the other data, including the required refinements, all other constant columns, this column modulo $`mL`$, and the entire weight vector at the transformed times. The remaining lifts are independent uniform by CRT. In this conditioning one may include as many levels as needed from $`Z`$ and all the other observations, keeping just the old level for this one column. This conclusion uses independence of the weight vector and the observation data from [the projection](laws.md#1-separated-copies).

## 2. Outside counts

Apply [the outside prime comparison](../grid-companions/external.md#2-structured-observations). Its centered terms give the same summable dyadic bound $`O(Q^{-1/4})`$ by the conditional maximal fourth norm estimate of §1 and the $`4/3`$ norm bound for the enclosing winner count. For the means, use (2) and Cauchy–Schwarz. At radius $`K/(pN)`$ the centered-window count of winners has second moment $`O_K(1/p)`$, so the upper limiting cost is

```math
O_{K,C}(p^{-(d+1)/2}).
```

This is summable since $`d\ge2`$, proving (1) for these counts. No sparsity relative to this higher-dimensional factor is needed.

## 3. The exception at a counted point

For the primitive comparison in a progression use the time and point measure from [the class argument](classes.md#2-removing-the-nonzero-classes), with all original horizontal marks of the counted point discarded. We claim that for any fixed bounded window in any fixed layer the limiting mass of this measure on $`E_p`$ is

```math
O_C(p^{-d}\log(2p)). \tag{3}
```

In the bound the constants can also depend on the window and dimensions. At fixed $`p`$ we may bound by all integral points of the layer, omitting the origin. The measure passes to the Haar observation by uniform integrability. A point in a different factor poses no difficulty by independence. In a nonzero layer of the same factor the expected count given the linear lattice is bounded uniformly by translation invariance, since the actual offsets are Haar and the layer has a nonzero coefficient in them. These two cases thus satisfy the stronger bound $`O_C(p^{-d})`$.

In the zero layer of the same factor sum over primitive dual witnesses $`\nu=(\xi,z)`$ in (2). A nonprimitive witness can be divided to give such a vector. Unfold the primitive dual point. The density of $`\nu`$ is a constant times Lebesgue measure, and conditionally on it the remaining lattice has the invariant law on this fiber, by [the homogeneous incidence formula](../progressions/incidence.md#2-a-primitive-incidence-and-its-congruence-orbit) applied to the dual lattice. Here the other congruence data have been dropped.

For clarity, in the original lattice the slice $`\langle\nu,x\rangle=0`$ is a rank-$`d`$ lattice of covolume $`|\nu|`$ in its hyperplane. The spacing of consecutive slices is $`1/|\nu|`$ by primitivity, and the full covolume is one. In the invariant fiber law this lattice is Haar at that covolume, and the first slice is translated uniformly modulo it. Indeed choose coordinates carrying $`\nu`$ to a multiple of the last coordinate covector. The determinant-one stabilizer then acts by all volume-preserving linear maps of the hyperplane and all translations of the first slice. Every other nonzero slice is translated uniformly as well, by multiplication on the translation torus. Only boundedly many slices can meet the window since $`|\nu|`$ is bounded. Their total expected count is $`O_C(1/|\nu|)`$, by translation in the nonzero slices and by Siegel in dimension $`d\ge2`$ at zero, omitting the origin.

Thus (3) follows by integrating

```math
\int_{|\xi|\le C/p,\ |z|\le C}
  \frac{d\xi\,dz}{\sqrt{|\xi|^2+z^2}}
  \ll_C p^{-d}\log(2p).
```

Indeed for $`|z|\ge C/p`$ integrate $`1/|z|`$, and in the remaining region scale by $`p`$.

## 4. Progression counts and conclusion

Apply [the primitive reduction and prime block estimate](classes.md#2-removing-the-nonzero-classes) with the test containing the chosen nonzero character. In the transformed sum subtract the lift average of §1, retaining all the other factors. The transformed point positions and the primitivity tests of the counted points are read from the original ordinary observations and their finer levels, without any of the new constant columns. On a block the unmarked limiting point measure therefore retains the conditional independence and centering from §1. More explicitly one may first draw the ordinary observations and the other conditioned data, then sum over the bounded-window points and finally integrate the remaining lifts. This is justified by the full-window uniform integrability. The centered terms thus have zero off-diagonal entries in the squared block estimate and the same summable cost $`O(\sqrt L/Q)`$ for $`L`$ primes in the block. For the lift means drop all bounded factors and use (3) at each prime, again summable. This proves (1) for progression counts.

Finally the data containing just $`Z,\mathcal B',\Omega`$ are covered by [the original-time outside theorem](../grid-companions/external.md#1-conditional-first-moment) and [the original-time progression theorem](../grid-companions/relative.md#1-relative-first-moments), respectively. These give the desired conditional means in that system. By (1) and [the reduction to the zero classes](classes.md#2-removing-the-nonzero-classes), the means stay the same in the full representative system. The actual shifted observations are measurable there by [the class readings](laws.md#2-forming-the-classes), and include the original time. Conditioning back down proves both [first moment assertions](README.md#2-first-moments). All subsequence choices can be made starting from an arbitrary proposed joint limit, which proves the assertions in every such limit.
