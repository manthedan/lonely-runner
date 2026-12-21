# Independence of the lattice rotations across blocks

[Theorems](README.md) · [Predicted points](prediction.md)

The [hidden coordinates](../prime-hidden/coordinates.md#1-the-space-and-its-volume) give a compact rotation for each marked rational coset of a positive real class. We show that these rotations are independent between distinct blocks of [linked classes](../prime-ratios/coverage.md#1-the-classes-to-be-removed), within every typical joint real component. No covering hypothesis is needed.

## 1. The spaces of frequencies

Use the notation of [the rational map argument](../prime-ratios/maps.md). For a real class $`C`$ of positive rate, its drift direction space $`U_C`$ is a rational vector subspace of $`\mathbb R`$ of finite dimension $`r_C`$. The drift $`u_C\in (U_C)_{\mathbb R}`$ has rationally independent coordinates, and physical evaluation $`L_C:(U_C)_{\mathbb R}\to\mathbb R`$ has $`L_C(u_C)=1`$. Write

```math
A_C=\{\ell(u_C):\ell\in U_C^*\}\subset\mathbb R
```

for the image of the rational dual. This evaluation map on the rational dual is injective. The rotation on the lattice quotient for any coset in $`C`$ has exactly $`A_C`$ as its set of frequencies. Indeed modulo successively smaller $`n!K^{r_C}`$ in rational coordinates the quotients are $`\mathbb R^{r_C}/n!\mathbb Z^{r_C}`$, with direction $`u_C`$. These generate the full quotient, so all its characters are obtained.

Mark a finite ordered list of distinct positive real classes together with one positive-rate coset in each. As in [the marking argument](../prime-ratios/coverage.md#1-the-classes-to-be-removed) we sum over choices above fixed positive rate thresholds and normalize. There is a bijection of the choices under each residue projection, so the resulting law has all the projection symmetries. The physical spaces, their evaluations and their drifts are unchanged in the common rational identification.

In each marked class take the symmetric convex body $`K_{C,\infty}`$ of [the hidden law at infinity](../tight-erosion/windows.md#1-local-shapes) of the selected coset. It defines a norm on $`(U_C)_{\mathbb R}/\mathbb R u_C`$ with this unit ball. For almost every marked component, for all sufficiently large primes $`p`$, **all** of these bodies change to $`K_{C,\infty}/p`$ under projection to any residue modulo $`p`$. This is the [real norm scaling](../prime-ratios/maps.md#2-a-real-norm-that-contracts-under-projection) from finite-dimensional visibility, applied to the finitely many marked cosets. Common translations of hidden locations do not affect the bodies.

## 2. Two restrictions from scaling

Suppose $`W\subset A_C`$ is a rational subspace in this marking, given by a measurable rule which is unchanged in the projections. Almost surely

```math
W=0\quad\text{or}\quad W=A_C. \tag{14}
```

Pull $`W`$ back to the rational dual. If it is proper, its real span does not contain $`L_C`$. Indeed its common kernel in $`U_C`$ contains a nonzero rational vector, which physical evaluation cannot kill. Therefore the linear map

```math
\ell\longmapsto\ell-\ell(u_C)L_C
```

is injective on that real span. Its image consists of forms on the real quotient by the drift. Use the dual norm there to define

```math
Z=\sup_{\ell\ne 0}
  \frac{|\ell(u_C)|}
{\|\ell-\ell(u_C)L_C\|_{K_{C,\infty}^*}},
```

on the real span of the pullback when $`W`$ is proper and nonzero, and set $`Z=0`$ otherwise. This notation for the dual norm means the supremum over the given unit ball. Thus $`Z`$ is finite, strictly positive when $`W`$ is proper and nonzero, and intrinsic. All such quantities are measurable by choosing rational bases and testing on dense sets.

Under every sufficiently large prime projection $`Z`$ becomes $`p Z`$. But for each prime the new value has exactly the original distribution. Taking bounded continuous tests, or comparing tails at each fixed positive threshold, forces $`Z=0`$ almost surely. This proves (14).

Also, suppose a rational map $`M:U_C\to U_D`$ is prescribed in the marking by a projection-invariant rule. The norm in the real quotient for $`D`$ of

```math
M u_C+\mathbb R u_D
```

likewise multiplies by $`p`$. Thus $`M u_C`$ is a real multiple of $`u_D`$ almost surely. If $`M\ne0`$, the [rational map theorem](../prime-ratios/maps.md) now places $`C`$ and $`D`$ in the same block. One can set a prescribed space or map equal to zero on any invariant event where the rule is not used.


## 3. Relations between several spaces

In a finite list take a minimally dependent sublist of spaces $`A_C`$, meaning their sum is not direct but every proper sublist has direct sum. The relation space

```math
\mathcal R=\ker\left(\bigoplus_C A_C
  \longrightarrow\mathbb R,\quad
(v_C)\longmapsto\sum_C v_C\right)
```

projects injectively to each $`A_C`$, and the image is nonzero by minimality. The images are prescribed invariant subspaces in (14), so these projections are all isomorphisms. Thus in this sublist we have invariant rational isomorphisms between any two of the dual spaces, and by transposition between their primal spaces. By §2 every class of the sublist belongs to the same block. All tests here use countable rational linear combinations. We can test each sublist separately on its invariant event of minimal dependence.

Consequently the spaces

```math
A_{\mathcal B}=\sum_{C\in\mathcal B} A_C
```

for the different blocks $`\mathcal B`$ have direct sum. To check this on any finite relation, within each individual block discard redundant spaces until the remaining sum is direct. This is possible because in any minimally dependent sublist each relation projection is onto, so each single space is contained in the sum of the others. The union of the retained lists must be direct, since any minimal dependence would have to lie in a single block. Varying the finite list and exhausting the marking thresholds proves the assertion almost surely.

Finally take any finite list of marked cosets and their lattice translates in a common stationary extension as in [the construction for prediction](prediction.md#3-all-the-selected-locations-are-predicted). In a real ergodic component any product of their characters within a block is an eigenfunction with frequency in $`A_{\mathcal B}`$. The expectation of a product across blocks vanishes unless every block frequency is zero, by directness and stationarity. If all are zero, every block product is constant by ergodicity. Thus all such expectations factor. Fourier uniqueness on compact abelian groups gives independence of the tuples of lattice translates in distinct blocks, within the real component.

This is an assertion about phases. It leaves the distribution of the lattices across components unrestricted by this argument. It also leaves open the dependence of which candidate points are used, even after the phases are given.
