# The rank detected by low-degree marks

[Main results and proof index](README.md)

Use the law, the field $`\mathcal A`$ and the line events of [Theorem 2](README.md#2-line-events). Put $`s=d-1`$. For a line represented by a primitive integral vector $`c_i`$ in one frame, form the row

```math
R_i=(c_i^\alpha)_{|\alpha|=s}
```

of all its degree-$`s`$ monomials. Give each factor its own block of coordinates and use zeros elsewhere. This is the vector of the symmetric power in monomial coordinates. Neither the choice of sign nor a common change of frame basis in one factor affects the ranks.

**Theorem.** If a finite set of rows $`R_i`$ is independent over $`\mathbb Q`$, the corresponding events are conditionally independent given $`\mathcal A`$. For countably many lines, almost surely on the event

```math
\sum_i w_i<\infty,\qquad
\Pr\left(\bigcap_i A_i^c\,\middle|\,\mathcal A\right)=0,
```

there is a nonempty subfamily $`J`$ with

```math
\sum_{i\in J} w_i
\ \ge\ \dim_{\mathbb Q}\operatorname{span}
\{R_i:i\in J\}. \tag{1}
```

It can be taken in one factor by the direct sum convention. The assertions hold on the same extension as in Theorem 2. They allow choices of the family from $`\mathcal A`$.

Distinct lines have nonproportional rows, since $`s\ge1`$. Every at most $`d`$ rows are independent by the Vandermonde projection used in [the finite proof](limits.md#3-freezing-low-degree-polynomial-coefficients). Thus (1) gives the previous threshold and can force a larger sum when the geometry rules out low-rank subfamilies. This strengthening uses the fixed-arrangement input of [the arbitrary rank theorem](rank.md#2-one-finite-product).

## 1. Polynomial parameters

In the [finite coefficient sampling](limits.md#3-freezing-low-degree-polynomial-coefficients), instead of the $`d`$ chosen scalar polynomials use any finite list of integral homogeneous polynomials $`Q_l`$ of degree $`s`$, choosing them separately on each factor. Thus for an integral matrix $`B`$ with rows indexed by the monomials and columns indexed by $`l`$, we may prescribe

```math
(Q_l(c_i))_l=R_i B.
```

In each factor use as before a common random polynomial $`W`$ for all $`l`$, so the sampled directions commute. The distribution on a line at one entry of its cyclic table and the dispersion estimate at two entries are unchanged. If the rows for a family of $`k`$ lines are independent, choose $`B`$ with $`k`$ columns so their projections remain independent modulo all sufficiently large primes. The conditional table average over the $`k`$ parameters then factors exactly, since the $`k`$ row values run through the product. Passing to the limit as in [the proof for colors](colors.md#4-conditional-inequalities) gives the first assertion.

## 2. Fixing the margins

For the second assertion enumerate all lines and use empty events to fill the unassigned entries as in [the countable line proof](countable.md#1-the-obstruction). If the assertion fails on a set of positive probability, then on that set the conditional miss probability is zero and all the strict rank inequalities of [the rank theorem](rank.md#1-result) hold with the rows $`R_i`$ and the varying weights $`w_i`$. These conditions are measurable. In checking strict rank inequalities at finite ranks it suffices to check the sums of the weights in every positive finite-dimensional rational subspace of the space of finitely supported rational rows. There are only countably many such subspaces.

Choose an integer $`D_0\ge2`$ larger than the total weight and use [the margin argument](rank.md#3-uniform-margins-on-subspaces) pointwise with $`D_0`$ in place of the dimension there. We may fix $`D_0`$, $`t>1`$ and $`\delta>0`$ on a common event $`E\in\mathcal A`$ of probability $`a>0`$ so that (4) of that argument holds throughout $`E`$. Indeed the choice of $`t`$ has an open neighborhood still giving positive margins, so rational choices of the two real parameters suffice. In particular $`t\sum_i w_i\le D_0-20\delta`$ on $`E`$.

Set $`\epsilon=\delta/2^{D_0+3}`$. Choose an integer $`K`$ so that on $`E`$ outside a subset of probability at most $`a/2`$ the sum beyond $`K`$ is less than $`\delta/t`$. We may simultaneously require

```math
\int_E\sum_{i>K} w_i<a^2\epsilon/10000.
```

Restrict $`E`$ to that good part, and update $`a`$. Then this last inequality still holds with $`1000`$ in place of $`10000`$.

Choose $`B`$ with $`D_0`$ columns preserving truncated ranks up to $`D_0`$ among the first $`K`$ rows as in [the rank proof](rank.md#4-passing-to-the-tables). Use those forms and the sampling of §1. We will use as reference weights on the prefix the values $`t w_i`$ rounded **up** to a positive multiple of a fixed mesh at most $`\delta/K`$, rounding zero to the first positive multiple. Write $`y_i`$ for the result. This gives only finitely many possible lists.

For each such list occurring on $`E`$, the projected prefix satisfies strict rank inequalities with weights $`y_i`$ since the total rounding cost is at most $`\delta`$. For every sufficiently large prime, the sum of the $`y_i`$ on a proper subspace over $`\mathbb F_p`$ is within $`2\delta`$ of a scaled sum on a rational subspace of dimension less than $`D_0`$, by truncated rank preservation, rounding and the tail bound. Thus it remains separated from the positive integers by at least $`18\delta`$. The total weight is at most $`D_0-19\delta`$. These are uniform versions of exactly the margins used in [the cyclic-table argument for arbitrary ranks](rank.md#4-passing-to-the-tables). We choose the prime large enough that the fixed-product estimate there holds simultaneously for all the possible lists. Hence with

```math
D=(p^{D_0}-1)/(p-1),
```

the missed fraction is at least $`(\epsilon/D)^{D_0}/D_0!`$ provided there is no active constant row and the combined excess above the reference degrees is at most $`\epsilon q`$.

## 3. Sampling the events

Use [the fine and coarse stages](countable.md#2-keeping-a-fixed-prime-visible-on-early-lines) with $`\epsilon`$ in place of the margin parameter there. The $`D_0`$ polynomials $`Q_l`$ in §1 replace the $`d`$ Vandermonde polynomials, still homogeneous of degree $`s`$, so all coefficient degree calculations remain unchanged. Only surjectivity of each of the first $`K`$ forms modulo $`q`$ is needed for [the early dispersion bound](countable.md#3-dispersion-on-the-coarse-stage). This holds for all sufficiently large primes by rank preservation.

Fix the prime after choosing the coarse stage, meeting all the requirements of §2 and the dispersion bound. With $`b_i`$ the proportions selected in the row images as in [the countable argument](countable.md#4-uniformly-positive-avoidance), we obtain on a subset of $`E`$ of probability at least $`a/2`$ for each sufficiently large $`n`$,

```math
\sum_{i\le K}|b_i-w_i|\le\epsilon/2,\qquad
\sum_{K<i\le n} b_i\le\epsilon/2.
```

Indeed the same calculation gives expected error below $`a\epsilon/100`$ for the first sum, and on $`E`$ the conditional expectation of the tail exceeds $`a\epsilon/20`$ on a set of measure at most $`a/25`$. The conditional Markov cost on the complementary low-expectation event is at most $`a/10`$.

Thus constant rows are inactive and, since $`y_i\ge w_i`$, the required bound on combined excess holds. The lower bound of §2 contradicts convergence of $`\int_E\Gamma_n`$ to zero as in [the end of the countable proof](countable.md#4-uniformly-positive-avoidance). This proves (1).
