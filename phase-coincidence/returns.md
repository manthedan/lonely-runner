# Returns in ordinary components

[Results](README.md) · [Exchange](exchange.md)

## 1. All regular primes

Suppress the coset index. We first record

```math
|\mathcal R_T(w)|/H\longrightarrow1 \tag{8}
```

in ordinary probability for any measurably chosen nonzero rational row. The convergence is simultaneous for all nonzero integral rows in any fixed norm bound, including in the Euclidean coordinates of [the mean count](../phase-siegel/README.md#1-the-lattices).

Here is a way to include every regular prime. Call the [prime array](../phase-lists/windows.md#1-the-array) $`I`$. It is contained in $`I_*=[H^2,T]\cap\{\text{primes}\}`$ and omits reciprocal sum $`o(1)`$ there. The [return theorem](../phase-returns/README.md#2-results) counts the regular returns within $`I`$. The same theorem counts all returns within $`I`$, including those at irregular primes, so the latter contribute only $`o_{\Pr}(H)`$. Norm bounds in the two conventions are equivalent up to constants depending on dimension by [the covariance comparison](../phase-siegel/counts.md#1-dual-rows).

More generally let $`F_p`$ be events of components in the [allowed field](../phase-returns/scaling.md#1-allowed-tests), possibly varying with $`T`$, with

```math
\sum_{p\le T}\Pr(F_p)/p=o(H).
```

Only $`o_{\Pr}(H)`$ regular returns at any row of bounded norm can occur with $`F_p`$. Indeed take the ball of that norm bound in Euclidean coordinates and impose also the overlap cut $`a_1>\delta`$ at a fixed $`\delta>0`$. The expected count of all such returns summed over the nonzero rows in the ball is bounded by

```math
C\,\mathbb E\left[
  1_{\{a_1>\delta\}}\Delta_\Lambda
\sum_{p\le T}\frac{1_{F_p}}p\right]
  =o(H). \tag{9}
```

Here $`\Delta_\Lambda`$ is the covolume in these coordinates. The bound follows by [the congruence identity](../phase-siegel/counts.md#1-dual-rows), since at a regular prime the return has residue fraction $`1/p`$. For the last estimate truncate the integrable factor $`1_{\{a_1>\delta\}}\Delta_\Lambda`$ and use $`\sum_{p\le T}1/p=O(H)`$. Send $`\delta`$ down to zero to remove the cut. Taking $`F_p=\{p\notin I\}`$ gives (8), since the primes below $`H^2`$ have reciprocal sum $`o(H)`$ and the invariant lists used to choose $`I`$ are allowed tests. Fixed nonzero rational rows chosen measurably are covered by clearing denominators and increasing the norm bound. The same simultaneous estimates imply (8) for choices using additional data, whenever the marginal on components is absolutely continuous with respect to ordinary law.

## 2. Fixed changes

Fix a positive rational $`c`$. Use the common rational identification at $`X,D_cX`$. For every fixed rational row chosen using the component, we have

```math
|\mathcal R_T(w;X)\mathbin\triangle\mathcal R_T(w;D_cX)|
  =o_{\Pr}(H). \tag{10}
```

The same holds for integral translations of the finite labels since these leave all the modules unchanged, also after enlargement.

To prove (10), let $`F_p`$ be the event that

```math
K_p(D_cX)\ne cK_p(X).
```

For almost every component this holds at only finitely many primes, since the two lattices are commensurable and the closures of their rational points are the local modules. Hence $`\Pr(F_p)\to0`$, and the same holds for this event tested at $`D_pX`$ by stationarity. All these events are allowed by the [finite-place comparison rule](../phase-returns/scaling.md#1-allowed-tests). Thus (9) removes these primes in (10) on the original side. It also removes them on the transformed side, now testing the inverse change. We may further remove primes irregular on either side. In fact

```math
\sum_{p\le T}\Pr(p\text{ irregular})/p=o(H)
```

by [the regularity estimate](../phase-returns/returns.md#1-regular-primes) and the reciprocal sum up to $`H^2`$. Irregularity of either configuration is again an allowed event.

At the remaining primes, regularity means that the return test is determined at the place $`p`$ alone. At all other places we have scalar equality of modules. The two pairs of modules at $`p`$ correspond by the same scalar $`c`$ in the original and transformed tests, and this is a unit at all but finitely many primes. We can clear the denominator of $`w`$ at both components by the same integer, changing at most a finite number of primes. This proves (10).

## 3. Counting in blocks

Use any fixed subdivision of the $`\log\log p`$ range $`[0,H]`$ by positive fractions of $`H`$, ignoring primes below $`H^2`$. The number of regular returns in each block is its length plus $`o_{\Pr}(H)`$, by (8) applied at the endpoints and (9) at the small primes. Within $`I_*`$ one may take just the primes retained in $`I`$ at the original cutoff $`T`$ by (9), and within that array one may count all returns by §1. On pair data in bounded windows these estimates hold simultaneously for all bounded integral rows by absolute continuity of the component marginal. All errors below for such a fixed subdivision may be bounded by deterministic $`o(H)`$ outside mass tending to zero.
