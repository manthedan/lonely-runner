# The entropy estimate

[Results](README.md) · [An arbitrary modulus](modulus.md)

## 1. A finite observation

Fix the parameters of [the comparison](modulus.md), including a typical dictionary. Write $`Y_0`$ for any stationary selection contained in $`\{w_{k,t}>\xi\}`$ from [(2)](tiers.md#1-equivariance-and-coverage), and use independent disclosure of $`X`$. Choose a sufficiently large dyadic $`n_0`$. For each large modulus $`d`$ use the tests [(3)](modulus.md#1-scales-and-the-retained-products) at all dyadic levels $`n_0\le n\le n(d)`$ with $`u=1`$ except at the last level, where $`u=d`$.

Use a common record partition $`Q_d`$ in $`[0,1)`$ giving the number of disclosures and for each disclosed point in time order

```math
1_{\{\text{earlier tier}\}},\qquad
\lfloor n(d)\ell\rfloor,\qquad
\lambda\bmod\left(d\prod_{\substack{n_0\le n\le n(d)\\
n\ {\mathrm{dyadic}}}} M_n\right).
```

All length meshes are nested, so the finite word $`W_d`$ of translates of $`Q_d`$ through the entire range of [(4)](modulus.md#2-uniform-tests), including both endpoint tiles and the origin, gives every disclosed count in (5) before removals.

We have

```math
h(W_d)=h(Q_d)\le H(Q_d)\le O_c(1)+C_1\theta c\log d \tag{10}
```

for large $`d`$, with $`C_1`$ independent of $`\theta`$. The first equality uses that a finite number of fixed translations does not change the entropy rate, taking the limit at each fixed $`d`$ first. In the last inequality the count is treated by the geometric bound, and each disclosed point has log alphabet size at most $`C_1\log d`$ by $`\sum_n L_n\le2L_{n(d)}`$ and the dictionary bound.

## 2. Comparing completions

Draw a second completion independently given $`W_d`$. Both marginal laws are unchanged. Say comparison succeeds under the following conditions.

* At all scales involved, both realizations satisfy the simultaneous adjacent-scale uniqueness from [the exception argument](modulus.md#2-uniform-tests) and the bounds in (6) for the finite tests and tolerance giving (7).
* For every point $`x`$ in the first $`Y_0`$ in $`[0,1)`$, and at all scales used, $`x`$ is exceptional at its own candidate $`\lambda_x`$ and [(8)](modulus.md#3-success-after-the-extra-projection) holds.

The failure probability tends to zero in the order $`d\to\infty`$, then $`n_0\to\infty`$, meaning the upper limit in the first variable tends to zero. Indeed the simultaneous statements hold eventually almost surely separately in both marginals for the ordinary scales, while the extra success test is used only once with failure probability tending to zero. The comparison need not be coupled consistently across $`d`$.

On success, every undisclosed point $`x`$ in the specified first list has an exceptional point in the second process at the same candidate label at **each** of the scales used. If there were none at one of these scales, the disclosed counts would still agree after removals. Thus by (7) the second law would give positive empirical mass to $`(0,k-1)`$. But without a removal the counted points include all actual contributors in this cover at time $`s_x+m_S t`$, by the rounding estimate. A nonempty set of at most $`k-1`$ contributors without earlier tiers is impossible by the tier rule. This proves the claim.

By uniqueness it is the same point $`y`$ at every scale. Thus

```math
|s_y|\le B e^{2\epsilon L_{n_0}},\qquad
\lambda_y\equiv\lambda_x\bmod d. \tag{11}
```

The first bound comes from the initial scale and the second from the forced factor at the final scale. For a disclosed $`x`$ use the corresponding disclosure in $`[0,1)`$ of the second completion to obtain (11).

## 3. The rate

Let $`P_d^0`$ record the ordered real-unit list for $`Y_0`$ with labels modulo $`d`$. Then

```math
h(P_d^0)\le h(W_d)+H(P_d^0\mid W_d) \tag{12}
```

by the chain rule on finite words. In the conditional entropy on the right we may add the whole second completion to the conditioning by conditional independence.

Write $`M`$ for the first list size in $`[0,1)`$ and $`Z`$ for the number of points of the second process in the time range of (11). Their second moments are bounded independently of $`d`$ at fixed $`n_0`$ by the intensity bounds. Send the success bit and $`M`$ at bounded expected cost. On success each of the $`M`$ labels has at most $`Z`$ possibilities in order by (11), at expected cost at most $`\mathbb E[M\log(1+Z)]`$, bounded for fixed $`n_0`$. On failure record each label at log cost $`\log d`$. By Cauchy–Schwarz and §2,

```math
\lim_{n_0\to\infty}\limsup_{d\to\infty}
  \frac{H(P_d^0\mid W_d)}{\log d}=0.
```

Equations (10) and (12) give an upper limit of $`C_1\theta c`$ for $`h(P_d^0)/\log d`$. Let $`\theta\downarrow0`$.

Finally $`Y`$ is covered by countably many stationary selections as in §1 by [the Palm test](tiers.md#1-equivariance-and-coverage), using rational thresholds. Take disjoint differences. Recording any fixed finite number of these ordered lists together costs the sum of their rates at most, plus a bounded rate to interleave the lists, using the list index at each point. A remainder of intensity $`v`$ costs at most $`v\log d+O_c(1)`$ per time unit by coding its count and all its labels. Send $`v`$ to zero. Arbitrary sublists cost at most one extra bit per point, and fixed finite marks likewise cost a bounded rate. This proves [Theorem 2](README.md#2-results).
