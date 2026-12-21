# Contraction along numerator levels

[Main results and proof index](README.md)

This chapter treats nonzero integer levels of a shortest relation among three speeds. We first study the unrestricted arithmetic measure. The [cutoff argument](cutoff.md) adapts the comparison to compact exhaustion.

## 1. A measure for one triple

Let $`\mathbf v=(x,y,z)`$ be positive integral, polynomially bounded in $`N`$, put $`G=\gcd(x,y,z)`$, $`D=\max\mathbf v/G`$, and assume $`D\ge N^{2+\nu}`$, $`\nu>0`$ fixed. Let $`\mathbf a=(a,b,c)`$ be a shortest primitive integral relation in sup norm of height $`h`$. Take three numerator masks $`f_i(n)`$, values in $`[0,1]`$, depending only on $`\gcd(n,v_i)`$ and nonincreasing in divisibility of the gcd. Examples are ordinary winner masks with any fixed containing list and the constant one. Write

```math
\mathcal M_{\mathbf v}(F)=
  N^3\int_{\mathbb T}\sum_{\mathbf n\in\mathbb Z^3,\ \mathbf a\cdot\mathbf n\ne0}
F(N(\mathbf vt-\mathbf n))\prod_i f_i(n_i)\,dt
```

for continuous compactly supported tests. We keep all terms, including coincidences, subject to the one indicated deletion.

For $`h\le N^{1+\kappa}`$ with $`0<\kappa<\nu/3`$, write $`L=|\mathbf a|_2/N`$, $`u=\mathbf a/|\mathbf a|_2`$, and

```math
F_u(t)=\int_{u\cdot e=t}F(e)\,d\sigma(e)
```

with Euclidean area. Let $`\rho_{\mathbf v}(\ell)`$ be the expectation of the product of the masks on the uniform solutions of $`\mathbf a\cdot\mathbf n=\ell\bmod m`$ for any common multiple $`m`$ of the $`v_i`$. The definition is consistent by primitivity. Then

```math
\mathcal M_{\mathbf v}(F)
  =\frac{1}{L}\sum_{\ell\ne0} \rho_{\mathbf v}(\ell) F_u(-\ell/L)+o(1). \tag{1}
```

The error is uniform on a common compact support and a uniformly bounded equicontinuous family of tests. If $`L\to0`$ both sides vanish eventually before the error. In all cases $`0\le\rho\le1`$ and $`\rho(-\ell)=\rho(\ell)`$.

Write each mask by divisor inversion as $`\sum_{d\mid v_i}\lambda_d 1_{d\mid n}`$, $`|\lambda_d|\le\tau(v_i)=N^{o(1)}`$. The sum of absolute weights is $`N^{o(1)}`$. For one divisor tuple let $`\mathbf v_0=\mathbf v/G`$. The integral level is a translate of $`\ker_{\mathbb Z}\mathbf a`$ with basis $`(\mathbf v_0,w)`$ and covolume $`|\mathbf a|_2`$. Index the lines parallel to $`\mathbf v_0`$ by $`j`$ along $`w`$. On each line sum the possible shifts by multiples of $`\mathbf v_0`$ modulo $`\mathbf v`$, that is modulo $`G`$. The accepted fraction is a constant at most one on a single residue class of $`j`$ and zero elsewhere, by projection of the affine congruence subgroup. Its average over a period is the level density, since uniform basis coordinates modulo $`m`$ parametrize the full level.

In scaled error space the line spacing is $`\Delta=N|\mathbf a|_2/|\mathbf v_0|_2`$. The time integral for the shifts on a line equals $`1/(N|\mathbf v_0|_2)`$ times their accepted fraction times the integral of $`F`$ along that line. For Lipschitz $`F`$ the line integrals have bounded total variation uniformly in orientation. Arithmetic progression summation gives (1) with error per divisor tuple per level $`O_F(N^2/D)`$, even for large moduli. The main normalization is $`N^2/(|\mathbf v_0|_2\Delta)=1/L`$. There are $`O_F(1+L)`$ levels. Continuous tests follow by the common local mass bound using the constant masks.

When $`h>N^{1+\kappa}`$ take the **whole** measure with no deletion. Then

```math
\mathcal M_{\mathbf v}(F)=\left(\prod_i\mathbb E f_i\right)\int F(e)\,de+o(1). \tag{2}
```

For a smooth test and divisor tuple put $`q=d_1d_2d_3`$. Fourier expansion of the periodization, in the normalization with $`N^3`$, gives

