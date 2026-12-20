# A short vector with zero first coordinate

[Main results and proof index](README.md)

## 1. Statement

Use uniform factors $`P^{o(1)}`$ as $`P\to\infty`$. Let $`\mathcal B`$ be a centered parallelepiped in $`\mathbb R^3`$, of volume $`\lesssim P^g`$. Write $`A`$ for a primitive integral linear form with $`|A|\lesssim P^2`$ throughout $`\mathcal B`$. Take a set of $`\gtrsim P^g`$ primitive integral points in the body with nonzero $`A`$, of which at most one thousandth are in any one real linear plane. Suppose $`A`$ at each point is divisible by at least one of $`\lesssim P^\lambda`$ specified primes $`\asymp_*P`$.

**Lemma 3.** If $`0\le\lambda<\min(1,g)`$, then there is a nonzero integral vector $`v`$ with

```math
A(v)=0,\qquad
\|v\|_{\mathcal B}\lesssim P^{-(g-\lambda)}, \tag{5}
```

using the norm with unit ball $`\mathcal B`$.

## 2. Sections by the primes

Suppose not. Pass to a subsequence where (5) fails even allowing a fixed small positive exponent loss. Write $`P^{-d_i+o(1)}`$ for the successive minima of the integers in the norm above. These exponents have subsequential limits with

```math
d_1\ge d_2\ge d_3\ge0,\qquad d_1+d_2+d_3=g.
```

Indeed the actual points span, so the minima are at most one. Triangulation gives the lower volume bound $`\gtrsim P^g`$, and we use Minkowski's second theorem.

We use also the elementary bound

```math
\#\big(\mathbb Z^3\cap P^{-c+o(1)}\mathcal B\big)
  \lesssim P^{\sum_i(d_i-c)_+}. \tag{6}
```

For instance, restrict to the span of these lattice points. If the dimension is $`j>0`$, the first $`j`$ minima there are the original first $`j`$ minima. Triangulate the convex hull in this section with all points as vertices, and use Minkowski's second theorem for section volume divided by its lattice determinant. The case $`j=0`$ is immediate. We will use this count for other lattices as well.

For each prime $`p`$ use the sublattice $`p\mid A`$, of index $`p`$ by primitivity.

If its points in $`\mathcal B`$ span, there are $`\lesssim P^{g-1}`$ by triangulation. All such primes together account for a negligible number of actual points. Those whose points span dimension at most one also contribute negligibly since the actual points are primitive and $`g>\lambda`$.

We may moreover discard all the points from at most three specified primes whose sections have rank two. They account for at most three thousandths of the points. Make the following choice of primes for this discard. If $`d_2=0`$, take an integral vector attaining the first minimum and, if $`A`$ is nonzero there, discard the primes dividing that value. There are at most three by the size bound. Otherwise no such discard is needed. Also if $`d_2>d_3`$, discard the actual points in the span of any fixed first and second minimum vectors of the original lattice. These cost at most one thousandth more.

The remaining primes with rank two sections must account for $`\gtrsim P^g`$ actual points. Select common dyadic scales $`P^{-a+o(1)},P^{-b+o(1)}`$ for the first two minima of these sublattices, retaining this lower bound and taking limits. By (6) on their two-dimensional sections there are at most $`\lesssim P^{a+b}`$ points per prime. Hence there are at least $`\gtrsim P^{g-a-b}`$ primes in use, and

```math
d_1\ge a\ge b\ge0,\qquad d_2\ge b,\qquad
a+b\ge g-\lambda>0. \tag{7}
```

If $`b>0`$, we must have $`d_3\ge b`$. Otherwise all the selected sections lie in the same plane. Indeed all their small independent vectors together span at most two dimensions since the third minimum is larger by a power. That plane contains every actual point in these rank two sections. But then $`d_2>d_3`$ and the plane was discarded before the dyadic selection, since it is also spanned by the original first and second minimum vectors.

With $`b>0`$ and $`d_3\ge b`$, each selected prime has $`\gtrsim P^{a-b}`$ nonzero vectors of norm $`\lesssim P^{-b}`$ with $`A`$ nonzero and divisible by the prime. To see this, take independent vectors attaining its two minima. If the first has nonzero $`A`$, use multiples up to the ratio of the minima. Otherwise add these multiples, starting at zero, to the second vector. Its $`A`$ must be nonzero since there is an actual point in the section. Each vector is counted for boundedly many primes, by divisibility and $`|A|\lesssim P^2`$. Now (6) gives

```math
P^{g-a-b}P^{a-b}\lesssim P^{g-3b},
```

a contradiction.

Thus $`b=0`$, $`a\ge g-\lambda>0`$. If $`d_2>0`$, (6) gives a power saving against $`P^{g-a}`$ for the number of vectors of norm $`\lesssim P^{-a}`$. Consequently at least one prime has a first minimum vector with $`A`$ zero. If $`d_2=0`$, all the first minimum vectors under consideration lie on the line of the original first minimum vector. They are primitive in their prime sublattices. If $`A`$ does not vanish on the line, each is a multiple by at least $`p`$ of the primitive vector on the line by our initial discard. This implies $`a\le d_1-1=g-1`$, contradicting (7) since $`\lambda<1`$. Hence in either case (5) holds, completing the proof.
