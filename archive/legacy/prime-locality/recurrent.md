# A conditional pair law for recurring and nonrecurring points

[Results](README.md) · [Single mark theorem](relative.md)

## 1. Ordinary process

Use the [all-prime process](../prime-decoding/README.md#1-setting) on $`\mathbb R\times K`$, with extra marks in a standard Borel space $`E`$. Its first intensity is $`ds\,d\lambda\,\alpha(dx)`$ and its ordered distinct pair intensity is the product. The rate $`c=\alpha(E)`$ is finite and positive. For each prime $`p`$ retaining $`\lambda\equiv j\bmod p`$ and sending

```math
(s,\lambda,x)\longmapsto (s/p,(\lambda-j)/p,x)
```

preserves the law for each $`0\le j<p`$.

A real gap recurs if it is a nonzero atom of the displacement measure in a real ergodic component, per unit length of roots. Let $`Y`$ be the sublist of points with some recurring real gap and $`Z`$ the rest. In this chapter $`Y`$ denotes the actual selected points. Write $`\mathcal K`$ for the [real Kronecker factor](../prime-peaks/prediction.md#1-the-factor), including the real component itself.

**Conditional pair law.** We have as random measures

```math
\mathbb E[Y\otimes Z\mid\mathcal K]
  =\mathbb E[Y\mid\mathcal K]\otimes\mathbb E[Z\mid\mathcal K].
\tag{18}
```

This includes both positions and all marks. The second factor on the right is $`ds\,d\lambda\,\alpha_Z(dx)`$ for a component intensity measure $`\alpha_Z`$. Moreover the first factor has countable support in the position $`(s,\lambda)`$ locally, and after querying the presence and mark at any one of these positions the conditional intensity of $`Z`$ is still the same. The position to query can be chosen using the whole factor.

Here and below countable support means concentration on a countable set, which need not be closed. Full independence of the two processes is not asserted.


## 2. The extended process and its factor

Make a common independent Haar translation of the finite coordinates and extend to $`G=\mathbb R\times\mathbb A_f`$ by [the consistency construction](../prime-peaks/coefficients.md#1-the-finite-coordinates). In each region with finite coordinates in $`n^{-1}K`$ the process is distributed as the translated ordinary process divided by $`n`$ in both coordinates. The extension is stationary under $`G`$ and invariant under all positive rational dilations. The choices of $`Y,Z`$ agree on nested regions by the [bijection of real classes](../prime-peaks/prediction.md#2-the-remaining-points-have-constant-conditional-mean). Thus we can use these selections on the whole extension. They are covariant under both actions. For example for a finite translation use regions large enough to contain the translating element and use the time process in each such region, which does not change under that translation. For a dilation compare a region and its scaled image, using consistency on subcells.

On this full process take $`B`$ to be the conditional law of the whole configuration given its real Kronecker factor. This is a random element of a standard Borel space with the actions by pushforward. It generates that factor, since integrating any indicator on the factor recovers it, and is equivariant under each fixed transformation by [naturality of the projection](../prime-peaks/prediction.md#1-the-factor). We can use the canonical configuration space, including the selections as measurable functions. Naturality applies also to first moments of integrable variables by truncation from bounded ones.

The [prediction identities](../prime-peaks/prediction.md#3-all-the-selected-locations-are-predicted) therefore give

```math
\mathbb E[Z\mid B]=dg\,\alpha_Z(dx).
```

Indeed these identities apply in each region, with its component rate, and the measures agree on nested regions. The component rates including marks are invariant under all retained residues, giving the same $`\alpha_Z`$ in every region. This measure is invariant under translations and dilation also by equivariance and uniqueness in the displayed identity. The conditional law of $`Y`$ has first moment supported on countably many real times in each region by the same prediction identities. All assertions with marks can be checked on a countable determining family and extended by measure uniqueness.

Let $`\Theta`$ denote $`\mathbb E[Y\mid B]`$ on positions, ignoring the extra marks. The displacement measure of $`\mathbb E[\Theta\otimes\Theta]`$ per unit volume of roots is locally finite by Jensen and the local second moments. It is invariant by simultaneous rational dilations of the displacement. By [the real-zero observation](multiplier.md#1-a-criterion) it gives zero mass to displacements with zero real part other than the origin. Thus each time atom of $`\Theta`$ carries a single finite coordinate. This assertion follows first on compact sets by integrating the conditional product measure at equal times, then by exhaustion. Hence $`\Theta`$ is purely atomic on $`G`$, and each atom has mass at most one by simplicity.


## 3. Querying the atoms

For $`\delta>0`$ take as carrier the set of atoms of $`\Theta`$ of mass at least $`\delta`$. It is determined by $`B`$, with finite intensity since its counting measure is at most $`\delta^{-1}\Theta`$. Mark each carrier point by the actual presence or absence of a $`Y`$ point there, including its extra mark if present.

Apply the [single mark theorem](relative.md#1-conditional-intensity-theorem) to this carrier, with the actual $`Z`$ measure restricted to any fixed extra mark set $`A`$, and $`c_B=\alpha_Z(A)\le c`$. Its hypothesis (14) follows by ordinary real ergodic averaging in the indicated finite cell. Indeed the component mean there is already the stated one, and convergence in mean follows from the mean ergodic theorem on unit counts, which have finite second moments. Equivalently, use continuous real averages of unit counts, with endpoint errors bounded in expectation. Thus the presence and the mark at any one carrier point leave this mean unchanged even for a test on any fixed bounded window of $`Z`$.

The actual $`Y`$ points are all on the countable lists almost surely, by taking conditional expectation on the complement of their union as $`\delta`$ decreases. Evaluate a product test in (18) by summing over these atoms, using the single mark assertion for each term, first for nonnegative tests. This proves (18) on the extension.

Pass first to the ordinary process after the common Haar translation by naturality of the real Kronecker projection, applied to each linear count and each product of two counts on bounded sets. The products are integrable by the local second moments, so truncation suffices. This gives (18) on the translated law. To undo the translation, retain its random value as well in a stationary extension. Equation (18) lifts to that extension by the same argument. The translation value is in its Kronecker factor since it is constant under the time flow. We can thus undo it in the conditional measures. Apply naturality once more to the original process. Atomicity and the uniqueness of the finite coordinate at a time atom likewise transfer through these steps. In the original law, (18) now gives the single query assertion by testing the random measures at a prescribed atom, with its extra mark in any specified set, and taking the complement for absence.


## 4. A necessary covering inequality

Give the points closed intervals of length $`\ell(x)`$ centered at their times, with lengths in $`[a,b]`$ for $`0<a\le b<\infty`$. Suppose the line is covered almost surely. In a given component put

```math
z=\int\ell\,d\alpha_Z.
```

Given $`\mathcal K`$, list the candidate positions of $`Y`$ with possible coverage of zero. Let $`p_i`$ be the conditional probability that candidate $`i`$ is present and covers zero, and put $`w=\sum_i p_i`$. Then

```math
w\ \ge\ 1-z+z\sup_i p_i, \tag{19}
```

using zero for the supremum over an empty list. Indeed before any query we have $`w+z\ge1`$. On failure of query $`i`$ the expected number of residual hits is still $`z`$. If $`z<1`$ we therefore need

```math
w-p_i\ge(1-p_i)(1-z).
```

For $`z\ge1`$ this inequality already follows from $`w\ge p_i`$. This proves (19), including certain hits. In particular, on a component with $`z<1`$, whenever at most one $`Y`$ candidate can contribute, it must cover almost surely given the factor.

Another consequence of (18) is that the numbers of $`Y`$ and $`Z`$ hits at any two fixed times have zero conditional covariance given $`\mathcal K`$. The proof gives no conditional product identity involving two separate queries on the $`Y`$ side.
