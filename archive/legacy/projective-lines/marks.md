# Mark differences and missed sets

[Statement and proof index](README.md) · [Construction](model.md)

## 1. Repetitions in one realization

At a fixed sample put $`B_x=h_{x,\infty}`$. Almost surely every realized difference $`B_y-B_x`$ for a distinct pair in the ordinary cell is realized infinitely many times in that cell. Indeed translate both lattice rows by the same integer row in the chosen basis with sufficiently small real second coordinate. There are infinitely many such rows, since the second column of $`g_\infty`$ has rationally independent entries almost surely. All finite entries of the translation are integral.

In contrast, none of these differences are atoms in [the translation component test](../repeated-marks/README.md#1-a-graph-from-mark-differences). For clarity, condition on the invariant field for translations by all of $`G`$. For each bounded displacement window measure mark differences by the expected count of pairs with first position in $`[0,1]\times K`$ and displacement in the window, in that component.

Almost surely the real second-coordinate difference $`\delta=B_y-B_x\ne0`$ fixes the entire lattice difference in the given realization by rational independence, even for rational rows. In particular it fixes $`c=s_{y,\infty}-s_{x,\infty}`$. We have

```math
y_\infty-x_\infty
  =\frac{c-\delta x_\infty}{B_y}.
```

Since $`1<B_y<2`$, for fixed $`\delta`$ and bounded displacement window the possible first real positions are bounded in that sample. In almost every translation component this holds simultaneously for all realized differences. If a value is an atom there, the stationary collection of first real positions for that fixed value and window is nonempty with positive probability. It is bounded whenever nonempty, impossible since its supremum on that event would have a translation-invariant probability distribution on the line. Taking a countable exhaustion of windows proves the claim.

The distinction persists with the whole mark $`h`$ in place of $`B`$. An atom of differences of the whole mark would give an atom in the real projection.


## 2. No covering with any finite mean on the given marks

Let $`D_h\subset G`$ be any jointly Borel family of sets with

```math
\int_W |D_h|\,d\alpha(h)<\infty.
```

We claim there is positive probability that no $`x+D_{h_x}`$ contains zero. This includes intervals of arbitrary lengths depending on the given marks, with the finite window $`K`$.

For **each** underlying lattice $`\Gamma`$, averaging over its translate gives the same first intensity by unfolding. Choose $`R>0`$ and a positive integer $`m`$ so the expected number covering zero from outside $`[-R,R]\times m^{-1}K`$ is less than $`1/4`$. The choice works for each lattice by the common first intensity and integrability.

Use the fundamental domain for the translate with real part uniform modulo $`\Lambda=\mathbb Z^2g_\infty`$ and independent finite part uniform on $`K^2`$. A retained point inside that box must have real row in

```math
[-2R,2R]\times[1,2].
```

Its finite row belongs to $`(m^{-1}K)^2`$ since all finite multipliers are units. Thus the rational row indexing the lattice vector is in $`m^{-1}\mathbb Z^2`$, by invertibility of $`g_f`$ over $`K`$. The real row belongs to the uniform translate of $`m^{-1}\Lambda`$ supplied by the same shift.

There is positive probability that $`\Lambda`$ has a nonzero dual vector $`(a,b)`$ with $`m(4R|a|+|b|)<1/4`$. This is a nonempty open condition, as seen on rectangular lattices. Pair the real rows with $`m(a,b)`$ modulo one. The value is common to the whole translated lattice and uniform on the circle, while the required rectangle projects to length less than $`1/4`$. For each such lattice the probability of any candidate inside the box is therefore less than $`1/4`$. Together with the exterior bound this gives conditional probability at least $`1/2`$ of no cover at zero, proving the claim.
