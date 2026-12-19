# Small ratios and the full set of divisors

[Main results and proof index](README.md)

Keep $`D,\beta`$ as in [the character expansion](phases.md) and suppose

```math
H<L^\sigma,\qquad \delta<L^\mu,\qquad
\beta<L^\tau,\qquad 0<\tau\le\sigma\le\mu\le 1/1000.
```

Use

```math
K_v=\prod_{j=2}^d T_j,
```

from [the dual coordinates](local.md#4-dual-coordinates). This tends uniformly to infinity. Fix any small constant $`\kappa>0`$. We treat all the indicated groups except those satisfying both

```math
K_v<H^\kappa,\qquad\delta<H^\kappa. \tag{1}
```

We bound the positive contribution of the central test $`\phi`$, dropping the two negative translates. All signed comparisons with the auxiliary mask use its full weight prior to splitting. The bound here tends to zero up to an error vanishing with the auxiliary cutoffs.

## 1. A positive majorant

Fix $`v,w,D`$ and a reduced fraction $`a_1/c`$ in [phases (1)](phases.md). Recall $`z=\beta W,\ R=C/D`$. On writing $`m=D x`$ and $`s=c n_1,\ u=a_1 n_1`$ we have

```math
z x\equiv c n_1\bmod R\delta,\qquad
b_v j x\equiv a_1 n_1\bmod R,\qquad (x,R)=1.
```

Here $`b_v=b/\gamma`$ and the horizontal point is $`Bj`$. Indeed $`z m-C\delta n=\beta i`$. We necessarily have

```math
c\, b_v j\equiv a_1 z\bmod R,\qquad
1\le |n_1|\ll U/(DqH). \tag{2}
```

Fix $`j`$. Write $`k=(z,b_v j,R)`$, so $`k\le\beta`$ since $`(z,C)=\beta`$. We have $`k\mid n_1`$ by coprimality of $`a_1,c`$. At fixed $`n_1`$ any simultaneous solutions for $`x`$ form a coset of size $`k`$ modulo $`R\delta`$ before imposing its unit condition, since $`(z,\delta)=1`$. At primes $`p`$ where $`k`$ contains the full positive $`p`$-part of $`R`$, this leaves a fraction $`1-1/p`$ after imposing it. At all other primes $`p\mid R`$ we must have $`p\nmid n_1/k`$ by reducing the two congruences after dividing their common $`p`$-power.

Consequently the total number of choices for $`x\bmod v/D`$ and $`n_1`$ is

```math
\ll\frac{\gamma}{\delta}\frac{U}{DqH}\,
\theta(D),\qquad \theta(D)=\frac{\varphi(C/D)}{C/D}.
\tag{3}
```

Here $`\varphi`$ is Euler's totient. To justify the sieve bound, count $`n_1/k`$ through an interval of length comparable to $`U/(kD qH)\gg L^{1/2}`$ at fixed $`q`$. Primes above $`L^{1/10}`$ have negligible reciprocal sum among divisors of $`C`$ by [local (3) and (4)](local.md#2-divisors-near-this-length). Among smaller relevant primes perform inclusion-exclusion stopping a product on the first exceedance of $`L^{1/5}`$. All stopped products are at most $`L^{3/10}`$, and there are $`L^{o(1)}`$ terms including the earlier products by (3) there.

More precisely expand $`\prod(1-1_{p\mid n_1/k})`$ in prime order, keeping an unexpanded tail of absolute value at most one on stopped products. Comparing to the expansion at independent probabilities $`1/p`$ costs $`O(L^{-1/5+o(1)})`$ in density by counting multiples, since each subset appears once at its last prime. The desired product is $`L^{-o(1)}`$, for instance from $`\prod_{p\mid C,\ p\le L^{1/10}}(1-1/p)^{-1}\ll\log L`$ by the usual elementary product estimate. This proves (3).

Dropping the auxiliary weight at cost at most two and bounding $`\psi`$ by its maximum, (3) and the normalization $`qN/v=q/(\gamma U)`$ per pair of numerators give the following positive majorant up to a constant, at fixed $`v,H,\delta`$,

```math
P(z)=\frac1{H\delta}
\sum_{\substack{D\mid C\\D\le L^{o(1)}}}\frac{\theta(D)}D
\sum_{a_1/c}
\sum_{c b_v j\equiv a_1 z\bmod C/D} \phi(Bj), \tag{4}
```

using the ratios of (1) in the expansion. Crucially all partners at the fixed $`\delta`$ can use this same function of $`z=w\delta/\gamma`$. The formula has no $`\beta`$ restriction on its right hand side. In applying (3), $`u`$ and the signed split are considered in physical variables before any Fourier truncation.

## 2. Character weights in the fourth power

Poisson summation writes (4) as

```math
\frac1{H\delta U}\sum_{D}\theta(D)
\sum_{a_1/c}\sum_{\xi\in\Lambda_v^*}\widehat\phi(\xi)
\sum_{\substack{\lambda\bmod C\\D\mid\lambda\\
c\lambda\equiv\eta_\xi\bmod C}}
\exp(2\pi i\lambda a_1 z/C). \tag{5}
```

Indeed one may sum over the residues $`b_v j\bmod C`$ first and apply character orthogonality. Use the same rapidly decaying truncation and dyadic ranges $`Z`$ as in [the lift estimate](lifts.md#1-the-signed-count), here with $`\phi`$. The error per $`z`$ is negligible since the innermost sum has at most $`c`$ terms and all other outside counts are at most polynomial in $`R_0`$.

Take a fourth moment on $`z\bmod C`$. Absorb the signs into the four numerators, writing $`t_i=a_i/c_i`$. Orthogonality requires $`\sum a_i\lambda_i=0\bmod C`$. Clearing denominators forces

```math
\sum_i t_i\xi_i=0
```

exactly as in [the ratio proof](high.md#1-the-alias-equation), since $`|a_i|,c_i\ll R_0`$. Fix this tuple $`t`$. In dual coordinates all $`d`$ columns belong to the relation lattice $`\Gamma_t`$ in [the affine count](affine.md#2-counting-coordinate-columns), with minima $`\lambda'_j`$ in increasing order. The sides for these columns are $`M_i=C_4 Z T_i`$ with $`C_4`$ sufficiently large.

We claim that counting all $`\lambda_i,D_i`$ in (5), including the $`\theta(D_i)`$ weights and imposing orthogonality, costs at most $`H^{o(1)}`$ over the lattice upper bound

```math
O_d\left((U Z^d)^3/P_t\right),\qquad
P_t=\prod_{i=1}^d\prod_{j=1}^3\min(M_i,\lambda'_j). \tag{6}
```

Here and below a bound by $`H^{o(1)}`$ allows a constant at bounded $`H`$, independent of $`L,\delta`$.

First fix the four $`D_i`$. The count of the four $`\lambda_i`$ depends only on the tuple of indices $`\eta=(\eta_{\xi_i})`$ inside the image of $`\Gamma_t`$ modulo $`C`$, and is unchanged upon translating by $`B_2\Gamma_t`$ with

```math
B_2=\prod_i D_i c_i.
```

Indeed if the index shift is $`B_2 r`$ with $`r\in\Gamma_t`$, translate $`\lambda_i`$ by $`B_2 r_i/c_i`$. This preserves divisibility and the zero sum.

In the coordinate counts leading to (6) we may therefore replace this multiplicity by its average over uniform $`\eta\in\Gamma_t\bmod C`$ up to the constant in (6). Here are the details. For each long column $`T_i\ge c_0 L`$ from [local (9)](local.md#4-dual-coordinates), each coset modulo $`B_2\Gamma_t`$ contributes at most

```math
O_d\left(\frac{M_i^3}{B_2^3 D_t}\right)
```

choices, where $`D_t`$ is the primitive height used in [the large denominator count](high.md#3-a-large-residual-denominator). This follows by the fundamental-domain bound since $`\lambda'_3\ll H^2\delta`$ and $`B_2\lambda'_3\ll L^{1/2}`$.

Sum over the $`B_2^3`$ cosets for each such column, and bound the other columns by (6). Uniform cosets give the desired average because the long index coefficients generate modulo $`C`$. More explicitly, uniform columns of $`\Gamma_t`$ modulo $`B_2 C`$ give this same average for our function by its invariance, and their combination with those coefficients is uniform modulo $`C`$ in the image of $`\Gamma_t`$. Short columns only translate that law. Summing the resulting upper bounds over the choices of $`D_i`$ uses the same average law for every choice.

Put $`A_*=(a_1,a_2,a_3,a_4)`$ and $`M_*=\operatorname{lcm}(c_1,\ldots,c_4)`$. Coprimality gives $`(A_*,M_*)=1`$ and the primitive normal to $`\Gamma_t`$ has entries $`a_i M_* /(A_* c_i)`$. Indeed at every prime of $`M_*`$ take a denominator with largest valuation. The image modulo $`C`$ is the whole kernel of this primitive row by elementary integral operations, of size $`C^3`$. Thus the averaged multiplicity after summing all four $`D_i`$ is bounded by

```math
\frac1{C^3}\sum_{\substack{\lambda\bmod C\\
\sum (a_i/A_*)\lambda_i=0\bmod C}}
\prod_i W_C(\lambda_i),\qquad
W_C(l)=\sum_{D\mid(C,l)} \varphi(C/D)/(C/D). \tag{7}
```

We dropped the upper bounds on $`D_i`$. In fact taking $`\eta_i=c_i\lambda_i`$ requires vanishing of $`M_*\sum(a_i/A_*)\lambda_i`$, and orthogonality requires the same with $`A_*`$ replacing $`M_*`$. These are equivalent to the one displayed condition.

For $`p^e\parallel C`$ the local weight on a uniform argument is

```math
(1-1/p)(1+r)+p^{-1}1_{\{r=e\}},\qquad r=\min(e,\nu_p(l)).
```

Its mean is one, its fourth moment is bounded and the third absolute moment of its difference from one is $`O(1/p)`$. The factors in (7) multiply over primes. If $`p\nmid\prod a_i`$ then any three arguments at this prime are independent uniform. Expanding about one, the only possible nonconstant term is the product of all four differences. Its expectation in absolute value is $`O(p^{-2})`$ because one can use Cauchy on the two pairs, then use pairwise independence and the $`O(1/p)`$ second moment of each difference. At the remaining primes express one argument as a linear combination of the other three uniform ones using a unit coefficient. It has valuation distributed as a shift of a uniform valuation, capped at $`e`$, with shift at most $`\nu_p(\prod a_i)`$. Hölder therefore gives an upper bound $`O((1+\nu_p(\prod a_i))^4)`$ at this prime. This also covers the combination identically zero modulo $`p^e`$. The product bound for (7) is $`H^{o(1)}`$ by the ordinary divisor estimate, proving the claim.

## 3. Summing the ratios

The following improvement on (3) of [the large denominator count](high.md#3-a-large-residual-denominator) holds,

```math
\sum_t\frac1{D_t}\ll H^4\delta(H\delta)^{o(1)}.
\tag{8}
```

Indeed $`D_t\ge M_* \max_i |a_i/A_*|/(2H\delta)`$. For fixed $`A_*`$ the sum of $`1/\max_i|a_i/A_*|`$ over numerator choices is $`O((H/A_*)^3)`$ by counting shells. Sum over $`A_*`$ and use $`\sum_{m\le(2H\delta)^4}\tau(m)^4/m\ll(H\delta)^{o(1)}`$ for the denominator choices.

For tuples $`t`$ admitting a full integral relation of length at most $`10 M_2`$, the proof of [the affine estimate](affine.md#2-counting-coordinate-columns), with $`k=1,r=0`$, gives

```math
\sum_t 1/P_t\ll H^{4-\eta}\delta^2 \tag{9}
```

whenever $`\delta\le H^\kappa`$ and $`H\ge2`$. In that proof the full condition means all entries of the relation are nonzero. The only use of axis deletion there is to ensure the indicated short full relation. For the other tuples $`\lambda'_3\gg M_2`$ by the finite combination argument of that proof. Since $`M_1\gg L\gg\lambda'_3`$, (6) has $`P_t\gg D_t M_2`$ on these tuples and $`P_t\gg D_t`$ on all tuples.

At fixed $`v,H,\delta`$ let

```math
J_\delta=\frac1N\sum_w P(z)^4
```

on all partners under consideration with this $`\delta`$. Since $`z\asymp C\delta`$ and distinct partners give distinct $`z`$, we may pay $`O(U\delta)`$ times the normalized fourth moment on residues. Equations (5) and (6), after summing the fourth roots over $`Z`$ using rapid decay, give

```math
J_\delta\ll H^{o(1)}\frac{1}{H^4\delta^3}
\sum_t \frac1{P_t} \tag{10}
```

up to a negligible truncation error. For $`\delta\ge H^\kappa`$ take (8), giving $`(H\delta)^{o(1)}/\delta^2`$. For $`\delta\le H^\kappa`$ and $`K_v\ge H^\kappa`$ we use $`M_2\gg K_v^{1/(d-1)}`$ and (8),(9), obtaining for $`H\ge2`$

```math
J_\delta\ll H^{o(1)}\left(H^{-\eta}/\delta+
  H^{-\kappa/(d-1)}/\delta^2\right).
```

Thus $`\sum_\delta J_\delta`$ away from (1) saves a power of $`H`$, and at each bounded $`H`$ the $`\delta`$ tail tends to zero uniformly. Hölder applied to all these $`\delta`$ together bounds the normalized sum of the positive contributions since each partner belongs to just one group. We can first restrict $`H`$ and then $`\delta`$ to fixed ranges with arbitrarily small cost, uniformly in the auxiliary cutoffs.

## 4. Bounded parameters

Use the auxiliary weights only up to their error here, going back to the actual winning pairs. For each fixed $`H,\delta`$ and ratio the physical contribution at a pair is bounded by a constant independent of $`P`$ and $`T`$. Indeed the ratio specifies $`u`$ uniquely, and the possible $`Bj`$ for that $`u`$ lie in a coset of $`\Lambda_{v,D}`$ with growing shortest length. Thus the positive contribution of the excess weights in these finitely many cases is $`O(1/P)`$ with a constant depending on the chosen height and $`\delta`$ cutoffs.

By (2), a contributing first winner shares its center with an integer

```math
c b j-a_1\delta w,\qquad |Bj|\le A_0.
```

Indeed $`v\mid m(c b j-a_1\delta w)`$ since $`D\mid m`$ and $`z=w\delta/\gamma`$. If this integer is zero, the [fixed progression argument](../slope-palm/ratio.md#3-fixed-heights) gives only $`o(N)`$ choices of $`w`$. Otherwise at each fixed $`w`$ the nonzero integers in question belong to boundedly many generalized progressions of fixed rank and volume $`O(N)`$ and have size $`O(M)`$. Apply [the coincidence bound](../progressions/coincidence.md) to the first winners, taking a sufficiently wide fixed window at the progression speeds since $`v\asymp M`$. It gives

```math
\frac1N\sum_v\Pr_{m\bmod v}(\text{such a winning coincidence})
  =o(1)
```

uniformly in $`w`$. This event depends only on $`(m,v)`$ for fixed labels. Thus [the marked pair estimate](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers), allowing the gcd test to depend on both labels, gives a vanishing weighted contribution for the pairs in the enlarged fixed error window. This completes the treatment of the bounded parameters by choosing the finite ranges first, then $`P`$ large.
