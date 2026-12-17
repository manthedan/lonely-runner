# Rational rows, two probability laws and a denominator split

[Main results and proof index](README.md)

## The part of the list studied here

Sections 1–9 prove a moment comparison for the rationally represented sublist $`R`$ from [the choice of pivots](remainder.md). In these sections use $`V`$ locally for this list, or what remains of it after discards. Thus $`V`$ here may have substantial avoidance probability. The only covering assumption in these sections is a **lower** bound $`\eta`$ on avoidance of the rows for which we obtain a common denominator. Write

```math
v=a_v\cdot g/M_v,\qquad g\in\mathbb Z^r,\quad
a_v\in\mathbb Z^r,\quad |a_v|_\infty,M_v\le N^A,\quad M_v\ge1,
```

and reduce each fraction so that the positive integer $`M_v`$ and the entries of $`a_v`$ have gcd one. We take $`r,A\ge1`$. Within the comparison we use the letters $`m,R`$ for two denominator factors and $`X`$ for a hit count on this rational list. In [the final argument](conditioning.md) this count is called $`Y`$.

The comparison will involve an ordinary base $`x\in[0,1)^r`$ together with congruence coordinates $`y`$ for rational denominators. Conditional on $`x`$ we have near-uniformity on every modulus of polynomial size. The full least common multiple can be much larger. The conclusion to be proved is [(24) and (25)](transfer.md).

* We split each remaining denominator as $`m R`$. The possible $`m>1`$ have a power saving in their counting function. The $`R`$ give a sparse graph of shared prime factors. The graph has to be used in order of increasing size of $`m`$.
* We count hits with the slowest speed retained at each coincident center. For $`m>1`$ we prove concentration of their **summed** projected probabilities even after fixing the coordinates used by up to two earlier hits. This uses the variance theorem for reduced fractions. Divisor inversion lets us treat many choices of the earlier moduli simultaneously.
* For $`m=1`$ we first handle centers of large conditional mass separately. The probability of avoiding these centers is bounded below. For either kind of denominator the extra congruences needed by a center mask can be treated by a sieve at bounded polynomial cost.
* Only first, second and one-sided third moments are used. We never compare the full avoidance formula on all congruence coordinates with product measure.

## 1. Reduction and the two laws

At a fixed outer stage the integers $`r,A`$ are bounded. The inner parameters can be chosen in terms of those bounds, after which all required independence and height cutoffs are finite powers of $`N`$. This is the order specified in the pivot choice. In particular we can assume that $`g`$ has no nonzero integral relation of height up to any of the powers needed at the stage. Also every sublist with $`M_v\mid D`$ for one positive integer $`D`$ of the permitted polynomial size has avoidance at least $`\eta`$.
We use auxiliary integers $`j\to\infty`$ sufficiently slowly. Bounds called polynomial in this proof are $`N^{O_j(1)}`$ with $`r,A`$ fixed. All estimates as $`N\to\infty`$ at fixed $`j`$ can be imposed before increasing $`j`$. Unless specified otherwise, $`o(1)`$ refers to the resulting diagonal sequence. In particular estimates with a power saving depending on $`j`$ may be used with any fixed logarithmic losses. The coefficients required in comparisons and the exponent of our $`D`$ will fit the two available exponents by this choice.

We will construct $`D`$ and discard $`o(N)`$ rows. Discarding costs $`o(1)`$ in measure. With $`D`$ in place write

```math
D a_v/M_v=(a/d)u,\qquad u\in\mathbb Z^r\text{ primitive},
  \quad u\cdot g>0,\quad a,d\in\mathbb N,\quad(a,d)=1. \tag{4}
```

Here $`a,d,u`$ depend on $`v`$. Thus $`d=M_v/(M_v,D)\le N^A`$. We often index by $`i`$ instead of $`v`$. The core consists of $`d=1`$. Its avoidance has measure at least $`\eta`$ along our sequence, even if some rows have been discarded.

