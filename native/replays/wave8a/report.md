# Wave 8A — An explicit stability interval above two, and Case 2 up to four

## Statements and scope

Let $`N\to\infty`$, $`V\subset[1,CN]\cap\mathbb Z`$, $`|V|\le N+o(N)`$. Assume the measure $`p_N`$ of times on the unit circle with $`\|vt\|>1/N`$ for every speed tends to zero. Equivalently for our purposes one can assume $`K=o(N^2)`$, counting these times among reduced fractions with denominators from 2 to $`2\lfloor CN\rfloor`$. Only the implication from K to measure is needed here.

**Theorem A.** Define explicit integers and rationals by

```math
D=(10^{100})!,\qquad t_0=D^{-1000},\qquad t_i=t_0^{2^i},
  \qquad J=10^{10},\qquad c_0=t_J^{13}.
```

For $`C=2+c_0`$,

```math
\min_{g=1,2}|V\triangle g[1,N]|=o(N).
```

The same follows at every smaller height. In particular Case 1 is impossible at this height. The constant is extremely small. No claim of practicality or optimality is intended.

Theorem C below forces further saturation outside every fixed reciprocal-prime cutoff. Theorem D settles all widths for residue-independent measurable profiles supported up to two.

**Theorem B.** For any $`2<C<4`$, along any weakly convergent subsequence for which the signed profile tiles with step $`(2,b)`$ for some profinite unit $`b`$, there is a grid $`g[1,N]`$, $`g\in\{1,2,3\}`$, $`g\le C`$, at distance $`o(N)`$. This closes the unit-tiling case (Case 2) also at and above three. The new finite step uses only the indices from $`-13`$ to $`13`$ as centers of tests at conductor 166320.

These are research proofs for independent review. Theorem A uses extra necessary tests from **shifted** reduced fractions and exact finite indicator identities. It does not assert that the unshifted pointwise HW relaxation suffices. All estimates on profiles below are for arbitrary bounded measurable densities satisfying the stated hypotheses. There is no interpolation of mass across a cut bin. Theorem A in fact works on the original sets without passing to a profile. Sections 2–6 adapt the rough-grid and replacement methods of Dumitru–Nacu, *The lonely runner conjecture for speeds slightly above twice the number of runners*, §§3, 7–8 (local copy text (`/tmp/dense_nacu.txt`)). The main changes are a finite quantitative Fourier and ordering argument, and a descent counting **all** holes for vanishing measure. Section 7 adapts Wave 7A-1 §§5–6 (`/home/ddbb/.t3/scratch/2026-12-20-act-as-the-review-sub-a89d00f2/audit_report.md`) with a new exact finite descent.

## 1. Audit and the correct blocked law

Wave 7C (`/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-7171feed/report.md`) C1 passes **after a modulus correction**. Use $`Q=d\prod_{p\le H}p`$ with $`H`$ above every prime of $`d`$. The printed modulus has only $`p^{v_p(d)}`$ at $`p\mid d`$ and does not detect exact valuation. With the extra factor, writing $`M=dm`$ ensures $`(d,m)=1`$ on the indicated classes. The reciprocal tail bound per cylinder is $`\varepsilon_d/(H\tau)+o(1)`$ in units of $`N/Q`$, so the union and margin argument works. In the other branch at most $`M(1-\varphi(m)/m)+K(M)`$ tests are lost on the allowed residues. Translating each sheet against continuous tests and integrating a period gives the claimed bound and equality case. For $`d=2`$ the two forced strips follow by dropping terms from equality and using the small-x two-term law, with $`\varepsilon_0`$ shortened if necessary. The cover in (A) is a tiling only at equality.

C2(a), (b), (c) **pass** for their stated restricted tests. In (a) the middle strip has length $`C/4-2/3`$ and the low set has mass $`1/3`$. The five x-ranges in that proof cover the domain up to null boundaries. The two numerical failures require checking all wraps, as below. In (b) attach the zero vertex 2 to 3 or 4 in each star. A star on the remaining triple centered at $`i`$ gives $`(1-f_i)(f_j+f_k-1)\ge0`$, whose sum is the displayed identity. The evaluated star on the interpolation has deficit $`t(1-2t)`$. In (c) the doubling images of the chosen alternate dyadic intervals are disjoint from those intervals. Change of variables charges the images at half price, proving $`4/3`$ for arbitrary measurable input. The given binary example attains it.

For $`2<y=M/N<C<3`$, $`0<x=h/N<y/2`$, the full list of possible positive blockers in scaled coordinates is

```math
y,\quad x,\ 2x,\ y-x,\ y-2x,\quad
y+x,\ y+2x,\ 2y-x,\ 2y-2x
```

with values above C discarded (in particular $`2y-x>3`$). For $`1<y<2`$ take all positive multiples of $`y`$ and all $`|x+jy|`$ up to C. The class argument is the **same linear form** in the two residues, with the sign also applied when taking absolute values. Indeed multiplication by the inverse of the numerator sends grid residues of absolute value at most $`\lfloor y\rfloor`$ to the corresponding multiples of h. There are at most four nonzero residue classes in Band 2, potentially more than four representatives. The blocker y cannot be dropped.

For either list, write $`a_i`$ for its densities. On primitive residue pairs (no common prime) a.e. in both Haar coordinates and the real variables, one has

```math
\sum a_i\ge1,\qquad \sum a_i-\sum_{ij\in E}a_i a_j\ge1
```

for every forest of pairs of linearly independent forms. This includes attaching y to every nonparallel vertex. To see this, the Boolean score counts components of the selected induced forest. Primitive failures cost $`o(N^2)`$ on compact interior windows by the reduced-fraction test. Weak convergence of the selected lattice divided by N gives $`f\,dx\,dr`$, $`0\le f\le1`$, by domination by the full lattice, where $`G=\widehat{\mathbb Z}`$ has probability Haar measure. For an independent pair with integer matrix A, the image of a cylinder $`z+L G^2`$ is $`Az+LA G^2`$, of index $`L^2|\det A|`$ by integer diagonalization. Integer points in this coset have integer preimages in the designated classes by the inverse matrix and ordinary divisibility. Product weak convergence on the transformed rectangle and coset therefore cancels the real Jacobian against the index, giving exactly the integral of the product of pullbacks. For a single form complete it by an independent unrestricted coordinate. Impose primitivity first through primes up to P. Remaining common primes cost $`O(N^2/P+N\log N)`$ on bounded boxes by summing counts of multiples. Send P to infinity, then differentiate rectangle/cylinder tests. This proves the laws without assuming independence for proportional forms or three forms. Pointwise finite coverage is exact, the resulting moment inequalities are necessary.

For the C2(a) witness at $`C=14/5`$, $`(y,x)=(5/2,23/20)`$ the extra wraps all exceed C. At $`(23/20,97/100)`$ in Band 1, both multiples and every signed lift miss. In fact the same two failures work throughout $`8/3<C<3`$ with the following adjustment for the first. Take $`y=5/2`$, $`x=7/6`$ so $`y-x=4/3<C/2`$, $`y-2x=1/6`$, and $`2y-2x=8/3`$ is above the occupied support. All possible extra wraps are above 2. For the second, $`1.33<C/2`$ throughout and any further lifts above 2 are absent. Both failures persist on open rectangles.

