# Wave 9D — How many relations does a missed cube force?

Research note, 20 December 2026. Throughout, $`k`$ counts moving speeds, $`n=k+1`$, speeds are nonzero integers, and $`L(v)=\max_t\min_i\|tv_i\|_{\mathbb T}`$. Distinct positive speeds are assumed for LRC. The two rank theorems also allow repetitions, arbitrary starting positions and closed subgroups with surjective coordinate projections. Logarithms are natural unless marked.

## Results and scope

Here are the results I derive in this note. Priority is unverified. The principal claims are mathematical arguments, with computational cross-checks. They have not undergone peer review or formal verification.

* **Two large families of relations.** If $`L(v)\le 1/n`$, then for each fixed $`\varepsilon>0`$ and sufficiently large $`k`$, there are at least $`(1/2-\varepsilon)k`$ linearly independent **odd** relations of Euclidean length at most $`C_\varepsilon\sqrt k`$. Separately, there is a saturated sublattice of rank at least $`k/2-O(k/\log k)`$ with determinant per dimension at most $`O(\log^5(2k))`$. It can be chosen with an odd basis. The two conclusions need not use the same basis. The corresponding unsigned assertions hold for every shift. See §§3–5.
* **Finite reduction.** Assuming LRC for smaller sizes, any primitive vector with $`L(v)\le1/n`$, including equality, satisfies

