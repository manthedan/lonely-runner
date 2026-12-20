# A rational pencil from prime fields

[Main result](README.md#1-the-result)

## 1. A finite-field observation

Write $`G`$ for the affine group over $`\mathbb F_p`$, viewed in the coefficient plane as $`(a,b)`$ corresponding to $`j\mapsto a j+b`$, $`a\ne0`$. Suppose $`\mu`$ is a nonnegative measure of mass at most one, with

```math
\sum_{g\in G}\mu(g)^2\lesssim 1/p,\qquad
\sum_{g\in G}\mu(g)|\langle\pi_p(g)f,f\rangle|\gtrsim1
```

for some mean-zero function $`f`$ of norm at most one. Here $`p`$ tends to infinity as a positive power of $`N`$. Then some affine line in the coefficient plane has $`\mu`$-mass $`\gtrsim1`$.

On mean-zero functions the representation satisfies

```math
\left\|\sum_g c_g\pi_p(g)\right\|_{\mathrm{HS}}^2
  \le p\sum_g |c_g|^2. \tag{3}
```

Indeed in the orthonormal basis of nonconstant additive characters the input frequency $`k`$ goes to $`k/a`$ with phase $`\exp(-2\pi i k' b /p)`$ where $`k'=k/a`$. The input and output indices determine $`a`$, so Parseval in $`b`$ gives (3).

By duality the sum of squared matrix coefficients in our hypothesis is at most $`p`$. A set with $`\mu(g)<\eta/p`$ contributes at most $`\sqrt\eta`$ by Cauchy–Schwarz. The set with $`\mu(g)>L/p`$ contributes $`\lesssim1/L`$ by the square bound. Choosing $`\eta\gtrsim1`$ sufficiently small and $`L\lesssim1`$ sufficiently large, then cutting off small coefficients, we have a set $`A`$ with $`|A|\asymp_*p`$, weights $`\asymp_*1/p`$, and coefficients of absolute value $`\gtrsim1`$.

Choose unit phases $`c_g`$ on $`A`$ so the sum in (3) has operator norm $`\gtrsim p`$. Multiplying by its adjoint on the right gives operator norm $`\gtrsim p^2`$. Hence (3) yields

```math
\sum_u r(u)^2\gtrsim p^3,\qquad
r(u)=\#\{(a,b)\in A^2:\ a b^{-1}=u\}.
```

Here and below products in $`G`$ are compositions. The rest of the argument is elementary. We include the graph and growth steps to specify all power losses.

## 2. Small products

Join two copies of $`A`$ on pairs whose differences $`a b^{-1}`$ have $`r(a b^{-1})\gtrsim p`$ with a uniform threshold. This graph has density $`\delta\gtrsim1`$ since $`r(u)\le|A|`$ and $`\sum r=|A|^2`$. Its set of differences $`\mathcal D`$ has size $`\lesssim p`$.

There is a neighborhood $`B`$ in the first copy of size at least $`\delta |A|/2`$ containing fewer than $`|B|^2/20`$ ordered pairs with common degree less than $`\delta^2 |A|/100`$. Indeed for a random vertex on the right, the expected number of these pairs in its neighborhood is at most $`\delta^2|A|^2/100`$, and the expected squared neighborhood size from neighborhoods of the required size is at least $`3\delta^2|A|^2/4`$. Discard from $`B`$ the vertices in more than $`|B|/4`$ such pairs as first component. Any two vertices left in $`B_0`$ are joined by $`\gtrsim p^3`$ four-step walks, by choosing the middle vertex in $`B`$ and then the common neighbors. The product of the alternating differences along the walk gives the difference of its endpoints. From the first vertex and the four differences we recover the whole walk. Thus

```math
|B_0 B_0^{-1}|\lesssim p
```

by counting inside $`\mathcal D^4`$, choosing one endpoint pair per difference.

The number of pairs of equal left differences on $`B_0`$ is $`\gtrsim p^3`$ by Cauchy–Schwarz. It equals the number of pairs of equal right differences, since $`a b^{-1}=c d^{-1}`$ is equivalent to $`c^{-1}a=d^{-1}b`$. Take the symmetric set $`S`$ of popular right differences $`s`$, with $`\gtrsim p`$ choices of $`b\in B_0`$ such that $`b s\in B_0`$, using a common threshold chosen to give $`|S|\asymp_*p`$. It contains the identity.

For each fixed $`k\ge1`$,

```math
|S^k|\lesssim p. \tag{4}
```

Choose one expression $`s_1\cdots s_k`$ for each product and fix $`b_0,b_{k+1}\in B_0`$. For every choice of $`b_i,b_i s_i\in B_0`$ represent the product between these endpoints by

```math
b_0s_1\cdots s_k b_{k+1}^{-1}
  =(b_0 b_1^{-1})(b_1 s_1 b_2^{-1})\cdots(b_k s_k b_{k+1}^{-1}).
```

All factors lie in $`B_0 B_0^{-1}`$ and the tuple recovers the product and then $`b_1,\ldots,b_k`$. Counting the $`\gtrsim p^k`$ choices in a space of size $`\lesssim p^{k+1}`$ proves (4).

## 3. Growth in the affine group

If $`S`$ has only $`\lesssim1`$ slopes it has $`\gtrsim p`$ points on one coefficient line. The same conclusion holds if its elements commute. Indeed a nontranslation has a unique fixed point, which every commuting transformation fixes. If $`S`$ has that many points on a line then so does $`B_0`$, since each $`s\in S`$ occurs in $`\gtrsim p`$ pairs $`b,b s`$ and left translation by fixed $`b`$ preserves lines. This proves the desired $`\mu`$-mass in either case.

In the remaining case, passing to a subsequence, the slope set $`B_1`$ has size at least $`p^\delta`$ for fixed $`\delta>0`$. It contains 1. A commutator in $`S^4`$ is a nontrivial translation by some $`c`$. Conjugating it by elements of $`S`$, multiplying the resulting translations and using inverses, we obtain translations by $`c z`$ for any expression $`z`$ of bounded length formed from $`B_1`$ by addition, subtraction and multiplication. For multiplication expand the expression first, then realize each monomial by conjugation with a product. The word length in $`S`$ is bounded in terms of the expression length.

Within a bounded number of such operations we obtain at least $`p/2`$ values of $`z`$. To see this, take a set $`B`$ obtained so far, initially $`B_1`$. If $`(B-B)/(B-B)`$ with nonzero denominator is a proper subset of the field, some $`q`$ in it has $`q+1`$ outside it by cyclicity. Then $`B+(q+1) B`$ has $`|B|^2`$ members. Multiply by the denominator of $`q`$ to express all members of the scaled set using boundedly many operations on $`B`$. If the ratio set is the full field, average the number of coincidences of $`b+q b'`$ over $`q`$. This gives at most $`|B|^2+|B|^4/p`$, so some sumset has size at least $`\min(p,|B|^2)/2`$. Clear its denominator in the same manner. Starting at $`p^\delta`$, a bounded number of iterations suffices. Multiplying the resulting translations by elements of $`S`$ of distinct slopes contradicts (4). This finishes the finite-field observation.

## 4. Varying the prime

**Lemma 2.** Let $`\sigma`$ be a positive measure of mass at most one on rational affine maps $`j\mapsto a j+b`$ with $`a\ne0`$, all heights polynomial in $`N`$ (numerator and denominator separately). Suppose each atom has mass $`\lesssim 1/D`$, where $`D`$ is as in [Theorem 1](README.md#1-the-result).

Suppose for $`\gtrsim D`$ primes $`p\asymp_*D`$, with mean-zero $`f_p`$ of norm at most one on $`\mathbb F_p`$,

```math
\int |\langle\pi_p(g) f_p,f_p\rangle|\,d\sigma(g)\gtrsim1, \tag{5}
```

omitting terms whose reductions are undefined or noninvertible. Then some rational line in the coefficient plane has mass $`\gtrsim1`$.

**Proof.** Otherwise along a subsequence all line masses save a power. The probability mass of collinear triples for $`\sigma`$ then saves a power too, by first exposing two maps and treating equal maps by the atom bound. Each distinct pair can reduce to equal maps for only $`O(1)`$ primes in this range. Likewise each noncollinear triple reduces to collinear coefficients for only $`O(1)`$ primes, by clearing the determinant. Thus over the indicated primes the mean sum of squared weights after reduction is $`\lesssim1/D`$ and the mean mass of collinear triples after reduction saves a power. Choose a prime with both bounds, allowing a fixed factor. This contradicts §1 since the cube of a line mass bounds the collinear mass from below.

When single slopes save a power, the resulting line has the form $`g(s)=t`$ for rational $`s,t`$ of polynomial height. Indeed two distinct maps on it determine $`s,t`$ by linear equations. We apply this conclusion to [loops in the multiplier graph](walks.md).
