# Covariance when the auxiliary product changes

[Statement](README.md) · [Transfer](transfer.md) · [Iteration](iteration.md)

Keep [the notation of the transfer](transfer.md#1-target-tests), with a fixed bin width parameter $`0<\epsilon<1/2`$. For $`r\ge2`$ suppose the selected $`y`$ profiles in $`A`$ satisfy

```math
\sum_{q\in\mathcal P:\ h-T_0\le t(q)<h-T_0+1}
a_q(y)/q\le b,\qquad 0\le b\le 2. \tag{11}
```

We will prove

```math
\left|\sum_d\pi_d d I_{p,d}(A)\right|
  \ll_r (\epsilon+o(1))\mu+p^{-c_r}
  +C_{r,\epsilon}\sqrt{\mu}\,(b+p^{-c_r})^{(r-1)/2}. \tag{12}
```

For $`r=1`$ the last term may be replaced by $`o_\epsilon(1)`$ with no condition on the profiles.

## 1. One bin

For the bins $`D\le d<(1+\epsilon)D`$ use consecutive endpoints in ratio $`1+\epsilon`$, and let $`w_D=\sum_{\mathrm{bin}}\pi_d`$. Then

```math
\|S_B\|_2\ll B^2/p,\qquad B=p/D.
```

Indeed $`B\ge\sqrt p`$. Use the [second moment of the matched broad count](../phase-filter/transfer.md#2-a-second-moment), replacing $`v,w`$ there modulo $`p`$ by $`v'_p,x/p^{k_p}`$ in the congruences. To spell out the use of the thresholds, each first sparse count per column has mean $`O(B/p)`$ by the raw match. For two columns the distinct-center pairs have conditional mean $`O((B/p)^2)`$ given ordinary data. A common hit has mean $`O(B/p)`$ and needs the column digits $`\ell'/v'_p`$ to agree. The expected number of column pairs is $`O(B^2)`$, and those with agreeing digits have expectation $`O(B+B^2/p)`$. The latter follows from the [two-numerator formula](../pair-incidence/positions.md#2-the-two-numerators) at fixed levels for independent columns, and the same $`O(B)`$ proportional-column bound as in the cited argument. The second moment is thus

```math
O(B^4/p^2+B^2/p+B^3/p^2)=O(B^4/p^2).
```

For $`d,d'`$ in this bin let $`L_{d,d'}`$ be the covariance of $`G_d,G_{d'}`$. By the [affine covariance formula](../slope-colors/affine.md#1-statement) it is the nonnegative mean at shared centers. Cauchy–Schwarz and $`d/B\ll D/B`$ bound the absolute contribution of the bin to the sum of the main terms in (9) by

```math
O\left(\left[\sum_{d,d'\text{ in bin}}
  \pi_d\pi_{d'} L_{d,d'}\right]^{1/2}\right). \tag{13}
```

Here $`(D/B)(B^2/p)=1`$.

## 2. Using all but one prime

Let $`r\ge2`$. At a common center between $`d\,y/p`$ and $`d'\,y'/p`$ with retained numerators, consider a prime $`q\mid d'`$ not dividing $`d`$. The second numerator is a unit there, and $`\nu_q(y')\ge k_q`$. Hence the reduced denominator has valuation at least $`k_q+1`$. On the first side this requires $`\nu_q(y)>k_q`$. As there is at most one second hit per center, we have

```math
L_{d,d'}\ll\int_A
\prod_{\substack{q\mid d'\\q\nmid d}} a_q(y)\,d\mu_y(y).
```

Indeed we may use the full first numerator mean on the indicated labels. All conditions involve only finitely many primes for fixed $`p`$.

Fix $`d`$ and such a profile $`y`$. In forming $`d'`$ in the same bin, the reciprocal weight on each of its first $`r-1`$ primes is at most $`b+p^{-c_r}`$ before dividing by $`H_j`$. The extra term covers using the corresponding prime of $`d`$. For the last prime, with the earlier product $`u`$ fixed, use **all** primes lying in its given $`t`$-interval and in

```math
[D/u,(1+\epsilon)D/u).
```

If the intersection is nonempty, $`\log(D/u)\gg_r\log D`$, since all the prime logarithms are within a fixed ratio and large. The harmonic mass of the last choices is $`O_r(1/\log D)`$ by Chebyshev's upper estimate for primes. It follows that

```math
\sum_{d,d'\text{ in bin}}\pi_d\pi_{d'}L_{d,d'}
  \ll_r \frac{w_D}{\log D}
\mu (b+p^{-c_r})^{r-1}. \tag{14}
```

Over the occupied bins $`\sum_D1/\log D=O_{r,\epsilon}(1)`$ since $`\log D`$ is comparable to $`\log p`$ with constants depending on $`r`$. Thus $`\sum_D\sqrt{w_D/\log D}=O_{r,\epsilon}(1)`$. Apply (13), and use (7) of [Insertion](insert.md#3-a-mask-loss) in summing the errors in (9). This proves (12).

## 3. The one-prime estimate

For $`r=1`$ use the original [overlap estimate](../pair-sparse/dilations.md#2-batches-of-dilates). For distinct $`q,q'`$ in the bin,

```math
L_{q,q'}\ll D_q+D_{q'}+1/q+1/p.
```

In fact before restricting the labels in $`W(p)`$ by their $`q`$-tests, use the mask losses on the entire $`W(p)`$. These are bounded by $`D_q+O(1/p)`$ and $`D_{q'}+O(1/p)`$. To see this, the comparison of the reduced numerator mask with the original one at $`y`$ can only differ on $`p\mid n`$, also when testing at $`qn`$ or $`q'n`$. All retained competitors are compared as before, and a removed competitor has exponent at most $`k_p`$ at $`p`$. The two counts have their further restrictions from the start of [Transfer](transfer.md#1-target-tests), which can only reduce the common-center mean. On the diagonal use $`L_{q,q}\ll1`$.

Write $`u_D=\sum_{\mathrm{bin}}\pi_q D_q`$ and note $`\max_q\pi_q\ll p^{-c_1}`$. The sum under the square root of (13) is at most

```math
O(w_D u_D+w_D p^{-c_1}).
```

By Cauchy and (7), $`\sum_D\sqrt{w_D u_D}=o(1)`$. There are $`O_\epsilon(\log p)`$ bins, so the other square roots also sum to $`o_\epsilon(1)`$. This proves the stated version of (12).
