# LEM_VERTICAL_TILT

[LEM_VERTICAL_TILT](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_VERTICAL_TILT, THM_SOLENOID_REALIZATION].** Take a [Solenoid Realization](THM_SOLENOID_REALIZATION.md) table. Use the notation there, including the ordinary real and profinite frames, the independent coefficient $`z`$, and the array on a primitive direction $`v`$. Put

```math
F_b(x,J)=\int P_{(x,J,Z)}(B_{1,b}=1)\,d\nu(Z),
  \qquad \sigma_b=\int F_b(x,J)\,dx\,dJ.
```

Work on a fixed compact real frame patch with a chosen integral basis, with local Haar measure. Write the profinite frame rows as $`I,W`$, so $`J_v=Iv`$, $`W_v=Wv`$.

   Fix $`r\ge1`$. Prescribe at each prime $`p`$ a set of $`r_p`$ distinct projective directions $`v_{p,i}`$ modulo $`p`$. Allow any $`0\le r_p<p/2`$ with $`r_p\le r+\sqrt{\log\log(3p)}`$. At each prime retain the horizontal row $`I`$ unchanged and condition the vertical completion on

```math
p\nmid Wv_{p,i}\quad(1\le i\le r_p).
```

The conditional choices at the primes are independent. Call the resulting law the tilt. The expected number of raw radius-one hits with given denominator $`b`$ is

```math
O(\sigma_b) \tag{1}
```

under every such tilt, uniformly in $`b`$ and in the primes chosen, with constant depending only on $`r`$ and the patch. Empty tilts are allowed. The result concerns individual bit hits, counted before election. Infinite tilts need not be absolutely continuous.

2. **Step 2 [uses 1].** Sum over all nonzero integral columns $`u=\ell v`$ with $`\ell>0`$ and $`v`$ primitive, subject to $`X_u>0`$, $`|Y_u|<b`$. Given the ordinary data, the expected bit at $`(\ell,b)`$ along $`v`$ is $`F_b(X_u,J_u)`$ by multiplier consistency and Haar substitution. Its support requires $`(J_u,b)=1`$, hence $`(\ell,b)=1`$, so $`b\mid W_v`$ is equivalent to $`b\mid W_u`$. These marginal facts hold unchanged under the tilt as they involve no $`W`$.

   At $`p^a\Vert b`$ and $`p\nmid J_u`$, a completion differs from a fixed one by a Haar multiple of $`I`$. There is exactly one parameter modulo $`p^a`$ giving $`p^a\mid W_u`$. If tilted at $`p`$, we have deleted at most $`r_p`$ residue classes modulo $`p`$. The divisibility condition is now impossible if $`u`$ is parallel to any $`v_{p,i}`$ modulo $`p`$, since $`u`$ is nonzero modulo $`p`$. Therefore after conditioning on $`I`$ the vertical probability is at most

```math
\frac{w_b}b\,1_{\{u\ {\mathrm{admissible}}\}},\qquad
w_b=\prod_{p\in S_b}(1-r_p/p)^{-1}, \tag{2}
```

where $`S_b`$ comprises tilted primes dividing $`b`$ and admissibility excludes at each such prime the union of the indicated lines.

3. **Step 3 [uses 2, LEM_ADELIC_SIEVE].** The density of $`J_u`$ against profinite Haar at $`J`$ is

```math
\zeta(2)\ell 1_{\ell\mid J}\prod_{p\mid J/\ell}(1-1/p)
  =\zeta(2)\ell^2\,\Pr(G_J=\ell).
```

Indeed $`Iv`$ has the primitive-row marginal, giving the first formula by local counting. Here $`G_J=\gcd(J,z_0)`$ for independent Haar $`z_0\in\widehat{\mathbb Z}`$ in the sense of [Adelic Sieve](LEM_ADELIC_SIEVE.md). The random integer is finite for almost every $`J`$, since two independent Haar elements have expected number of common prime divisors $`\sum_p p^{-2}`$ and finite valuations at all primes almost surely. The second formula follows by taking the required valuations of $`z_0`$.

