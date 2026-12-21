# Predicting one coefficient at its two incident pairs

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Consider $`a x+b y+c z=0`$ with positive speeds. We compare lists of possible values of $`c`$ offered at $`(x,z)`$ and at $`(y,z)`$. Above the square-root coefficient scale, if the first list is sufficiently short, the second must have the full coefficient exponent to capture significant weight. At the square-root scale two subpower lists are still impossible under the three opposite divisor estimates. These results apply in particular when the reduced speed height lies strictly between $`N`$ times the coefficient scale and $`N^2`$.

## 1. A bound using two lists

Use three lists with at most $`N`$ distinct positive integers in each, bounded by a fixed power of $`N`$. Each weighted record specifies one label $`x,y,z`$ from each list, a positive common divisor $`G`$, and integer coefficients. Write

```math
X=x/G,\quad Y=y/G,\quad Z=z/G,\qquad
a X+b Y+c Z=0. \tag{1}
```

Use $`\lesssim`$ for an upper bound up to a uniform $`N^{o(1)}`$ factor, and $`\gtrsim,\asymp_*`$ for the reverse and the two-sided comparison. Assume

```math
\begin{gathered}
0<\alpha\le1,\qquad 0\le\beta\le\alpha,\qquad \mu>0,\qquad H=N^\alpha,\\
|b|,|c|\asymp_* H,\qquad |a|\lesssim N^\beta,\qquad
\max(X,Z)\gtrsim N^\mu,\qquad
(X,cZ),(b,cZ)\lesssim1.
\end{gathered} \tag{2}
```

Parentheses around integers in (2) denote gcds. Use nonnegative weights, with weight $`\lesssim1/H`$ in total for identical records. Equivalently merge duplicates first. In particular this weight assumption holds given an opposite divisor estimate on $`b`$ at fixed $`x,z`$, taking the divisor $`|b|`$.

Offer finite lists of signed integers $`\mathcal U(x,z)`$ and $`\mathcal V(y,z)`$. Define

```math
U=\sum_{x,z}|\mathcal U(x,z)|,\qquad
V=\sum_{y,z}|\mathcal V(y,z)|,\qquad
\rho=\min(2\alpha-1,\mu-1-\beta).
```

**Theorem 1.** The total weight $`W`$ on which $`c\in\mathcal U(x,z)\cap\mathcal V(y,z)`$ satisfies

```math
W\lesssim V/H + U N^{-\rho/2}. \tag{3}
```

In particular take $`\alpha>1/2`$ and $`\mu>1+\beta`$. If $`\mathcal U(x,z)`$ has size $`\lesssim N^\sigma`$ with $`\sigma<\rho/2`$, then even allowing $`\lesssim N^{\alpha-\epsilon}`$ choices in $`\mathcal V(y,z)`$ for any fixed $`\epsilon>0`$ gives a power saving over $`N^2`$.

This works with essentially no control of the smaller of $`X,Z`$ and allows large common divisors of coefficients on different records. The proof [pairs records](paths.md) at fixed $`y,z,c,G`$. It uses the entire product $`c Z`$ as modulus, and when $`Z`$ is small relative to $`X`$ it narrows the real interval for a ratio of products of coefficients.

## 2. Consequences for weighted triples