Use the phase $`(a/d)u\cdot(x+y)`$ where $`x`$ is uniform in $`[0,1)^r`$. In the **ideal law**, $`y`$ is uniform modulo any required common multiple of the $`d`$, independently of $`x`$, in $`r`$ dimensions. It is equivalent to independent uniform prime-power blocks. Enlarging the common multiple does not affect smaller coordinates.

In the **runner law** we can use the same uniform $`x`$ and a conditional distribution of $`y`$ such that for all $`q\le N^{K}`$ used below its reduction modulo $`q`$ is pointwise within relative error $`N^{-K}`$ of uniform. We may prescribe $`K`$ as large as needed for fixed $`j`$. More precisely the law can be used for hit and center tests at an exceptional cost below $`N^{-K}`$ in total probability. Here are details.

Take a common multiple $`M`$ also divisible by all desired small moduli. Sample $`t`$ uniformly in $`[0,DM)`$ and split $`g t/D`$ into integer part $`y`$ and fractional part $`x_0`$. The tests are exactly the original ones since speeds are integral. Partition the unit cube into congruent cubes of side $`1/H`$ for $`H`$ a sufficiently large polynomial integer. Replace $`x_0`$ within its cube by an independent uniform point there, and give the cubes exactly uniform weights, keeping the conditional $`y`$-law within each cube. For $`q\mid M`$, each joint cube and residue test on $`(x_0,y\bmod q)`$ is a box of side $`1/(Hq)`$ on the torus sampled by $`g s`$ at uniform time $`s`$. Its probability differs from volume by less than any prescribed inverse polynomial for our sequence. Indeed convolve a slightly enlarged and a slightly shrunken box with a product of unit-mass Fejér kernels. At boundary displacement $`\Delta`$ the tail cost is $`O_r(1/(L\Delta))`$ for order $`L`$, by the geometric sum formula. The convolved averages equal the box volumes by absence of short relations. Take $`\Delta`$ a sufficiently small inverse polynomial and $`L`$ a sufficiently large polynomial. This proves the marginal assertion and bounds the reweighting cost.

For each fixed test radius $`c/N`$ the changes of any hit predicates within a cube, for **all** residues, are confined to cubes meeting polynomially many hyperplanes $`a u\cdot x=k\pm cd/N`$ with $`k`$ integral in a polynomial range. Indeed $`|k|\le r a\lVert u\rVert_\infty+cd/N`$. Include all center activations used below. The congruences and mask decisions are fixed for given $`y`$ and label $`k`$. A hyperplane meets cubes of total volume $`O_r(1/H)`$ by slicing along a largest normal coordinate. Thus with $`H`$ large enough all the stated exceptional costs follow, even for moments bounded by a fixed power of $`N`$. We use this modified law throughout. All arguments conditional on $`x`$ use only the stated marginal bounds. Keep the time $`t`$ in the sample, including for all the weights in §8.

For clarity, choose the bound on $`D`$ from §2 and hence bounds on the heights in (4) first, then the sieve degrees and required moduli. Take the mesh fine enough for boundary costs and finally the Fourier cutoff for boxes and mixed products. These choices need only be made before choosing how far out in the original sequence to work.

## 2. The denominator partition

We give quantitative slack in this construction so that arbitrarily slow growth of the available relation exponent is allowed. Put $`L=\log N`$, $`e=1/j`$, $`P=L^{1-e}`$. Use $`j`$ sufficiently large. Fix absolute $`K_0=10^9`$, $`\alpha=1/(1000K_0)`$, $`\beta=4\alpha`$. In particular we can assume $`e<\alpha/100`$. Put

```math
c_0=\min(e,\alpha)/1000,\qquad
\gamma_0=c_0/(10^8(r+1)),\qquad \theta=\gamma_0^2.
```

First include in $`D`$ all prime powers at primes $`p\le j`$ needed by any row, and every prime-power level dividing the original denominator of more than $`\theta N`$ rows. This costs $`\log D\le O_{j,A}(L)`$ by summing $`\log M_v`$, charging $`\log p`$ to each occurrence of a selected level at $`p`$. Every remaining prime occurs on at most $`\theta N`$ rows. In this section the primes used by a row are those in its remaining denominator.