4. **Step 4 [uses 2,3].** For $`(x,y)=(X_u,Y_u)`$, put $`S=C\sqrt{x^2+y^2}`$, with $`C`$ a large fixed patch constant. The real pushforward density is $`\ll S^{-2}`$, supported where $`|u|\le S\ll |u|`$. Indeed for unit directions one may rotate on the right in the frame group, staying in a fixed compact set. The first column there has bounded density by smooth submersion and compactness. Real scaling by $`|u|`$ proves the estimate.

   Write $`C_b(H)`$ for the number of admissible integer vectors in $`[-H,H]^2`$. For $`(J,b)=1`$ the multiplier $`\ell\mid J`$ is coprime to $`b`$, so admissibility of $`u`$ is exactly that of $`v`$. By the preceding densities and (2), to prove (1) it suffices to bound, uniformly at each $`x`$ and almost every such $`J`$,

```math
\frac1b\int_{-b}^b
\mathbb E\left[1_{G_J\le S}w_b\frac{C_b(S/G_J)}{(S/G_J)^2}\right]\,dy
  \ll_r 1. \tag{3}
```

5. **Step 5 [uses 4]. Short sieve.** For large $`b`$ put $`t=\log\log b`$. We claim

```math
w_b\le\exp(O_r((\log t)^{3/2})),\qquad
w_b C_b(H)\ll_r H^2\qquad(H\ge\exp(t^2)).
```

Primes above $`\log b`$ cost $`O_r(1)`$ in $`\log w_b`$ by $`r_p\ll_r\sqrt{t}`$ for $`p\mid b`$ and the bound $`\log b/t`$ on their number, so we can omit them. For smaller primes $`r_p=O_r(\sqrt{\log t})`$, and the sum of prime reciprocals up to $`\log b`$ is $`O(\log t)`$ by [Retained Pairs Step 10](THM_RETAINED_PAIRS.md). This proves the first bound.

   At each remaining prime the forbidden proportion is $`\delta_p=r_p/p-(r_p-1)/p^2`$ by the $`r_p`$ distinct lines. Since $`\sum_p r_p/p^2<\infty`$, we have $`\prod_p(1-\delta_p)\ll_r1/w_b`$. Use upper Bonferroni through $`2\lceil\sqrt t\rceil`$ factors. The sum of the $`\delta_p`$ is $`O_r((\log t)^{3/2})`$. Therefore the tail of the expansion of the main term after division by the square's point count is bounded by

```math
\sum_{j>2\lceil\sqrt t\rceil}\frac{(O_r((\log t)^{3/2}))^j}{j!}
  =o_r(1/w_b).
```

   Each retained modulus $`d`$ is at most $`\exp(O(t^{3/2}))`$. CRT and counting full $`d`$ by $`d`$ blocks give the indicated product of forbidden proportions with normalized error $`O(d/H)`$ per term. There are at most $`\exp(O(t^{3/2}))`$ such moduli, completing the proof.

6. **Step 6 [uses 3–5].** In (3) the trivial estimate for $`C_b(H)/H^2`$ at $`H\ge1`$ is nine, enough for bounded $`b`$, or on $`S<\sqrt b`$ by the length $`O(\sqrt b)`$ of this range in $`y`$. At $`S\ge\sqrt b`$ the remaining range is bounded by Step 5 except when

```math
S\exp(-t^2)<G_J\le S.
```

Its probability is $`O((t^2+1)/\log b)`$ by summing [Adelic Sieve Step 2](LEM_ADELIC_SIEVE.md) on dyadic intervals, with truncation for the profinite version. Thus even multiplied by the full $`w_b`$ it is $`o_r(1)`$. This proves (3) and the lemma.