Fix $`0<\alpha\le1`$. Take the [three-list assumptions of Own slope](../own-slope/README.md#1-the-statement). Thus the normals are primitive, $`G=(x,y,z)`$, all three coefficients have absolute size $`\asymp_* H`$, all three pair gcds are $`\lesssim G`$, and $`\max(X,Y,Z)\asymp_*N^\mu`$ with $`\mu>1+\alpha`$. We have the opposite divisor estimates

```math
\sum_{y,a,b,c:\ d\mid b} w\lesssim1/d \tag{4}
```

at every fixed $`x,z`$ for each integer $`d\ge1`$, and the two analogous estimates by permutation. Call a restriction large if its weight is $`\gtrsim N^2`$.

**Corollary 2.** For $`\alpha>1/2`$, on a large restriction where $`c`$ belongs to lists of size $`\lesssim N^\sigma`$ at $`x,z`$ with

```math
\sigma<\tfrac12\min(2\alpha-1,\mu-1-\alpha),
```

no lists of size $`\lesssim N^{\alpha-\epsilon}`$ at $`y,z`$ capture a further large restriction for fixed $`\epsilon>0`$. For $`\alpha\ge1/2`$ there is no large restriction on which $`c`$ is in subpower lists at both pairs. These statements allow any permutation of the three positions.

*Proof.* Suppose the indicated restrictions are large. The largest two speeds have the same exponent by (1), so $`\max(X,Z)\asymp_*N^\mu`$. We may impose $`(c,x),(b,z),(b,c)\lesssim1`$ while retaining a large restriction. For example at given $`x,y`$ the common divisors of $`c,x`$ exceeding $`N^\delta`$ for fixed $`\delta>0`$ cost at most $`\lesssim N^{-\delta}`$ by the cap on $`c`$ and the divisor bound. The other cases are the same, using $`(b,c)\mid x`$ by primitivity. Sum the bounds over pairs and decrease $`\delta`$ to zero sufficiently slowly. This gives (2) with $`\beta=\alpha`$, proving the assertion for $`\alpha>1/2`$ by (3).

Let $`\alpha=1/2`$, with both lists subpower. In [the local bound (8)](paths.md#3-the-weight-estimate) we have $`\rho=0`$. At each fixed $`z,c,G`$ use $`n_x,n_y`$ for the numbers of participating $`x,y`$ respectively. Their sums over $`z,c,G`$ are $`\lesssim N^2`$ by the list bounds, since $`G\mid z`$. The bound reads

```math
W_{z,c,G}\lesssim n_y/H + n_x\sqrt{n_y/N}.
```

For fixed $`\delta>0`$, the total from $`n_y<N^{1-\delta}`$ saves a power. Hence we may keep a large family on which $`n_y\gtrsim N`$. For each fixed $`z`$ the sum over $`c,G`$ of $`n_y`$ is $`\lesssim N`$, so $`c`$ now belongs to a subpower list depending on $`z`$ alone. This contradicts [the own-speed exclusion](../own-slope/README.md#1-the-statement). $`\square`$

In the subpower-list conclusion one can also include a fixed neighborhood below $`\alpha=1/2`$, for a fixed polynomial height bound and fixed positive margin in $`\mu-1-\alpha`$. Indeed if no such neighborhood works one can take a diagonal sequence with $`\alpha\to1/2`$ and $`\mu`$ convergent, a contradiction to the corollary at $`1/2`$.

## 3. Interfaces

Theorem 1 applies to the [anchored assumptions of Coefficient recovery](../coefficient-recovery/README.md#1-the-weighted-setting) with its $`\mu>2`$ relaxed to $`\mu>1+\alpha`$. To compare a prediction of its $`b`$, use its labels in order $`x,z,y`$ and coefficients in order $`a,c,b`$ for our theorem. Then $`(X,cZ)`$ and $`(b,cZ)`$ in our notation are subpower, and either our $`X`$ or our $`Z`$ has exponent $`\mu`$. Our weight hypothesis follows from the opposite cap on its $`c`$. At $`\mu>2`$ the cited result already forbids subpower lists for its $`b`$ using just the first incident pair, even given a divisor of the opposite coefficient of strictly smaller exponent.

For the [shorter records in the single-grid question](../critical-triples/README.md#1-statement), use their polynomial labels after the common division. At uniform limiting exponents $`\mu>1+\alpha`$ their hypotheses imply the three-list assumptions in §2. Indeed at each complementary pair the omitted gcd factor $`u_i`$ in its opposite divisor estimate satisfies $`u_i\lesssim1`$. To require $`d\mid a_i`$, sum the estimates with divisor $`d/(d,u_i)`$ over those possible $`u_i`$, giving (4) up to subpowers. The same argument works after further restrictions. Corollary 2 therefore applies independently of the construction using actual hits.

For actual hits the [divisor gap](../pairing/README.md#1-the-divisor-gap) and [switching argument](../switched/README.md#1-statement) give additional restrictions. In particular Switching excludes certain bounded lists at just one pair under more hypotheses on prime factors and sizes. Here we do not transfer a hit or its numerators to a different time, and (3) uses only the arithmetic assumptions above. The results leave open a short list at one pair with unrestricted choices at the other, and do not settle the general single-grid or Lonely Runner problems.

## 4. Checks

See [the finite calculations](checks.md) for the command, the identities tested and examples with a small third speed.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