For $`p\ge P`$ use bands $`T\le p<T^2`$ with $`T=P^{2^b}`$, $`b\ge0`$. In a band call a prime frequent by the following iterative rule. Remove a prime when it occurs on more than $`N T^{-\beta}`$ rows whose current total exponent in the band is at most $`T^{2\alpha}`$. Continue to exhaustion. Each row, from the first time it counts towards such removals, contributes at most $`T^{2\alpha}`$ incidences. The resulting set $`\mathcal F`$ of frequent primes thus has at most $`T^{2\alpha+\beta}`$ members in a band. For any prime outside $`\mathcal F`$, the number of rows using it with final band exponent at most $`T^{2\alpha}`$, counting outside $`\mathcal F`$ only, is at most $`NT^{-\beta}`$.

Let $`U_0`$ be all primes $`p<P`$ together with frequent primes in bands starting at $`T\le L^{K_0}`$. This includes at most $`L^{1-e}+O(L^{1/10})`$ primes. For an integer $`s`$ measure its $`U_0`$ part by

```math
b(s)=\max_{p\in U_0}\nu_p(s)\log p.
```

For some $`b_0\in[L^{e/2},2L^{e/2}]`$, only $`o(N)`$ remaining denominators have $`b(s)\in(b_0,b_0+2L^{e/3}]`$. This follows by using disjoint intervals. Discard those rows and multiply $`D`$ by the product of $`p^{\lfloor b_0/\log p\rfloor}`$ on $`U_0`$. This costs $`o(L)`$ in its logarithm. For the final $`d`$ in (4), the $`U_0`$ part

```math
s(d)=\prod_{p\in U_0}p^{\nu_p(d)}
```

is either one or at least $`\exp(L^{e/3})`$. All edges and prime classifications below refer to these $`d`$.

In each band let $`n_v(T)`$ be the total exponent of primes outside $`\mathcal F`$ on row $`v`$. Choose $`\alpha_T\in[\alpha,2\alpha]`$ so that, discarding $`o(N)`$ more rows, every $`n_v(T)`$ satisfies

```math
n_v(T)\le T^{\alpha_T-\xi}
  \quad\text{or}\quad n_v(T)\ge T^{\alpha_T},
  \qquad \xi=(\log P)^{-1/2}.
```

The choice again follows by disjoint intervals in the exponent. Only a bounded number of bands can have $`T^\alpha\le O_A(L)`$, as $`T`$ squares each time. For all larger bands use $`\alpha_T=2\alpha`$ and no discards. The larger alternative is called dense.

Write $`d=mR`$ with coprime factors $`m=m_v`$, $`R=R_v`$ as follows. Begin $`m`$ with all full powers at primes of $`U_0\cup\mathcal F`$ and in dense bands. Whenever

```math
T^{\alpha_T}\log T\le 4\log m
```

include all powers of this row from that band as well. Repeat until stable. Put $`R=d/m`$. Here and below this partition depends only on $`d`$ on the retained list. In particular all powers in $`R`$ are at primes $`\ge P`$ and outside $`\mathcal F`$, in bands with $`n_v(T)\le T^{\alpha_T-\xi}`$.

In the rest of the proof the classes $`m=1`$ and $`m>1`$ both refer to residual rows $`d>1`$, excluding the core. We record three consequences.

1. The number of ordered pairs sharing a prime of their respective $`R`$ is $`o(N^2)`$, by summing $`N^2\sum_T T^{2\alpha-\beta}`$. This also bounds pairs for which a later $`R`$ shares a prime with an earlier $`d`$ if ordered by increasing $`m`$, since a band contributing to the later $`R`$ cannot be dense or added by the closure rule for an earlier row.
2. For each dyadic $`Z\le m<2Z`$, $`m>1`$, one has $`Z\ge L^{K_0}/2`$ for large $`N`$. Write $`\mathcal M_Z`$ for the possible distinct $`m`$ in this interval. There is a prime set $`\mathcal P_Z`$ containing their supports such that

