# Removing a line in the plane

[Main results and proof index](README.md)

## 1. Consequences of equality on the horizontal space

By [Equality and enlargement](rigidity.md), under equality in [the main proof, (C)](README.md) all positive-density parts of higher-dimensional classes are centered and have horizontal dimension two. Fix one such class of unsigned density $`\rho>0`$. Merge any finite prefix of this class integrally and use that horizontal basis as reference. All further parts of the same class have **rational horizontal coordinates only**, with individual bounds on positions and denominators. This follows by transporting their own homogeneous presentations by the bounded isomorphisms of [Bases (1)](bases.md). No offsets are needed. Write

```math
f(x,u),\qquad (x,u)\in\mathbb R^2\times\mathbb A_f^2,
  \quad 0\le f\le1,\quad \int f=2\rho
```

for the sum of the signed index densities. Its contribution to the full observation, with $`M`$ the real three-dimensional basis and $`\gamma`$ its finite orientation, is

```math
F(M,\gamma)=
  \sum_{(j,n)\in(\mathbb Q^2\times\mathbb Q)\setminus\{0\}}
f(x,u)\mathbf1_{s\in\widehat{\mathbb Z}}\mathbf1_{|z|\le1},
  \qquad M(j,n)=(x,z),\quad \gamma(j,n)=(u,s).
\tag{1}
```

We shall prove the following two claims for the **same** reference.

```math
F(M,\gamma)\ge 2\rho\quad\text{almost surely},\qquad
\sum_{j\in\mathbb Q^2\setminus\{0\}}f(Aj,Uj)=2\rho
  \quad\text{almost surely}. \tag{2}
```

Here $`(A,U)`$ is the random horizontal pair of [Equality and enlargement](rigidity.md), with $`A`$ a unimodular basis and $`U`$ uniform in $`\mathrm{GL}_2(\widehat{\mathbb Z})`$. The joint equivalence is simultaneous right action of $`\mathrm{SL}_2(\mathbb Z)`$.

The first assertion is [the main proof, (E)](README.md) for this presentation, using $`\rho`$ locally for its unsigned density. For the second, begin with any fixed finite selection of the rational parts.

Keep the comparison maps already used to express a finite selection in the reference. Enlarge the reference horizontal lattice by the sum with those transported horizontal lattices. The functional is integral on the sum, and the index is bounded. Normalize the covolume by a bounded scalar as usual. Let $`g`$ denote the selected density in reference coordinates and $`g'`$ the integral one in the new system. The $`T,R`$ calculation of [Equality and enlargement §2](rigidity.md) gives

```math
g'(Tx,Ru)=g(x,u),\qquad
\operatorname{supp} g\ \subseteq\ \{(x,u):Ru\in\widehat{\mathbb Z}^2\}
```

up to null sets, with representatives chosen accordingly. Indeed $`R_N`$ is integral on the old lattice, and sends each selected rational column to an integer column. For the linear pair $`(A,U)`$ of (2) there,

```math
\sum_{j'\in\mathbb Z^2\setminus\{0\}}g'(A'j',U'j')
  =\sum_{j\in\mathbb Q^2\setminus\{0\}}g(Aj,Uj).
```

Use $`j'=Cj`$. A nonzero summand on the right requires $`RUj=U'Cj`$ integral, and hence $`Cj\in\mathbb Z^2`$. Conversely each integer $`j'`$ has a rational preimage. By [Equality and enlargement (3)](rigidity.md) the rational sum of the selected parts is therefore at most $`2\rho`$ almost surely. Exhaust the parts and use monotone convergence. The full horizontal sum has expectation $`\int f=2\rho`$ by [Horizontal (9)](horizontal.md), proving (2).

## 2. A fixed ray with a uniform positive contribution

Write $`\widehat{\mathbb Z}_{\mathrm{prim}}^2`$ for the columns that are primitive at every prime, a set of finite Haar measure $`1/\zeta(2)`$. For $`m\in\mathbb Q_{>0}`$ let $`g_m(r)`$ be the average of $`f(x,u)`$ over uniform directions of $`|x|=r`$ and the uniform probability on $`m\widehat{\mathbb Z}_{\mathrm{prim}}^2`$. These finite orbits have volume $`m^{-2}/\zeta(2)`$ and exhaust up to null sets. Hence

```math
\sum_{m>0,\ m\in\mathbb Q}
  \frac1{m^2}\int_{\mathbb R^2}g_m(|x|)\,dx=2\rho\zeta(2).
\tag{3}
```