The arbitrary-$`\Omega`$ version of Conjecture 7D is false. Take $`\Omega=2G`$ and the second grid, of mass one, fully saturated there. This does not refute the rough-odd version. Also a bound for full saturation by itself does not imply an upper bound on a partial mean. The primitive-sum-free condition should be restricted to the domain on which it is asserted. In $`(0,2)`$ the two-term implication follows from a star only where all other lifts and blockers vanish. We do not rely on that reformulation.

## 2. Elementary tests and conventions for Theorem A

A complementary gap of the closed bad arcs has endpoints $`(a+1/N)/v`$ and $`(b-1/N)/w`$ on a real lift. Then $`bv-aw>(v+w)/N`$ and $`(a+b)/(v+w)`$ is strictly inside. It reduces to a counted fraction. Thus there are at most K gaps for a nonempty set. By pigeonholing $`0,t,\dots,Nt`$ every time is within $`1/(qN)`$ of a reduced fraction of denominator $`q\le N`$. Denominators below $`\epsilon N`$ cost $`O(\epsilon+1/N)`$ in total length. For larger denominators, points in gaps are within $`1/(\epsilon N^2)`$ of a gap endpoint or of a counted fraction. This proves $`p_N\to0`$ from small K (the empty set has $`\gg N^2`$ fractions by the elementary coprime count below).

For fixed $`a,B,\gamma>0`$, only $`o(N^2)`$ distinct reduced fractions of denominator at most $`aN`$ can admit a shift of size at most $`B/N^2`$ giving clearance $`\ge(1+\gamma)/N`$. Indeed intervals of radius $`\gamma/(2CN^2)`$ about the shifted points are good and overlap boundedly by the spacing $`1/(aN)^2`$. We call this the shifted test. In particular it applies above the cutoff in K. For $`t=\ell/q+u/(Nq)`$ use grid units, in which a residue e moves to $`e+u v/N`$ and the threshold is $`q/N`$.

Delete any $`o(N)`$ excess above N, costing at most $`2/N`$ per deletion in measure. Use $`|V|\le N`$ without padding. The reflection estimates below need only this upper bound. For the final replacement step we also allow more holes than extras.

We use

```math
\sum_{d\le X}(d/\varphi(d))^2\le 10^3 X.
```

Indeed expand the product over primes of $`1+((1-1/p)^{-2}-1)\mathbf1_{p\mid d}`$, average each squarefree divisor by at most its reciprocal, and bound the Euler product by $`\exp(6\sum_{n\ge2}n^{-2})<10^3`$. Thus a positive proportion of denominators in any fixed scaled compact interval away from zero contributes $`\gg N^2`$ reduced fractions. In particular almost all (up to $`o(N)`$) denominators on any such interval below 1 and bounded away from 1 divide some speed. For fixed modulus m, classes of q and h with $`\gcd(q,h,m)=1`$ in a fixed open rectangle give at least $`\operatorname{area}/(4m^2)`$ times $`N^2`$ primitive pairs eventually. Sieve finitely many primes outside m by CRT, then use the common-prime tail from §1 and $`\prod_{n\ge2}(1-1/n^2)=1/2`$.

## 3. An explicit supply of almost complementary reflections

Here and below all scales, however small, are fixed before $`N\to\infty`$. For each $`t=t_i`$, $`0\le i\le J`$, put $`P=t^{-6}`$, $`W=\prod_{p\le P}p`$, $`\rho=\varphi(W)/W`$, $`\delta=t^{12}`$, $`I=(2-3t,2-t/16)`$. Call coprimality to W roughness. We claim that for all sufficiently large N there are at least

```math
\eta\rho |I|N,\qquad \eta=10^{-9},
```

rough q in NI free of speed multiples, with $`q-\varphi(q)\le t^2N`$ and at most $`t^2N`$ missing primitive signed residues (no speed congruent to either sign). The following details give constants.

First $`\rho\ge 10^{-2}P^{-1/3}`$. The factors 2 and 3 give $`1/3`$. For $`p\ge5`$ use $`-\log(1-1/p)\le1/p+2/p^2`$. The sum of reciprocals at primes from 5 to P is bounded by $`1+\frac13\log P`$ by summing the two progressions starting at 5 and 7 by integrals. The squares cost at most $`1/2`$ after doubling. On any fixed scaled interval of length l in $`[1,3]`$ the sum of $`q-\varphi(q)`$ over rough q is at most $`(3/P)\rho l N^2+o(N^2)`$ by summing $`3N/p`$ over prime divisors $`p>P`$ with at most $`\rho l N/p+O(W)`$ such q per prime.

Consider rough $`q/N\in(2+\delta,2+2\delta)`$, necessarily above the height. Let $`n_q(h)`$ count signed representatives at h modulo q. Its values are 0,1,2 and its sum is $`2|V|\le q`$. Since doubling permutes residues, the number with $`n_q(h)\ge1,n_q(2h)=2`$ is at most the number with $`n_q(h)=0,n_q(2h)\le1`$ (subtract the common count with $`0,2`$ from the two marginal counts). The latter, summed over q, is at most

```math
(3/P+2\sqrt\delta)\rho\delta N^2+o(N^2).
```

Indeed discard nonunits and the at most $`2\sqrt\delta N+2`$ residues per q for which the least absolute residue of $`2h`$ is below $`\sqrt\delta N`$. At the remaining inverse fractions no speed has residue $`0,\pm1`$, and at most one has absolute residue 2. If present its size is at least $`\sqrt\delta N`$. Shift with $`|u|=4\sqrt\delta`$ in its outward direction. The grid distances are at least $`\min(2+4\delta,3-12\sqrt\delta)`$, enough by the shifted test.

For all but $`o(N)`$ multiples $`a`$ of 12 in $`[tN/4,tN/2]`$, either a or $`2a`$ belongs to V. Otherwise shift all reduced fractions of denominator a by $`u=2/5`$ in grid units. Multiples $`ja`$ present have $`j\ge3`$ and normalized distance at least $`6/5`$ in units of $`1/N`$ (j is bounded for fixed t). Nonmultiples have grid distance at least $`1-2C/5>0.1`$. Use the second moment and shifted test. Consequently at least $`tN/100`$ distinct h divisible by 6 in $`[tN/8,tN/2]`$ have $`2h\in V`$, by taking $`h=a/2`$ or a.

For each such h require $`q,q-h,q-2h`$ all rough in the upper q window. CRT gives at least

```math
\delta N\,\frac13\prod_{5\le p\le P}(1-3/p)-O(W)\ \ge\ 10^{-2}\rho^3\delta N-O(W)
```