```math
\#\mathcal M_Z\le Z^{1-8\sigma},\qquad
\log (R_i|_{\mathcal P_Z})=o(\log Z)\quad\text{for every row }i, \tag{5}
```

where restriction means the part on the indicated primes and

```math
\sigma=\begin{cases}
  1/32 & 2Z<\exp(L^{e/4}),\\
  c_0 & 2Z\ge\exp(L^{e/4}).
\end{cases}
```

Take $`\mathcal P_Z=U_0\cup\mathcal F`$ together with bands satisfying $`T^{\alpha_T}\log T\le4\log(2Z)`$. This includes the dense bands used. The logarithm from any such band in $`R_i`$ is at most $`2T^{\alpha_T-\xi}\log T`$. Summing gives the second bound in (5), since $`\sum_T T^{-\xi}=o(1)`$.

   For the count, in the smaller range only frequent primes from $`T>L^{K_0}`$ can occur. Indeed either $`s(d)>1`$ or the presence of any added or dense band forces $`\log m\ge L^{e/4}`$ for large $`N`$. On $`\mathcal F`$ the sum $`\sum_{p\in\mathcal F}p^{-1/4}`$ is bounded, so the count in that range is $`O(Z^{1/4})`$ by the Euler product. In the larger range all nonfrequent primes allowed satisfy $`p\le L+ (4\log(2Z))^{2/\alpha}`$. With $`z=1-10c_0`$, the sum of $`p^{-z}`$ over these primes is $`o(\log Z)`$ even counting all integers, by the lower bound on $`\log Z`$. The same holds on $`\mathcal F`$. The bound $`(2Z)^z\prod_p(1-p^{-z})^{-1}`$ over the allowed primes gives (5). The same count argument gives

```math
\sum_{s(d)>1}^{\mathrm{distinct}}1/s(d)=o(1), \tag{6}
```

with a power saving in $`\exp(L^{e/3})`$, by using $`U_0`$ alone.
3. Define a graph on residual rows $`d>1`$. Join two rows sharing a prime in their two $`R`$'s. For either ordering $`i,v`$ with $`m_i<2Z`$ and $`m_v\in[Z,2Z)`$, $`m_v>1`$, also join them if

```math
(m_v,d_i)>Z^{\gamma_0}. \tag{7}
```

This graph has $`o(N^2)`$ edges. Indeed by (5) the $`R_i`$ contribution to (7) has logarithm below $`\gamma_0\log Z/2`$ eventually. Thus $`m_i>1`$ and $`\log(m_v,m_i)>(\gamma_0/3)\log m_i`$ for large $`N`$. For fixed $`i`$, summing the left side over $`v`$ costs at most $`\theta N\log m_i`$ by the prime incidence bound. Use $`\theta/\gamma_0\to0`$.

   Order rows by increasing $`m`$, with a fixed order on ties. For an independent tuple a later $`R`$ is coprime to every earlier $`d`$ by item 1. For a later $`m`$ in the band $`Z`$ and at most two earlier rows, the product of their $`d`$'s has gcd at most $`Z^{2\gamma_0}`$ with $`m`$. Throughout this proof independent tuples have distinct entries and contain no graph edge.

## 3. Centers and projections

All hit and mask calculations in §§3–9 use only the residual rows $`d>1`$, except for the separate core avoidance and raw-list comparisons explicitly identified below. In particular the $`m=1`$ rows of §5 have $`R=d>1`$.

Use radius $`c/N`$ for fixed $`0<c\le 3`$. We will take $`c=1`$. A hit on row $`v`$ has an integer label $`\ell`$ satisfying

```math
|a u\cdot(x+y)-d\ell|\le cd/N.
```

On fixing $`x`$, its possible **centers** are the pairs $`(u,z)`$ with $`z=k/a`$ on the real line and

```math
|u\cdot x-z|\le cd/(Na),\qquad
a u\cdot y\equiv-k\pmod d,\qquad
\ell=(a u\cdot y+k)/d. \tag{8}
```