The positive half of the first axis, $`j=m e_1`$ in (2), is bounded by the full count. Average over $`U`$ and over real rotations. Since the projection of Haar on real bases onto the length of their first column is equivalent to Lebesgue measure on $`(0,\infty)`$ locally, we get

```math
G(s):=\sum_{m>0,\ m\in\mathbb Q} g_m(ms)\le 2\rho
  \quad\text{for a.e. }s>0. \tag{4}
```

The horizontal identity can be lifted to Haar almost every real basis by countably many changes of basis.

We need a positive mass on some ray bounded below **independently of the size of the integral prefix**. Fix a single old part of positive density. In its own horizontal model its sum has positive mean, so with some positive probability the contribution on one primitive direction, including its integral multiples of both signs, exceeds $`2c`$ for a fixed $`c>0`$. Such a direction exists by countability. When this part is included in any larger merged integral prefix, [Equality and enlargement (2)](rigidity.md) identifies its sum term by term, with an old column $`j`$ sent to $`Cj`$ in the enlarged system. Thus the property that **some** rational line carries contribution $`>2c`$ still has positive probability in the new horizontal model. The old columns on one line remain on a line. This assertion does not require a common lower bound for the probability or the particular direction across prefixes.

Choose our reference prefix large enough that its omitted unsigned density $`\kappa`$ in this class is as small as desired in terms of $`c`$ alone. In particular

```math
\int_{u\notin\widehat{\mathbb Z}^2} f(x,u)\,dx\,du\le2\kappa. \tag{5}
```

Fix this representation and extract the limiting data in (1)–(4). By countability and a fixed right basis change we may select a positive-measure set on which the first axis carries at least $`2c`$. Consequently we can use an auxiliary law $`\mathcal D`$ on $`(A,U)`$ with bounded density on a compact set of real bases times uniform finite orientations, depending on only finitely many primes of $`U`$, such that

```math
\mathbb E_{\mathcal D}
\sum_{j\in\mathbb Q^2,\ j_2\ne0} f(Aj,Uj)\le 2\rho-c. \tag{6}
```

Indeed restrict first to a compact chart of positive measure, then approximate the event by finite-coordinate events, using (2) to bound the count. No uniform bound on the density of $`\mathcal D`$ is required.

We will take $`h`$ uniform in $`(1+\delta,1+2\delta)`$ and write $`A_h=h^{-1/2}A`$. With $`\delta>0`$ small enough, (6) holds with $`A_h`$ and with $`3c/4`$ in place of $`c`$. This follows by continuity of real dilation in $`L^1(dx\,du)`$ and the horizontal unfolding applied to the absolute error, since the chosen real chart is compact and the density is bounded. The compact set can be covered by finitely many standard lattice charts.

## 3. A singular horizontal block at just one prime

Use the real basis of [Horizontal §3](horizontal.md) with no offsets,

```math
x=A_h j+v n,\qquad z=\beta^T x+h n,
```

where $`v`$ is uniform in the fundamental parallelepiped of $`A_h`$, and $`\beta`$ is uniform in $`[-\epsilon,\epsilon]^2`$ independently. We will choose $`\epsilon>0`$ sufficiently small after $`\delta`$. Fix a prime $`p`$ outside the finite dependence of $`\mathcal D`$. Take a cutoff $`P\ge p`$ also including all those primes. At every $`l\le P`$ other than $`p`$ impose the unit condition [Horizontal (8)](horizontal.md). At $`p`$ instead impose that the top left block of the $`\mathrm{SL}_3(\mathbb Z_p)`$ orientation belongs to

```math
\mathrm{GL}_2(\mathbb Z_p)\operatorname{diag}(p,1).
```

In this open set of positive probability the first column of the block is divisible by $`p`$ and after division the two columns form an invertible matrix. Such a block can be completed, for instance for $`\operatorname{diag}(p,1)`$ by completing its first and last rows and columns with a determinant-one two-by-two block. Conditionally the top left block has the form $`U_p\operatorname{diag}(p,1)`$ with $`U_p`$ uniform invertible by left invariance. At the other restricted primes the block is $`U_l`$ uniform invertible. Tilt the real basis and these ordinary finite blocks by the density of $`\mathcal D`$. Above $`P`$ leave the orientation unconditioned. All these tests are absolutely continuous in the full observation, so $`F\ge2\rho`$ under them.

We split (1) into $`n\ne0`$ and $`n=0`$. All contributions are nonnegative. We first bound the former **uniformly in $`p`$ and in the density of $`\mathcal D`$**.

## 4. Nonzero vertical coefficients

