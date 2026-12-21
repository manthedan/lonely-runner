# The directions of the two local changes

[Results](README.md) · [Exchange](exchange.md)

## 1. Definitions in one coset

In the [real component](../real-hulls/modules.md#1-a-common-group-of-dilations) of the parent sample $`X`$ take the law $`\mu`$ of the typical hidden position and the finite label $`\lambda`$ on it. These data refer to one selected coset and the ordinary cell with labels in $`K`$. For a prime $`p`$ let $`B_{p,j}`$ be the local module at $`p`$ computed on the law of the hidden position **conditional** on $`\lambda\equiv j\bmod p`$, still in parent units. Use throughout the [absolute Fourier threshold](../tight-erosion/windows.md#1-local-shapes). By the projection rule,

```math
B_{p,j}=p K_p\big(D_{1/p}(X-(0,j))\big).
```

Take the following definitions.

* If a strict majority of the $`B_{p,j}`$ are the same index-$`p`$ submodule of $`K_p`$, its reduction is $`\mathcal H_p`$. Leave the hyperplane undefined otherwise.
* Put $`C_p=p^{-1}K_p(D_p X)`$. If $`C_p`$ contains $`K_p`$ with index $`p`$, let $`\mathcal L_p=p C_p/pK_p`$. Leave the line undefined otherwise.

Both are intrinsic and unchanged by finite translations in $`K`$. The first uses all residues and the second uses an enlargement with an unchanged cell. For an upward step at $`p`$ call the sample **good at the place** if in $`D_p X`$ the hyperplane exists and residue zero uses its preimage. In particular $`C_p`$ then gives the stated enlargement.

Let $`J_p`$ denote the [invariant list of possible users](../prime-layers/choices.md#1-lists-fixed-throughout-the-process) for the single hidden place $`p`$, taking the union over our indices. Its size is bounded by the sum of their ranks. For $`\ell\notin J_p\cup\{p\}`$ the two data are carried under $`D_\ell`$ by scaling the ambient modules, and goodness is unchanged. Indeed under the inverse step the hidden marginal at $`p`$ is unchanged up to translation and division by $`\ell`$, since the label at $`\ell`$ is independent of this marginal. The same is true of the joint law with the label modulo $`p`$, allowing the permutation by division by $`\ell`$ fixing zero. This follows because [the two labels are independent conditionally on the marginal coordinate](../prime-channels/posteriors.md#1-conditional-independence). Apply this also in $`D_p X`$ and use commutation. These statements include the tests of being defined.

## 2. An ordinary prime step

Let $`p`$ have the independent harmonic law of Theorem 1. We prove that with probability tending to one in the parent, for a fraction $`1-o(1)`$ of the labels $`j`$,

* $`B_{p,j}`$ is the preimage of a single common hyperplane,
* every other finite module in parent coordinates is unchanged by conditioning, and so is the real metric.

First fix rational coordinates for the typical hidden location in the parent, choosing an origin for the law. For any small error $`\rho>0`$ take a sufficiently large fixed cutoff $`M`$. Except with probability below $`\rho`$, the joint marginal on all finite places above $`M`$ is within $`\rho`$ in total variation of Haar probability on the full integral tail. This follows from absolute continuity by approximation in $`L^1`$ by functions with a constant integral tail. Use $`\rho<1/10`$. The modules above $`M`$ are then precisely the standard integral modules. The probability of $`p\le M`$ or of use by $`p`$ of the real and low places tends to zero, by finiteness of [their joint list](../prime-layers/choices.md#1-lists-fixed-throughout-the-process).

By [prime linearity](../prime-channels/README.md#1-result) the label mod $`p`$ agrees with a permutation of a nonzero linear form on the first digit of the $`p`$-coordinate, except with probability tending to zero over parent, prime and typical point. Indeed both the exceptional prime set of finite reciprocal weight in each parent and the further finite set at a typical point have vanishing harmonic probability. Count poles as failures. Use any such linear rule as a default on exceptions.

Compare the joint law of the tail and this label to Haar probability on the integral tail with the exact linear rule and permutation. The total variation error is at most the marginal error plus the failure probability for that parent and prime. Both labels are uniform on the $`p`$ residues, so the error is exactly the **average** conditional total variation error. Thus except for a proportion tending to zero, first in the prime limit and then as $`\rho\downarrow0`$, the conditional law at a uniform residue is within $`1/10`$ of Haar on the prescribed hyperplane coset times the other integral modules. The Fourier test gives all the asserted modules exactly, since Haar on a coset has Fourier modulus zero or one. The result for the fraction of labels follows by Markov's inequality. The low marginals are unchanged without error when there is no use.

In particular a strict majority succeeds with high probability. The distinguished residue zero succeeds with the same probability as a uniform one by first applying a uniform finite translation in $`K`$. This proves (1). In the rational basis of $`\Gamma`$, the new lattice in old units has index $`p`$ by completion, giving the claimed determinant. The real metric transforms by [the common dilation rule (2)](../real-hulls/modules.md#1-a-common-group-of-dilations), so that the same basis change applies to the compensated representatives. Applying the result in $`D_p X`$, which has the original law for each $`p`$, proves the reverse assertion. In particular the probability of failure of goodness at the place tends to zero.

All these limits hold also for prime probabilities dominated by a fixed constant times the harmonic law up to a cutoff tending to infinity. This includes the harmonic law on the prime interval in (2) and on its fixed constant enlargements, by Mertens' theorem for primes.