Throughout §§3–8 a **basic label** records the row and center $`(u,k/a)`$ with its congruence in (8). It leaves the full integer $`\ell`$ unfixed. Fixing $`\ell`$ could reveal higher digits of $`y`$ that have not been exposed. The congruence has probability $`1/d`$. The possible hits on the same row are disjoint. At a common center, simultaneous hits have identical scalar center $`u\cdot y+z`$ in the lift. Within a direction keep only the slowest among residual rows with this scalar center. The longer interval contains all shorter ones and the union is unchanged. Call this the full mask. It depends on $`\ell`$ by divisibility tests. For a slower row $`w`$ with the same $`u`$, the eliminating condition is

```math
(a d_w)/(a d_w,a_w d)\mid\ell. \tag{9}
```

For a first mask $`\rho_v^0`$ use just the slower rows of the **same denominator** $`d`$ in (9). It depends only on $`\gcd(\ell,a)=\gcd(k,a)`$. Call hits with this first mask basic hits. At each $`(u,z)`$ there is at most one basic hit label per denominator $`d`$, even before choosing $`y`$. Indeed integrality of $`a_w z`$ for a slower row with the same $`d`$ deletes the faster occurrence.

For two different rows in the ideal law the joint hit measure at **distinct** centers is at most $`(2c/N)^2`$, without masks. Different directions give independent phases on a common covering torus. In a single direction use the elementary grid bound. For two center grids of orders $`v,w`$ on a circle, the lifted differences have spacing $`1/\operatorname{lcm}(v,w)`$ and multiplicity $`\gcd(v,w)`$ per period. The overlap length of intervals of radii $`r,s`$ is even, decreasing for positive separations and has integral $`4rs`$ in the difference. Summing over nonzero differences costs at most $`4vwrs`$, by comparison with the two half integrals. Clear any rational periods by taking a common circle. This argument also applies to sums with multiplicities and to subgrids retaining only every $`b`$-th center, giving an extra factor $`1/b`$. With the full mask, distinct rows never hit at the same center. In particular the expected number of graph edges with both endpoints hitting is $`o(1)`$ in either law. In the runner law use just the unmasked tests at distinct centers, which only use the two denominators.

We will use equality of the single-row full-mask means in the two laws before the negligible box adjustment of §1. Indeed (9) is just $`v/(v,w)\mid\ell`$, so the period of the full mask on $`\ell`$ divides $`v`$. It also divides $`aM/d`$ on a common lift with all $`d_w\mid M`$, by the formula (9). In the runner law $`\ell`$ is uniform modulo $`v`$ conditional on a hit, and in the ideal law it is uniform modulo $`aM/d`$, by uniformity of the primitive scalar on the lifted circle of length $`M`$. Thus the same fraction of hits is retained in either case, independently of radius. The first mask has this property as well.

### A projected grid formula

For a hit with any weight depending only on $`\gcd(\ell,a)`$, fix $`y\bmod h`$ with $`h\mid d`$, say $`y\equiv z_0\bmod h`$, and average over the remaining digits. With $`\omega=u\cdot(x+z_0)/h`$, the result is

```math
\frac{h}{d}\sum_{k\in\mathbb Z} \rho(k)
\mathbf1_{|a\omega-k|\le cd/(hN)}. \tag{10}
```

Here $`\rho(k)`$ has the same gcd rule. To see this put $`y=z_0+hY`$. The projected integer is $`k=(d/h)\ell-a\,u\cdot Y`$, with the same gcd against $`a`$ as $`\ell`$ since $`(a,d)=1`$. Primitivity of $`u`$ gives probability $`h/d`$ for its congruence. The formula holds for signed weights. Averaging with $`x`$ uniform and $`z_0`$ uniform modulo $`h`$ makes $`\omega`$ uniform modulo one. For nonparallel directions the two such phases at the same $`h`$ are independent.

We allow a further condition on the center label. For squarefree $`b`$ let