```math
\frac1q\sum_{r\in\Lambda'}\widehat F(r/N),
  \qquad \Lambda'=\mathbf v^\perp\cap\prod_i d_i^{-1}\mathbb Z.
```

This lattice contains the ordinary relation lattice with index $`l\le q`$. Its shortest vector has length at least $`h/l`$ by clearing the quotient, and its covolume is at least $`D/l`$. Thus the number of nonzero vectors in radius $`M`$ is $`O(lM/h+lM^2/D)`$, by counting in a reduced basis in the plane. Summation by rapid decay bounds the nonconstant part uniformly by $`O_F(N/h+N^2/D)`$, power saving even after summing the divisor coefficients. The zero modes give the product of the means. Approximate general tests as before.

## 2. Averaging over comparable primes

Use families of $`O(N^3)`$ triples as in (1) with $`\min L\to\infty`$. Each coordinate comes from a list of $`O(N)`$ labels. We now use indicator masks, downward closed in divisibility. Each mask is fixed by its position and the label there, independently of the other two labels. Suppose that on each compact error box the measures of actual noncentral hits summed over the family, in normalization $`N^{-3}\sum\mathcal M_{\mathbf v}`$, have the following property.

**Marginal bound after truncation.** Given any $`\epsilon>0`$ we may discard mass at most $`\epsilon`$ in upper limit. On the remainder the measure of $`(v_i,n_i\bmod v_i)`$ in each position is bounded by a fixed multiple of the measure assigning mass $`1/N`$ to each label and using uniform numerator there. The multiple may depend on $`\epsilon`$ and the box.

In particular it suffices that the number of simultaneous choices in the other two positions can be truncated at fixed size with arbitrarily small mass loss. The arithmetic part of the argument only needs this hypothesis.

Put

```math
D_{\mathbf v}(\psi)=\frac1L\sum_{\ell\ne0}
\rho_{\mathbf v}(\ell)\psi(\ell/L),
  \qquad \psi^{[s]}(r)=s\psi(sr).
```

We claim that for every $`s>0`$ and $`\psi\in C_c(\mathbb R)`$,

```math
\frac1{N^3}\sum_{\mathbf v}
  \left|D_{\mathbf v}(\psi)-D_{\mathbf v}(\psi^{[s]})\right|\to0. \tag{3}
```

The absolute values are inside the sum. Thus the conclusion is local to the individual triples in the averaged sense, including any restrictions by their labels.

### Prime sets

It suffices to treat $`s>1`$ and real nonnegative tests. Fix $`b=s^{1/12}`$ and $`0<\eta<1/10`$. In the logarithmic prime coordinate to base $`b`$ take the five disjoint bins

```math
[5n+j,5n+j+\eta),\qquad 0\le j<5
```

for integers $`n_0\le n\le M`$, with $`n_0`$ a sufficiently large fixed integer. Write $`H=\sum_{n=n_0}^M 1/n`$. Each bin contains $`\asymp_{b,\eta} b^{5n}/n`$ primes by the prime number theorem, of total reciprocal weight $`\asymp_{b,\eta}1/n`$. Here $`M`$ will always be fixed before $`N`$ tends to infinity.

For each triple color each prime as follows. Its color is $`i`$ if just the $`i`$th coefficient of $`\mathbf a`$ is a unit at that prime. Its color is zero if at least two coefficients are units. There are four colors by primitivity. In each bin retain a most frequent color. For each $`n`$ choose two bins of the same retained color, ordering them by size. Choose a gap $`j_*\in\{1,2,3,4\}`$ in bin indices so that over the chosen pairs at this gap the sum $`H_*`$ of $`1/n`$ is at least $`H/4`$. All choices may depend on the triple.

For each such $`n`$ take the product of the uniform probability measures on the two retained prime sets, multiplied by $`1/(nH_*)`$, and sum in $`n`$. Write $`\pi(p,q)`$ for the resulting probability weights and $`r=b^{j_*}`$. Then

```math
b^{-\eta}r\le q/p\le b^\eta r.
```

Each marginal $`\pi_p,\pi'_q`$ is $`\ll 1/(Hp),1/(Hq)`$ respectively, with constants depending only on $`b,\eta`$. Moreover if $`\mathcal P_n`$ is the full five-bin union, we have for $`p,q\in\mathcal P_n`$

```math
p\,\pi(p,q)\ll\frac1{H|\mathcal P_n|}. \tag{4}
```

These bounds have no dependence on the colors.

For weights $`\alpha_p\ge0`$ with $`\sum_p\alpha_p=1`$ and $`\alpha_p\ll 1/(Hp)`$ in these bins, the function