choices. For the product bound, $`(1-3/p)/(1-1/p)^3\ge1-6/p^2`$ for $`p\ge5`$ and the product of the latter factors is at least $`\exp(-12\sum_{n\ge5}n^{-2})\ge e^{-3}`$. Both differences lie in NI. If both are present we counted a pair of type $`\ge1,2`$ above. Each missing rough z in NI costs at most $`8\rho^2\delta N+O(W)`$ pairs. Indeed for $`z=q-h`$ require $`q,2z-q`$ rough, and for $`z=q-2h`$ require $`q,(q+z)/2`$ rough. Each excludes two distinct classes per odd prime, and $`1-2/p\le(1-1/p)^2`$. Thus if M is the number missing,

```math
10^{-4}t\rho^2 \le 5t^6+8(M/N)\rho+o(1).
```

Here $`t\rho^2\ge10^{-4}t^5`$. Since $`|I|<3t`$, this leaves more than $`10^{-6}\rho |I|N`$ missing eventually. They are free since $`2q>CN`$. The totient discard costs at most $`(3t^4+o(1))\rho |I|N`$, and the primitive-miss discard costs $`o(N)`$ by the unshifted inverse test on I. This proves the claim.

Write X for the indicator of $`V\cap[1,2N]`$ on the cycle of length $`2N`$, using $`2N`$ for zero. For every retained q use the interior $`8tN<h<2N-8tN`$. There $`2q-h>(2+2t)N`$ and $`q+h>(2+5t)N`$. On this interior at most $`2t^2N`$ h have both entries zero. On the cycle the number of double ones is at most the number of double zeros since $`\sum X\le N`$. Hence with $`R_q X(h)=X(q-h)`$,

```math
\|X+R_q X-1\|_2^2\le 20t
\tag{1}
```

for normalized counting measure, eventually. Only the $`8t`$ interior is used.

## 4. Fourier concentration at one scale, ordering at two finer scales

All Fourier arguments here are on the finite cycle and do not presume any smoothness of the limit. Put $`t=t_0`$ and let Q be the retained family. For $`\theta=k/(2N)`$ put $`m(\theta)=|Q|^{-1}\sum_{q\in Q}e^{2\pi i q\theta}`$. For large N,

```math
|m(\theta)|>1-10^{-30}
  \quad\Longrightarrow\quad
\operatorname{dist}(\theta,a/d)\le 100/(tN)
  \quad\text{for some }d\mid D.
\tag{2}
```

To prove this, a failure sequence has a subsequence with $`\theta`$ converging on the circle. An arc of length $`10^{-10}`$ centered at the phase of m contains over half of Q's phases: outside, the loss in the real part after rotation is at least $`2\cdot10^{-20}`$ by the sine bound. Pass also to a limiting arc center and enlarge to length $`2\cdot10^{-10}`$. The arc must carry at least $`\eta/2`$ of the limiting distribution of **all** rough q in NI, using regular closed arcs and the CRT count.

If the limiting frequency is irrational, all nonzero fixed moments tend to zero by geometric summation on each residue modulo W. The same holds for a rational limit $`a/d`$ in lowest terms if $`N|\theta-a/d|\to\infty`$ on a subsequence: for a resonant fixed moment the normalized bound is $`O_{W,k'}(1/(N|\theta-a/d|))`$ at moment $`k'\ne0`$. These cases give uniform distribution by trigonometric approximation. Otherwise pass to $`N(\theta-a/d)\to\lambda`$ finite, using a local real lift. Splitting modulo $`\operatorname{lcm}(W,d)`$ yields the convolution of $`\lambda y`$ for y uniform in I and $`ar/d`$ for r uniform mod d excluding multiples of primes common to W and d. If $`|\lambda|\ge100/t`$, the first distribution has wrapped density at most 2. If $`d>10^{100}`$, write $`m_0=\gcd(W,d)`$. Inclusion-exclusion shows that the discrete distribution on any arc of length l has mass at most

```math
l+\frac{2\cdot2^{\omega(m_0)}}{d\varphi(m_0)/m_0}
  \le l+2\cdot 2^{\omega(d)}/\varphi(d)
  \le l+20 d^{-1/4}.
```

Indeed a selected divisor imposes an equally spaced grid. For the last bound use $`2p^{1/4}/(p-1)\le1`$ at $`p\ge5`$, the factors at 2 and 3 have product below 10, and higher powers only help. Neither distribution can give the required mass in these cases. Thus $`d\le10^{100}`$, $`d\mid D`$, and $`|\lambda|<100/t`$, proving (2).

Averaging (1) over q and subtracting the squared norm of the mean gives by Parseval

```math
\sum_k |\widehat X(k)|^2(1-|m(k/(2N))|^2)\le20t.
```

Here the coefficient of the reflection is a phase times $`\widehat X(-k)`$, of the same modulus. Outside (2)'s neighborhoods the energy is at most $`20\cdot10^{30}t`$. For every multiple z of D with $`|z|\le4t^2N`$, in the neighborhoods the multiplier for a difference has modulus at most $`2\pi\cdot400t`$. Hence

```math
\#\{h:X(h+z)\ne X(h)\}\le10^{34}tN.
\tag{3}
```

This uses $`X\in\{0,1\}`$ on actual integers.

