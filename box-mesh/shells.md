# Integration near rational vectors

[Fourier comparison](harmonics.md) · [Completion](completion.md)

Work on [the arcs (11)](harmonics.md#2-the-region-of-small-values). Split $`\Delta`$ by a smooth dyadic partition at $`\langle\Delta\rangle\asymp R\ge1`$, with derivatives bounded on rescaling to size one. Write $`A=h/(qR)`$. The contribution at fixed $`q,R`$ of amplitude $`A^3`$ to the integral divided by $`\mu_h`$ is $`O(1/q)`$, since area in $`\theta`$ per numerator is $`O(R^2/(h^2 N))`$. We use normalized averages over primitive $`a\bmod q`$ and scaled area $`d\Delta/R^2`$ on the shell. Primitive means $`(a_1,a_2,q)=1`$.

## 1. Two prime restrictions

By Poisson summation in $`m`$ we have, up to errors smaller than any prescribed fixed power of $`1/H`$,

```math
F_i=\frac hN\sum_{q\mid a\cdot J} b_i(J)
\widehat\psi_i(-\Delta\cdot(J/L)),
  \qquad |F_i|\lesssim_* A. \tag{14}
```

Indeed $`qR\ll H^{1-\kappa}`$, so the other frequencies give rapid decay even after including the subpower coordinate and smoothness losses. Each permitted residue of $`J\bmod q`$ has $`\lesssim_* BN/(Rq^2)`$ points with $`|\Delta\cdot(J/L)|\le B`$ for $`B\ge1`$, by counting cells of side $`q`$. The change within one such cell is $`O(Rq/\min L_i)=o(1)`$. There are $`q`$ permitted residues, and dyadic summation proves the bound. For $`p\mid q`$ the formula for $`D_{i,p}`$ has prefactor $`h/(Np)`$ and modulus $`q/p`$, so the same bound holds. All these expressions are unchanged under $`a\mapsto u a`$ with $`u`$ a unit modulo $`q`$.

For $`p\nmid q`$ we claim

```math
|D_{i,p}|\lesssim_*1+A/p,\qquad
\mathbb E_{a,\Delta}|D_{i,p}|^2\lesssim_*(A/p)^2. \tag{15}
```

For the first take a positive envelope of sufficiently high polynomial decay for the Poisson sum. More explicitly use an envelope $`H^{o(1)}(1+|y|)^{-B}`$ for arbitrarily large fixed $`B`$ at

```math
y=hl/p-h a\cdot J/q-\Delta\cdot(J/L),
  \qquad l\in\mathbb Z.
```

Within each residue of $`J\bmod q`$ dominate the envelope sum by the integral over the corresponding cells in scaled coordinates times $`O(N/q^2)`$. The cells lie in a common box with subpower sides. On summing residues, the shifts $`hl/p-h a\cdot J/q`$ run over a grid of spacing $`h/(pq)`$ with multiplicity $`q`$, by $`p\nmid q`$. Integration on the box of the sum over this grid costs $`\lesssim_*1/R+pq/h`$. This follows by integrating along $`\Delta`$ when $`|\Delta|\gg1`$ and by the pointwise count for bounded $`\Delta`$. The remaining prefactor is $`h/(pq)`$, proving the bound.

For the second estimate use the average over all $`a`$ at bounded cost and a positive smooth majorant on the scaled shell. Write $`m=p l`$. Orthogonality and Fourier decay on expanding the square count pairs with

```math
lJ-l'J'\equiv0\bmod q,\qquad
\|(lJ-l'J')\|_L\le B h/(pR)
```

with rapid decay for dyadic $`B\ge1`$ and $`|l|,|l'|\asymp_* h/p`$. Put $`r=(l',q)`$, $`r_0=(l,l',q)`$. Then $`r/r_0`$ divides both components of $`J`$, and $`J'`$ belongs to one class modulo $`q/r`$ in a translated box of sides $`\lesssim_*B L_i/R`$. Enlarging the box bounds if necessary, $`qR\ll\min L_i`$ gives a count

```math
\lesssim_* N(r_0/r)^2\, B^2 N r^2/(qR)^2.
```

Summing $`r_0^2`$ over the nonzero $`l,l'`$ costs $`\lesssim_* (h/p)^2`$ by summing over divisors of $`q`$. Include the prefactor $`N^{-2}`$ to obtain (15).

Expand $`U_{2,p}U_{3,p}`$ in (9). For $`p\nmid q`$ every term with at least two $`D`$ factors has average absolute value $`\lesssim_* A^3/p^2`$ by (14), (15) and Cauchy–Schwarz. This saves a power after summation over $`p`$. For $`p\mid q`$ use scalar invariance to average the twist over units. For the Ramanujan sum $`c_q`$ this gives

```math
\mathbb E_{a\ {\mathrm{primitive}}}
  \frac{|c_q(kK\cdot a)|}{\phi(q)}\lesssim_* 1/q. \tag{16}
```

Indeed bound the numerator by $`\sum_{r\mid(q,kK\cdot a)}r`$ by Möbius inversion, and average over all residues using primitivity of $`K`$ and $`0<|k|\lesssim_*1`$. The divisors of $`q`$ and $`q/\phi(q)`$ cost subpowers. There are boundedly many relevant prime divisors and $`q\ge H^\delta`$ in this case, giving a power saving as well.

We are left with $`F_1^* F_2 F_3`$, where $`F_1^*=\sum_p w_p D_{1,p}`$ uses the bounded additional multiplier coefficients $`\sum_{p\mid m}w_p`$. This term retains the original twist and cutoffs.

## 2. Saving at large denominators

We prove a further factor $`\lesssim_*q^{-1/2}`$ on the shell estimate $`O(1/q)`$ for the twisted integral. Put

```math
f_1(\theta)=\frac1N\sum_J b_1(J)e(J\cdot\theta),
  \qquad \int|f_1|^2\lesssim_*1/N.
```

Average over $`a\mapsto u a`$ with $`u`$ a unit modulo $`q`$, leaving $`F_2 F_3`$ unchanged up to negligible error by (14). Split the multiplier range of $`F_1^*`$ into $`\lesssim_* R`$ intervals of length $`M=h/R`$, larger than $`q`$ by a power. In each interval freeze $`m/h`$ in $`f_1(m u a/q+(m/h)\Delta/L)`$ at a representative value $`t`$ of the same sign and $`|t|\asymp_*1`$. The fundamental theorem of calculus reduces the remaining term to the same estimate. Indeed differentiation in $`t`$ inserts a sum of factors $`2\pi\mathrm i(J_j/L_j)\Delta_j`$, with $`J_j/L_j`$ absorbed in a subpower change of coefficients and $`|\Delta_j|=O(R)`$ paid for by the $`O(1/R)`$ length. The $`m`$ coefficients can include the resulting partial interval indicators.

At a fixed $`t`$ the averaged expression for this interval, including the rational twist, is

```math
\sum_{v\bmod q} B_v(a) f_1(v a/q+t\Delta/L),\qquad
B_v(a)=\frac1{\phi(q)}\sum_{\substack{m,\ u\bmod q\\ (u,q)=1,\ m u=v\bmod q}}
c_m e(-kK\cdot a\,u/q)
```

where the $`m`$ range is the interval, only $`u`$ must be a unit, and $`|c_m|\lesssim_*1`$.

For each $`r\mid q`$ consider residues $`v`$ of additive order $`r`$. We have

```math
\mathbb E_a\sum_{\operatorname{ord}(v)=r}|B_v(a)|^2
  \lesssim_* M^2 r/q^3,\qquad
\mathbb E_{a,\Delta}\sum_{\operatorname{ord}(v)=r}
|f_1(v a/q+t\Delta/L)|^2\lesssim_* 1/(rR^2). \tag{17}
```

For the first bound extend the average to all $`a`$ at bounded cost. Orthogonality leaves only $`q\mid k(u-u')`$, hence $`O(q|k|)`$ pairs by primitivity of $`K`$. For each pair and each $`v`$ there are $`O((M/q)^2)`$ choices of the two multipliers. Divide by $`\phi(q)^2`$ and sum over the at most $`r`$ residues. For the second, again use all $`a`$. For each $`v`$ the centers $`v a/q`$ now run uniformly over the grid of size $`r^2`$. Their translated boxes of side $`O(|t|R/L_i)`$ are disjoint since $`qR\ll H^{1-\kappa}`$. The change of variables costs $`N/|t|^2`$, so Parseval gives the bound.

By (17) and Cauchy–Schwarz the averaged first factor in each interval costs $`\lesssim_* M/(q^{3/2}R)`$ after summing over the orders. Summing the intervals gives $`\lesssim_* A/\sqrt q`$. The other two factors cost $`\lesssim_* A^2`$ as required.

## 3. Saving on distant shells

For large $`R`$ write $`\Delta=R\rho\omega`$ with $`\rho\asymp1`$ and $`\omega`$ on the unit circle. By (14) the product $`F_2 F_3`$ and all its fixed radial derivatives are $`\lesssim_* A^2`$, since derivatives are absorbed by rapid decay in $`\Delta\cdot(J/L)`$. Include the shell and arc cutoffs. Group $`m`$ in $`F_1^*`$ by sign and residue $`b\bmod q`$, and put $`\tau=\rho m/h`$. The integral for a group after division by $`A^2`$ pairs

```math
f_1(b a/q+\tau R\omega/L)
  \quad\text{with}\quad
\sum_{m\equiv b\bmod q}\widetilde c_m(\tau,\omega)
e(-R\tau h k T_0\cdot\omega/m).
```

We have included the Jacobian and the rational part of the twist in the coefficients. Their fixed $`\tau`$ derivatives are all $`\lesssim_*1`$, with $`|\tau|\asymp_*1`$ on the support. The first function has $`L^2(d\tau\,d\omega)`$ norm $`\lesssim_*1/R`$ on this range by Parseval and $`R/\min L_i\ll H^{-\epsilon}`$.

The second function has squared norm $`\lesssim_* (h/q)^2/R`$. Indeed for a fixed $`\omega`$ the radial frequencies have spacing $`\gtrsim_* R q |k T_0\cdot\omega|/h`$, by subtraction of reciprocals, where $`\gtrsim_*`$ allows subpowers as usual.

Expand the square and integrate by parts twice in $`\tau`$, also using the trivial estimate. This bounds the integral at fixed $`\omega`$ by

```math
\lesssim_* \frac hq\left(1+
  \min\left(\frac hq,\frac{h}{Rq|kT_0\cdot\omega|}\right)\right).
```

Since $`|kT_0|\gtrsim_*1`$, integration near the two perpendicular directions loses at most subpowers on the second term, including a logarithm. Also $`qR\le h`$ for large $`H`$. This proves the squared norm estimate. Cauchy and summation over residues and signs give $`\lesssim_* h/R^{3/2}=A q/\sqrt R`$ after division by $`A^2`$.

## 4. Returning to smooth tests

Fix $`\alpha>0`$ sufficiently small with $`5\alpha<\delta/2`$. Section 2 makes the sum over $`q>H^\alpha`$ negligible with a power saving. Section 3 does the same at $`q\le H^\alpha`$ on $`R>H^{4\alpha}`$. In the remaining range $`p>q`$ and $`qR`$ is smaller than $`h/p`$ by a fixed power. Poisson summation as in (14) then gives $`D_{1,p}=F_1/p`$ up to arbitrary power errors. Thus the remaining term is the smooth product of (14) times the **exact** scalar $`c_H`$. The arc cutoff is one here. Keep the shell partition on these remaining shells until [completion of the integral](completion.md#1-extending-the-ranges).
