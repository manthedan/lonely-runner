# Deterministic sampling at transcendental slopes

[Main results and proof index](README.md)

[Sampling statement](README.md#2-local-sampling)

**Theorem.** Suppose the badly approximable number $`\lambda`$ is transcendental. Both conclusions of [the sampling theorem](README.md#2-local-sampling) hold with the strip replaced by

```math
j/N\in I,\qquad v=\lfloor\lambda j\rfloor,\qquad
\gcd(j,v)=1. \tag{1}
```

Thus one prescribed partner per index suffices. In fact one may add any fixed integer to $`v`$ before testing coprimality.

For instance there are uncountably many applicable numbers, by taking continued fractions with all partial quotients in $`\{1,2\}`$ and omitting the countably many algebraic numbers. To recall the elementary bound, the convergent denominators satisfy $`q_{k+1}\le3q_k`$, and $`|q_k\lambda-p_k|<1/q_k`$ by the adjacent-convergent determinant and bracketing. For $`n\ge1`$ take the first $`q_k>2n`$, so $`q_k\le6n`$. Then $`n p_k/q_k`$ has distance at least $`1/q_k`$ from an integer, giving $`\|n\lambda\|\ge1/(2q_k)`$.

## 1. One-variable linear phases

Write the fixed added integer as $`b_0`$. For each primitive $`c=(m,n)`$ with $`l_c=m+\lambda n>0`$ choose a second row $`(r_0,s_0)`$ of determinant one as in [horizontal transport](transport.md#3-transport-along-a-column) and put

```math
\omega_c=\frac{r_0+s_0\lambda}{m+n\lambda}.
```

As $`c`$ varies, these numbers together with one are linearly independent over $`\mathbb Q`$. Indeed a relation would hold as a rational function by transcendence. For $`n\ne0`$ the functions have distinct simple poles with nonzero residues. Only $`c=(1,0)`$ remains, giving a nonconstant affine function.

Enlarge the coefficient observations of [§1 of transport](transport.md#1-one-line-information) by all the circle marks $`\omega_c k\bmod M`$ at numerator $`k`$, for every positive integer $`M`$. They are degree-one nilmanifold tests. In the one-variable limit denote their compatible readings by

```math
\eta_c=\eta_c(y,J,w)\in
\mathcal S=\varprojlim_{M}\mathbb R/M\mathbb Z,
```

where $`y=k/N`$ in the horizontal law, $`J`$ is the profinite index and $`w\in\mathcal V`$ is the one-variable coefficient. We need two properties.

1. For almost every fixed $`(y,J)`$, under $`d\nu(w)`$ the $`\eta_c`$ are independent Haar points. Indeed by the horizontal measure formula with no weight their joint law is the limit on the actual horizontal indices. Every nonconstant character on finitely many of these marks gives an irrational frequency there. Its sum along any fixed residue class on any fixed scaled interval is $`O(1)`$ by geometric summation. This proves the assertion by Fourier approximation.
2. At fixed $`y,J`$, left translation on the coefficient variable by a compatible sequence of group elements adds a constant to each $`\eta_c`$. At any finite circle projection this follows from the [observation formula](../nil-marks/coefficients.md#2-the-observation). The target factor is an additive circle, so the evaluation homomorphism gives an additive shift. Real and residue terms are unchanged. Compatibility over all $`M`$ follows also from compatibility under Haar measure and its preservation by translation.

When the same $`y,J`$ are used for all $`c`$, even **separate** prescribed translations of the coefficient argument in the readings $`\eta_c`$ therefore preserve their joint independence and Haar laws.

## 2. The actual sample and the selector

For fixed $`c`$, make the same integral change of variables as in [transport §3](transport.md#3-transport-along-a-column),

```math
k=mj+nv,\qquad h=r_0j+s_0v.
```

The allowed $`h`$ at given $`k`$ are now the integers satisfying

```math
\omega_c k+\frac{b_0-1}{l_c}< h
  \le \omega_c k+\frac{b_0}{l_c}. \tag{2}
```

Indeed $`l_c h-(r_0+\lambda s_0)k=v-\lambda j`$. The number of choices and their residues at any fixed level $`M`$ are determined by $`\omega_c k\bmod M`$. Endpoints are null in the limiting circle law. Equivalently, for $`\eta\in\mathcal S`$ take the real representative $`z\in[0,1)`$ of its class modulo one and write $`\eta=z+H`$ with $`H\in\widehat{\mathbb Z}`$. The possible limiting $`h`$ are $`H+i`$ over integers $`i`$ in

```math
z+\big((b_0-1)/l_c,b_0/l_c\big].
```

Define

```math
P_c(J,\eta)=l_c\sum_i 1_{\gcd(J,H+i)=1}, \tag{3}
```

where coprimality in $`\widehat{\mathbb Z}`$ means no common prime divisor. For uniform $`\eta`$, $`z`$ is uniform and $`H`$ is independent Haar, by the description at every finite level. Thus

```math
0\le P_c\le1+l_c,\qquad
\mathbb E_\eta P_c(J,\eta)=\Psi(J). \tag{4}
```

The average over $`z`$ of the number of integers in the interval is $`1/l_c`$.

Before imposing coprimality the limit of $`s=j/N`$ and $`(j,v)`$ at all residue levels is the product of their uniform laws. Indeed on each fixed class of $`j`$ modulo $`M`$ the fractional parts of $`\lambda j/M`$ are uniform by geometric summation. Also a common divisor $`h_*>H_*`$ costs $`O_{\lambda,I,b_0}(1/H_*)`$ in probability by the [spacing argument](transport.md#2-the-strip-and-its-residues), using $`\|\lambda(j/h_*)\|\le(1+|b_0|)/h_*`$ when $`h_*`$ divides both. Thus the coprime restriction again has limiting probability $`1/\zeta(2)`$ and imposes only primitivity in the limit. The inverse residue completion is conditionally uniform as before.

Use the transported coefficients $`z`$ of [transport §3](transport.md#3-transport-along-a-column), now with this deterministic $`v`$. For each fixed primitive column $`c`$ with $`l_c>0`$ the conditional law of the **bits**, the second line of (4) of transport, still holds. To verify this before the primitive restriction, set $`y=l_c s`$. Changing from $`j`$ to $`k`$ gives the horizontal law from §1, with each admissible $`h`$ in (2) counted with weight $`l_c`$ coming from $`dy=l_c\,ds`$. Indeed $`k=l_c j+O_c(1)`$ so changing the endpoints costs only boundedly many pairs. Apply the horizontal formula both with and without weight $`B_{D,N}(k)`$, keeping any finite levels of $`k,h`$. The choice and residues of $`h`$ use only $`\eta_c`$ and have null discontinuity sets. Thus the weight multiplies the limiting measure by exactly $`H_D(y,J,w)`$ even retaining those residues. Pass to the countably many levels and impose primitivity, equivalently coprimality of $`k,h`$. This proves the assertion, including the additional inverse completion by conditional uniformity.

The first line of (4) of transport changes. Given $`s`$, the joint law of $`J=J_c`$ and $`w=R_c z`$ **after** the primitive restriction is

```math
\zeta(2) P_c(J,\eta_c(l_cs,J,w))\,dJ\,d\nu(w). \tag{5}
```

This follows from the same calculation by summing out $`h`$. We need the density only after summing out that variable. At denominator $`d`$ and column $`gc`$, the conditions $`(gJ,d)=1`$, $`d\mid gK_c`$ retain proportion exactly $`1/d`$ on $`(gJ,d)=1`$. Indeed on that set $`(J,d)=1`$ and the inverse completion uniformly varies $`K_c`$ by multiples of $`J`$ modulo $`d`$. The additional residue condition does not bias (5) there.

## 3. Smoothing at a fixed stage

At fixed stage $`P`$ left translate the transported coefficient point by an independent element with smooth compactly supported density near the identity. Choose supports shrinking in every fixed projection as $`P\to\infty`$. Fill higher stages by conditional Haar as in [comparison §1](comparison.md#1-approximating-the-transported-law). The coefficient density at this step is bounded by a constant depending on $`P`$, uniformly in the other data. Indeed the chosen compact nilmanifold is covered by a compact set of representatives and translates of this set meet only boundedly many lattice cells on the fixed compact support.

At the smoothed point the ordinary conditional miss law from the original almost cover applies for the **exact** real slope $`\lambda`$, in the following sense. The expected product (2) of [comparison §2](comparison.md#2-the-product-of-miss-probabilities) tends to zero as the cutoff tends to infinity. First perturb the slope to uniform on $`[\lambda-\eta,\lambda+\eta]`$ without changing the smoothed point. The argument there applies since the joint law is now absolutely continuous, and the original tail bound times the stage-dependent density bound is sufficient at this step.
 Let $`\eta\to0`$ for each fixed cutoff before increasing that cutoff, using the same density bound for the continuous approximation. In particular at the exact slope the expected product through a smaller cutoff is bounded by the sum of individual hit probabilities outside it. For this subtract the product through a larger cutoff and use the union bound on the added tests, then let the larger cutoff grow.

To get a uniform estimate in $`P`$, fix a translation $`u`$ before the conditional Haar lift. In (5) at the output of the smoothing, replace $`P_c`$ by

```math
p_c(y,J,w)=
  \mathbb E_{\nu}\left[
  P_c(J,\eta_c(y,J,w)-\Delta_c)
\,\middle|\,\pi_P w\right], \tag{6}
```

where $`y=l_c s`$, $`\pi_P`$ is projection to the chosen one-variable stage and $`\Delta_c`$ is the additive shift of §1. Indeed lift $`u`$ to a compatible element at all stages by surjectivity of the group maps, then translate the entire coefficient before forgetting the higher stages. This only translates the argument of the density on the restriction by the homomorphism $`R_c`$. Given the coarse point, the finer restriction is then redrawn by Haar over the coarse restriction, by the [restriction-fiber argument](../diagonal-frames/diagonal.md#3-concentrating-a-coefficient-fiber). This gives the conditional expectation formula. The inverse completion remains conditionally uniform throughout. The estimates below are uniform in the translation, so they can be averaged over $`u`$.

Thus for fixed $`y,J`$ and distinct primitive columns, the functions in (6) are the conditional expectations on a **common** probability space of independent nonnegative variables of means $`\Psi(J)`$ and upper bounds $`1+l_c`$. In the unsmoothed transported law the same holds with no shifts and no projection.
