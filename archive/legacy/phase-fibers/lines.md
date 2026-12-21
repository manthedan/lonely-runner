# Incidence on one line

[Results](README.md) · [Local laws](local.md) · [Phase differences](lifts.md)

## 1. A test in a single phase

Count ordered pairs with a residual first point as in [Theorem 3](README.md#3-conditional-law-of-a-phase), retaining $`z`$ without additional phases. Use the chosen lift in the real ergodic component. At the first point, the phase $`x=\Phi`$ of $`C`$ has [representatives](../prime-layers/short.md#1-phase-and-lattice) in $`U_\mathbb R\times(U\otimes\mathbb A_f)`$. For each actual point of $`C`$ the phase has a representative whose finite part is exactly that point's finite hidden position, since shifting the real time origin has no effect there.

For each sufficiently large agreement $`p`$, let $`B_p`$ be the unique coset of $`p K_p(X_p)`$ carrying more than half the mass of $`\mu_p^p`$. This depends only on the component, the first label and the chosen hidden origins. Its existence follows from (7) in [the local lemma](local.md#1-uniformity-and-actual-marks). Ignore places without this coset or with (1) failing.

Use a fixed measurable representative $`x_f`$ in the product of the $`K_\ell(X)`$. Test whether for some $`v\in U`$,

```math
x_p+v\in B_p\quad\text{at infinitely many }p\mid a, \tag{11}
```

where $`x_p`$ denotes the $`p`$-component of $`x_f`$.
At fixed data the test is Borel and Haar-null for almost all data. Indeed under Haar use the usual fundamental box, so $`x_p`$ is uniform in $`K_p(X)`$. For any fixed $`v`$ the probability at one prime is at most $`1/p`$ by (1), and

```math
\sum_{p\mid a}1/p<\infty
```

almost surely by the displacement bound. Apply the first Borel–Cantelli lemma and take the countable union over $`v`$. The test does not depend on the representative.

If a point of $`C`$ belongs to the line through our pair, (11) holds at the actual phase. In fact the label of this point agrees with $`j`$ modulo infinitely many primes dividing $`a`$. This includes the case of the second point itself. Its finite hidden coordinate lies in $`B_p`$ at all sufficiently large such primes by the actual-point assertion of (7), since only the residue of the label matters. Its representative differs from the chosen one by a single element of the diagonal rational space.

Consequently the coordinate must be on its singular part. For cosets in distinct link blocks the [joint phase formula](../phase-graphs/README.md#1-result) precludes simultaneous success of (11) in both coordinates. Indeed each term of that formula has at least one of the two coordinates Haar. We may work in a joint lift, since the origins used in (11) can be taken in that same lift.
## 2. Two witnesses in one coset

For a single $`C`$ we need the stronger form of [the one-prime estimate](../phase-siegel/short.md#1-one-high-agreement). For each $`0<\kappa<1/r`$ and $`H=\log\log T\to\infty`$, on the singular part only

```math
o_{\Pr}(H)\text{ agreements }p\in[H^2,T]
\text{ satisfy }\lambda_1(p\Gamma(X_p))\le p^\kappa. \tag{12}
```

Here the norm is the source Euclidean norm. As shown in that proof, the list of offending primes is determined by $`\omega,j`$ and has reciprocal weight $`o_{\Pr}(H)`$ under ordinary component law times Haar label. Applying the [rare-prime test](../phase-spans/rarity.md#2-removing-a-small-reciprocal-sum) gives (12).

If two distinct points of $`C`$ were on this line, then by the [line theorem](../ratio-root/README.md#1-the-stationary-model) each agrees with both points of the pair at all but $`o(H)`$ of the $`(1+o(1))H`$ agreements through $`T`$. This also holds for a witness equal to the second point. Thus $`(1+o(1))H`$ agreements in $`[H^2,T]`$ are shared by all, since the agreements below $`H^2`$ have count $`o(H)`$.
Take the difference $`v\ne0`$ of the two rational corrections supplying the actual representatives. It is nonzero since the real times are distinct. Their membership in $`B_p`$ at all sufficiently large shared agreements gives $`v\in pK_p(X_p)`$. After multiplication by a fixed positive integer to put it in $`\Gamma(X)`$, (2) gives a nonzero vector in $`p\Gamma(X_p)`$ at all those agreements. Its fixed source norm is eventually less than $`p^\kappa`$. This contradicts (12) on any event of positive measure, since by §1 the event lies on the singular part. For instance one can take a subsequence with almost sure convergence of the normalized count in (12).

Exhaust the component cutoffs, ranks, point indices and bounded time windows. The conclusions hold simultaneously for all ordered pairs with residual first point, giving at most one link block and at most one actual point per coset. The [candidate argument](candidates.md) goes further without using the phase tests.
