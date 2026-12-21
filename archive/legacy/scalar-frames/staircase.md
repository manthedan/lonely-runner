# Successive prime cutoffs and a common list

[Main results and proof index](README.md)

Use [the setting and divisibility condition (2)](README.md#1-setting-and-profiles) with the set of primes $`\mathcal P`$, unit density $`\mathfrak c`$, full horizontal profile $`f`$ and averaged profiles $`F,F_d`$. We prove that for almost every $`0<s<1`$ there is a probability law on finite subsets $`A\subset\mathbb N`$ such that

```math
\Pr(m\in A)=F_{d(m)}(ms),\qquad
\Pr\big(\forall t\in\mathbb R/\mathbb Z\
\exists m\in A:\|mt\|\le s\big)=1. \tag{1}
```

The law need not be the original pattern law. We obtain it by taking weak limits over longer and longer prefixes of unit residues. At any finite collection of lines the prefixes can end at different primes. Each line keeps exactly its prescribed marginal. This permits successive limits even for patterns which depend strongly on the smallest prime dividing the root.

## 1. Line functions

We specify the input from [the single-factor argument](../colored-factors/one.md#5-conditional-bits) and [the coefficient law](../nil-marks/coefficients.md#3-the-limiting-measure). Use the grid of step one on columns $`(j,n)`$, with physical coordinates $`(j/N,N(j\theta+n))`$ for uniform $`\theta`$ modulo $`N!`$, at all fixed principal levels. Include the ordinary data and the structured extension $`\mathcal Z`$ of that argument. For each finite $`D\subseteq\mathbb N`$ consider the event of missing the selection at all multiples in $`D`$ of a given column. Its conditional probability on $`\mathcal Z`$ is represented at a nonzero integral frame position $`c`$ of positive horizontal coordinate by

```math
H_D(x_c,J_c,R_c z). \tag{2}
```

Here $`x_c`$ is its physical horizontal position, $`J_c`$ its original horizontal index at all profinite levels, and $`R_c z`$ the one-variable restriction along $`u c`$ of the coefficient observation in frame coordinates. The variables $`z`$ and $`R_c z`$ are read at a countable family of finite stages, described below. Use the letter $`v`$ for an abstract variable with the law $`\nu`$ of $`R_c z`$, independent of the ordinary data. Different lines need not have independent coefficient restrictions. The events on different rational lines **are** conditionally independent given $`\mathcal Z`$.

Here are details justifying this common representation.

* Take the countably many approximations from [the horizontal splitting](../colored-factors/one.md#1-splitting-a-horizontal-test) for the missing patterns, on increasing compact horizontal boxes. Use increasing finite families of the polynomial nilmanifold tests in these approximations. In each added factor, [retain the previous independent scalars](../nil-marks/reduction.md#2-independent-scalar-coefficients) during the [reduction](../nil-marks/reduction.md#3-reduction-along-the-lower-central-series). Extend the previous scalar directions to the new targets, with each new scalar direction projecting to zero in the old targets. Since the generators project onto their predecessors, each new coefficient group projects onto the old one degree by degree. A sufficiently fine new lattice maps into any required old lattice by clearing denominators of the rational projections. Use cofinal levels throughout. These projections commute with restriction to $`u c`$. Conditional on the whole ordinary data, the observations are compatible Haar points in their respective coefficient spaces. This follows by first keeping any finer ordinary level, then using conditional expectation limits. Thus one can use the inverse limits of these compact metrizable spaces and their Haar laws. Denote the coefficient space in frame variables by $`\mathcal U`$, and its one-variable counterpart by $`\mathcal V`$.
* Restriction onto the one-variable group takes the group and the lattice onto the corresponding group and lattice at a primitive $`c`$. Indeed substitution of an integral linear form taking value one at $`c`$ provides a section. At a multiple, compose with the polynomial substitution $`T_m:u\mapsto mu`$. This maps the lattice into itself and acts surjectively on the group. Thus the restricted law is $`\nu`$ for every $`c`$, and $`T_m`$ preserves $`\nu`$. By [the observation formula](../nil-marks/coefficients.md#2-the-observation) each approximating reading at $`c`$ depends continuously on $`x_c`$, on a finite residue of $`J_c`$ and on a finite stage of $`R_c z`$. The physical and periodic factors of that formula are retained here.
* The resulting limits are measurable functions $`H_D`$ of the three arguments, common to all $`c`$. For clarity, convergence of the approximations at the first basis column suffices to take limits in measure locally for $`dx\,dJ\,d\nu`$. Its horizontal position has a smooth positive marginal on suitable real frame charts covering the positive axis. Its original horizontal residue is the first entry of a uniform primitive pair, with distribution equivalent to $`dJ`$. Indeed two independent Haar entries conditioned to have no common prime give such a pair. The conditional probability of this condition at a given first entry is $`\prod_{p\mid J}(1-1/p)>0`$ almost everywhere. Any fixed nonzero $`c`$ has horizontal marginal absolutely continuous in these three variables, including after multiplication by an integer. The same approximations therefore give (2) there by uniqueness of limits. For imprimitive positions, the horizontal residual remains orthogonal on multiples by imposing the congruence and dividing the index in the test, as in [the one-line calculation](../diagonal-frames/diagonal.md#one-line-information). One may work chart by chart on compact sets and exhaust.
* The functions are consistent void probabilities of a law on a binary sequence for almost every $`(x,J,v)`$, by the ordinary identities for conditional probabilities and the equivalence at the first basis column. In particular $`H_\varnothing=1`$. Reading a pattern on a multiple of that column gives

```math
H_D(mx,mJ,T_m v)=H_{mD}(x,J,v),\qquad
\int H_{\{m\}}(x,J,v)\,d\nu(v)=1-f(mx,mJ). \tag{3}
```

The second identity uses the [one-column law](../grid-lines/pairs.md#1-horizontal-profiles), including for imprimitive positions. All statements hold simultaneously for countably many displayed choices.

We will change the coefficient measure at one finite stage. Use [the concentration of a coefficient fiber](../diagonal-frames/diagonal.md#3-concentrating-a-coefficient-fiber), multiplying the uniform density in a logarithm cube so all monomial coordinates except those of $`X_1^b`$ are independently uniform on $`[0,\xi)`$ in scaled units instead of $`[0,1)`$. This absolutely continuous change preserves the entire marginal law $`\nu`$ of every $`R_{(m,n)}z`$ with $`m\ne0`$. At the chosen stage this follows by the triangular coordinate calculation there. For later stages use the same restriction-fiber argument there, since the projections are onto and commute with the integral sections at primitive positions. At multiples again use $`T_m`$. In particular the preservation holds for every $`H_D`$ individually on every such line, also with all ordinary levels retained. At the chosen stage the restricted variables at $`(m,n)`$ and $`(m,0)`$ become uniformly close for each fixed pair as $`\xi\downarrow0`$.

## 2. A comparison on finitely many slopes

Fix a compact interval $`I\subset(0,1)`$ of positive length. Use independent uniform $`s\in I`$ and $`0<t<1`$. At an integer cutoff $`T`$ take the finite set of slopes $`r=n/m`$ for $`1\le m\le T`$ and $`-m-1\le n\le1`$ integral. At each slope put

```math
D_r=D_r(s,t)=
  \{1\le m\le T: mr\in\mathbb Z,\ |mt+mr|\le s\}.
```

These are exactly the first indices on the common diagonal, grouped by rational line.

Take profinite indices $`(\alpha,\beta)`$ independent of $`s,t`$, with law absolutely continuous relative to the primitive pair law. On $`\mathcal P`$ take $`\alpha_p`$ uniform on the units and $`\beta_p`$ uniform in $`p^{L_p}\mathbb Z_p`$ independently across entries and primes, with $`L_p\ge0`$ finitely supported. This is absolutely continuous since $`\mathfrak c>0`$. Independently on the complementary primes take any law of the pair invariant under simultaneous multiplication by all units there, subject to the absolute continuity just imposed. Require $`\beta`$ divisible by the denominators of all slopes, and write $`J_r=\alpha+r\beta`$. Each $`J_r`$ has absolutely continuous law relative to $`dJ`$, since the same holds for independent unrestricted Haar coordinates with the indicated divisibility restriction. We claim

```math
\mathbb E_{s,t,\alpha,\beta,v}
\prod_r H_{D_r}(s,J_r,v)\le \tau_T, \tag{4}
```

where $`v`$ is one common independent variable of law $`\nu`$. Here $`\tau_T`$ depends on $`I,F,\mathcal P`$ and tends to zero as $`T\to\infty`$, uniformly over the above choices.

Use the ordinary lattice frame

```math
(m,n)\longmapsto (ms+u z',z'),\qquad z'=(mt+n)/s,
```

with $`u`$ independently uniform in $`(0,\xi)`$, $`\xi<\min I/2`$. As in [the diagonal comparison](../diagonal-frames/diagonal.md#4-ordinary-frame-changes-and-the-tail), this is an absolutely continuous change of real frame measure. The first row of residues is changed to $`(\alpha,\beta)`$ with the other entries taken conditionally. The candidate positions are exactly $`m\ge1`$, $`|mt+n|\le s`$. Almost surely there is a selected candidate under the original law. Indeed first restrict to a compact horizontal window away from zero in the marked limit. Its boundaries are null for the lattice law. The cost in the prelimit of omitted labels is at most twice their number divided by $`N`$, which can be made arbitrarily small by tightness and the trivial count near zero. Thus the same almost-sure assertion holds after the absolutely continuous frame changes and any fixed coefficient change of §1.

For every candidate position the conditional mean of its bit given ordinary data is still $`f(ms+u z',m\alpha+n\beta)`$, since its coefficient restriction law was preserved and (3) holds. After averaging the residues, [unit averaging](README.md#1-setting-and-profiles) replaces $`f(x,J)`$ by $`F_{d(J)}(x)`$ since $`J=m\alpha+n\beta`$ has absolutely continuous law invariant under all units. We bound the expected count with $`m>T`$ by

```math
\tau_T=\frac{C_I}{\mathfrak c}\int_{x>T\min I/2} F(x)\,dx.
```

Here are details of the [uniform tail argument](../diagonal-frames/sparse.md#uniformity-in-all-the-exponents). At additive Haar almost every $`J`$ define

```math
M(n,J)=\prod_{p\in\mathcal P}p^{\min(v_p(J),L_p+v_p(n))},
  \qquad v_p(0)=\infty.
```

This is finite almost surely. At the primes of $`\mathcal P`$ the density of $`m\alpha+n\beta`$ relative to additive Haar is at most

```math
\mathfrak c^{-1}M(n,J)\mathbf1_{\{M(n,J)\mid m\}}.
```

Indeed when $`v_p(m)<L_p+v_p(n)`$ the required valuation equals $`v_p(m)`$ and the density there is $`p^{v_p(m)}/(1-1/p)`$. Otherwise the law is uniform on $`p^{L_p+v_p(n)}\mathbb Z_p`$. Multiplication gives the bound, also on the infinite product since the local densities are dominated in product by $`m/\mathfrak c`$. Outside $`\mathcal P`$ the averaged profile needs no coordinates.

For each $`m,n`$ the range in $`t`$ has length at most $`2/m`$ even allowing any $`s\in I`$, and the derivative of $`x=ms+u z'`$ in $`s`$ is at least $`m/2`$ on the candidate window. Hence the weight after the change of variables is $`O_I(m^{-2})`$. At fixed $`x,J`$,

```math
\sum_{|n|\ll_I x}
\sum_{\substack{m\asymp_I x\\ M(n,J)\mid m}}
M(n,J)m^{-2}\ll_I 1
```

on the contributing range, since the inner count is $`O_I(x/M(n,J))`$. Now integrate $`F_{d(J)}(x)`$ against additive Haar to get the stated tail bound.

For a slope $`r=n_0/m_0`$ in lowest terms with $`m_0>0`$ write $`c=(m_0,n_0)`$. The original conditional probability of missing all the initial candidates is

```math
\prod_r H_{D_r/m_0}(x_c,m_0 J_r,R_c z),
```

with an empty factor interpreted as one. This conditional formula persists because the densities changing the law are measurable from $`\mathcal Z`$. Its changed expectation is at most $`\tau_T`$ since a miss requires a tail hit.

Approximate each of these finitely many functions for fixed $`T`$ and the fixed law of $`(\alpha,\beta)`$ by continuous functions with values in $`[0,1]`$ on one sufficiently fine stage and residue level, on compact horizontal windows. Errors in the expectation can be made arbitrarily small both at the displayed arguments and at

```math
(m_0s,m_0J_r,T_{m_0}v).
```

In fact the physical densities on these windows are bounded uniformly for small $`\xi`$ by the same derivative bound, and the residue law is fixed and absolutely continuous. The coefficient marginals for both evaluations are exactly $`\nu`$ at every stage, conditional on the ordinary data. Continuous cylinder approximation in $`L^1`$ for the corresponding product dominating measures therefore suffices. There is no uniformity requirement here over the laws of $`(\alpha,\beta)`$.

Make the coefficient change at this chosen stage and take $`v=R_{(1,0)}z`$. As $`\xi\downarrow0`$ the approximations at the two arguments approach each other uniformly by §1, since $`T_{m_0}v=R_{(m_0,0)}z`$ and the residue arguments agree. The expectation at the second arguments uses the same independent uniform $`v`$ for every $`\xi`$. Send the approximation errors to zero and apply (3) to obtain (4).

## 3. Successive prime cutoffs

Use $`\Omega=\prod_p\mathbb Z_p^\times`$ with the product of uniform unit probabilities. For $`\omega\in\Omega`$ and an integer $`R\ge2`$, define

```math
H_{D,R}(s,\omega,v)=
  \int H_D(s,J,v)\,
\prod_{\substack{p>R\\p\notin\mathcal P}}dJ_p,\qquad
J_p=\omega_p\ (p\le R\text{ or }p\in\mathcal P).
```

Each input law of $`J`$ here, after averaging over $`\omega`$, is absolutely continuous relative to $`dJ`$. On one sequence of $`R\to\infty`$ take weak-star limits in $`L^\infty(ds\,d\omega\,d\nu)`$ simultaneously for all finite $`D`$, denoted by $`G_D`$. This uses separability of $`L^1`$ on the indicated product. All finite linear inequalities expressing that the $`H_D`$ are consistent void probabilities pass to $`G_D`$, as does

```math
\int G_{\{m\}}(s,\omega,v)\,d\omega\,d\nu(v)
  =1-F_{d(m)}(ms). \tag{5}
```

Indeed for each finite $`R`$ the law of $`mJ`$ before taking the weak limit is absolutely continuous and invariant under all units, with $`d(mJ)=d(m)`$. Apply (3) and unit averaging before taking the limit.

We prove

```math
\mathbb E_{s,t,\omega,v}
\prod_r G_{D_r}(s,\omega,v)\le\tau_T \tag{6}
```

at each fixed $`T`$, with one common $`\omega`$. List the slopes as $`r_1,\ldots,r_b`$. Choose integers $`R_1<\cdots<R_b`$ from the sequence, with $`R_1>b`$ large enough that the slopes are integral and pairwise distinct modulo every prime $`p>R_1`$.

Construct an ordinary pair $`(\alpha_p,\beta_p)`$ locally at each $`p`$ as follows, independently over the primes. Call row $`i`$ active at $`p`$ if $`p>R_i`$ and $`p\notin\mathcal P`$.

* For $`p\le R_1`$ or $`p\in\mathcal P`$ use a uniform unit $`\alpha_p`$ and set $`\beta_p=0`$.
* For $`p>R_1`$ outside $`\mathcal P`$ give each active $`i`$ probability $`1/p`$ of being chosen, with the remaining probability assigned to no choice. If no row is chosen take the same rule as at the small primes. If $`i`$ is chosen, take $`\beta_p`$ uniform on the units and independently sample $`J_{i,p}`$ uniformly on $`p\mathbb Z_p`$. Set $`\alpha_p=J_{i,p}-r_i\beta_p`$.

Every pair is primitive. Define $`J_i=\alpha+r_i\beta`$. In the second alternative every $`J_{j,p}`$ with $`j\ne i`$ is a uniform unit, since $`r_j-r_i`$ is a unit and $`J_{i,p}\equiv0\bmod p`$. Thus $`J_i`$ has **exactly** the uniform unit law through $`R_i`$ and on $`\mathcal P`$, and independent Haar coordinates elsewhere. Its marginal is unaffected by any of the other cutoffs.

Although this pair law can be singular, (4) holds for it. To see this, keep the construction only through prime $`P\ge R_b`$. Replace each zero $`\beta_p`$ there by a uniform variable in $`p^A\mathbb Z_p`$ for $`A`$ large enough that all $`r_i\beta_p`$ are divisible by $`p`$. This preserves the one-row unit laws in those cases. Beyond $`P`$ use the ordinary independent primitive pair law outside $`\mathcal P`$, and independent uniform $`\alpha_p`$ on units and additive Haar $`\beta_p`$ on $`\mathcal P`$. These changes give an admissible absolutely continuous pair in (4), including the unit invariance and divisibility of $`\beta`$ by the slope denominators. At each prime above $`P`$ outside $`\mathcal P`$ the law of $`J_{i,p}`$ has density at most $`(1-1/p^2)^{-1}`$ relative to Haar, by dropping the primitive condition in the numerator. At primes of $`\mathcal P`$ the row law has density bounded by $`(1-1/p)^{-1}`$. Thus for fixed cutoffs, the modified and original row marginals are all dominated by a fixed constant times additive Haar. Approximate each $`H_D`$ in $`L^1`$ for additive Haar by functions of finitely many prime coordinates to finite precision, allowing arbitrary dependence on $`s,v`$. For those functions the joint evaluations agree in law for all sufficiently large $`P,A`$. This proves the extension of (4).

Now let $`R_b`$ tend to infinity with earlier cutoffs fixed, then $`R_{b-1}`$, and so on. We justify each replacement separately. After the rows above $`i`$ have been treated, the local construction uses just the cutoffs through $`R_i`$. Row $`i`$ uses $`H_{D_{r_i}}`$ and has Haar tail beyond $`R_i`$ outside $`\mathcal P`$. Each already treated row $`j>i`$ uses $`G_{D_{r_j}}`$ with an all-unit input $`J_j`$ from the construction in which it is never active. Thus these rows have fixed unit marginals at every prime. The untreated rows $`j<i`$ have their original fixed marginals.

Approximate every factor except row $`i`$ in $`L^1`$ by functions using only primes through a fixed $`P_0`$ in their row inputs. Errors are uniform in $`R_i`$ by those fixed marginals. There are only finitely many $`D_r`$ to consider. For $`R_i>P_0`$, conditional on the local data through $`P_0`$ and on $`s,t,v`$, integrating out the tail of row $`i`$ above $`R_i`$ outside $`\mathcal P`$ replaces its factor by $`H_{D_{r_i},R_i}(s,J_i,v)`$, using the unit prefix through $`R_i`$ and its unit coordinates on $`\mathcal P`$. Equivalently, in this last expression use the construction with row $`i`$ never active. It gives exactly the same joint input through $`R_i`$ and on $`\mathcal P`$, and extends $`J_i`$ to an all-unit sequence. This construction is independent of $`R_i`$.

The weak-star limit now replaces this last function by $`G_{D_{r_i}}(s,J_i,v)`$. Indeed $`J_i`$ in the new construction has law $`d\omega`$ independent of $`s,t,v`$. For each possible value of $`D_{r_i}`$ the other factors and the indicator of this choice can be averaged conditionally on $`(s,J_i,v)`$ to give a fixed bounded test for weak-star convergence. Send the errors in the other rows to zero. This proves the induction step. At the end there are no active rows, so every $`J_i`$ is the same uniform unit sequence. This proves (6).

## 4. Infinite products and the common list

Conditionally on $`(s,\omega,v)`$ let $`A`$ be a random subset of $`\mathbb N`$ with void probabilities $`G_D`$. Such a measurable kernel exists by the finite consistency relations and the countable product extension theorem. By (5) the conditional probability of $`m\in A`$ given $`s`$ is $`F_{d(m)}(ms)`$.

For almost every $`s`$ we have $`\sum_{m\ge1}F_{d(m)}(ms)<\infty`$. Indeed on $`I`$ integrate termwise and substitute $`x=ms`$. The coefficient of $`F_{d(J)}(x)`$ under $`dx\,dJ`$ is bounded by the sum of $`d(J)/(\mathfrak c m)`$ over $`m\asymp_I x`$ divisible by $`d(J)`$, hence is $`O_I(1/\mathfrak c)`$. In particular $`A`$ is almost surely finite. For almost every $`(s,t,\omega,v)`$ we also have

```math
\sum_{m\ge1} (1-G_{\{m\}}(s,\omega,v))<\infty.
```

At each slope $`r`$ let $`D_r^\infty`$ be the increasing union of its finite lists in §2. Denote the corresponding void probability by $`G_{D_r^\infty}`$, using continuity from above of probabilities. The sum of $`1-G_{D_r^\infty}`$ over all slopes is finite almost surely by the union bound, since at each $`m`$ at most two integers $`n`$ satisfy $`|mt+n|\le s`$.

On the other hand (6) and bounded convergence show that the product of these limiting void probabilities is zero almost surely. Indeed for finite $`T`$ insert factors one at unrepresented slopes and use monotonicity, or first compare the limiting product with every finite-cutoff product. An infinite product of positive factors in $`[0,1]`$ with summable deficits is positive. Thus some $`G_{D_r^\infty}`$ vanishes almost surely. All void probabilities refer now to the **same** random set $`A`$. Conditional on the displayed data it therefore contains some $`m`$ with $`\|mt\|\le s`$ almost surely.

Take $`t`$ independently of this set conditional on $`(s,\omega,v)`$. By Fubini, for almost every $`s`$ and almost every $`A`$ we have coverage at almost every time. The set $`A`$ is finite, so its covered set is closed and must be the whole circle. Exhausting $`0<s<1`$ proves (1).