```math
t_b=\prod_{p\mid b}p^{\nu_p(a)},\qquad
b t_b\mid\ell.
```

This replaces the denominator by $`d b`$, numerator by $`a'=a/t_b`$ and phase radius by $`c/(Nb t_b)`$. Indeed put $`\ell=b t_b\ell'`$. The new numerator and denominator are coprime. The weight still has a gcd rule, now on $`a'`$. Projecting at $`h\mid db`$ gives weight factor $`h/(db)`$, center grid of order $`a'`$ and radius $`cd/(hNa)`$ in the $`\omega`$ variable. The mean in absolute value for weights bounded by $`B`$ is at most $`2cB/(Nb t_b)`$. The same-$`d`$ mask still ensures at most one contribution per center and direction for fixed $`d,b,h`$. At a reduced center $`k'/a'`$ the old rule is applied to $`t_b k'`$ modulo $`a`$ up to units. Thus it detects exactly the same slower numerators integral at this center.

### Two variance bounds

We use [Koukoulopoulos, Maynard and Yang, Theorem 2](https://arxiv.org/pdf/2404.14628v2#page=3) with $`\epsilon=1/2`$, including when the total mean is less than one. At reduced denominator $`q`$ their parameter $`\psi(q)`$ is $`q`$ times the radius. In a sum of centered intervals at reduced fractions, with the same radii and weights on each reduced grid, suppose radius times reduced denominator is at most $`1/2`$. If all weights are nonnegative, the total weight at one center is at most $`W`$, and the mean is $`M_0`$, the variance is

```math
\ll W M_0+W^{1/2}M_0^{3/2}. \tag{11}
```

Indeed divide by $`W`$, select at most one radius at each reduced denominator with its stated probability, independently, and average. Apply the cited variance bound to each realization centered at its own mean $`Z_0`$. Then $`\mathbb E Z_0=M_0/W`$ and $`\mathbb E Z_0^2\le (M_0/W)^2+M_0/W`$, since each grid contributes at most one to the mean. Convexity of the squared norm bounds the variance of the averaged centered sums by the average variance. Cauchy–Schwarz gives the required bound for $`\mathbb E Z_0^{3/2}`$. Finite support is allowed by extending after the cutoff to make the infinite mean divergent. For many directions sum the variances by pairwise independence. Split positive and negative weights if necessary using the total absolute mean.

We also need an elementary estimate for large radii. If $`|\rho|\le1`$ depends only on the gcd with $`a`$ and $`H\ge1`$, the centered $`L^2`$ norm of

```math
\frac{1}{2H}\sum_{k\in\mathbb Z}\rho(k)
\mathbf1_{|a\omega-k|\le H}
```

is $`O(H^{-1/4})`$. For completeness the normalized discrete Fourier coefficients of $`\rho`$ are constant, say $`b_q`$, on all characters of order $`q\mid a`$, by unit invariance. Parseval gives $`\sum\varphi(q)|b_q|^2\le1`$. In the displayed expression the frequency $`l`$ has the corresponding discrete coefficient times $`\sin(2\pi l H/a)/(2\pi l H/a)`$. For order $`q`$ the sum of squared nonconstant multipliers is at most a constant times

```math
\sum_{n\ne0,(n,q)=1}\min(1,q^2/(nH)^2).
```

For $`q\le H`$ this is $`O(q^2/H^2)`$. Otherwise it is $`O(\varphi(q)/H+\tau(q))`$ by counting coprime integers with inclusion-exclusion error at most $`\tau(q)`$ and summing dyadic tails. Both bounds are $`O(\varphi(q)H^{-1/2})`$ by $`q/\varphi(q)\le\tau(q)`$ and $`\tau(q)\ll q^{1/4}`$. We use $`\tau(n)\ll_\epsilon n^\epsilon`$ also below, which follows by bounding $`k+1\le p^{\epsilon k}`$ for sufficiently large primes and absorbing the finitely many smaller ones into a constant.

Continue to [§§4–5, concentration of projections](concentration.md).