```math
Z(k)=\sum_p p\alpha_p 1_{p\mid k}
```

on uniform residues modulo the product of the primes has mean one and variance at most $`\sum_p p\alpha_p^2\ll1/H`$. This applies to both marginals. It applies in the limit on integer intervals of diverging length, uniformly in the weights for fixed $`M`$. In particular

```math
D_{\mathbf v}(\psi)=
  \frac1L\sum_{\ell\ne0}\rho(\ell)\psi(\ell/L)
\sum_{p,q}p\,\pi(p,q)1_{p\mid\ell}
  +O_\psi(H^{-1/2})+o_M(1). \tag{5}
```

Here and below constants may also depend on $`b,\eta`$ unless specified, $`o_M(1)`$ tends to zero with $`N`$ for fixed $`M`$, and $`\rho=\rho_{\mathbf v}`$.

### Changing the prime

We compare the levels $`pj`$ and $`qj`$ for each prime pair and each $`j\ne0`$ with $`p,q\nmid j`$, meaning that neither divides $`j`$. In (5) the cases of divisibility by either have cost $`O_\psi(1/H)+o_M(1)`$, by counting multiples and the marginal bounds. On all prime parts except $`p,q`$ transport the numerators by the unit $`q/p`$, preserving the gcds. On the two remaining prime parts use the uniform solutions independently, in each of the two laws. At color zero every coordinate is uniform on each prime part at both levels, because one can solve for a different coordinate. Thus a decrease of the product can occur only with probability $`O(1/p+1/q)`$.

At color $`i`$ one has $`pq\mid v_i`$ by the speed equation. At each prime the other two coordinates are unrestricted independent uniform variables. The source $`n_i`$ is divisible by $`p`$ and a unit at $`q`$. The target is a unit at $`p`$ and divisible by $`q`$, with probability at most $`1/q`$ of needing a $`q`$-valuation above one in its gcd. Indeed, after division of the equation by $`q`$ the right side is a unit. If both other coefficients were divisible by $`q^2`$ the new valuation is exactly one. Otherwise at least one independent uniform residue has unit coefficient after division, giving the bound. If $`q^2\nmid v_i`$ no such issue arises.

Let $`f_i^{(p)}`$ mean that the $`p`$-part of the gcd is set to one, and put

```math
E_{i,p,q}(n)=f_i^{(p)}(n)-f_i^{(p)}(qn)\ge0.
```

Thus

```math
\rho(pj)\le \rho(qj)+O(1/p+1/q)
  +\mathbb E_{pj}\left[\left(\prod_k f_k(n_k)\right)
  1_{p\mid n_i}E_{i,p,q}(n_i)\right]. \tag{6}
```

The last expectation uses the **source** uniform congruence law and is omitted for color zero. Indeed if the source passes, monotonicity gives $`f_i^{(p)}(n_i)=1`$. Except for the stated probabilities, any new rejection is accounted for by this difference. This comparison is also valid with $`p,q`$ interchanged, using the other source law.

### Charging changes to individual numerators

Insert (6) in (5) with $`\ell=pj`$. The error from the $`O(1/p+1/q)`$ term is $`O_\psi(1/H)+o_M(1)`$. We bound the additional loss in average over the triples. Choose a fixed smooth compactly supported nonnegative $`F`$ whose sections $`F_u(t)`$ are at least $`\|\psi\|_\infty`$ on a compact interval containing the test support and its negative, for every $`u`$. It suffices to use a large radial bump. By the proof of (1) the loss is bounded, up to $`o_M(1)`$, by the actual integral with the original masks and this bump, inserting

```math
\sum_{p,q}p\,\pi(p,q)1_{p\mid\mathbf a\cdot\mathbf n}
1_{p\mid n_i} E_{i,p,q}(n_i)
```

and retaining only pairs of color $`i`$, summed over the three possible $`i`$. Indeed every extra test is periodic in the original numerator coordinates, and the period of $`1_{p\mid\mathbf a\cdot\mathbf n}`$ is handled simply by restricting the selected levels. In this case each $`E_{i,p,q}`$ is a gcd function modulo $`v_i`$, so the same divisor bound holds for the additional tests.

The insertion is bounded by $`Z(\mathbf a\cdot\mathbf n)`$ for weights $`\pi_p`$. Its second moment against the unmasked noncentral integrals is $`O_\psi(1)`$ in upper limit, by (1) on the selected levels and the preceding variance estimate. Thus the exceptional mass in the marginal hypothesis costs $`O_\psi(\sqrt\epsilon)`$ in upper limit, with the constant uniform for large $`M`$ at fixed $`b,\eta`$.

