# Integral points on polynomial curves

[Main results and proof index](README.md)

## 1. A cover by integer polynomials

Assume (F). Let $`W\subseteq\mathbb P^n_{\mathbb C}`$ have dimension at most two, with defining equations of degrees at most $`D`$, and write $`V=W\cap\{X_0\ne0\}\subseteq\mathbb A^n_{\mathbb C}`$. Suppose each irreducible surface component $`Z`$ meeting $`V`$ has a smooth projective birational model $`f:X\to Z`$ with

```math
\pi_1^{\mathrm{ét}}(f^{-1}(V))\text{ infinite}. \tag{1}
```

There is no extra hypothesis for curves. Condition (1) follows in particular if the smooth projective model has infinite étale fundamental group, since connected finite étale covers stay connected on a dense open.

**Corollary.** For fixed $`\epsilon>0`$, all but $`O_{n,D,\epsilon}(H^\epsilon)`$ points of $`V\cap[-H,H]^n\cap\mathbb Z^n`$ lie on the images of $`O_{n,D,\epsilon}(H^\epsilon)`$ maps

```math
t\longmapsto (P_1(t),\ldots,P_n(t)),\qquad
P_i\in\mathbb Z[t], \tag{2}
```

of positive degree at most $`C=C(n,D,\epsilon)`$. Each map is birational onto its image in $`V`$. All coefficients have absolute value at most $`H^C`$, and for every covered point we can take an integer parameter $`|t|\le H^C`$, for $`H\ge2`$. In particular each map produces integral points in $`V`$ at every integer parameter.