For each of the J finer scales, the retained denominators meet at least $`(\eta/2)\varphi(D)`$ unit residues modulo D. Indeed $`P>10^{100}`$, and roughness distributes uniformly among them by CRT for fixed scales. Since $`J\eta/2>1`$, choose two scales $`u>v`$ sharing such a class b, and denominators q at u and q' at v in that class. Then $`v\le u^2`$, $`u\le t^2`$, and $`s=q'-q`$ is a multiple of D in $`[uN/32,3uN]`$. The choices may depend on N.

For $`20uN<h<2N-20uN`$, a zero at h forces a one at $`q-h`$ apart from $`2u^2N`$ exceptions. A one there and a one at $`h+s`$ constitute a double one for q', costing at most $`40vN`$ by (1). Thus at most $`42u^2N`$ upward steps occur on that interior. For any multiple $`0<z<2N`$ of D, write $`z=ms+r`$, $`0\le r<s`$. On pairs with both endpoints in the interior, telescope along the m steps then use (3) **once** for r. There are at most $`64/u`$ steps. Including boundary losses gives at most $`10^{35}tN`$ pairs with $`X(h)=0,X(h+z)=1`$, $`1\le h<h+z\le2N`$.

The total number of inversions within classes mod D is at most $`2\cdot10^{35}t N^2`$. Sort each class with ones first. If $`a_i`$ ones move from the suffix into the prefix in class i, at least $`a_i^2`$ inversions occurred there. By Cauchy the edit count is at most $`2\sqrt{2D\cdot10^{35}t}\,N`$. Cut each sorted class at a real radius $`U_i\in[0,2]`$ (take midpoints or extreme endpoints, allowing $`O(D)`$ rounding). Including speeds above 2 gives a model

```math
V^*=\{1\le h\le2N:h/N<U_{h\bmod D}\},\qquad
|V\triangle V^*|\le E N,\qquad E=D^{-100}.
\tag{4}
```

All asymptotic count errors can be absorbed for sufficiently large N. This proves proximity to true initial intervals by a counting argument, without replacing any partial integral by a bin average.

## 5. Classifying the approximate cuts

Use $`e=10^{-80}`$. In what follows $`E`$ is much smaller than $`e^2/(10^{10}D^2)`$. From (1) for q' and (4),

```math
|U_i+U_{b-i}-2|<e \quad\text{for every i}.
\tag{5}
```

Indeed on $`1\le h<q'`$ in class i, the two initial cuts read from opposite ends disagree with complementarity on $`|\min(U_i,q'/N)+\min(U_{b-i},q'/N)-q'/N|N/D+O(1)`$ places, at most $`(40v+2E)N`$. Restoring 2 costs at most $`9v`$ in scaled length.

For each i,

```math
U_i\ge1-e\quad\text{or}\quad U_{2i}\ge2-2e.
\tag{6}
```

Otherwise denominators in $`(1-e,1-e/2)N`$ of class i have no model multiples. The edits can affect at most $`3EN`$ such denominators, contradicting the below-one test. In particular $`U_0\ge1-e`$, $`U_b\le1+2e`$.

A second implication is

```math
U_i<1-100e\quad\Longrightarrow\quad U_{i+b}\ge2-100e.
\tag{7}
```

If both cuts are smaller, take primitive pairs with $`q/N\in(1+3e,1+4e)`$, $`h/N\in(1-70e,1-60e)`$ in classes b and i. The model has no multiple of q and neither h nor $`h+q`$ is present. At the inverse with $`\ell h\equiv-1\pmod q`$ shift by $`u=1/10`$. No residue $`-1`$ is present. A speed with residue $`+1`$ is at least $`q-h>63eN`$, so its distance exceeds $`1+6e`$ in grid units. Larger absolute residues stay at distance at least $`2-2/10`$. Thus all these fractions have fixed positive clearance margin for the model. There are at least $`e^2N^2/D^2`$ pairs eventually. Each inserted speed can spoil at most $`100N`$ tests: for each q its possible residues are $`0,\pm1`$ before shifting, and residue zero can occur only for at most two such q, each having at most $`2N`$ choices of h. For $`\pm1`$ there are at most two h per q. This contradicts (4) and the shifted test for V.

Put $`Z=\{i:U_i<1-100e\}`$. By (7),(5), $`i\in Z`$ implies $`U_{-i}\le101e`$, hence $`-i\in Z`$ and also $`U_i\le101e`$. By (6),(5), $`b-2i\in Z`$. Normalize by multiplying indices by $`b^{-1}`$ mod D. Z in these coordinates is invariant under negation and closed under $`i\mapsto2i\pm1`$. If nonempty, iteration gives all odd residues (after k steps the offsets are every odd number from $`-(2^k-1)`$ to $`2^k-1`$). Then (7) gives all even cuts at least $`2-100e`$. Thus the second grid is within $`10^3 e N`$ edits by (4). If Z is empty, at most $`100eN+O(D)`$ members of the first grid are missing from the model, so the cap and (4) give the same estimate for the first grid.

## 6. From a fixed small distance to vanishing distance

On a subsequence fix the resulting g, either 1 or 2. In units of g let d be a hole if $`1\le d\le N`$ and $`gd\notin V`$. Extras lie outside the grid. Their number is at most the number of holes, itself at most $`10^{-70}N`$. Offer integral extras $`gw`$ with $`N<w<2N`$ to the hole $`w/2`$ if it exists, and those with $`2N<w\le7N/3`$ to $`w/3`$ if it exists. Assign one offered extra per receiving hole. Let S be unassigned holes, B unassigned extras, $`s=|S|`$, so $`|B|\le s`$. Odd speeds for $`g=2`$ all belong to B.

Take any fixed $`0<\beta\le1/5`$ and any collection H of holes with deficit $`D_d=N-d\ge\beta N`$. For each take x satisfying

```math
N+D_d/20<x<N+D_d/10,\qquad (x,6d)=1,\qquad x\equiv-d\pmod4\text{ if d odd}.
```

There are at least $`\beta N/(500F_d)`$ choices eventually, $`F_d=d/\varphi(d)`$. Indeed fix an allowed class mod 12 and sieve primes of d outside 6. The main term is at least $`D_d/(240F_d)`$ and the error at most $`2\cdot2^{\omega(d)}`$. Uniformly $`F_d\le2^{\omega(d)}=O(N^{1/4})`$ by bounding factors for primes at least 16 by $`p^{1/4}`$.

Put $`q=2x+d`$, $`\ell x\equiv1\pmod{gq}`$, test $`\ell/(gq)`$. We have $`2N<q<(3-4\beta/5)N`$. Absence of integral residues $`0,\pm1,\pm2`$ mod q and, for $`g=2`$, odd-speed residues $`\pm1,\pm3,\pm5`$ mod $`2q`$ gives fixed clearance margin. These pairs give distinct reduced fractions since q and the inverse x recover d. The complete possible integral w list is

```math
d,\ x,\ 2x,\ x+d,\ q,\ q+d
```

by listing $`0,\pm x,\pm2x`$ mod q up to $`7N/3`$. The first is absent. The next two cannot be assigned by parity and coprimality to 3. If $`x+d`$ is assigned its child $`(x+d)/2`$ is even, exceeds $`N/2`$, and has deficit between $`9D_d/20`$ and $`D_d/2`$. If q or $`q+d`$ is assigned the child is a third of it, in $`(2N/3,7N/9]`$. This last type cannot occur for $`d>N/2`$. Thus all children exceed $`N/2`$, and from there only an odd parent can have a child, necessarily even. For odd speeds when $`g=2`$, the possibilities are $`(4j+a)x+2jd`$ with $`a\in\{\pm1,\pm3,\pm5\}`$, $`|j|\le1`$: larger $`|j|`$ gives a negative value or one greater than $`7N/3`$ since $`x>N`$. All slopes are nonzero. Consequently a given extra costs at most 18 choices per d.

Let $`H'`$ contain all the assigned children so obtained. By the shifted test (shift zero) only $`o(N^2)`$ pairs escape all these blockers. For fixed $`T>1`$ all but $`o(N)`$ parents with $`F_d\le T`$ must satisfy $`\beta N/(1000F_d)\le18(s+|H'|)`$, since otherwise each contributes at least $`\beta N/(1000T)`$ escaping pairs. Using the second moment also for $`F_d>T`$, then $`T\to\infty`$, gives

```math
\limsup |H|/N\le 10^3(18000/\beta)^2\big(\limsup (s+|H'|)/N\big)^2. \tag{8}
```

For unassigned holes $`d>4N/5`$ restrict first to $`d\le(1-\zeta)N`$ for fixed $`0<\zeta<1/5`$. No integral speed in units of g is a multiple of d, by the assignment rule. At reduced fractions of denominator gd, integral speeds have a fixed margin. Each odd speed in the case $`g=2`$ can spoil at most two numerators via residues $`\pm1`$ (a solution requires invertibility). Otherwise the margin is fixed. Thus except for $`o(N)`$ such d with $`F_d\le T`$, $`d/F_d\le\varphi(gd)\le4s`$ by the same escape count. Let $`T\to\infty`$, then $`\zeta\downarrow0`$. The upper limiting proportion here is at most $`25000(\limsup s/N)^2`$.

Start (8) with $`H_0=S\cap[1,4N/5]`$, then its children and grandchildren. The next generation is empty. Each of the first three generations has deficit at least $`N/100`$. Put $`a=\limsup s/N\le10^{-70}`$. With $`\beta=1/100`$ the coefficient in (8) is below $`10^{18}`$. Backwards each generation has limiting upper proportion at most $`4\cdot10^{18}a^2\le a`$. Thus $`a\le(4\cdot10^{18}+25000)a^2`$, forcing zero. Now repeat (8) with **all** holes of deficit at least $`\beta N`$, for any fixed small $`\beta>0`$. The same depth bound holds, and child and grandchild deficits stay at least $`\beta N/10`$. Backwards each proportion is zero. Finally send $`\beta\downarrow0`$. The cap gives the symmetric-difference conclusion, proving A on every subsequence. Both grid limits have zero density at the odd top sliver, excluding Case 1.

## 7. The unit-tiling case for every $`2<C<4`$

Take a weak limit as in §1, extend f by zero, and put $`F(x,r)=f(x,r)+f(-x,-r)`$. Write T for the units s for which

```math
\sum_{j\in\mathbb Z} F(x+2j,r+js)=1 \quad\text{a.e.}
\tag{9}
```

Suppose $`b\in T`$. The following proof includes the analytic steps to specify exactly what the finite check uses.

### 7.1. Finite residue dependence

For $`0<x<(4-C)/3`$,

```math
f(x,r)+f(2x,2r)+f(3x,3r)\ge1 \quad\text{a.e.} \tag{10}
```

On compact inner subintervals choose a fixed y-window immediately below 4 with $`y>C+3x`$ and $`y>3`$. The only Band 3 candidates are the three displayed forward terms. Each h in the corresponding x-window has $`\gg N`$ coprime denominators there if $`h/\varphi(h)\le T_0`$ for fixed $`T_0`$, by inclusion-exclusion with error $`O(2^{\omega(h)})`$. Inverse misses cost $`o(N^2)`$. The other h cost $`O(N/T_0^2)`$ by §2. Thus all but $`o(N)`$ h have one of the three multiples selected. Test the resulting indicator inequality on intervals and cylinders, using the injective maps $`h\mapsto jh`$ (a cylinder mod L maps to one mod $`jL`$, real length multiplies by j). This proves (10).

For every $`s\in T`$ and $`r_0\in G`$ such that all $`s-jr_0`$ are units for $`1\le j\le3`$, at least one of them is in T. Indeed (9) gives $`1-f(2-jx,s-jr)\ge f(jx,jr)`$ a.e. for small positive x. Average the sum using (10) on $`(0,\epsilon)\times(r_0+P!G)`$. Each deficit average is at most j times its full-cylinder average at level $`P!`$ on $`(2-j\epsilon,2)`$ about $`s-jr_0`$. Thus some full average is at least $`1/6`$. Take $`P\to\infty`$, $`\epsilon\downarrow0`$ and a subsequence with j fixed. For each fixed cylinder and window, the limiting missing proportion supplies free denominators since $`2(2-3\epsilon)>C`$. On that progression the mean of $`1-\varphi(q)/q`$ is at most $`1/P+o(1)`$ by the reciprocal tail, and the mean number of missing primitive signed residues divided by N on the free subset tends to zero (trim an arbitrarily short terminal portion near 2 for the shifted test). Diagonal choice gives free $`q/N\to2^-`$, $`q\to s-jr_0`$ profinitely, with $`o(N)`$ total missing signed residues. Testing the cover at those individual q against continuous functions on $`(0,2)`$ and cylinders, translating each of the finitely many sheets, yields $`\sum F\ge1`$ there at the limiting shift. Reindexing extends to the line and integrating one period gives equality by the cap. This individual-denominator argument also proves the unit-tiling conclusion whenever a sequence of such denominators is available.

For a nontrivial additive character $`\chi`$ of order q with nonzero coefficient in F (as a function of x), Fourier transformation of (9) gives

```math
\sum_{j=-2}^{1}\chi(s)^j\widehat F_\chi(x+2j)=0\qquad(0<x<2)
```

a.e. There are at most three residues of T mod q, since four distinct phases would annul all coefficients by the Vandermonde determinant, covering the entire support. On every prime power $`l=p^a\mid q`$ the same cardinality bound applies. Each residue r mod l avoiding $`b-jr=0`$ mod p for $`1\le j\le3`$ lifts to $`r_0`$ as above by setting the other prime components to zero. Hence

```math
(p-\#\{j^{-1}\bmod p:1\le j\le3,\ p\nmid j\})p^{a-1}
  \le 3\sum_{j=1}^3\gcd(l,j).
```

For $`p\ge13`$ the left side is at least 10 and the right side 9. The remaining possible powers are $`2,4,8,16,3,9,27,5,7,11`$. Their lcm is $`L=166320`$. Thus f factors a.e. through $`\mathbb Z/L`$, by Fourier completeness (or approximation by cylinder averages). We now write $`f(x,c)`$ for this finite family.

### 7.2. Why the profile is binary

At residue zero, integration of (10) over $`(0,\epsilon/3)`$ gives $`\int_0^\epsilon f(x,0)\,dx\ge2\epsilon/11`$. By (9) the missing proportion in class b below 2 on width $`\epsilon`$ is at least $`2/11`$. We use the smaller lower bound $`1/7`$ below.

Fix small $`\epsilon`$ with $`3\epsilon<4-C`$ and $`2(2-\epsilon)>C`$. Take $`Q=P!`$ divisible by L, $`q_0`$ the largest integer $`\le2N`$ in class b mod Q. In the window $`(2-\epsilon,2)N`$ the free $`q=q_0+tQ`$ occupy at least $`1/7`$ of an ambient consecutive interval of $`T_N=\epsilon N/Q+O(1)`$ integers t ending at zero for large N, by weak convergence (include zero in the ambient interval). Write B for those t. Fix $`0\le c<Q`$, $`n=\lfloor2N/Q\rfloor`$, $`h=c+iQ`$ for $`0\le i<n`$, and X the indicator of signed speeds on the line. Set

```math
Z_t(i)=\sum_{j=-2}^1 X(h+jq).
```

The average proportion of zeros over B and i is $`O(\epsilon+1/P)+o(1)`$. Indeed outside $`0<h<q`$ costs $`O(\epsilon+1/n)`$, all possible lifts are listed, primitive misses cost $`o(N^2)`$ for fixed parameters by trimming at 2 as above, and common primes must exceed P. Summing products $`(\epsilon N/(Qp)+1)(2N/(Qp)+1)`$ gives relative cost $`O(1/P)+o(1)`$. The mean over i for each t differs from that at zero by $`O(\epsilon+1/n)`$ by shifting index ranges. At zero the limit is 1 by weak convergence in the four classes and (9). Since $`|Z-1|=Z-1+2\mathbf1_{Z=0}`$ and $`|Z-1|\le3`$, mean squared error is $`O(\epsilon+1/P)+o(1)`$.

Define $`u_j(v)=F(2v+2j,c+jb)`$ on $`(0,1)`$, $`U_j(i)`$ its exact cell average on $`[i/n,(i+1)/n)`$, and $`a_j(i)=X(c+iQ+jq_0)-U_j(i)`$. The $`U_j`$ sum to 1. On every fixed progression of i, the $`a_j`$ tend weakly to zero against continuous functions of $`i/n`$ with normalization $`1/n`$. Indeed weak convergence at level Q times the progression modulus gives the same $`u_j`$ by L-periodicity, and the cell averages have the same limit by continuous approximation in $`L^1`$. The shift of the real origins is $`O(Q/N)`$. On making the i indices cyclic the wrap errors cost $`O(\epsilon+1/n)`$. By Jensen the squared translation errors for $`U_j(i+jt)`$ are bounded by the squared periodic $`L^2`$ translation modulus of $`u_j`$ at scale $`2\epsilon`$ for large N. The finite family gives a common $`\omega(\epsilon)\to0`$. We obtain

```math
\mathbb E_{t\in B,i\bmod n}\left|\sum_j a_j(i+jt)\right|^2
  \le O(\epsilon+1/P+\omega(\epsilon))+o(1).
```

For clarity, Parseval controls the total energy of the four errors here. Normalize the four coefficients at any one frequency to norm one, skipping a zero vector. Multiplying by a phase turns the resulting Laurent polynomial into a polynomial of degree at most 3. Uniformly on the coefficient sphere its modulus on the unit circle is at least some $`\gamma>0`$ outside three arcs of length $`1/1000`$ each in turns: cover the roots for each polynomial by open arcs, use the positive minimum elsewhere, then a finite subcover of coefficient neighborhoods. For $`\theta=k/n`$ outside the neighborhoods of radius $`1/T_N`$ of rationals with denominator at most 1000, pigeonholing multiples of $`\theta`$ gives a reduced $`a/d`$ with $`1000<d\le T_N`$ and error $`\le1/(dT_N)`$. The points $`t\theta`$ in a given arc of length l number at most $`(T_N/d+1)(dl+3)\le2T_N(l+3/d)`$ by comparison with $`ta/d`$. The three arcs together cost at most $`0.024T_N<|B|/2`$. Thus the average squared polynomial is at least $`\gamma^2/2`$. The exceptional neighborhoods contain $`O(1+1/\epsilon)`$ frequencies for fixed parameters. There each $`\widehat a_j`$ tends uniformly to zero by writing $`\theta=a/d+\lambda/n`$ with bounded $`\lambda`$, separating progressions mod d and using a finite net of continuous exponentials. This proves a bound $`O(\epsilon+1/P+\omega(\epsilon))/\gamma^2`$ on the limiting total normalized error energy.

That limit equals $`\sum_j\int_0^1 u_j(1-u_j)`$ by $`X^2=X`$, convergence of cell averages in $`L^2`$, and continuous approximation of the cross term against bounded X. For c fixed mod L it is independent of P and $`\epsilon`$. Send P to infinity and $`\epsilon`$ to zero. Each integral vanishes. This proves binarity over every sheet. No regularity of $`u_j`$ beyond bounded measurability was used.

### 7.3. Interval order and its finite tests

For a.e. y just below 2 with $`f(y,b)=0`$ one has

```math
\sum_j F(x+jy,c+jb)\ge1
```

for a.e. x and every c mod L. Indeed apply the two-form product argument of §1 to the missing-q indicator times each signed sheet, subtract the missing indicator, and restrict q to b mod $`P!`$, h to c mod L. On interior rectangles the normalized lower error is $`O(1/P)`$ from common primes, with primitive error vanishing first. The main terms are independent of P by L-periodicity. Differentiate and extend by reindexing. The same proof works for any unit class with missing y accumulating in positive measure at 2 from below, and gives (9) by $`L^1`$ continuity and mass.

Choose such y tending up to 2. At (9) there is a unique active index $`J_c(x)`$ a.e. Subtract (9) from the cover at $`2-t`$, integrate against a nonnegative smooth compactly supported $`\psi`$, translate each term by $`jt`$, divide by t and let $`t\downarrow0`$ along the chosen sequence. This gives $`\int J_c\psi'\ge0`$. Only boundedly many indices occur locally. Convolution with nonnegative smooth approximate identities gives a nonincreasing representative. Thus the zero-index set in each signed fiber is an interval up to null sets, possibly empty. Write the intervals $`I_i=(A_i,B_i)`$, reindexing by the unit b so the step is 1. Reflection gives $`I_{-i}=-I_i`$. As x increases in the periodization, the active indices decrease. Consequently for successive nonempty fibers i and $`i+k`$,

```math
B_{i+k}=A_i+2k.
```

Indeed the translated intervals tile the line and are ordered, so adjacent endpoints coincide. The b class misses a left sliver at 2 by the positive deficit in §7.2 and its interval description.

Here are the exact Boolean constraints used in [descent.py](descent.py). No rounding to intervals of unit length is involved. Write $`P(i,j)`$ for membership in $`I_i`$ immediately at the indicated side:

```math
j=0,1,\ldots,7:\qquad 0^+,1^-,1^+,2^-,2^+,3^-,3^+,4^-.
```

For negative j use $`P(i,j)=P(-i,-1-j)`$ by reflection. These are one-sided a.e. values, well defined since there are only finitely many intervals. They describe a common sufficiently small neighborhood on each indicated side.

* $`P(1,3)`$ is false. Under the supposition of no opposite free unit classes, $`P(i,3)\lor P(-i,3)`$ holds for every unit i mod L.
* For $`0\le j<4`$ exactly one $`P(i+k,j+4k)`$ holds over $`-2\le k\le1`$, by (9).
* For $`-8\le j<j+2\le k<8`$, $`P(i,j)\land P(i,k)\Rightarrow P(i,j+1)`$ by the interval property.
* At least one of $`P(i,1),P(2i,3),P(3i,5)`$ holds by Band 0 just below 1. At least one of $`P(i,0),P(2i,0),P(3i,0)`$ holds by (10).
* For $`\gcd(h,c,L)=1`$, $`0\le j<4`$, either $`P(c,3)`$ or at least one $`P(h+kc,j+4k)`$, $`-2\le k\le1`$, holds. This is Band 1 at spacing 2 for every class missing the left sliver, including nonunits.

For the last two band tests, weak convergence to a binary interval profile implies $`o(N)`$ edits to the actual interval model by counting on finitely many continuity sets. A failed condition persists on an open interval or rectangle: first take x strictly on the designated side, then y sufficiently close to 2 from below. Other lifts are out of range since $`C<4`$. In Band 1 the CRT count of §2 gives $`\gg N^2`$ primitive pairs and each edit affects $`O(N)`$ pairs including changes of the blocker. Band 0 uses the totient moment of §2. These arguments justify the tests even for very short slivers.

The script imposes the displayed conditions only at $`|i|,|h|,|c|\le13`$, retaining all referenced outer variables. It generates 5538 clauses. Unit propagation deletes satisfied clauses and removes false literals. Conflicting units or an empty clause give failure, an empty list gives success, and otherwise both signs of a most frequent variable are tried. This is exhaustive by induction on unassigned variables. It returns **unsatisfiable**. There is no solver dependency. Radius 12 is satisfiable, and removing the no-opposite condition admits all three grids tested by direct substitution. Thus some pair of opposite unit classes misses left slivers.

### 7.4. Finishing the classification

Use that new unit as step 1 instead. Both orientations now supply (9) and interval order by §7.3. Besides $`B_{i+k}=A_i+2k`$ we have $`A_{i+k}=B_i-2k`$. Midpoints are equal along the cyclic list of active fibers, hence zero by reflection. Write their radii $`R_i`$, zero on empty fibers. Consecutive positive radii at distance k sum to $`2k`$, so $`k\le3`$. We have $`R_1<2`$ and

```math
\max_{m=1,2,3} R_{mi}/m\ge1.
```

In particular $`R_0\ge1`$. For $`R_c<2`$, $`\gcd(h,c,L)=1`$, the spacing-two cover requires

```math
\max(R_h,R_{h+c}-2)+\max(R_{h-c},R_{h-2c}-2)\ge2.
```

Indeed these maxima measure reach from left and right on $`(0,2)`$ by the four lifts, with the same open-rectangle justification. For $`R_h=0`$ this forces at least one of $`R_{h-c},R_{h+c}`$ to be at least 2 since $`C<4`$.

If $`R_1>0`$ then $`R_0+R_1=2`$. With $`c=0,h=1`$ the inequality gives $`R_1\ge1`$, so both equal 1. Every positive radius is 1 or 3 by the transition rule, and every unit has radius at least 1 by $`c=0`$. If $`R_h=0`$, the neighbors $`h\pm1`$ cannot both have radius 3 since their sum would have to be 4. Choose one as c with $`R_c<2`$. Then $`R_{h-c}=1`$ so $`R_{h+c}=3`$. This neighbor of $`2h`$ forces $`R_{2h}=0`$. Band 0 forces $`R_{3h}=3`$, so $`3h\pm1`$ are zeros. Write $`L=3^a m`$, $`(3,m)=1`$. The projected nonempty zero set mod m is stable under both permutations $`h\mapsto3h\pm1`$, hence their inverses and translation by 2. If m is even the permutations switch parity, so the projection is full in either case. Choose a zero projecting to the preimage of 1 under $`3h+1`$ mod m and apply that map. The resulting zero is a unit mod L, impossible. Thus all radii are 1.

If $`R_1=0`$, take $`h=1`$ for every c with $`R_c<2`$. By reflection c has a neighbor of radius at least 2, impossible if c is active by the transition rule. All positives are at least 2. A radius 2 forces the next to be 2 at distance two, since distance three would require 4. Iterating gives the second grid since $`R_0>0`$. Otherwise all gaps are three, the support is the multiples of 3 and the radii alternate with sum 6. Band 0 at 1 and 2 forces $`R_3,R_6\ge3`$, so both equal 3. This is the third grid, possible only when $`C\ge3`$. The $`o(N)`$ edit statement completes B.

## 8. A further measurable obstruction in Case 1 — large reciprocal sums are forced too

For $`2<C<4`$ suppose $`0\le f\le1`$, supported up to C, of mass at most one, has **no** unit tiling. Assume only the Band 1 star including the single blocker near 2. For almost every primitive pair $`(r,b)`$ and real pair $`(x,y)`$ with $`0<x<y`$, y just below 2, it gives

```math
f(y,b)<1\quad\Longrightarrow\quad
\sum_{j=-2}^{1}F(x+jy,r+jb)\ge1.
\tag{11}
```

Indeed the forest joining the blocker to every sheet gives this after factoring out $`1-f(y,b)`$. Take $`2y>C`$ to exclude the sheets beyond these four. This hypothesis holds for actual limits by §1, whose Band 1 derivation applies unchanged up to four on this window.

**Theorem C.** There are fixed $`\epsilon,d>0`$ and an integer $`P_0\ge5`$ such that for each $`P\ge P_0`$, every unit class $`a\bmod P!`$, every $`H\ge P`$, every finite $`R>0`$, and a.e. $`2-\epsilon<y<2`$, the set

```math
\{b\equiv a\pmod{P!}: f(y,b)=1,\quad \sum_{p>H,\ p\mid b}1/p>R\}
```

has positive Haar measure. There is a quantitative version: before the reciprocal-sum restriction, saturation has probability at least d under **any** of the finite independent prime biases described below. In particular saturation confined to $`\Omega_\delta`$ for any finite $`\delta`$ cannot be the sole obstruction.

For a unit s, the sum in (9) at s has integral at most 2 over $`(0,2)\times G`$. Since equality a.e. fails, the sum is below 1 on a positive measure set. By rectangle differentiation choose an interval compactly inside $`(0,2)`$ and a cylinder $`r_0+L_0 G`$ where its average is strictly below 1. This average depends continuously on real spacing near 2 by $`L^1`$ translation, and only on $`s\bmod L_0`$. By compactness of the unit group, a finite family of tests suffices, with a common deficit $`3d>0`$, width $`\epsilon`$ and all $`L_0\mid P_0!`$. Shorten the width so all x tested are below y, and enlarge $`P_0`$ so $`1/P_0<d`$.

Fix a unit class a at the stated level and choose a corresponding test. Choose x uniformly on its interval. At primes up to P take b uniform in the designated class and r uniform in the test cylinder, independently. At any finite selection of primes $`p>P`$, choose independently across primes the following joint law modulo p, lifting with independent uniform higher digits. Write $`J_*=\{-2,-1,0,1\}`$.
* With probability $`\alpha_p\in[0,1-4/p]`$ choose $`b=0`$ mod p and r uniform nonzero.
* Otherwise b is uniform nonzero. For each $`j\in J_*`$ give $`r=-jb`$ probability $`1/[p(1-\alpha_p)]`$ conditional on b, sharing the remaining probability uniformly among the other $`p-4`$ residues.

This law never has a common prime at such p. Each $`r+jb`$ is uniform: zero has probability $`1/p`$, and the nonzero values are symmetric under scaling. At other primes take independent Haar coordinates. Thus **each** $`r+jb`$ has precisely the original shifted test cylinder distribution, regardless of the biases. All input laws are absolutely continuous with respect to product Haar because only finitely many coordinates changed. The expected sum in (11) is at most $`1-3d`$, whereas nonprimitive pairs cost at most $`\sum_{p>P}1/p^2<d`$. Hence the marginal probability of saturation is at least $`2d`$ for a.e. y. Finally bias the primes $`H<p\le B`$ by $`1-4/p`$. Their reciprocal sum from divisibility has expectation tending to infinity (Euler's divergence follows from the harmonic series bounded above by the finite prime Euler product), with variance bounded by $`\sum p^{-2}`$. For finite B large enough the probability of sum at most R is below d by Chebyshev. The intersection retains probability at least d, proving C by absolute continuity. All real averages were over exact intervals.

This gives a further restriction on the remaining measurable problem. It does not force a uniform Haar mass at arbitrarily large R, since the change of measure can be very expensive. A simple relaxation survivor at **positive excess** is $`f=\tfrac12\mathbf1_{(0,2)}+\tfrac12\mathbf1_{(2-\epsilon,2)\times\Omega}`$, $`0<\epsilon<1`$ (the first summand is independent of the residue). It passes the full forest tests: if a vertex is one, root its component there. Otherwise in Band 1 the blocker y and the two lifts x and $`y-x`$ are half. In Band 2 for $`x<1`$ the two half vertices x and $`2x`$ are parallel, so the induced forest on the positive vertices either has two isolated vertices or at least three half vertices. For $`x>1`$ the three half vertices are x, $`y-x`$, $`y-2x`$. In each case the score is at least one. Band 0 has two half multiples. This example has mass $`1+\epsilon\mu(\Omega)/2`$ and therefore **does not** solve the mass-cap survivor request.

## 9. All widths in the residue-independent, support-two measurable problem

**Theorem D.** Suppose $`f(x,r)=f(x)`$, $`0\le f\le1`$, $`f=0`$ above 2, and f passes the complete Band 1 forest tests including the blocker and Band 2 up to 3. If $`f=1`$ a.e. on any left sliver at 2, then $`\int f>1`$. This closes the intermediate widths in the support-two question of C2(c) without any regularity assumption. The argument also works when the declared height exceeds two but the actual profile vanishes above two.

Suppose the mass is at most one. Band 2 at 3 gives

```math
f(x)+f(2x)\ge1\qquad(0<x<1/2) \tag{12}
```

a.e., since the other forms vanish. Equivalently take y sufficiently close to 3 on compact inner intervals. As f is independent of residue, the positive measure of primitive residue pairs suffices throughout. Integration on $`(0,1/2)`$ shows $`\int_0^1 f\ge1/3`$. Let $`e`$ be the maximal length of the saturated sliver. By countable exhaustion it is attained up to null sets, and $`0<e\le2/3`$. Write $`t=2-e`$, $`w=1-e`$, $`B=(2w,t)`$ and $`A=\int_B f`$. There are good $`y\uparrow t`$ with $`f(y)<1`$ by maximality. For $`2-y<x<2y-2`$ the only possible lifts are $`x,y-x`$ besides blocker y. The star at y and continuity of translations in $`L^1`$ imply

```math
f(x)+f(t-x)\ge1\qquad(e<x<2w)
```

a.e. Thus the central interval costs at least $`(2-3e)/2`$. Writing $`L(z)=\int_0^z f`$, our budget is

```math
L(e)+A\le e/2. \tag{13}
```

The other star, centered at x, is decisive. For a.e. $`0<x<1/2`$ with $`f(x)<1`$,

```math
f(y-x)+f(y)+f(y+x)\ge1\quad\text{for a.e. }1+x/2<y<t-x. \tag{14}
```

Indeed $`2y-x>2`$, so the full list including the blocker reduces to $`x,y-x,y,y+x`$. The center x is independent of each leaf. No independence between all four variables is required.

We use a consequence of (12): if $`0<z\le1`$ and f is one on $`(0,a)`$ up to null sets, then

```math
L(z)\ge z/4+a/2\qquad(0\le a\le z).
```

For $`a\ge z/2`$ this follows from $`L(z)\ge a`$. Otherwise integrate (12) on $`(a,z/2)`$, whose two charges together cost at most $`2\int_a^z f`$. The weaker formula with negative a also holds without a saturation requirement.

Set $`A_-=\int_{B\cap(0,1)}f`$, $`A_+=A-A_-`$. For a fixed x as in (14) restrict y further to $`y>2w+x`$. The available length, if positive, is

```math
\min(e-2x,\ w-3x/2).
```

All three leaf arguments are in B, and only $`y-x`$ can lie below 1. Hence the integral of the left side over this interval is at most $`3A_++A_-=:M`$. It follows that f is one a.e. up to

```math
a=\min(a_1,a_2),\qquad a_1=(e-M)/2,\quad a_2=2(w-M)/3
```

when positive, since $`a\le e/2<1/2`$.

If $`e\le1/2`$, for $`x>0`$ the stronger lower endpoint $`2w+x`$ already exceeds $`1+x/2`$, so the available length is $`e-2x`$ and we may always use $`a_1`$. In any case where $`a_1`$ applies,

```math
L(e)+A\ge e/4+a_1/2+A=e/2+A-M/4\ge e/2+A/4.
```

This forces $`A=0`$, f one on $`(0,e/2)`$ and zero on $`(e/2,e)`$ a.e., and equality in the central reflection bound.

In the remaining case $`e>1/2`$ with $`a_2`$ the minimum, we have $`a_2\le w`$. By (12) on $`(w,1/2)`$ the cost there is at least $`1/2-w-A_-/2`$. Since $`e>1/2`$,

```math
L(e)+A\ge w/4+a_2/2+1/2-w-A_-/2+A
  =e/2+w/12+A_-/6,
```

contradicting (13).

Finally in the equality case with $`e>1/2`$, $`w\ge e/2`$, and (12) forces f one throughout $`(w,1/2)`$ since $`A=0`$. This contradicts the zero interval. With $`e\le1/2`$, (12) forces f one on $`(e,2e)`$, inside the central interval. Reflection equality therefore extends the zero interval B down to $`2-3e`$. Now choose x just above $`e/2`$ and below e and $`1/2`$, and y with

```math
\max(2-3e+x,1+x/2)<y<t-x.
```

This is an open region of positive area: at $`x=e/2`$ the available length is $`\min(e,1-7e/4)>0`$. All three leaves of (14) and its center are zero a.e., a contradiction. This proves D.

## Status and verification

A proves an explicit unconditional breach for actual sequences and B completes the requested residue descent. For $`2+c_0<C<3`$ without a unit tiling I have neither a closure nor a mass-at-most-one rough-saturated measurable survivor satisfying all the bands and HW. Theorem C describes a necessary obstruction rather than a construction. The sharp rough-odd version of 7D remains unresolved here.

Run [reproduce.sh](reproduce.sh) in this directory. The standalone Python checks cover the exact Boolean contradiction and controls, rational inequalities, finite band lifts, assignment geometry, Fourier constants and local coupling identities. Analytic limiting arguments require mathematical review independently of these checks.