For $`n\ne0`$, the horizontal unfolding [Horizontal (9)](horizontal.md) works at fixed real $`A`$ and given the ordinary upper left blocks at the finitely many primes used in $`\mathcal D`$. Only invariance under right horizontal shifts $`j\mapsto j+b n`$ is needed, and these preserve the upper left blocks. At an ordinary conditioned prime, given its invertible upper left block, the row $`w`$ in the inverse vertical equation of Section 4 there is still unrestricted uniform by applying left lower shears, which vary the last row below the fixed block. At the exceptional prime $`p`$, $`v_p(\Delta)=1`$ and $`w`$ is uniform primitive, by left invariance under $`\operatorname{diag}(S,(\det S)^{-1})`$ and transitivity. Thus (10)–(11) there apply with $`e_p=1`$ forced and with an extra factor $`(1-p^{-2})^{-1}`$ in $`C_P`$. Explicitly if $`q`$ is the finite denominator of $`u`$, the bound on the contribution per unit $`f(x,u)\,dx\,du`$, after summing $`n\ne0`$, is at most

```math
h C_P (1-p^{-2})^{-1}\,
\mathbb E_{D',\beta}\left[
  b \sum_{a\in\mathbb Z\setminus\{0\}}
\mathbf1_{|\beta^T x+h b a|\le1}
\right],\qquad b=D'/q>0,
\tag{7}
```

where $`D'`$ is an integer as there, with the additional possible factor $`p`$ when $`u`$ is divisible by $`p`$. The local products are justified exactly as in [Horizontal §4](horizontal.md), the one extra prime costing only a fixed factor for the convergence of cylinder integrals.

To bound (7) set $`t=\epsilon|x|`$. At most $`2(1+\sqrt2\,t)/(hb)`$ nonzero integers can contribute. Each indicator has expectation at most $`\min(1,\sqrt2/t)`$ by conditioning on all but the longest shear coordinate, with bound one at $`t=0`$. Thus after multiplying by $`h b`$ the mean count is at most six. Since $`C_P(1-p^{-2})^{-1}\le\zeta(2)`$, we may take the absolute constant $`10`$ below. For integral $`u`$ the mesh parameter $`b`$ is an integer, so no nonzero summand occurs when $`2\epsilon |x|<\delta`$. Hence the entire contribution from $`n\ne0`$ is at most

```math
C\left(2\kappa+\int_{2\epsilon |x|\ge\delta} f(x,u)\,dx\,du\right) \tag{8}
```

with $`C=10`$ (take $`\delta<1/4`$). Choose the original $`\kappa`$ so small in terms of $`c`$ that the first term is below $`c/10`$, and now take $`\epsilon`$ so small that the second is below $`c/10`$. Neither choice uses $`p`$.

## 5. The horizontal terms at this prime

For fixed $`p,\delta,\epsilon`$, let $`P\to\infty`$. In the $`n=0`$ contribution we may take all other upper left blocks invertible and uniform subject to $`\mathcal D`$. Denote the resulting top left block by

```math
U C_p,\qquad (C_p)_p=\operatorname{diag}(p,1),\quad
(C_p)_l=I\ (l\ne p).
```

Here $`U`$ has the law used in $`\mathcal D`$ together with $`A`$. We justify the limit carefully because specifying the line in the kernel modulo $`p`$ breaks the symmetry used for horizontal unfolding.

### Averaging over the kernel line

Let $`T`$ be the upper left block of $`\gamma_p\in\mathrm{SL}_3(\mathbb Z_p)`$ and let $`\mu`$ be local Haar probability. Define

```math
E=\{v_p(\det T)=1\},\qquad
E_1=\{T\in\mathrm{GL}_2(\mathbb Z_p)\operatorname{diag}(p,1)\}.
```

On $`E`$, the reduction of $`T`$ has rank one. Its kernel line modulo $`p`$ is uniform on $`\mathbb P^1(\mathbb F_p)`$ by right multiplication by $`\operatorname{diag}(S,1)`$, $`S\in\mathrm{SL}_2(\mathbb Z_p)`$. The subevent with kernel $`\mathbb F_p e_1`$ is exactly $`E_1`$, by dividing the first column by $`p`$ and checking the determinant. Thus for nonnegative tests,

```math
\mu(\cdot\mid E_1)\ \le\ (p+1)\,\mu(\cdot\mid E).
\tag{8a}
```

