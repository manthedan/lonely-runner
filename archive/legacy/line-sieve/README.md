# Primitive triples often lying on prescribed lines modulo rough integers

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

## 1. The result

Use a growing parameter $`P`$ and write $`\lesssim`$ for upper bounds up to $`P^{o(1)}`$, $`\asymp_*`$ for comparisons in both directions at this precision. The sets and exponents below may be taken along sequences. A rational projective point in the plane is represented by a primitive integer triple up to sign. Its height is the maximum absolute coordinate.

Fix $`C>0`$ and limiting exponents

```math
.6\le\eta\le1,\qquad m+\eta\ge2.
```

Let $`\mathcal X`$ consist of $`\asymp_*P^m`$ distinct rational projective points of height $`\le P^C`$. Let $`\mathcal P`$ consist of distinct squarefree integers $`p\asymp_*P`$, each prime or a product of two primes. Prescribe a line modulo each prime factor of $`p`$ for each $`p\in\mathcal P`$. Thus the same prime may carry different lines for different integers divisible by it. Say $`x`$ matches $`p`$ if the reduction of $`x`$ lies on every line prescribed for $`p`$.

**Theorem 1.** Suppose each $`x\in\mathcal X`$ matches at least $`P^\eta`$ integers in $`\mathcal P`$, up to subpowers. Put

```math
d=.755-\eta/2,\qquad b=m-d-.01.
```

All but $`o(|\mathcal X|)`$ points lie on rational lines each containing at least $`P^b`$ points of $`\mathcal X`$. The number of such lines is $`\lesssim P^{d+.01}`$ and the total number of memberships in them is at most $`(1+o(1))|\mathcal X|`$.

An ordinary rational line is reduced modulo a prime by using a primitive triple of integer coefficients. Call a match aligned if the point lies on a line as in Theorem 1 and that line reduces to the prescribed line at **some** prime factor. This conclusion is weaker than agreement at every prime factor.

**Corollary 2.** Under the same hypotheses, if each point matches $`\lesssim P^\eta`$ integers in $`\mathcal P`$, all but a vanishing fraction of matches are aligned.

Indeed matches on the exceptional points from Theorem 1 cost a vanishing fraction if the exceptional point estimate saves a fixed power, which our proof gives. On a line with $`n\ge P^b`$ points, a match failing alignment restricts the point to one direction at each prime factor of $`p`$, by intersection of two distinct lines. Two distinct points share $`\lesssim1`$ such matches by the divisor bound applied to a nonzero two by two minor, of size at most $`2P^{2C}`$. Cauchy–Schwarz then gives at most

```math
\lesssim P+n\sqrt P
```

unaligned matches on that line. This saves a fixed power against $`nP^\eta`$ since $`b+\eta\ge 2-d-.01>1`$.

## 2. Proof guide

* [Prime valuations](valuation.md) use a determinant of homogeneous monomials. For a fixed prime, rows in one residue line force a valuation quadratic in their number up to a dimension factor. Rows in one residue point force a valuation of order the number of rows to the power $`3/2`$.
* [Selecting the data](selection.md) handles repetition of prime factors across different moduli. Large multiplicity at a single prime lets us apply a prime argument locally. Otherwise, either the lines carry enough distinct rows or the rows lie in a controlled list of intersection points.

* [The curve estimate](curves.md) removes nonlinear factors of the resulting homogeneous polynomial. Its proof uses a real determinant of fixed size on pieces of a smooth arc. Small-degree nonlinear factors have only a bounded number of possible residues outside a short list of primes.
* [Completion of the proof](selection.md#4-lines) counts repeated memberships of rational points in the large lines.

All estimates are uniform over heights in the stated range. In particular the proof rules out an exceptional set with $`\asymp_*P^m`$ members along any subsequence. This gives a fixed power saving on the exceptional set, since otherwise its exponent would approach $`m`$ along a subsequence.

## 3. Checks

With Python 3.10 or later and assertions enabled, run

~~~sh
python3 -IB check.py
~~~

[The checks](check.py) exercise 192 homogeneous determinants with two groups at a prime, 2,160 line intersections, 108 line restrictions of a conic, 2,338 common residue tests at products of primes and 27 Sylvester determinants at fibers with prescribed multiplicities. They also verify the exponent margins at 116,886 parameter choices. These are finite checks of ingredients, with the general argument in the proofs above.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