On the remaining mass use (4) and forget the level test. For each coordinate and each fixed label it suffices to bound, under uniform numerators modulo that label,

```math
\mathbb E_n \frac1H\sum_{l=n_0}^M\frac1{|\mathcal P_l|}
\sum_{\substack{p,q\in\mathcal P_l\\p\ne q,\ pq\mid v_i}}
1_{p\mid n} E_{i,p,q}(n).
```

Crucially this expression uses no other labels. By independence of the $`p`$-part, the expectation for each pair is

```math
\frac1p\mathbb E E_{i,p,q}(n)
  \le \frac1p\left(\mathbb E(f_i(n)-f_i(qn))+1/p\right).
```

Set $`D_q=\mathbb E(f_i(n)-f_i(qn))`$. This is nonnegative, vanishing if $`q\nmid v_i`$. Since $`p,q`$ in one block are comparable, the preceding block average is

```math
\ll\frac1H\left(1+\sum_{q\in\bigcup_l\mathcal P_l}\frac{D_q}{q}\right)
  \ll H^{-1/2}. \tag{7}
```

Indeed for $`q\mid v_i`$, $`\mathbb E f_i(qn)=q\,\mathbb E[f_i(n)1_{q\mid n}]`$. The sum of $`D_q/q`$ is bounded by the standard deviation of $`\sum_{q\mid v_i}1_{q\mid n}`$ with primes in the given bins, which is $`O(\sqrt H)`$ by independence. The change costs $`o(1)`$ on first sending $`N`$ to infinity, then $`M`$ to infinity at fixed truncation, then $`\epsilon`$ to zero. The same proof bounds the reverse loss.

### Conclusion

In (5) write $`\ell=pj`$, change $`\rho(pj)`$ to $`\rho(qj)`$, and replace $`p\psi(pj/L)`$ by $`q\psi^{[1/r]}(qj/L)`$. The cost of this last replacement after the summations tends to zero with $`\eta`$, uniformly in all the other limits. Indeed $`q/p`$ differs from $`r`$ by a relative error $`O_b(\eta)`$, the weights $`\pi`$ sum to one and there are $`O_{\psi,b}(L/p)`$ relevant nonzero integers $`j`$. Apply (5) for the second marginal. We have compared $`D_{\mathbf v}(\psi)`$ with $`D_{\mathbf v}(\psi^{[1/r]})`$ with the sum of absolute errors, divided by $`N^3`$, tending to zero in the indicated limits and finally as $`\eta\downarrow0`$.

Use exactly the same prime pairs for the tests $`\psi^{[b^k]}`$ with integers $`0\le k\le12`$. Each triple has a chosen $`j_*`$ dividing 12. Telescope in steps $`j_*`$ from 12 to zero, bounding the error by the sum for the fixed finite test list. This proves (3), since the final difference is independent of all the auxiliary choices.

For clarity, (3) implies there are numbers $`0\le c_{\mathbf v}\le 1+o(1)`$, independent of the test, with

```math
N^{-3}\sum_{\mathbf v}
  \left|\mathcal M_{\mathbf v}(F)-c_{\mathbf v}\int F\right|\to0. \tag{8}
```

Choose $`c_{\mathbf v}=D_{\mathbf v}(\psi_0)`$ for a fixed nonnegative continuous compactly supported probability density $`\psi_0`$. If (8) failed on a positive fraction of the $`N^3`$ scale, choose one triple at each of a subsequence witnessing failure with differences in (3) tending to zero for every rational positive $`s`$ and a countable dense family of tests, by diagonal selection. Pass further so $`u`$ converges and $`D_{\mathbf v}`$ converges vaguely. The limit is dominated by Lebesgue measure by Riemann sums. It is even and invariant under the normalized test dilations for every $`s>0`$, by continuity. Its mass on $`(0,t)`$ is therefore $`t`$ times its mass on $`(0,1)`$, so it is a constant times Lebesgue measure. Formula (1), continuity in orientation of the sections on a common compact set and integration of sections contradict the chosen failure. The uniform mass bound converts the vanishing exceptional proportion into the asserted mean.

This conclusion holds uniformly for any compact family of continuous tests with common compact support, by finite approximation. It holds also for boxes in any fixed bounded region with the test allowed to differ from triple to triple. Approximate by fixed grid boxes from both sides and then use continuous approximations and (8) at the finitely many chosen boxes. The $`c_{\mathbf v}`$ weights are bounded.