```math
\boxed{\quad \|v\|_2\le k^{k/2}\exp\big(O(k\log\log(3k))\big).\quad}
```

  Section 6 gives an explicit version with no asymptotic constants. The argument combines a low-determinant initial sublattice, coalescence, and the reverse Minkowski theorem. The asymptotic exponent of $`k`$ in the speed cutoff drops from $`2k+o(k)`$ in the [Malikiosis–Santos–Schymura benchmark](https://arxiv.org/abs/2411.06903) to $`k/2+o(k)`$. The constants here are expensive. No claim of a better small-instance check is intended.
* **A single positive law on odd relations.** For a missed box of half-widths $`h_i`$, a common measure satisfies $`\mathbb E m_i^2<1/(4h_i^2)`$ for every coordinate of a runner orbit, with all mixed differential inequalities in §2. This implies $`\|m\|_2^2<k(n/(n-2))^2`$ for some odd relation at the LRC threshold. It gives a constant loneliness guarantee for odd girth larger than $`k`$ by a fixed factor.
* **Localized obstructions.** The odd signed relations alone must have a component of rank at least $`(\log_2 k)/2-O(1)`$. A product of arbitrarily many separated Schur triples still gives strict LRC for $`k\ge18`$ (§7). Sections 8–9 give arithmetic families, a flow consequence, and exact stress tests.

These statements do **not** settle LRC. In particular the consecutive speeds obey the rank obstructions and attain equality. The numerical checks do not simulate hypothetical counterexamples.

**Provenance.** [Beck and Everett](https://arxiv.org/abs/2609.06259) already isolate harmful odd relations and use a compact Fourier window. [Yi, Gill, Kim and Bu, v3](https://arxiv.org/abs/2610.40694v3), especially §§16–19, already obtain odd signed relations, a weighted counting theorem and a covariance transference theorem for closed subgroups. Their box result controls the whole second-moment matrix by a projection and gives trace bound $`d/2`$ in scaled coordinates for relation rank $`d`$. Our coordinate argument gives trace $`k/4`$ and mixed inequalities, with no such matrix comparison. Their matrix result can be stronger in small rank. The Riesz methodology has precedents including [Bedert](https://arxiv.org/abs/2511.16636). The coalescence argument occurs in Yi et al., Lemma 11.2. [Allikvere, §3](https://arxiv.org/abs/2609.02604) uses a projected lattice flag and Gram–Schmidt prefix constraints. Our flag uses the minimum determinant over sublattices of each successive quotient. Our key additional construction is to remove a small, different set of factors for each exceptional coordinate. This preserves most of a probability density while neutralizing every significant harmonic on that coordinate.

## 1. Exact certificates, topology and geometry

Write $`H=C_v\le\mathbb T^k`$, or more generally a closed subgroup, with normalized Haar measure. Its annihilator is $`\Lambda=\{m\in\mathbb Z^k:m\cdot x=0\pmod1\text{ on }H\}`$. For the orbit this is exactly $`v^\perp\cap\mathbb Z^k`$. Put $`B(\theta,h)=\{x:\|x_i-\theta_i\|_{\mathbb T}<h_i\ \forall i\}`$, with $`0<h_i<1/2`$. The unshifted target uses $`\theta=\mathbf1/2`$ and $`h_i=1/2-\delta`$. At $`\delta=1/n`$ an open hit means **strict** LRC. Conventional LRC uses the closed cube. The case $`k=1`$ is immediate, so take $`k\ge2`$.

Let $`\pi`$ be orthogonal projection onto $`E=v^\perp`$, $`L_p=\pi\mathbb Z^k`$, $`K=\pi[-1/2,1/2]^k`$. The kernel of $`\pi`$ is $`\mathbb Rv`$, and projection maps the open box to the relative interior of its projected closed box. For the latter assertion, an interior point can be dilated slightly about zero within the image and a lift contracted back. Therefore the **open** orbit test is

```math
L_p\cap(\pi\theta+2h\,\operatorname{relint}K)\ne\varnothing.
```

For a closed hit use $`K`$ itself. Since $`v`$ is integral the projection matrix is rational, so $`L_p`$ is a lattice. Testing pairings against the projected coordinate vectors gives $`L_p^*=\Lambda`$. The support function on $`E`$ is $`\|m\|_1/2`$, giving $`K^\circ=\{m\in E:\|m\|_1\le2\}`$. For primitive $`v`$, extending $`v`$ to a unimodular basis and computing the volume by projection gives $`\det L_p=1/\|v\|_2`$, hence $`\det\Lambda=\|v\|_2`$. Here and below determinants are Euclidean covolumes in the real span.

The zonotope has Euclidean volume $`\sum_i |v_i|/\|v\|_2`$. Indeed, for positive speeds each line parallel to $`v`$ through the cube exits at an upper facet, uniquely outside projected ridges. Projected upper facets thus tile the image up to null sets. Their Jacobians are $`v_i/\|v\|_2`$ by the base-times-height determinant formula. Reflections handle signs. This gives relative volume $`\sum_i |v_i|`$ for primitive speeds. Relative volume is the average number of points over shifts by integration over a fundamental domain. It does not specify the count at the center.

**A finite disjunctive separation certificate.** Choose representatives $`0\le\theta_i<1`$ and $`t\in[0,1]`$. For positive $`v_i`$ list $`a_i=\theta_i+z_i\in[-1/2,v_i+1/2]`$ with $`z_i\in\mathbb Z`$. For each lift form

```math
d(a)=\max\left(0,\max_i(-a_i),\max_i(a_i-v_i),
\max_{i<j}\frac{|v_j a_i-v_i a_j|}{v_i+v_j}\right).
```

Then $`\min_a d(a)`$ is the minimum sup-distance to the center. Indeed the time intervals $`[(a_i-u)/v_i,(a_i+u)/v_i]`$ and $`[0,1]`$ meet iff every pair meets, precisely $`u\ge d(a)`$. Distance at most $`1/2`$ is automatic, so the list suffices. For open emptiness give a maximizing obstruction of size at least $`h`$ for **each** lift. For closed emptiness require strictly greater. At positive $`h`$, strict interval inequalities are equivalent to $`d(a)<h`$. For unequal radii replace $`u`$ in the intervals by $`u h_i`$ and compare to 1. The pair normals $`v_je_i-v_ie_j\in\Lambda`$ are circuits. A single linear separation of the union of all lifts is not required.

**Exact parity test.** Let $`e(u)=\exp(2\pi i u)`$, $`g_i=f_i*\widetilde f_i`$, $`\widetilde f_i(x)=\overline{f_i(-x)}`$, with nonnegative real $`L^2`$ functions of integral one, supported on an interval of length $`h_i`$ and positive a.e. inside. Then $`g_i>0`$ precisely on $`\|x\|_{\mathbb T}<h_i`$, and $`\widehat g_i=|\widehat f_i|^2`$. The reflected convolution matters for asymmetric windows. Parseval gives absolute summability. Hence

```math
I(\theta)=\int_H\prod_i g_i(x_i-\theta_i)\,dx
  =\sum_{m\in\Lambda} w_m\cos(2\pi m\cdot\theta),\qquad
w_m=\prod_i|\widehat f_i(m_i)|^2.
```

An open hit is equivalent to $`I>0`$ since a relatively open nonempty subset has positive Haar measure. For general continuous tests use rectangular Fejér means, as raw absolute convergence need not hold. The tents have closed support touching the boundary and vanish there. A function supported in a smaller open subcube need not detect every hit. For a closed hit one may check every slightly enlarged open box and use compactness.

At the half-shift let $`E_w,O_w`$ sum weights of even and odd coordinate sum, respectively, with the origin included in $`E_w`$. Thus $`E_w-O_w=I(\mathbf1/2)`$, $`E_w+O_w=I(0)`$, and equality $`E_w=O_w`$ exactly certifies a missed open box. The coarse sufficient test $`O_w<1`$ discards all nonzero even terms. Zero Fourier coefficients mean some even rows give no help. For a distribution of centers replace the cosine by its expectation. A positive average certifies a hit at some center in its support. To certify the original box this way one must ensure the translated smaller boxes are inside it, for example by bounding the coordinate shifts by the lost radii.

The **odd girth** $`g=\min\{\|m\|_1:m\in\Lambda,\ \sum_i m_i\text{ odd}\}`$ is infinity for the empty set. An odd row gives $`\|m\|_1(1/2-L(v))\ge1/2`$ by pairing with the center. For primitive $`v`$, all speeds odd force all relations even. Otherwise some pair has opposite parity and $`v_je_i-v_ie_j`$ is odd. Thus $`g=\infty\iff L(v)=1/2`$, realized at $`t=1/2`$. Normalize common factors before using the parity of speeds.

## 2. A differential transference law for missed boxes

**Theorem 1.** Suppose $`H\cap B(\theta,h)=\varnothing`$. Put $`a_i=1/(4h_i^2)`$. There is one probability law on rows $`m\in\Lambda`$ with $`m\cdot\theta\notin\mathbb Z`$ such that, simultaneously for all subsets $`S\subseteq[k]`$,

```math
\mathbb E\prod_{i\in S}(a_i-m_i^2)\ge0.
```

For an orbit with nonzero speeds all these inequalities are strict. In particular for every nonnegative cost vector $`c\ne0`$ some such row satisfies $`\sum c_i m_i^2<\sum c_i a_i`$ on an orbit.

**Proof.** Use the windows $`f_i(x)=c'_i\cos(\pi x/h_i)`$ on $`[-h_i/2,h_i/2]`$, zero outside, with $`c'_i>0`$ chosen for unit integral. In distributions

```math
(a_i+\partial_x^2/(4\pi^2)) f_i
  =\frac{c'_i}{4\pi h_i}(\delta_{-h_i/2}+\delta_{h_i/2}).
```

The endpoint masses are the positive jumps of its first derivative divided by $`4\pi^2`$. Therefore $`p_i=(a_i+\partial_x^2/(4\pi^2))g_i`$ is continuous, nonnegative, zero for $`\|x\|_{\mathbb T}\ge h_i`$, and positive for $`0<\|x\|_{\mathbb T}<h_i`$. Twice integrating by parts, or using the displayed distributional identity, gives $`\widehat f_i(r)=O_i((1+|r|)^{-2})`$, so all mixed series used here converge absolutely.

In the parity test replace $`g_i`$ by $`p_i`$ on $`S`$. At $`\theta`$ the integral is still zero because every resulting product vanishes everywhere on $`H`$. At zero it is nonnegative and, along the runner orbit, strictly positive for all sufficiently small positive times. Subtract the two Fourier formulas and divide by the original $`I(0)>0`$. This proves the assertion with the **phase-defect law**

```math
\rho(m)=w_m(1-\cos(2\pi m\cdot\theta))/I(0).
```

Its normalization is the empty-subset identity. The singleton inequalities and a weighted average give the conclusion. ∎

For the half-shift the law lives entirely on odd rows. For equal $`h`$, Cauchy–Schwarz gives an odd row of $`\ell_1`$ length $`<k/(2h)`$. At $`h=(n-2)/(2n)`$, it suffices for strict LRC that $`g\ge kn/(n-2)`$, or that every odd row has squared length at least $`k n^2/(n-2)^2`$. For $`g<\infty`$, taking $`h=1/2-L(v)`$ is legitimate since $`0<L(v)<1/2`$. We obtain

```math
\tfrac12-\tfrac{k}{2g}<L(v)\le\tfrac12-\tfrac1{2g}.
```

In particular $`g\ge(1+\eta)k`$ implies $`L(v)>\eta/(2+2\eta)`$. These are sufficient tests. A short odd row is not a proof of failure.

**A geometric use with selected rows.** For a subspace $`W\subseteq E`$ spanned by relations define $`S_W=W^\perp\bmod\mathbb Z^k`$ (image of the real subspace). If $`x\in S_W`$ has $`h_i=\|x_i\|_{\mathbb T}-\delta>0`$ for every $`i`$, absence of strict loneliness forces for every positive $`c`$ a row **outside** $`W`$ with $`\sum c_i m_i^2<\sum c_i/(4h_i^2)`$. Indeed $`B(x,h)`$ is inside the lonely cube and all rows in $`W`$ pair integrally with $`x`$. This handles an already understood set of short rows without charging its multiplicity again.

## 3. A Riesz product with coordinate-dependent deletions

For a shift $`s`$ write $`y=x+s`$ with $`x`$ Haar on $`H`$. The bad sets are $`\|y_i\|_{\mathbb T}\le\delta`$. For a runner $`s=0`$ is the original problem. All projections, ranks and spans below are real unless called integer.

Let $`W\subseteq\operatorname{span}\Lambda`$ be spanned by lattice rows, of dimension $`r`$. Choose $`r`$ pivot columns $`P`$ on which restriction of $`W`$ is injective, and let $`B=[k]\setminus P`$. Thus $`W\cap\mathbb R^B=0`$. We use the following invariant for $`j\in P`$, with integers $`M,D\ge1`$ and cutoff $`R>0`$:

```math
\mathcal A_j(B;D,M,R)=
  \{ b\in\mathbb Z^B:\ \|b\|_\infty\le D,\ \|b\|_2\le R,\
b+q e_j\in\Lambda\ \text{for some }1\le q\le M\},
  \qquad p_j=\dim\operatorname{span}\mathcal A_j.
```

Vectors on $`B`$ are extended by zeros. Call $`p_j`$ the **restricted harmonic rank**. A pivot set $`P_j\subset B`$ of size $`p_j`$ kills every nonzero such $`b`$ when we require $`b|_{P_j}=0`$. For the orbit $`b=0`$ cannot occur. For the general-subgroup statements we require that each coordinate project onto the whole circle, equivalently $`q e_i\notin\Lambda`$ for $`q\ne0`$. Nonconstant finite-image characters are excluded.

Use the Fejér kernel $`F_d(u)=d^{-1}|\sum_{a=0}^{d-1}e(au)|^2`$. Define

```math
A_D(u)=\frac{D+1-F_{D+1}(u)}{D},\qquad
a(0)=1,\qquad a(b)=-\frac{D+1-|b|}{D(D+1)}
  \quad(1\le |b|\le D)
```

with $`a=0`$ otherwise. These are its Fourier coefficients. Direct expansion gives

```math
0\le A_D\le1+1/D,\qquad
A_D(u)\le 20D^2\|u\|_{\mathbb T}^2,\qquad
|a(b)|\le\exp(-b^2/D^2)\quad(D\ge3).
```

For the middle bound express $`A_D`$ as a convex combination of $`1-\cos(2\pi b u)`$, $`1\le b\le D`$, and use $`2\pi^2<20`$. For the last, $`1/D\le1/3<e^{-1}`$. For $`C\subseteq B`$ write $`A_C(y)=\prod_{i\in C}A_D(y_i)`$ and $`a_C(b)=\prod_{i\in C}a(b_i)`$.

**Deletion lemma.** Suppose for every $`C\subseteq B`$ the mean of $`A_C`$ lies in $`[1-\tau,1+\tau]`$. Suppose also, for each $`j\in P`$, with $`C=B\setminus P_j`$,

```math
\sum_{q=1}^M\left|\int_H A_C(y)e(qy_j)\,dx\right|\le u.
```

Let $`0<\eta`$, $`\delta+\eta<1/2`$ and $`2M\eta>1`$. If the shifted orbit or subgroup misses the open cube, then

```math
1-\tau\ \le\
20|B|D^2\delta^2(1+\tau)
  +\frac{2(\delta+\eta)}{1-1/(2M\eta)}
(1+\tau+2u)\sum_{j\in P}(1+1/D)^{p_j}. \tag{1}
```

**Proof.** Integrate the cover by bad events against $`A_B`$. Each bad coordinate in $`B`$ costs at most $`20D^2\delta^2(1+\tau)`$ by dropping its own factor. For a pivot $`j`$ use $`A_B\le(1+1/D)^{p_j} A_{B\setminus P_j}`$, with a different choice at each event. A majorant of its bad arc is

```math
Q=\frac{\mathbf1_{\{\|u\|_{\mathbb T}\le\delta+\eta\}}*F_M}{1-1/(2M\eta)}.
```

Indeed $`F_M(t)\le1/(4M\|t\|_{\mathbb T}^2)`$ off zero by the sine formula, and the tail beyond $`\eta`$ has integral at most $`1/(2M\eta)`$. Thus $`Q\ge1`$ on the bad arc, its degree is at most $`M-1`$ and all coefficients have modulus at most its mean, the prefactor in (1). Expanding $`Q`$ proves (1) including the pair of conjugate frequencies. ∎

By character orthogonality the absolute value of a tested harmonic is at most

```math
\sum_{\substack{b\in[-D,D]^C\cap\mathbb Z^C\\b+q e_j\in\Lambda}}
|a_C(b)|. \tag{2}
```

Each surviving $`b`$ has norm $`>R`$. This is the important distinction between the cost of suppressing a harmonic, which is a rank, and the number of its representations. We now give two ways of estimating (2).

## 4. Linear rank in a Euclidean ball

**Theorem 2.** For each $`\varepsilon>0`$ there is a finite $`C_\varepsilon`$ such that for all sufficiently large $`k`$, missing the open cube at $`\delta=1/n`$ forces

```math
\dim\operatorname{span}\{m\in\Lambda:\|m\|_2\le C_\varepsilon\sqrt{k}\}
\ \ge\ (1/2-\varepsilon)k.
```

For an unshifted orbit the same conclusion holds with just odd rows, enlarging the constant. In particular these odd rows have $`\ell_1`$ norm $`O_\varepsilon(k)`$.

**Proof.** Fix $`D\ge3`$, $`0<\beta<1/2`$, $`A>1/\beta`$, independently of $`k`$. Set $`M=\lceil An\rceil`$, $`\eta=\beta/n`$, $`s_0=\lceil3\log_2 M\rceil`$, $`R=D\sqrt{s_0}`$. Take $`W`$ to be the span of all rows of norm at most $`2D\sqrt k`$. No nonzero such row is supported on $`B`$. Thus $`\tau=0`$, and (2) has at most one summand for each $`q`$, by subtraction. Any survivor has more than $`s_0`$ nonzero entries, so $`u\le M2^{-s_0}\le M^{-2}`$.

We claim $`p_j\le3`$ for large $`k`$. Suppose $`b_1,\ldots,b_4`$ are independent, with respective $`q_i`$ in the defining range. Take $`N=\lfloor k^{2/5}\rfloor`$. Sort the $`(N+1)^4`$ integer tuples $`t\in\{0,\ldots,N\}^4`$ into bins according to $`\lfloor(\sum_i t_i q_i)/N\rfloor`$. There are at most $`4M+1`$ bins. One contains at least $`(N+1)^4/(4M+1)>N+1`$ tuples for large $`k`$. A line contains at most $`N+1`$ tuples by projection on any varying coordinate. Thus two independent differences $`d`$ occur in that bin. They give independent lattice rows

```math
m=\sum_i d_i(b_i+q_i e_j),\qquad
\|m\|_2\le4NR+N=o(\sqrt k).
```

Both rows belong to $`W`$, both are supported on $`B\cup\{j\}`$, and restriction to $`P`$ is injective on $`W`$. This is impossible since those restrictions lie on one coordinate axis.

Inserting these bounds in (1) yields

```math
\liminf_{k\to\infty} r/k\ \ge\
  \frac{1-1/(2A\beta)}{2(1+\beta)(1+1/D)^3}
```

along any sequence of missed cubes. Choosing $`\beta`$ small and then $`A,D`$ large proves the unsigned assertion. For the half-shift Theorem 1 gives an odd row $`m_0`$ of norm $`<n\sqrt k/(n-2)`$, already in $`W`$. Extend it to a basis of $`W`$ from the short generating rows. Add $`m_0`$ to each even basis row. This preserves independence and makes every row odd with the asserted bounds. ∎

The result also says that a missed cube forces many independent *narrow directions* for $`K`$, since its width in direction $`m`$ is $`\|m\|_1`$. This is stronger information than one upper bound on its least width. The determinant argument below uses different directions, without individual length bounds.

## 5. A sublattice of small determinant per dimension

Write $`D_*(\Gamma)=\inf_{0\ne J\le\Gamma}(\det J)^{1/\operatorname{rank}J}`$ for the minimum normalized covolume, interpreted as infinity for the zero lattice. We will only need the infimum definition. For any lattice subspace $`W`$ of $`\operatorname{span}\Lambda`$, put $`U=\operatorname{span}\Lambda\cap W^\perp`$ and $`\Gamma_W=\pi_U\Lambda`$. We use **saturated** sublattices $`\Lambda\cap W`$. The lattice $`\Gamma_W`$ is a lattice in $`U`$ because a basis of the saturated kernel extends to an integer basis of $`\Lambda`$ (the quotient is torsion free). In a flag $`W\subset W'`$ of lattice subspaces,

```math
\det(\Lambda\cap W')=\det(\Lambda\cap W)
\det(\Gamma_W\cap W'). \tag{3}
```

Indeed a lift of a basis of the latter intersection completes a basis of the former kernel, and projection factors the volume. If a sublattice of $`\Gamma_W`$ is used to enlarge $`W`$, saturating it only decreases its determinant, by its index. Empty determinants equal one.

**External theorem used here and in §6.** By [Regev–Stephens-Davidowitz, Theorem 1.2](https://arxiv.org/pdf/1611.05979), in dimension $`d\ge1`$, if $`D_*(\Gamma)\ge T>0`$, then

```math
\sum_{m\in\Gamma}\exp(-\pi(t_d/T)^2\|m\|_2^2)\le3/2,\qquad
t_d=10(\log d+2).
```

This follows by applying their theorem to $`\Gamma/T`$. This published reverse Minkowski theorem is our only deep geometric input. The elementary shifted Gaussian inequality

```math
\sum_{m\in\Gamma}\exp(-\pi s^2\|m+z\|_2^2)
  \le\sum_{m\in\Gamma}\exp(-\pi s^2\|m\|_2^2)
```

follows by expanding the periodized Gaussian in characters of the dual lattice. The coefficients are $`(\det\Gamma)^{-1}s^{-d}\exp(-\pi\|\xi\|_2^2/s^2)`$, all positive, from the Gaussian integral. A perpendicular component of $`z`$ only decreases the sum.

For $`T>0`$ define the **relation determinant profile**

```math
b_\Lambda(T)=\max\{\dim W:\ W\text{ a lattice subspace},
\ \det(\Lambda\cap W)\le T^{\dim W}\}.
```

This keeps the whole determinant budget, unlike counting short rows. If $`W`$ attains the maximum then $`D_*(\Gamma_W)\ge T`$. Otherwise one could enlarge $`W`$ via (3). This reasoning only uses a maximum of finitely many possible dimensions.

**Theorem 3 (explicit).** For $`k\ge2`$, put

```math
z=\lceil\log_2(2n)\rceil,\quad D=z^2,\quad
M=nz^2,\quad h_0=8z,\quad R=4Dz,\quad T=100Dz^3,\quad
\tau=n^{-2},\quad u=2Mn^{-4}.
```

If a shifted cube at $`\delta=1/n`$ is missed, then $`r=b_\Lambda(T)`$ satisfies

```math
1-\tau\le
  \frac{20kD^2}{n^2}(1+\tau)+
  \frac{2(1+1/z)(1+\tau+2u)}{n(1-1/(2z))}
(1+1/D)^{h_0}r. \tag{4}
```

In particular $`r\ge k/2-O(k/\log(2k))`$.

**Proof.** Choose a maximizing $`W`$ and pivots as before. On vectors supported in $`B`$ that belong to $`\Lambda`$, projection to $`U`$ is injective. It also distinguishes all $`b`$ for a fixed $`q`$ in (2), because their differences belong to $`\Lambda\cap\mathbb R^B`$. Consequently for any such nonempty fiber the projected $`b`$'s lie without repetitions in $`\Gamma_W-q\pi_U e_j`$. We take orthogonal projections in the ambient $`\mathbb R^k`$ even when $`b`$ itself is outside $`\operatorname{span}\Lambda`$.

For $`d=\dim U>0`$, $`T/(4D)\ge 2zt_d`$ since $`\log d\le z`$ and $`z\ge3`$. Every nonzero vector of $`\Gamma_W`$ has length at least $`T`$ by rank one. Applying reverse Minkowski and extracting the extra Gaussian decay gives

```math
\sum_{0\ne m\in\Gamma_W}\exp(-\pi\|m\|_2^2/(4D)^2)
  \le\tfrac12\exp\big(-\pi((T/(4D))^2-t_d^2)\big)\le n^{-2}.
```

The last inequality follows from $`T/(4D)\ge2zt_d`$, $`t_d\ge1`$ and $`\log n\le z`$. For $`d=0`$ the sum is zero. Thus the means of every $`A_C`$ differ from one by at most $`\tau`$, by (2) at $`q=0`$, contraction of projection and the Gaussian majorant for $`|a_C|`$. For each nonzero tested $`q`$ after deleting $`P_j`$, every surviving row has $`\|b\|_2>R`$. Then

```math
|a_C(b)|\le n^{-4}\exp(-\pi\|\pi_U b\|_2^2/(4D)^2)
```

because $`(1-\pi/16)R^2/D^2\ge4\log n`$. The shifted Gaussian inequality bounds (2) by $`2n^{-4}`$, giving $`u`$.

Finally $`p_j<h_0`$. Otherwise take $`h_0`$ independent vectors and corresponding $`q_i`$. Two of the $`2^{h_0}`$ subset sums of the $`q_i`$ agree, since $`2^{h_0}>1+h_0 M`$ (use $`n\le2^{z-1}`$ and $`z\ge3`$). Subtraction gives a nonzero relation supported on $`B`$ of length at most $`h_0 R<T`$. Its projection is nonzero and shorter than $`T`$, impossible. Apply (1) with $`\eta=1/(nz)`$. The width condition holds even at $`n=3`$. This proves (4). Since $`(1+1/D)^{h_0}\le e^{8/z}`$ and $`kD^2/n^2=O(1/z)`$, the asymptotic follows. ∎

For an unshifted runner orbit, if $`W`$ contains only even rows add the odd row from Theorem 1 and saturate. This costs at most a factor $`n\sqrt k/(n-2)`$ in determinant by (3). Since the rank is linear, the determinant per dimension remains $`O(\log^5(2k))`$. An integer basis then includes an odd row (otherwise its span would be even), and adding it to the even basis elements gives an odd basis. This last step does not promise short individual basis lengths.

## 6. A determinant recursion and a finite speed cutoff

The following lemma explains the geometry of the residual dimensions. Specialize to a primitive runner vector. For a relation subspace $`W`$ as above let $`d=k-1-\dim W`$. In $`U=E\cap W^\perp`$ the primal lattice is

```math
\Gamma_W^*=L_p\cap U,
```

since pairing with $`\pi_U\Lambda`$ on $`U`$ equals pairing with $`\Lambda`$. Every point of $`S_W`$ has a representative $`a v+u`$ with $`u\in U`$. Subtracting a vector of $`L_p\cap U`$ changes it only by an integer vector and a multiple of $`v`$. Therefore its sup-distance from $`C_v`$ is bounded above by the ambient coordinate sup-distance from $`u`$ to $`\Gamma_W^*`$. This is a one-sided covering comparison. It requires neither a conjecture for arbitrary shifts nor equality of the two covering radii.

**Lemma 4.** For $`d\ge1`$ every point of $`U`$ is within ambient sup-distance

```math
\frac{G_k}{D_*(\Gamma_W)},\qquad
G_k=10(\log k+2)\sqrt{\log(12k)/\pi}
```

of $`\Gamma_W^*`$.

**Proof.** Write $`\Gamma=\Gamma_W`$, $`s=t_d/D_*(\Gamma)`$, which is finite and positive (integer exterior powers of any lattice are discrete in their spans, so nonzero wedge norms have a positive lower bound in each rank). For $`x\in U`$ put

```math
Z(x)=\sum_{y\in\Gamma^*}e^{-\pi\|y-x\|_2^2/s^2}.
```

By Gaussian periodization and reverse Minkowski all nonconstant Fourier terms have total absolute value at most half the constant term. Thus $`Z(x')/Z(x)\le3`$. Sample $`y`$ with probabilities proportional to the summands of $`Z(x)`$. For $`a=\pi_U e_i`$ and $`t>0`$, completing the square gives

```math
\mathbb E e^{t\langle a,y-x\rangle}
  =e^{t^2s^2\|a\|^2/(4\pi)} Z(x+t s^2a/(2\pi))/Z(x)
  \le3 e^{t^2s^2/(4\pi)}.
```

The same holds with $`-a`$. Markov's inequality with $`t=2\pi b/s^2`$ gives two-sided probability at most $`6e^{-\pi b^2/s^2}`$ for coordinate deviation at least $`b`$. For $`b=s\sqrt{\log(12k)/\pi}`$ the union probability is at most $`1/2`$. Some lattice point thus has all coordinates within the required bound. ∎

**Coalescence lemma (prior work, proof included).** In a rational subspace $`F\subseteq\mathbb R^k`$ of dimension $`d+1`$ where no coordinate vanishes identically, there is an integer vector with no zero coordinates and at most $`k-d`$ distinct absolute values. Indeed the restrictions of coordinate forms span $`F^*`$. In dimension at least two, take the plane generated by two independent restrictions, and consider all rays of the restricted forms in this plane and their negatives. Two consecutive distinct rays form an angle strictly between zero and $`\pi`$ by antipodal symmetry and the existence of two lines. Choose their signed forms $`f,g`$. Their sum lies strictly between them and is proportional to none of the restricted forms. On the rational hyperplane $`\ker(f+g)`$ no coordinate vanishes identically, and two previously distinct classes up to sign merge. Previously merged classes stay merged. Iterate to a rational line and clear denominators. ∎

**Theorem 5 (finite reduction).** Assume conventional LRC for all smaller numbers of speeds, and $`L(v)\le1/n`$. For every lattice subspace $`W\subseteq E`$ of rank $`r`$ and $`m=k-1-r`$,

```math
\boxed{\displaystyle
  \|v\|_2\le\det(\Lambda\cap W)
  \frac{(G_k n^2)^m}{m!}.} \tag{5}
```

In particular one may use

```math
\|v\|_2\le\max_{r_0\le r\le k-1}
T^r\frac{(G_k n^2)^{k-1-r}}{(k-1-r)!},
```

where $`r_0`$ is the least nonnegative integer satisfying (4). This maximum uses only $`k`$. The threshold can be rounded outward by replacing $`G_k`$ with any rational upper bound.

**Proof.** At any current $`W`$ with $`d=k-1-\dim W>0`$, apply coalescence to $`W^\perp`$, which contains $`v`$. By the smaller cases, $`S_W`$ has a point with all distances at least $`1/(n-d)`$. Such a point has distance at least

```math
\Delta_d=1/(n-d)-1/n=d/(n(n-d))
```

from $`C_v`$, because the minimum of coordinate distances is 1-Lipschitz for the torus sup-metric. Lemma 4 gives $`D_*(\Gamma_W)\le G_k/\Delta_d\le G_kn^2/d`$. A minimizing sublattice exists by discreteness of the exterior powers in each of finitely many ranks. If it has rank $`b`$, enlarge $`W`$ by its span in $`U`$. Equation (3) bounds the determinant multiplier by $`(G_k n^2/d)^b`$, at most $`\prod_{i=d-b+1}^d(G_kn^2/i)`$. Continue until dimension $`k-1`$. The product telescopes to (5), since $`\det\Lambda=\|v\|_2`$. The maximum follows from Theorem 3. ∎

For the asymptotic let $`m=k-1-r`$ at the maximizing rank. Equation (4) gives $`m\le k/2+O(k/\log(2k))`$. Using $`\log(m!)\ge m\log m-m`$ for $`m\ge1`$ and $`m\log(k/m)\le k/e`$ gives

```math
\log\|v\|_2\le m\log k+O(k\log\log(3k))
  \le \tfrac12 k\log k+O(k\log\log(3k)).
```

The $`m=0`$ case is immediate. This also bounds each speed, and $`\sum_i v_i\le\sqrt k\,\|v\|_2`$. The same proof without the initial determinant profile, starting at $`W=0`$, gives only $`k^{(1+o(1))k}`$. The gain comes from showing that roughly half the dimensions already have small *aggregate* determinant before any smaller case of LRC is invoked.

## 7. Odd signed relations, sparse directions and Schur triples

Here is a smaller, fully finite test for situations in which the short odd relations are already known. Write $`\mathcal R=\Lambda\cap\{-1,0,1\}^k`$, $`w=\tan^2(\pi\delta)`$ and assume $`kw<1`$. The following certificate is from [Yi et al., Lemma 16.1](https://arxiv.org/pdf/2610.40694v3), with a harmless normalization. Put $`A_i=1-\cos(2\pi x_i)`$, $`B_i=1+\cos(2\pi x_i)`$ and

```math
\Phi=\prod A_i-w\sum_i B_i\prod_{j\ne i} A_j.
```

If any coordinate is bad then $`A_i\le wB_i`$ there and $`\Phi\le0`$. The Fourier coefficients on ternary vectors are

```math
(-1/2)^{s(m)}(1+(2s(m)-k)w),\qquad s(m)=|\operatorname{supp}m|.
```

This follows by replacing one $`A_i`$ by $`B_i`$, flipping the coefficient precisely when $`m_i\ne0`$. All other frequencies vanish. Consequently all even contributions are positive and all odd ones negative.

**Definition.** An admissible decomposition consists of a partition $`I_1,\ldots,I_\ell`$ and rational spaces $`W_j\subseteq\mathbb R^{I_j}\cap v^\perp`$ such that $`W=\bigoplus_j W_j`$ contains every odd row of $`\mathcal R`$. Put $`r_j=\dim W_j`$. Define the **odd signed block cost** as the minimum, over these decompositions, of

```math
\mathcal C=\sum_j |I_j|\,\cot^2\!\left(\frac{\pi}{2(2^{r_j}+1)}\right).
```

This is a minimum of finitely many values, with at least the one-block choice. For a fixed partition one need only take spans of the restrictions of the odd rows to each block if these restrictions are themselves relations. If any restriction is not a relation that partition is inadmissible.

**Theorem 6.** $`w\mathcal C<1`$ for an admissible decomposition implies $`L(v)>\delta`$. In particular if $`L(v)\le 1/n`$, then for large $`k`$ **every** admissible decomposition has some $`r_j\ge\frac12\log_2 k-O(1)`$. This includes the decomposition into connected components of supports of the odd signed rows, using their spans and singleton isolated coordinates.

**Proof.** Average $`\Phi`$ on the subtorus $`W^\perp\bmod\mathbb Z^k`$. Its annihilator is $`W\cap\mathbb Z^k`$ since a real subspace pairs integrally everywhere only with its orthogonal complement. Compared with the runner orbit this average keeps every odd term and may discard some positive even terms. Thus it is a lower bound. Let $`D_0=\int\prod A_i`$ and $`J_i=\int B_i\prod_{j\ne i}A_j`$ on this larger torus. The mean $`D_0`$ is positive since the subtorus contains $`C_v`$ and the integrand is positive somewhere on the latter.

Fix $`i\in I_j`$. There is an integer direction $`a\in W^\perp`$ with $`a_i\ne0`$, supported on at most $`r_j+1`$ coordinates of $`I_j`$. Indeed take a rational row basis of $`W_j`$. Column $`i`$ is a combination of the other columns since $`v|_{I_j}`$ is a kernel vector nonzero there. Use at most $`r_j`$ independent columns and clear denominators, also allowing a zero column. At a fixed $`x`$ consider

```math
P(t)=\prod_{l\ne i}(1-e(x_l+t a_l)).
```

It has at most $`N=2^{r_j}`$ distinct frequencies. If $`U`$ is multiplication by $`e(x_i+t a_i)`$, then

```math
|\operatorname{Re}\langle P,UP\rangle|\le
  \cos(\pi/(N+1))\|P\|_2^2.
```

To prove this, join frequencies differing by $`|a_i|`$. They form disjoint paths of at most $`N`$ vertices. Taking absolute values bounds the correlation by the sum of products of neighboring magnitudes. The matrix with $`1/2`$ on adjacent diagonals on a path of length $`b`$ vertices has eigenvectors $`\sin(\pi l u/(b+1))`$, $`1\le u\le b`$, with distinct eigenvalues $`\cos(\pi l/(b+1))`$, $`1\le l\le b`$, by the sine addition formula. Its top eigenvalue gives the bound, including the zero polynomial. Therefore

```math
\|(1+U)P\|_2^2\le \cot^2(\pi/(2(N+1)))\,\|(1-U)P\|_2^2.
```

Average in $`x`$ and use Haar invariance under $`ta`$ to get $`J_i\le\cot^2(\pi/(2(N+1)))D_0`$. Summing proves positivity of the average if $`w\mathcal C<1`$. For $`\delta=1/n`$, $`w=O(k^{-2})`$, while $`\mathcal C\le k(2^{\max r_j}+1)^2`$ by $`\tan t\ge t`$. The rank lower bound follows. ∎

**Exact block rule.** On any admissible decomposition, the torus used in the proof splits into a product. If $`D_j`$ is the block mean of the product and $`J_j`$ the block sum of the replacement means, positivity follows from $`w\sum_j J_j/D_j<1`$. Both are computable using only signed rows in the individual spaces. For the actual orbit an equivalent identity for the uncorrected mean is

```math
D_0(v)=2^{-k}\sum_a
  \left(\sum_{S\subseteq[k]:\sum_{i\in S}v_i=a}(-1)^{|S|}\right)^2,
  \qquad \sum_i J_i(v)=2\sum_i D_0(v_{\ne i})-k D_0(v).
```

Expand $`|\prod_i(1-z^{v_i})|^2`$ and use Parseval for the first identity and $`B_i=2-A_i`$ for the second. This gives a polynomial implementation without trigonometric rounding.

For example take $`\{10^j,2\cdot10^j,3\cdot10^j:0\le j<m\}`$. Every signed relation splits into relations on the individual triples since a highest nonzero digit dominates $`6\sum_{i<j}10^i`$. Each triple has only the zero and the two opposite Schur rows. Thus $`D_j=3/4`$, $`J_j=15/4`$, and strict LRC follows from $`5m\tan^2(\pi/(3m+1))<1`$ for $`m\ge6`$. Indeed for $`n=3m+1\ge19`$ the left side is at most $`50m/[n^2(1-5/n^2)^2]<1`$ by $`\pi^2<10`$, $`\sin x\le x`$, $`\cos x\ge1-x^2/2`$ and monotonicity of $`m/(3m+1)^2`$ there. This example contains $`(3^m-(-1)^m)/2`$ odd signed rows by parity counting. Merely counting the adverse terms loses the product structure.

## 8. Arithmetic and flow interpretations

**Dyadic layers.** Let $`e_i=\nu_2(v_i)`$. For any relation, divide by $`2^{e_*}`$ where $`e_*=\min_{m_i\ne0} e_i`$ and reduce modulo two. The sum of the coefficients on the bottom occupied level is even. Hence an odd row has an odd coefficient strictly above that level. This also supplies an elementary integer refinement of Theorem 1. If each coefficient on a set $`J`$ must be divisible by $`d_i`$ at index $`i`$ in every relation (one may take $`d_i=\gcd(v_l:l\ne i)/\gcd(v)`$), then $`\mathbb E|m_i|\le \mathbb E m_i^2/d_i`$ on $`J`$. One may combine this bound with $`\mathbb E|m_i|\le\sqrt{\mathbb E m_i^2}`$ coordinate by coordinate. The divisibility follows from the relation after reducing modulo the gcd of the other entries. For example if all speeds but one are multiples of $`2^a`$, and the remaining one is odd, then the exceptional coefficient is divisible by $`2^a`$.

A complementary constructive invariant is a **dyadic partition bound**. Denote the number of speeds at level $`e`$ by $`c_e`$. For a block of exponents $`[l,u)`$ set

```math
C_{l,u}(\delta)=\sum_{e=l}^{u-1}
c_e\,2^{e-u}\lceil 2\delta\,2^{u-e}\rceil.
```

If the range from zero through the top occupied level can be partitioned into blocks with $`C_{l,u}<1`$, then even for arbitrary shifts one can attain all distances at least $`\delta`$. Process blocks from high to low. Given a time $`t`$, consider all $`t+a/2^u`$ for $`0\le a<2^{u-l}`$. Higher levels are unchanged. A level $`e`$ in this block runs through a rotated grid of $`2^{u-e}`$ points exactly $`2^{e-l}`$ times because its odd part is invertible there. An open bad arc of length $`2\delta`$ contains at most $`\lceil2\delta\,2^{u-e}\rceil`$ grid points. The union bound leaves a choice at each step. This proves the claim. In particular distinct valuations give shifted loneliness at least $`1/4`$ using single levels. For unshifted speeds a separate witness $`1/2^{1+\max e_i}`$ gives at least $`2^{-1-\max e_i}`$. Small *number* of occupied levels and small *largest* exponent differ.

**Lacunarity and additive hypotheses.** If successive ordered speeds satisfy $`v_{i+1}\ge qv_i`$ with $`q>1`$, one has shifted loneliness at least $`\delta=(q-1)/(2(q+1))`$. A closed good component for speed $`v_i`$ has length $`(1-2\delta)/v_i`$. It contains an entire good component for the next speed whenever its length is at least $`(2-2\delta)/v_{i+1}`$, since left endpoints are one period apart. Nest them. If instead $`v_i>\sum_{j<i}v_j`$, the highest nonzero coefficient rules out every nonzero signed relation, so the elementary $`\Phi`$ test works whenever $`kw<1`$ at every shift. For powers of an even integer $`a\ge2`$ including $`1,a`$, the exact unshifted value is $`a/(2(a+1))`$. The row $`(a,-1)`$ gives the upper bound and $`t=a/(2(a+1))`$ works by $`a\equiv-1\bmod(a+1)`$. For odd bases it is $`1/2`$.

A $`B_h`$ set has distinct sums of $`h`$ terms up to permutation, allowing repetitions. This only forbids balanced equalities with at most $`h`$ terms on each side, by padding. For instance $`\{1,3,4\}`$ is both Sidon and pairwise coprime, yet has $`1+3=4`$. A $`B_h`$ family with a specified odd relation length is the powers of an even base $`a>h`$, with $`1,a`$ included. Base expansion proves the $`B_h`$ property, and the exact value just proved forces odd girth at least $`a+1`$, attained by the pair row. These results do not imply LRC for all Sidon or all pairwise-coprime sets.

**Circular coloring and flows.** The Cayley graph on $`\mathbb Z`$ with steps $`\pm v_i`$ has odd girth $`g`$ as defined in §1. A closed odd walk compresses to a relation by net signed counts, preserving parity without increasing length. Conversely a relation expands to a closed walk, and every odd closed walk contains an odd cycle by cutting at repeated vertices. Infinite girth here means absence of odd cycles. A time at level $`\delta`$ gives the circular coloring $`x\mapsto tx\bmod1`$ with edge separations at least $`\delta`$, hence circular chromatic number at most $`1/\delta`$ in the unit-circle convention. Our obstruction concerns linear colorings, without an assumed equality with the unrestricted optimum.

There is also a formulation where the rank conditions operate on **all flows at once**. Let $`A`$ be a totally unimodular integer matrix with $`k`$ columns and $`F=\ker_{\mathbb R}A`$, with no coordinate vanishing identically on $`F`$. Let $`H=F\bmod\mathbb Z^k`$. It is a closed torus by rationality, with surjective coordinate maps and annihilator $`\operatorname{row}_{\mathbb R}(A)\cap\mathbb Z^k`$. If its relation determinant profile violates (4), or the unsigned rank condition of Theorem 2 fails in its range, there exists $`x\in F`$ whose fractional parts all lie strictly between $`1/n`$ and $`1-1/n`$. Write $`x=\lfloor x\rfloor+f`$. Then $`nf`$ belongs to the nonempty bounded polytope

```math
Ay=-n A\lfloor x\rfloor,\qquad \mathbf1\le y\le k\mathbf1.
```

It has an integral vertex by total unimodularity, since every nonsingular set of active constraints has determinant $`\pm1`$ after expanding along coordinate bounds. Thus $`y+n\lfloor x\rfloor`$ is an integer kernel vector with every coordinate nonzero modulo $`n`$. For an oriented graph incidence matrix this is a nowhere-zero modular flow. Total unimodularity there follows by induction on square minors, expanding a column with at most one nonzero entry, or using row dependence if every column has both signs. The same rounding applies to any integer kernel vector taking $`k`$ distinct absolute nonzero values once the runner test succeeds on those labels, after orienting each column positively. For a graph one can pass from a modular flow to an integer flow with magnitudes between 1 and $`k`$ by taking residues $`y`$, rounding $`y/n`$ to a vertex of $`Az=Ay/n,\ 0\le z\le1`$, and using $`y-nz`$. The right side is integral. This is a consequence in the tradition of [Bienia, Goddyn, Gvozdjak, Sebő and Tarsi](https://pagesperso.g-scop.grenoble-inp.fr/~seboa/sebo_files/papers/jctb98runner.pdf), not a claim to improve general graph flow bounds.

## 9. Adversarial checks and limitations

**The covering-radius distinction is real.** The worst center needs dilation $`\mu(L_p,K)`$, the maximum of the pointwise gauge distances to $`L_p`$. Equivalently it is $`1-2\inf_s\max_t\min_i\|v_i t+s_i\|_{\mathbb T}`$ by §1, since $`s=\mathbf1/2-\theta`$ varies freely. [Blanco, Criado and Santos, Figure 1 and Proposition 5.12](https://arxiv.org/pdf/2603.24784) give the following two witnesses. Both are rechecked here by independent exact optimizers.

```math
\begin{array}{c|c|c}
  v&s&\max_t\min_i\|v_i t+s_i\|_{\mathbb T}\\\hline
  (1,2,3,4,5)&(0,46,38,47,72)/94&15/94<1/6\\
  (2,3,4,5,6,8)&(0,29,17,0,16,22)/30&2/15<1/7
\end{array}
```

For $`[k]`$ unshifted, $`t=1/n`$ attains $`1/n`$ and no larger value is possible by taking a shortest circular gap among $`0,t,\ldots,kt`$ (coincidences give zero). A common dilation of speeds gives the same image. Therefore replacing the particular half-shift by a uniform covering statement loses the problem already for five speeds.

**What the computations compare.** Use normalized tents $`g_i(u)=(1-\|u\|_{\mathbb T}/h)_+/h`$ at $`h=1/2-1/n`$. Their weights are products of squared sinc factors $`\big(\sin(\pi h m_i)/(\pi h m_i)\big)^2`$, with value one at zero. The table uses exact signs, not approximations. The last column is the rank of odd rows in the strict squared-radius ball $`\|m\|_2^2<k n^2/(n-2)^2`$ of Theorem 1. This radius is much smaller than the unspecified asymptotic constant in Theorem 2.

| Speeds | $`L`$ | $`g`$ | Odd signed rows | $`O_w<1`$ | $`E_w>O_w`$ | Rank |
|---|---:|---:|---:|:---:|:---:|---:|
| $`[6]`$ or $`2[6]`$ | 1/7 | 3 | 18 | no | no | 5 |
| $`1,3,5,7,9,11`$ | 1/2 | $`\infty`$ | 0 | yes | yes | 0 |
| $`1,2,4,8,16,32`$ | 1/3 | 3 | 0 | no | yes | 5 |
| $`4,8,9,25,27,49`$ | 9/29 | 3 | 0 | yes | yes | 5 |
| Sidon $`1,2,5,11,13,18`$ | 1/4 | 3 | 8 | no | yes | 5 |
| $`B_3`$ powers of 4 through 256 | 2/5 | 5 | 0 | yes | yes | 0 |
| $`1,3,8,21,55`$ | 10/29 | 5 | 0 | yes | yes | 4 |
| $`3,10,12,40,48,160`$ | 6/17 | 5 | 0 | yes | yes | 3 |
| $`2,3,5,7,11,13`$ | 1/4 | 3 | 12 | no | yes | 5 |
| $`23,24,25,26,27`$ | 23/50 | 13 | 0 | yes | yes | 0 |
| $`1,2,3,4,5,7,8,10,11`$ | 1/6 | 3 | 236 | no | yes | 8 |

For the binary powers the exact odd mass is $`102504966979919/60000000000000>1`$, but the even mass is $`16405305302519/7500000000000`$ and wins. For $`[6]`$ the masses agree and both exceed six. There the identity detects failure of **strict** improvement at the correct endpoint. It cannot distinguish equality from a counterexample using only this one box. In six seeded random six-speed samples the cheap odd-mass test passed four times, the exact strict comparison six times. These tiny samples warrant no prevalence claims.

**Verification design.** Run the supplied shell script (`/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-e9570922/reproduce.sh`) from any directory. It uses Python's standard library and exits on an assertion failure. The main program (`/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-e9570922/verify.py`) computes maxima by checking pair breakpoints and by the lift formula. At a positive maximum the active linear pieces have both signs, including the possibility of a single apex. Therefore some pair satisfies $`(v_i+v_j)t+s_i+s_j\in\mathbb Z`$, explaining the breakpoint enumeration. It checks all subsets of sizes two through five of $`[9]`$ and additional samples. It obtains the continuous tent sums by integrating exact rational piecewise polynomials at every knot and using §1. This is an evaluation through the physical side, not an independent summation of infinitely many irrational terms. A second check on cyclic grids computes both sides independently by a parity convolution in $`\mathbb Z[X]/(X^{N/2}+1)`$ for power-of-two $`N`$, the ring of the primitive root $`e(1/N)`$. For tent width $`l/N`$ the discrete weights are $`\sum_{|a|<l}(l-|a|)X^{am}/l^2`$. The program also checks the polynomial norm identity, the dyadic construction where applicable, odd girth by exact walk lengths and explicit integer balls.

The structural suite (`/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-e9570922/structural.py`) checks rational Gram–Schmidt volume factorization, projected cosets, pivot injectivity, the two independent differences in Theorem 2, expansion and deletion of the bounded Fourier products, component inequalities, a flow rounding example and separated triples. It also checks a finite cyclic analogue of every mixed inequality of Theorem 1 in several small examples using the two-site Dirichlet ground state and the discrete second difference. It tests integer parameters of (4) up to $`n=1024`$ and at two larger arguments. The supplied transcript (`/home/ddbb/.t3/scratch/2026-12-20-act-as-the-research-sub-e9570922/results.txt`) records a successful run. Asymptotic thresholds, the infinite Gaussian theorem and the conditional bound for a first counterexample are proved or cited above, not established by those finite tests.

**Where the method stops.** Equation (1) spends approximately $`2/n`$ for each pivot after controlling the other coordinates. With half the coordinates exceptional this budget is exhausted. At $`[k]`$ the even relations cannot simply be discarded, and even a saturated rank-$`k-1`$ relation lattice of low determinant per dimension is consistent with tightness. The new reduction leaves a concrete next question. Can one control *simultaneous* bad events among pivots in a way that uses the special half-shift, while retaining the small deletion cost for external harmonics? The shifted counterexamples rule out any proof that would give the full endpoint uniformly for all centers.
