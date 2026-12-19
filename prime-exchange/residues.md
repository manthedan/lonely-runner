# Two assignments and observations at fixed levels

[Main results and proof index](README.md)

## 1. Extension of the comparison

Use uniform time modulo a fixed integer $`D\ge1`$ and the hypotheses of [Theorem 1](README.md#1-two-lists). Allow two different assignments in the ordered pair, each retaining at most one label per center on this period. Each decision at $`v`$ may use

```math
(n,v),\quad n/(n,v)\bmod D,
```

and in particular $`n\bmod D`$. The comparison (3) holds, using the two corresponding retained fractions over $`n\bmod Dv`$ in the second line. The two centers in the pair must still be different. One can take the first moment against the slow miss in either role, with equality up to $`o(1)`$.

Use $`t=Dx`$ with $`x`$ uniform modulo one, replacing all the labels by $`Dv`$ and $`Dh`$ on the unit circle. This preserves the pair height and (1) of Theorem 1. The [level pair estimate](../poisson-rows/levels.md#2-pair-means) gives the second line of (3), including on pairs of sublists with different assignments. The proof there only uses large reduced ratios in measure for this pair calculation. The same smoothing proof in [Exception §1](exception.md#1-a-projected-exceptional-function) applies. Indeed in the [smoothing argument](../scale-mass/README.md#4-averaging-inside-a-set-with-few-boundary-points) the off-center term uses exactly the same determinant partial sums, here with fixed levels as just cited. Enlarging the displacement range in proportion to the smoothed width increases the range of averaging, so the estimates uniform for length at least the original displacement range apply. The diagonal term uses the single assignment cap. This also proves the first-moment assertion against $`F_H`$, which on the truncated slow list has $`O_D(NB)`$ boundary points with the constant allowed to depend on the truncation.

For a bounded interval of scaled errors depending on the allowed marks, the same first-moment result follows by rounding both endpoints to a fixed mesh. Indeed the smoothing argument for a fixed signed interval has the same bounds for support and variation, and one may sum over the finitely many rounded tests. The mesh loss is bounded in raw expectation, as is the cost of truncating the slow list after Cauchy–Schwarz with the bounded second moment of a retained count. Uniform integrability of the product of the two retained counts follows from [the distinct-center theorem](../cluster-pairs/README.md#1-the-theorems) applied to each on the unit circle with the enclosing error box. This covers every use of uniform integrability and every array partition in Exception §2, taking the two roles separately.

## 2. The transport

Before the full block size cutoff further partition each block into residue classes modulo $`D`$. This loses negligible reciprocal weight as in [Exchange §2](exchange.md#2-choosing-the-schedule-from-d). All products $`Q`$ in one schedule now have a common unit residue $`\sigma\bmod D`$. For $`q\mid Q`$ the valuations in [Transport](transport.md) are unchanged by multiplying the labels by $`D`$. The terms from the shift $`j/M`$ add multiples of $`Dv`$ and $`Dw`$ locally at the primes of $`D`$. In particular at these primes the numerator after division by its local gcd is multiplied by $`Q`$ modulo the prescribed local power of $`D`$.

Outside $`Q`$ the original gcd is unchanged. In the regular cases of Transport §3, the lower label's gcd stays unchanged also at $`Q`$, and so does the other gcd in the equal type. In the strict type the higher label's gcd is multiplied by $`Q`$. Thus the second mark in §1 is multiplied by $`\sigma`$ in the unchanged cases and remains unchanged in the higher case.

Use these transformations in forming the two retention tests. For the lower label the test is independent of the product choice, and the array for the other label is still read at that label alone. Define arbitrary entries where a prescribed divisibility is impossible, and recover the source marks at regular target pairs by the inverse transformations, using $`\sigma^{-1}`$ as necessary. The array need only be correct at the entries corresponding to actual subblock choices outside the negligible exceptions of Transport §3. All conclusions of [the pair proof](pairs.md) now apply.

Disjoint sublists need not be used for the two roles. On the same label there are no simultaneous hits at distinct centers in the tested box for large $`N`$.
