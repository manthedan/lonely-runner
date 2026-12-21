# Application to the Fourier residual

[Main theorem](README.md#1-the-characterization)

## 1. Large residuals

Use the scales and sets of Theorem 1. Let $`|c_{i,v}|\lesssim1`$ be complex coefficients and let $`\psi_i`$ be smooth functions with common compact support away from zero and bounded derivatives of each fixed order. Write

```math
G_i(t)=\frac1N\sum_{v\in V_i}c_{i,v}
\sum_{m\in\mathbb Z}\psi_i(m/M_i)\exp(2\pi i m v t).
```

For fixed $`0<\eta<\epsilon/4`$, on each of the disjoint arcs

```math
t=a/q+u/(Y_i M_i)\bmod1,\qquad
(a,q)=1,\quad q\le h_i M_i H^\eta,\quad |u|\le H^\eta
```

let $`Z_i`$ be the part of $`G_i`$ on labels divisible by $`q`$. Elsewhere take $`Z_i=0`$. Write $`R_i=G_i-Z_i`$.

**Corollary 3.** Suppose

```math
\Pr\{ |R_i(t)|\gtrsim A_i\text{ for all }i\}
\gtrsim\sigma. \tag{18}
```

Then (2) and the common progression assertion of Theorem 1 hold.

**Proof.** We give details of the transfer as in [Double Angles](../double-angles/transfer.md#2-the-residual-bound). By Poisson summation the inner sum for a label has magnitude $`\ll_j M_i(1+M_i\|v t\|)^{-j}`$ for each fixed $`j`$. Choose a sufficiently large subpower factor $`B\ge1`$, uniform over all the roles, so that labels failing $`\|v t\|\le B/M_i`$ contribute $`o(1)`$ in total. One can first take $`B=H^\beta`$ at each fixed $`\beta>0`$, choosing $`j`$ large depending on $`\beta`$, then let $`\beta`$ decrease sufficiently slowly.

Thus in each role the retained labels give $`\gtrsim N/L_i`$ hits at this enlarged radius. No center carries half these hits. Indeed, its reduced denominator would satisfy $`q\lesssim h_i L_i`$ by counting multiples, and its distance from $`t`$ would be at most $`2B/(Y_i M_i)`$. This would be a subtraction arc removing every such label. Restoring removed labels can only increase the count after deleting one most populated center.

Apply Theorem 1 with $`M_i/B,A_i/B`$ and lower exponent $`\epsilon/2`$. The values $`L_i`$ are unchanged and all $`\sigma_i`$ increase by the subpower factor $`B^2`$, preserving (1). The resulting comparisons and properness hold at the required scales. The argument also works when the lower exponent on $`A_i`$ is smaller than $`\epsilon`$ provided it remains fixed and positive. The restriction on $`\eta`$ need only ensure disjoint arcs, since $`B`$ is subpower.

## 2. Products of three residuals

Here let $`k=3`$, retain $`H^\epsilon\le M_i\le H`$ and use $`0<\eta<\epsilon/4`$. Suppose $`M_i\le D\le H`$, and put $`\rho=\max_i |V_i|/N`$. Fix $`0<\beta<1/10`$.

**Corollary 4.** Suppose along a sequence with $`\rho>0`$ that

```math
\int_{\max_i |R_i|\ge H^\beta}|R_1 R_2 R_3|\,dt
\gtrsim \rho D/N. \tag{19}
```

Then $`M_i\asymp_*D`$ for every $`i`$, and the $`h_i`$ are comparable up to subpowers. There is a common progression as in (3) with $`\gtrsim N`$ labels of every role represented with $`y\ne0`$, proper at dilation $`R\gtrsim H^\beta`$.

**Proof.** The [raw cubic and tail bounds](../raw-center-tail/fourier.md#1-the-subtraction) give

```math
\int|R_i|^3\lesssim \rho_i M_i/N,\qquad
\int_{|R_i|\ge H^\beta}|R_i|^3\lesssim\rho_i^2 M_i/N, \tag{20}
```

where $`\rho_i=|V_i|/N`$. For the second estimate sum the tail bound dyadically and allow for normalizing the coefficients by a common subpower factor, using threshold $`H^{\beta/2}`$ after normalization. By Hölder on each of the three choices of a high role, (19) forces $`\rho\gtrsim1`$ and $`\rho_i\asymp_*1`$, $`M_i\asymp_*D`$ in every role.

Take dyadic magnitudes $`A_i`$ for which

```math
\Pr\{|R_i|\asymp A_i\text{ for all }i\}
\gtrsim D/(N A_1 A_2 A_3),
  \qquad \max_i A_i\gg H^\beta.
```

Indeed values below $`H^{-C-5}`$ in any role are negligible by the trivial upper bounds $`|R_i|\lesssim M_i`$, leaving logarithmically many bands for each. The first bound of (20) in a role with largest $`A_i`$ forces all $`A_i`$ comparable up to subpowers. We may cap these scales at $`M_i`$ at subpower cost, giving (18) with lower level exponent $`\beta/2`$. Corollary 3 now proves the claim.

The proof also applies if some $`1\le M_i<H^\epsilon`$ and $`R_i=G_i`$ there, provided $`D\ge H^{3\epsilon}`$. Indeed $`\int|G_i|^3\lesssim\rho_i H^{2\epsilon}/N`$ for such a role by the trivial bound and Parseval using the divisor bound on frequency multiplicity. Hölder makes (19) impossible.

## 3. One central factor

Retain two residuals with $`H^\epsilon\le M_1,M_2\le D`$ and use the central part $`Z_3`$ of a third list with $`H^\epsilon\le M_3\le D`$. Under the other hypotheses of §2, suppose

```math
\int_{\max(|R_1|,|R_2|)\ge H^\beta}
|R_1 R_2 Z_3|\,dt \gtrsim \rho D/N.
```

Then the same necessary conclusion of Corollary 4 applies to roles 1 and 2. Indeed [the central square estimate](../wiener-cubics/mixed.md#2-a-residue-sum-with-the-origin-removed) gives

```math
\int |Z_3|^2 |R_1|\,dt\lesssim \rho D/N.
```

Its argument only uses the residue bound (3) there on each arc and the estimate

```math
\frac{M_3^2}{N h_3 M_3}\sum_q q\nu_q^2\lesssim \rho M_3/N,
  \quad \nu_q=N^{-1}\#\{v\in V_3:q\mid v\},
```

which follows by $`q\nu_q\le h_3`$ and the divisor bound. It is independent of any energy or relation hypothesis. Thus by Cauchy–Schwarz,

```math
\int_{\max(|R_1|,|R_2|)\ge H^\beta}
|R_1| |R_2|^2\,dt\gtrsim \rho D/N.
```

Use Corollary 4 on the lists with roles $`1,2,2`$, taking the corresponding maximum relative size there, which is at most $`\rho`$.

As in (4), a quantitative exclusion of the indicated common progression gives a uniform fixed power saving in these implications. For example one can use the exclusion stated before (4) with $`A=H^\beta`$ in the dilation condition, and fixed $`0<\kappa<\beta`$.