Right horizontal basis changes generally move $`E_1`$. At $`n=0`$, $`k=0`$, [Horizontal (9)](horizontal.md) needs invariance under these changes. Dropping the density of $`\mathcal D`$ alone leaves $`E_1`$ in place. First dominate by (8a). The new law has the requisite symmetry, has $`e_p=1`$, and its inverse last row has primitive horizontal part uniform by left invariance. The primitive density comparison at this prime costs $`(1-p^{-2})^{-1}`$, and $`p^{\min(1,a_p)}`$ costs at most $`p`$ beyond the ordinary denominator factor. All other primes are treated exactly as in [Horizontal §4](horizontal.md). This use of (8a) is confined to approximation errors.

In detail, write $`J_P(g)`$ for the expected $`n=0`$ sum with a nonnegative profile $`g`$ under the original singular test with cutoff $`P\ge p`$, at fixed $`\delta,\epsilon,\mathcal D`$. Write $`q=q(u)`$ for the exact denominator of $`u`$. Drop the bounded density on its compact set of real bases and dominate the integral over this set by finitely many horizontal lattice charts. After (8a), [Horizontal (9)–(11)](horizontal.md) and the shear average give

```math
J_P(g)\le
  C_{\mathcal D}\,p(p+1)(1-p^{-2})^{-1} C_P
\int g(x,u)
  \frac{1+b_P(q u)}{q(1+\epsilon |x|)}\,dx\,du.
\tag{8b}
```

The harmless real factor $`h\le 3/2`$ is included in $`C_{\mathcal D}`$. To see the rough-prime term directly, the forced contribution at $`p`$ to the product $`D'`$ is at most $`p`$. The expected remaining product is at most $`1+b_P(q u)`$, with $`b_P`$ as in [Horizontal §4](horizontal.md). For $`0\le g\le1`$ of finite mass, Hölder with any $`s>3`$ bounds the part of the integral containing $`b_P`$ by

```math
C_{\epsilon,s}\|g\|_1^{1-1/s}
  \left(\mathbb E b_P(U)^s\sum_{q\ge1}q^{2-s}\right)^{1/s}=o(1)
```

as $`P\to\infty`$, where $`U`$ is a Haar integral column. This includes unbounded supports and denominators.

For compact real supports, a bounded denominator and finite-coordinate tests, the $`n=0`$ sum has the stated limit with all ordinary top blocks invertible. Indeed $`u`$ of denominator dividing $`b`$ and $`s`$ integral imply $`j\in b^{-1}\mathbb Z^2`$ by invertibility of the **full** orientation. Only finitely many such $`j`$ are relevant on the compact real chart. For each, finitely many primes determine the test and vertical integrality. The expectations stabilize once $`P`$ includes those primes. On such tests (8b) in the limit bounds the limiting intensity by $`C_{p,\mathcal D}\,dx\,du`$. This bound extends to Borel sets by regularity on each compact range and exhaustion. Now approximate $`f`$ in $`L^1`$ by functions of the indicated kind in $`[0,1]`$. Apply (8b) to the absolute errors, and the limiting intensity bound to the errors in the limiting model. This proves the asserted convergence for the entire $`f`$. No $`p`$-uniform error estimate or absolute continuity of the all-prime test is used.

### Separating the rational directions

Write a nonzero rational column uniquely as $`j=t(a,b)`$ with $`t>0`$ rational, $`(a,b)`$ a primitive signed integer pair. Its real argument in (1) is $`A_h j`$. For the primes different from $`p`$, conditional on their top left blocks the probability of integrality of the original vertical coordinate $`s`$ is the reciprocal of the part of the denominator of $`t`$ prime to $`p`$, since the lower left row is uniform. These restrictions are independent of the other data given the top left blocks.

If $`p\nmid b`$, then at the exceptional prime $`(p a,b)`$ is still primitive. Averaging over $`U_p`$ therefore gives exactly the same finite argument distribution as the ordinary block would, before imposing the vertical-integrality restriction. Dropping that restriction and the height test bounds all these terms by the non-axis sum in (6) at $`A_h`$, hence by $`2\rho-3c/4`$ in expectation.

Suppose $`p\mid b`$, including $`b=0`$. Now $`p\nmid a`$. At $`p`$ the coefficient below the first column of the exceptional block is a unit, since the entire three-by-three orientation is invertible and the first two entries of that column are divisible by $`p`$. Thus $`s`$ can be integral only if $`t`$ is $`p`$-integral. Put

```math
m=p t,\qquad q=\operatorname{den}(m)=\operatorname{den}(t).
```

We have $`p\mid\operatorname{num}(m)`$ in lowest terms. The other primes' vertical restriction costs $`1/q`$. The output finite column belongs to the content orbit $`m\widehat{\mathbb Z}_{\mathrm{prim}}^2`$, as $`(a,b/p)`$ is primitive at $`p`$ and multiplication by $`p`$ is a unit elsewhere. In upper bounds on these remaining terms we may drop the tilt by $`\mathcal D`$ at the cost of a fixed factor, allowing the whole uniform orbit in this assertion. The real basis then has bounded density on a fixed compact set in $`\mathrm{SL}_2(\mathbb R)`$.