More generally take $`S`$ an arbitrary set of primes with $`|S|\le C_0\log H`$. The same conclusion holds with $`\mathbb Z`$ replaced everywhere by $`\mathbb Z[S^{-1}]`$, the input points measured by $`H([1:x_1:\cdots:x_n])\le H`$, and all coefficient and parameter bounds measured by rational height. The constants may depend on $`C_0`$. The [larger-range version](primes.md#2-cardinality-alone) also allows $`|S|\le(\log H)^{1+o(1)}`$ along a sequence.

## 2. Only one place at infinity

Apply the [integral covering theorem](README.md#1-main-theorem) with $`G=X_0`$ and exponent $`\epsilon/2`$, allowing the prime sets by [the prime estimate](primes.md). Indeed at a primitive rational representative the allowed denominator primes are exactly the prime divisors of its first coordinate.

No positive-dimensional piece can be a surface. Otherwise it would equal one of the surface components in (1). The birational map from its covering model to the model in (1) is defined at all codimension-one points by properness, and it commutes with the maps to $`Z`$ on its domain by separatedness. It thus maps the open part of this domain into $`f^{-1}(V)`$. Pull back connected finite étale covers of unbounded degree there. The pullbacks are generically integral since the map is birational. Normalizing the open part of the covering model in the resulting fields and applying [purity](https://stacks.math.columbia.edu/tag/0BMB) gives connected finite étale covers of unbounded degree on that open part. This contradicts the theorem.

Ignore the point pieces at the stated cost. Each remaining piece is a curve. Its smooth projective model has finite geometric étale fundamental group, by restricting covers to the dense open as above. It has genus zero and is isomorphic to the projective line over $`\mathbb Q`$, as in [the projective surface proof](../uniform-covers/surfaces.md#2-reduction-to-genus-zero). The preimage of $`X_0=0`$ is nonempty, because the hyperplane bundle pulls back to positive degree. If two distinct geometric points were removed, take complex coordinates putting them at $`0,\infty`$. The covers $`z\mapsto z^m`$ of the multiplicative group restrict to connected finite étale covers of the open part of orders $`m`$ for all $`m`$. This too is impossible.

After dropping pieces with fewer than $`\max(3,k^2+1)`$ assigned labels for each degree $`k`$, use [the parametrization bound](../uniform-covers/surfaces.md#3-controlling-the-parametrization). The covering model was an isomorphism at the assigned points as required there. This gives forms $`F_0,\ldots,F_n`$ of degree $`k`$ and parameters of polynomial height. The single geometric root of $`F_0`$ is rational and of polynomial height by the rational root bound. An invertible integral two-by-two matrix of polynomial height, with nonzero determinant, sends $`(1:0)`$ to that root. Precompose the forms with this linear substitution. Now $`F_0(s,t)=c t^k`$ with $`c\ne0`$. Thus the affine parametrization is by rational polynomials of degree at most $`k`$ with coefficients of polynomial height. Every assigned parameter is finite and of polynomial height by the inverse linear substitution.

The geometric images needed so far number $`O_{n,D,\epsilon}(1)`$ if no surface component is uniruled, by [the bounded family argument](../uniform-covers/surfaces.md#4-when-the-surface-is-not-uniruled). The next step may require several polynomial maps onto the same curve.

## 3. Making the parameter integral

Use one nonconstant coordinate $`Q(t)/D_0`$, where $`Q\in\mathbb Z[t]`$ has leading coefficient $`a\ne0`$ and $`D_0\ge1`$. These data have polynomial size. For a parameter producing an $`S`$-integral point the equation $`Q(t)-D_0x_i=0`$ shows $`u=at\in\mathbb Z[S^{-1}]`$ by the rational root bound at every prime outside $`S`$. This follows also by substituting $`u/a`$ and multiplying by $`a^{\deg Q-1}`$ to obtain a monic equation.

After this substitution, put the coordinate polynomials over a common denominator $`D_1`$ of polynomial size. Write them as $`R_i(u)/D_1`$ with $`R_i\in\mathbb Z[u]`$. Let $`d`$ be the largest divisor of $`D_1`$ prime to every prime of $`S`$. For all the assigned parameters

```math
R_i(u)\equiv0\pmod d\quad(1\le i\le n)
```

in $`\mathbb Z[S^{-1}]`$.

**Progression lemma.** If all $`\deg R_i\le k`$ with $`k\ge1`$, the simultaneous solutions modulo $`d`$ can be covered by at most $`k^{\omega(d)}`$ residue classes $`u\equiv r\bmod M`$ with $`M\mid d`$, $`0\le r<M`$, such that **every coefficient** of every $`R_i(r+MT)`$ is divisible by $`d`$. Here $`\omega(d)`$ counts distinct prime divisors.

Fix $`p^e\Vert d`$. Remove any common power of $`p`$ dividing all coefficients, reducing the modulus by the same power. If no condition remains use the whole class. Otherwise at least one polynomial has nonzero reduction modulo $`p`$. Choose one such reduction of degree $`q\le k`$. If it is constant there is no solution. We show by induction on the remaining positive exponent that at most $`q`$ classes are needed.

Every possible residue $`c`$ modulo $`p`$ is a root of the chosen reduction. Let $`j_c`$ be its multiplicity. Substitute $`c+pT`$ in every polynomial and let $`h`$ be the minimum valuation of all new coefficients. A common root gives $`h\ge1`$. The coefficient at $`T^{j_c}`$ in the chosen polynomial has valuation exactly $`j_c`$, by first translating by $`c`$ and then scaling by $`p`$. Hence $`h\le j_c`$. If $`h`$ already reaches the remaining exponent, keep this one class. Otherwise divide by $`p^h`$ and continue at the reduced exponent. Every nonzero reduction at the next step has degree at most $`h`$, since before division the coefficient at $`T^i`$ was a multiple of $`p^i`$. The induction bound for this branch is therefore at most $`j_c`$. Summing over $`c`$ gives at most $`q`$ classes. The substitutions record the stronger coefficient divisibility at each terminal class.

Combine the local classes by the Chinese remainder theorem. The global substitution is an integral affine substitution into every local one, so the coefficient divisibilities hold simultaneously. The case $`d=1`$ uses $`M=1,r=0`$. This proves the lemma.

For each resulting class substitute $`u=r+MT`$ in the parametrization. Its coefficients now lie in $`\mathbb Z[S^{-1}]`$, and the matching assigned parameters have $`T\in\mathbb Z[S^{-1}]`$. All heights remain polynomial. The count of maps per curve is $`H^{o(1)}`$ since $`d\le H^{O(1)}`$, $`k`$ is bounded and $`\omega(d)!\le d`$. This fits the remaining $`\epsilon/2`$ in the exponent and proves the corollary.

## 4. What the count detects

For a fixed affine curve over a number field, [Alvanos, Bilu and Poulakis, Theorem 1.1](https://arxiv.org/pdf/0907.2097#page=2) characterize infinitude of $`S`$-integral points. In genus zero this includes certain cases with two places at infinity. Our conditional bound permits infinitely many points in such cases. It bounds their growth in height by $`O(H^\epsilon)`$ uniformly for bounded defining degrees and the prime sets in Section 1.

For a fixed $`V`$ as in Section 1, failure of $`O_\epsilon(H^\epsilon)`$ for some $`\epsilon>0`$ for ordinary integral points is equivalent under (F) to the existence in $`V`$ of the image of a nonconstant tuple in $`\mathbb Z[t]^n`$. One implication follows from the cover. Conversely a fixed tuple of degree $`k`$ gives $`\gg H^{1/k}`$ distinct integral points in the box by evaluating at integers up to a suitable constant times $`H^{1/k}`$ and bounding each fiber by $`k`$.