Two elementary bounds will be used. For nonzero real $`y`$, the distribution of $`A_h y`$ against such compactly restricted Haar measure has density $`O(|y|^{-2})`$ supported on $`c_1 |y|\le |x|\le C_1|y|`$, with fixed positive constants. Indeed projection to the first column is a submersion on compact charts, and a right rotation taking the direction of $`y`$ to that axis stays in a fixed compact enlargement. Also the average over the real shear of the height indicator at $`n=0`$ is $`O(1/(1+\epsilon |x|))`$ by the longest-coordinate interval.

### The remaining non-axis terms

For $`b\ne0`$ write $`b=p b'`$ and drop coprimality after averaging the finite argument as above. The real input columns are $`m(a/p,b')`$, with $`a\in\mathbb Z`$ and nonzero $`b'\in\mathbb Z`$. At a given $`x`$ the number of possible such columns under the compact comparison is

```math
O\big(p (|x|/m)^2\big)
```

and vanishes unless $`|x|\gg m`$. This follows by counting the two coordinates separately. By the two elementary bounds, the total contribution of these terms is at most a constant times

```math
\sum_{m:\ p\mid\operatorname{num}(m)}
  \frac{p}{q(1+\epsilon m)m^2}
\int_{\mathbb R^2} g_m(|x|)\,dx =o_{p\to\infty}(1). \tag{9}
```

Indeed $`mq\ge p`$ so the extra factor is at most $`1/\epsilon`$, and (3) gives dominated convergence since each numerator is fixed in the sum.

### The axis

For $`b=0`$ we have $`a=\pm1`$. By polar coordinates and the elementary density bounds the expected contribution is at most a fixed constant times

```math
L_p=\sum_{m:\ p\mid\operatorname{num}(m)}
  \frac1{q(1+\epsilon m/p)}
\int_{c_1/p}^{C_1/p} g_m(ms)\,\frac{ds}s. \tag{10}
```

In fact the length of the input is $`m/p`$, so the displayed annulus after substitution $`|x|=ms`$ is exactly the required one, with harmless changes of $`c_1,C_1`$.

The sum of $`L_p`$ over $`P_0\le p<2P_0`$ is bounded independently of $`P_0`$ for fixed test parameters. Indeed for a given $`m>0`$ rational the number of such prime factors of $`mq`$ is at most $`\log(mq)/\log P_0`$, interpreted as zero for $`mq=1`$. Hence

```math
\sum_{\substack{P_0\le p<2P_0\\ p\mid\operatorname{num}(m)}}
  \frac1{q(1+\epsilon m/p)}=O_\epsilon(1)
```

uniformly in $`m`$ and $`P_0\ge2`$, by separating $`m\le2P_0`$ and larger $`m`$ or using $`q(1+\epsilon m/(2P_0))\ge1+\epsilon mq/(2P_0)`$ for $`\epsilon\le1`$. Thus the block sum in (10) is

```math
\ll_\epsilon\int_{c_1/(2P_0)}^{C_1/P_0}G(s)\,\frac{ds}s=O_{\epsilon,c_1,C_1}(1)
```

by (4). There are dyadic blocks arbitrarily far out with arbitrarily many primes, already by divergence of their reciprocal sum. Therefore we can choose $`p\to\infty`$ outside all fixed levels with $`L_p\to0`$.

## 6. Conclusion

For each such $`p`$, first let the auxiliary level cutoff $`P\to\infty`$. The expected value of (1) under the absolutely continuous tests is at least $`2\rho`$. But by (8)–(10) its upper limit along the chosen primes is at most

```math
2\rho-3c/4+c/5<2\rho.
```

This contradiction rules out any higher-dimensional class of positive density under equality. It proves the strict part of [the main proof, (C)](README.md).

The mechanism uses both the real and the finite coordinates. A constant primitive sum on real two-dimensional lattices alone would not justify the argument when the real supports are unbounded. The single singular finite-prime block removes one ray of the compact horizontal test, and the continuous shear controls any return of that mass at distant real positions.

The [finite check](check.py) enumerates the singular local frames modulo $`p^2`$ for $`p=2,3`$, checks the inverse-row distribution and verifies the horizontal pushforward at integral inputs. It separately checks the kernel-line factor (8a). The limiting arguments require the proofs above.
