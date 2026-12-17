# Pair geometry and the outer ranges

[Results and proof index](README.md)

Here we estimate the expected number of ordered sparse pairs with a grid hit at a third center, **without a count cap**, under three alternative size conditions on a pair. Sections 1–2 give the lattice description and the bound for a single direction used throughout the proof. Sections 3 and 4 handle the two large parameters. Sections 5–9 treat small reduced height by averaging over the large prime factors of a determinant.

## Statement

Fix $`0<c<C`$ and $`K>0`$. Let $`Q=Q_N`$ be any positive integer, and let $`W\subset[cQN,CQN]`$ contain at most $`N`$ distinct positive integers. Assume $`|W\cap P|=o(N)`$ uniformly over arithmetic progressions $`P`$ of at most $`LN`$ terms, for each fixed $`L>0`$. Write $`(x,y)`$ for the gcd of integers and $`[x,y]`$ for the lcm when used in arithmetic formulas. For ordered distinct $`v,u\in W`$ write

```math
g=(v,u),\qquad T=Q/g,\qquad
c_0=(g,Q),\qquad e=g/c_0,\qquad q=Q/c_0=eT.
```

In particular $`(q,e)=1`$. The reduced pair height $`\max(v,u)/g`$ is comparable to $`NT`$.

For $`\delta>0`$ count the ordered pairs for which at uniform time $`s`$ one has

```math
|vs-m|,|us-n|\le K\delta/N,\qquad
|Q j s-k|\le K\delta/N\quad\text{for some }1\le j\le CN,
```

with integer numerators and three distinct rational centers. Count just one occurrence per pair, regardless of the number of possible $`j`$. Use only pairs satisfying at least one of

```math
T\le N^{1/2000},\qquad q\ge N^{1+\gamma},\qquad
e\ge T^8, \tag{1}
```

for a fixed $`\gamma>0`$. Write $`Y_\delta`$ for their count. Then

```math
\lim_{\delta\downarrow0}\limsup_{N\to\infty}
\delta^{-2}\mathbb E Y_\delta=0. \tag{2}
```

In particular if $`Q\le N^{1/2000}`$, every pair is covered. For $`v,u`$ coprime the conclusion applies in the ranges $`Q\le N^{1/2000}`$ and $`Q\ge N^{1+\gamma}`$. For the small-height conclusion the exponent is chosen conservatively. Both sublists and additional winner masks are allowed by positivity.

One short vector along a rational direction can produce many grid hits. The proof bounds the probability of any such hit by a divisor condition. It gives no corresponding estimate for the number of triples.

## 1. Pair parameters

Put $`A=(a,b)=(v/g,u/g)`$ and choose $`M_0=(m_0,n_0)\in\mathbb Z^2`$ with $`\det(A,M_0)=1`$. Distinct sparse centers force $`D=an-bm\ne0`$. The hit inequalities give

```math
|D|=|a(n-us)-b(m-vs)|\le (a+b)K\delta/N\le H\delta T
```

for a fixed $`H`$ depending only on $`c,C,K`$. It suffices to consider positive $`D`$, since $`s\mapsto-s`$ reverses its sign. The numerator classes modulo translation by $`(v,u)`$ are

```math
M=(m,n)=D M_0+t A,\qquad t\bmod g.
```

One class contributes at most $`2K\delta/(cQ N^2)`$ in time by integrating the intersection of a single pair of lifted intervals over the line. This also covers intervals crossing a period boundary, since translating the time by one adds $`(v,u)`$ to the numerator column. A grid hit gives the nonzero vector

```math
k e A-q j M\in
\Lambda_D(t):=\langle e A,\ q(DM_0+t A)\rangle_\mathbb Z,
  \qquad |k e A-q j M|_\infty\le H\delta q. \tag{3}
```

Indeed $`c_0`$ times that vector is $`k(v,u)-Qj(m,n)`$, and the error inequalities prove the bound after increasing $`H`$. The determinant of the vector against $`A`$, in the order $`\det(A,k e A-q j M)`$, is $`-qjD`$, so it cannot be parallel to $`A`$. The lattice has determinant $`e q D`$ and depends only on $`t\bmod e`$, since increasing $`t`$ by $`e`$ adds $`q`$ times the first generator to the second.

For a fixed pair and determinant, divide the time bound by $`\delta^2`$ and sum over $`g`$ classes. Each residue modulo $`e`$ occurs equally often. Thus we have an upper bound of

```math
\frac{2K}{c}\frac{g}{Q N^2\delta}
  =\frac{2K}{cN^2\delta T}
```

times the uniform average modulo $`e`$ of the necessary lattice test. This is a **dominating measure**. Selecting winners, imposing a cap or choosing a witnessing row need not preserve uniformity.

We use normalized costs throughout, giving each ordered pair mass $`1/N^2`$, each $`1\le D\le H\delta T`$ mass $`1/(\delta T)`$, and $`t`$ the uniform law modulo $`e`$. The total mass is bounded. Determinants $`D<\xi\delta T`$ cost $`O(\xi)`$ for any fixed $`0<\xi<\min(H,1)`$. Henceforth require $`D\ge\xi\delta T`$. Necessarily $`T\ge1/(H\delta)`$. We may take $`0<\delta\le1`$.

## 2. Directions and random divisors

The lattice

```math
\Lambda_0=\langle A,q M_0\rangle_\mathbb Z
  =\{Y\in\mathbb Z^2:\det(A,Y)\equiv0\bmod q\}
```

has determinant $`q`$. We reserve the subscript zero for this auxiliary lattice. Take a primitive direction in this lattice, with generator $`Y=x A+q y M_0`$ and $`(x,y)=1`$. Put

```math
h=|Y|_\infty,\qquad m_Y=\det((v,u),Y)/Q=e y.
```

The following two estimates apply to (3) and later to its analog with $`D`$ replaced by any divisor $`d`$ of $`D`$ chosen as a function of $`D`$.

**Uniform control of $`m_Y`$.** For any fixed $`\beta,\epsilon>0`$, off a set of pairs of normalized mass tending uniformly to zero as $`H_0\to\infty`$, one has

```math
\sigma_{-\beta}(|m_Y|):=\sum_{l\mid |m_Y|} l^{-\beta}
  \le h^\epsilon\quad(h\ge H_0,\ m_Y\ne0). \tag{4}
```

This holds simultaneously in all the directions. Indeed all fixed positive integer moments of $`\sigma_{-\beta}`$ up to $`X`$ are $`O_{\beta,k}(X)`$ in sum, by expanding the $`k`$th power. For a tuple of divisors with maximum local exponent $`j\ge1`$ at $`p`$, the weight is at most $`p^{-\beta j}`$ and divisibility by the lcm costs the local factor $`p^{-j}`$. The resulting Euler product converges, with local factors bounded by

```math
1+\sum_{j\ge1}(j+1)^k p^{-j-\beta j}.
```

For $`h\asymp R`$, $`|m_Y|\ll RN`$. For each of $`O(R^2)`$ possible $`Y`$ and each $`m_Y`$, fixing one label determines the other, after choosing which label to fix according to a nonzero entry of $`Y`$. Thus exceptional pairs cost $`O(R^{3-k\epsilon})`$ after normalization. Sum over dyadic $`R`$ with $`k\epsilon>4`$. For **bounded** $`h`$ even existence of $`Y`$ costs $`o(N^2)`$ pairs. With $`Y`$ and one label fixed, the other lies in a progression of modulus $`Q/(Q,Y_i)`$ for a fixed nonzero coefficient $`Y_i`$, inside $`[cQN,CQN]`$. Its length is $`O_{Y_i}(N)`$. Use sparsity.

**Probability for a direction.** Suppose $`d\mid D`$, and, conditional on $`D`$, the new parameter $`t'`$ is uniform modulo $`e`$. If $`\Lambda_d(t')`$ has a nonzero vector along $`Y`$ of length at most $`L e d`$ then

```math
h\le L(y,d)\,(e,d' x-q t' y'),\qquad
d'=d/(y,d),\quad y'=y/(y,d). \tag{5}
```

Indeed the multiple $`kY`$ belongs to $`\Lambda_d(t')`$ precisely if $`d\mid k y`$ and $`e\mid kx-qt' k y/d`$. Substitution $`k=d' k_1`$ gives least positive multiplier

```math
d'\frac{e}{(e,d'x-qt'y')},
```

which proves (5). For $`l\mid e`$, the condition $`l\mid d'x-qt'y'`$ is impossible if $`(l,y')>1`$, since $`(d'x,y')=1`$. Otherwise it determines one class of $`t'\bmod l`$ since $`(q,e)=1`$. This holds for arbitrary prime powers. Thus for $`0<\beta<1`$, conditionally on $`D`$,

```math
\mathbb E_{t'}(e,d'x-qt'y')^{1-\beta}
  \le\sum_{l\mid e} l^{1-\beta}/l=\sigma_{-\beta}(e).
```

When $`y\ne0`$, use $`(y,d)\mid(y,D)`$ and the determinant mass at most $`H/l`$ for $`l\mid D`$. The integrated $`(1-\beta)`$th power of the first gcd in (5) is at most $`H\sigma_{-\beta}(|y|)`$. Both $`e`$ and $`|y|`$ divide $`|m_Y|`$. Raising (5) to this power now bounds the mass by

```math
H(L/h)^{1-\beta}\sigma_{-\beta}(|m_Y|)^2. \tag{6}
```

Deleting some determinants before sampling $`t'`$ can only reduce this mass. Formula (6) counts a direction once even if many multiples of $`Y`$ work.

Two consequences will be used. If all relevant directions of $`\Lambda_0`$ lie on a single line depending only on the label pair, their mass is negligible for any fixed $`L`$, by (4) and (6) with $`\beta+2\epsilon<1`$, excluding bounded directions first at each fixed $`H_0`$, then taking $`H_0\to\infty`$. This requires $`y\ne0`$, and will only be used where $`y=0`$ is excluded. More generally there are $`O(1+R^2/q)`$ primitive directions with $`h\le R`$ by determinant spacing of slopes. Split into two charts where the larger coordinate is in the denominator. Distinct slopes are separated by at least $`q/R^2`$ there.

### Planar lattice count

For a planar lattice of determinant $`\Delta`$ and shortest nonzero maximum norm $`\lambda`$, the number of nonzero points in a square of radius $`S`$ centered at zero is

```math
4S^2/\Delta+O(S/\lambda).
```

Here $`\lambda^2\ll\Delta`$, since a square of area greater than $`\Delta`$ has two distinct points equal modulo the lattice, by integrating its translates over a fundamental parallelogram. A shortest vector is primitive. Complete it to a basis and reduce the parallel projection of the second vector to at most half the Euclidean length of the first by subtracting a multiple of it. The height of the second vector above the first line is comparable to $`\Delta/\lambda`$, so its length is $`O(\Delta/\lambda)`$. For $`S\ge\Delta/\lambda`$ tile with the fundamental parallelogram. Tiles meeting the boundary lie in a strip of area $`O(S\Delta/\lambda)`$, giving the stated error after division by $`\Delta`$, including the omission of zero. For $`\lambda\le S<\Delta/\lambda`$ there are $`O(1)`$ rows parallel to the first vector, each with $`O(S/\lambda)`$ points. When $`S<\lambda`$ only the area term needs bounding, and $`S^2/\Delta\ll S/\lambda`$.

If two independent points fit in the square, one is independent of a shortest vector and hence $`\Delta\ll S\lambda`$. The error is then absorbed by $`O(S^2/\Delta)`$. The same upper bound holds for a Euclidean disk with two independent points, by enclosing it in a square in orthonormal coordinates. We will also scale rectangles to squares before using this observation.

## 3. Large $`q`$

Assume $`q\ge N^{1+\gamma}`$. For each grid row write $`w=(v,u,Qj)`$, $`f=\gcd(w)`$, $`w'=w/f`$. The numerator classes for three hits give nonzero vectors $`w'\times(m,n,k)`$ in the integral orthogonal lattice to $`w'`$, of length $`\ll \delta Q/f`$. They are nonzero since the centers are distinct. The kernel on integer columns is $`\mathbb Z w'`$, so at most $`f`$ classes modulo $`w`$ occur per vector. Each has time cost $`O(\delta/(QN^2))`$ as before.

Any two independent integral orthogonal vectors have cross product an integral multiple of $`w'`$, hence length $`\gg QN/f`$. If the lattice has two independent vectors within a sufficiently large constant times $`\delta Q/f`$, the number of its vectors in this range is $`O((\delta Q/f)^2/(QN/f))`$. Indeed the lattice determinant is at least a constant times $`QN/f`$ by the cross product of a basis, so the planar count of §2 applies. Multiplying by the class multiplicity and the time cost gives

```math
\ll \frac{(\delta Q/f)^2}{QN/f}\, f\,\frac{\delta}{QN^2}
  =\frac{\delta^3}{N^3}
```

per triple. If there is just one direction in range and its primitive integer generator has length $`>N/\delta`$, the bound $`O(\delta Q/f)/(N/\delta)`$ on the number of its nonzero multiples also gives $`O(\delta^3/N^3)`$. All these triples together cost $`O(\delta^3)`$.

Otherwise a vector $`(B_1,B_2,B_3)`$ generating the direction has length $`\le N/\delta`$. Its first two coefficients supply

```math
v B_1+u B_2=-Q j B_3.
```

Thus $`e(aB_1+bB_2)=-qjB_3`$. Since $`(q,e)=1`$, $`q\mid aB_1+bB_2`$, so $`Y=(-B_2,B_1)`$ lies in $`\Lambda_0`$. It is nonzero and the actual vector of (3) is proportional to $`Y`$, by the cross product formula. Take the primitive generator inside $`\Lambda_0`$, of height $`h\le N/\delta`$. Here $`y\ne0`$, since otherwise the actual vector would be parallel to $`A`$, whereas its determinant against $`A`$ is $`-q jD`$. Now take a union over directions for each **pair**, regardless of the row. Use (6) with $`d=D`$, $`L=H/\xi`$, since $`H\delta q\le (H/\xi)eD`$. Outside the exceptions of (4), the normalized cost per label pair over $`h\ge H_0`$ is bounded by a constant times

```math
\sum_{\substack{R\ {\mathrm{dyadic}}\\H_0/2\le R\le N/\delta}}
(1+R^2/q) R^{-1+\beta+2\epsilon}.
```

Choose $`\kappa=\beta+2\epsilon<\min(1,\gamma)`$. The sum is

```math
O_{\beta,\epsilon}\left(H_0^{-1+\kappa}
  +(N/\delta)^{1+\kappa}/q\right).
```

The second term tends to zero as $`N\to\infty`$ at fixed $`\delta`$, and the first tends to zero as $`H_0\to\infty`$. The bounded directions were already excluded. This proves (2) in the second range of (1).

## 4. A large extra common divisor

First, for all $`e\ge T^{1/4}`$, apart from a set of pairs of negligible normalized mass as $`\delta\to0`$,

```math
\lambda_1(\Lambda_0)\ge \min(e^{1/4},c NT). \tag{7}
```

Here and below $`\lambda_1`$ uses maximum norm. Write $`v/Q=z_v/R_v`$ in lowest terms. Then

```math
q=\operatorname{lcm}(R_v,R_u),\qquad e=(z_v,z_u).
\tag{8}
```

For instance $`v/Q=e a/q`$, $`u/Q=e b/q`$ with $`(a,b)=1`$, $`(e,q)=1`$, proving both equalities. For $`E\le e<2E`$ we have $`R_v\le q=eT\le(2E)^5`$ and $`z_v\le CNR_v`$. Except for $`O(N E^{-2})`$ labels at this dyadic scale, $`z_v`$ has at most $`E^{1/16}`$ divisors through $`2E`$. Indeed the $`k`$th moment of the truncated divisor count over integers up to $`X`$ is

```math
\ll X\prod_{p\le 2E}\left(1+\sum_{i\ge1}(i+1)^k p^{-i}\right)
  \ll_k X(\log(2E))^{O_k(1)}
```

by expansion over divisors and the prime reciprocal sum. Summing the upper bounds $`CNR_v`$ over possible denominators costs $`O(NE^{10})`$, so taking any fixed integer $`k>192`$ and using Markov's inequality give the claimed exceptional count. For $`v`$ outside this exception there are at most $`E^{1/16}`$ choices of $`e`$ by (8). A vector $`Y`$ violating (7) has $`O(E^{1/2})`$ possibilities. It gives an integer $`m_Y`$ divisible by $`e`$ and of size $`O(NE^{1/4})`$. Moreover $`m_Y\ne0`$, since a nonzero multiple of $`A`$ has length at least $`c NT`$. Fix the label on the appropriate side according to the nonzero coefficient of $`Y`$ and apply the divisor restriction to that label. The number of other labels per $`Y,e`$ is $`O(NE^{1/4}/E)`$ because $`m_Y\ne0`$. Hence the total normalized mass is $`O(E^{-3/16})`$. This is summable over dyadic $`E`$, whose lower endpoint tends to infinity since $`e\ge T^{1/4}`$ and $`T\ge1/(H\delta)`$.

When $`e>(c NT)^4`$ we handle the pair directly. At fixed determinant $`D`$ the $`g`$ representatives differ in real time by translations $`t/g`$. Take any point of the intersection for a single representative. Under the translations of this point, the phase of row $`j`$ ranges over a uniform grid of $`e/(e,j)`$ points with equal multiplicity, since $`Q/g=q/e`$. A hit requires distance at most $`K\delta/N`$ to an integer. The fraction of shifts allowing some $`j`$ is

```math
O_{C,K}(\delta)+\sum_{j\le CN}(e,j)/e
  \ll_{C,K}\delta+N^2/e.
```

This remains true after integration over the common interval, with one representative translated to all the others. Thus this range already satisfies (2). In the rest of the argument with $`e\ge T^{1/4}`$ we assume $`e\le(c NT)^4`$ so (7) applies off the stated exceptions, including equality by using a strict inequality for violations.

For every $`d\ge1`$, uniform $`t\bmod e`$ and $`R>0`$, one has

```math
\Pr(\lambda_1(\Lambda_d(t))\le R)
  \ll \frac{R^2}{e q d}
  +\frac{R \tau(e)^2}{e\,\lambda_1(\Lambda_0)}. \tag{9}
```

To prove it write $`Y=xA+q d y M_0`$. The membership condition is $`x\equiv qt y\bmod e`$. With $`l=(y,e)`$ its probability is $`l/e`$ if $`l\mid x`$ and zero otherwise. Divide $`Y`$ by $`l`$, then enforce coprimality of the remaining second coordinate against $`e/l`$ by Möbius inversion. The mean number of nonzero vectors is exactly

```math
\sum_{l\mid e}\frac le\sum_{k\mid e/l}\mu(k)
\#\{0\ne Y\in \langle A,q d k M_0\rangle_\mathbb Z:
|Y|_\infty\le R/l\}.
```

Apply the square count of §2. Each auxiliary lattice has determinant $`qdk`$ and shortest length at least $`\lambda_1(\Lambda_0)`$. The sum of the errors is $`O(R\tau(e)^2/(e\lambda_1(\Lambda_0)))`$, where $`\tau(e)`$ counts the divisors of $`e`$. The main term is $`4R^2/(eqd)`$ times

```math
\sum_{l\mid e}\frac1l \sum_{k\mid e/l}\frac{\mu(k)}k
  =\frac1e\sum_{l\mid e}\varphi(e/l)=1.
```

The probability is bounded by the expected number of nonzero vectors, giving (9).

If $`e\ge T^8`$, use (9) at $`d=D`$ with $`R=H\delta q`$. The bound is

```math
O(\delta/\xi)+O(\delta T\tau(e)^2/e^{1/4})=O(\delta/\xi)+o(1)
```

since $`T\tau(e)^2/e^{1/4}\le e^{-1/8+o(1)}`$. We use the elementary bound $`\tau(n)=n^{o(1)}`$. For each $`\epsilon>0`$ the local inequality $`a+1\le p^{a\epsilon}`$ holds for $`p\ge2^{1/\epsilon}`$, and the remaining finitely many primes each cost a bounded factor uniformly in $`a`$. This proves the third range of (1).

## 5. A small residual determinant

Set $`\theta=1/100`$. For any divisor $`d=d(D)`$ satisfying $`d\le T^\theta`$ and any fixed $`L`$, the total normalized mass on which

```math
\lambda_1(\Lambda_d(t'))\le L e d \tag{10}
```

tends to zero in the order of (2), for $`t'`$ uniform modulo $`e`$, $`T\le N^{1/2000}`$ and $`e<T^8`$.

Indeed if $`e\ge T^{1/4}`$ then $`e^{1/4}<cNT`$ in the remaining range $`T\le N^{1/2000}`$, which is the only range needed here. Apply (7) and (9) at $`R=L e d`$. The cost tends to zero, since $`e<T^8`$ and

```math
L^2 d/T+L d \tau(e)^2/e^{1/4}
  \ll_L T^{\theta-1}+T^{\theta-1/16+o(1)}.
```

If $`e<T^{1/4}`$, every vector in (10) lies in $`\Lambda_0`$ and has length $`\le L e T^\theta`$. Since $`(L e T^\theta)^2/q\le L^2 T^{1/4+2\theta-1}=o(1)`$, all nonzero vectors in this entire range are proportional by determinant spacing. A generator has $`y\ne0`$ since $`|A|_\infty\ge c NT`$. The single-line consequence of (6) proves the assertion.

## 6. Replacing residues at the large primes

We prove an additive version of [the projection argument for speed energy](../speed-energy/projection.md). In this section $`b`$ denotes an initial modulus. We take projections separately at each prime-power extension of $`b`$.

Let $`U\to\infty`$, $`N\ge U^{2000}`$, $`1\le b\le U^{20}`$, and let $`\nu`$ be uniform on a nonempty set of distinct integers from $`[1,C'NU]`$ of size at least $`N U^{-150}`$, with $`C'`$ fixed. Write $`\nu_{bD}`$ for reduction modulo $`bD`$, and $`\nu_{bd}^{\uparrow bD}`$ for the law obtained by a uniform lift from $`bd`$ to $`bD`$ when $`d\mid D`$. Fix $`0<\eta<1`$. For $`d=d(D)`$ the part of $`D`$ supported on primes $`\le U^\eta`$, we have

```math
U^{-1}\sum_{D\le C'U}
\|\nu_{bD}-\nu_{bd}^{\uparrow bD}\|_1
  \ll_{\eta,C'} U^{-\eta/4}. \tag{11}
```

Here the norm denotes total absolute mass. All constants and exponents in the cutoff hypotheses are merely convenient choices.

For $`j\ge1`$ let

```math
\Delta_j=\sum_{k\mid j}\mu(j/k)\nu_{bk}^{\uparrow bj},
  \qquad m_j=\|\Delta_j\|_1.
```

Lifting to modulus $`bD`$ and summing over $`j\mid D`$ gives $`\nu_{bD}`$ by Möbius inversion. The part with $`j\mid d`$ is precisely $`\nu_{bd}^{\uparrow bD}`$. Lifting preserves the norm. A remaining summand has $`j\nmid d`$, hence $`j>U^\eta`$. By counting multiples of $`j`$, it suffices to bound $`\sum_{U^\eta<j\le C'U}m_j/j`$.

For $`k\mid j`$ let $`E_k`$ average functions modulo $`bj`$ over the fibers down to $`bk`$, viewed again as functions modulo $`bj`$. For $`j>1`$ put

```math
f_j=\sum_{k\mid j}\mu(j/k) E_k(\operatorname{sgn}\Delta_j).
```

By duality with uniform lifting, $`\int f_j\,d\nu=m_j`$, and $`|f_j|\le\tau(j)=U^{o(1)}`$. For every $`p\mid j`$ we have $`E_{j/p}f_j=0`$. Indeed pair the terms indexed by $`k`$ and $`k/p`$ when $`v_p(k)=v_p(j)`$, where $`v_p`$ denotes the exponent at $`p`$. All other coefficients vanish and the paired coefficients cancel since

```math
E_{j/p} E_k=E_{k/p}=E_{j/p} E_{k/p}.
```

This follows by averaging independently in each prime component. Even if $`p\mid b`$, the digit removed is the one at exponent $`v_p(b)+v_p(j)`$.

Take a dyadic block $`J\le j<2J`$ with $`J\ge U^\eta/2`$ and $`J\le C'U`$. Use

```math
l=\left\lceil\frac{350\log U}{\log J}\right\rceil.
```

This is bounded in terms of $`\eta`$, and $`(2J)^{2l}\le U^{702+o(1)}`$ since $`J\le C'U`$. Expand the $`2l`$th moment of $`\sum_{J\le j<2J}f_j`$. Each term has a period $`b[j_1,\ldots,j_{2l}]\le U^{722+o(1)}`$. Over that period the mean is zero if the highest positive exponent at some prime $`p`$ among the $`j_i`$ occurs only once. Average over the last $`p`$ digit of the period. Only the factor with that highest exponent depends on this digit, and it has zero mean by the preceding identity. In the other terms the product of all $`2l`$ indices is squarefull, since every prime used occurs in at least two indices. There are $`O(X^{1/2})`$ squarefull positive integers up to $`X`$ by writing each as $`a^2 b^3`$ with $`b`$ squarefree. Each has $`U^{o(1)}`$ factorizations here by the divisor bound. Thus over the interval $`[1,\lceil C'NU\rceil]`$ the mean of the $`2l`$th power is at most

```math
J^l U^{o(1)}+O\big(U^{1440}/N\big).
```

In replacing each interval average by its periodic average, the incomplete period costs at most $`O(U^{722+o(1)}/N)`$ per tuple, including the sup norms. The number of tuples is at most $`U^{702+o(1)}`$, so the total fits in the stated error. Since $`N\ge U^{2000}`$ this error tends to zero. The support of $`\nu`$ has density $`\gg_{C'}U^{-151}`$ in the interval. Applying Hölder to the integral of the sum over this support gives

```math
J^{-1}\sum_{J\le j<2J}m_j
  \ll J^{-1/2}U^{151/(2l)+o(1)}
  \ll J^{-1/2+151/700+o(1)}.
```

Here $`o(1)`$ in the last bound is for fixed $`\eta`$. This gives (11) on summing the dyadic blocks since $`1/2-151/700>1/4`$.

## 7. A lift of the pair event

Consider $`U\le T<2U`$ dyadic, with $`T\le N^{1/2000}`$ and $`e<T^8`$. We may assume $`U`$ large. Then

```math
e\ll U^8,\qquad q=eT\ll U^9,\qquad R_v,R_u\le q.
```

Let $`d`$ be the part of $`D`$ supported on primes $`\le U^\eta`$ and $`r=D/d`$. Require

```math
d\le U^\theta,\qquad (r,q e)=1. \tag{12}
```

The first exception costs $`O(\eta/\theta)+o(1)`$ over all pairs as the minimum band parameter tends to infinity. Indeed the mean of $`\log d`$ in our determinant measure is at most

```math
H\sum_{p\le U^\eta}\log p/(p-1)\ll \eta\log U+1
```

by [the elementary prime estimates](entropy.md). Apply Markov's inequality with threshold $`\theta\log U`$. There are $`O_\eta(1)`$ distinct primes $`>U^\eta`$ dividing $`qe`$, each dividing $`D`$ on a set of mass $`O(U^{-\eta})`$. This proves the second exclusion.

At fixed $`D`$ choose $`t'`$ by $`r t'\equiv t\bmod e`$, so it is uniform. Then

```math
\Lambda_D(t)\subset\Lambda_d(t'),\qquad
Y\in\Lambda_D(t)\ \Longrightarrow\ \det(A,Y)\equiv0\bmod r.
\tag{13}
```

Indeed in the basis $`A,q M_0`$ the generators of $`\Lambda_D(t)`$ have coordinates $`(e,0),(q t,D)`$. The law of the random lattice $`\Lambda_d(t')`$ for uniform $`t'`$ is determined by $`A`$ modulo $`b d`$ with $`b=e q`$, provided $`A`$ is primitive modulo $`bd`$. To see this, choose any $`M_0`$ with $`\det(A,M_0)=1\bmod b d`$. Define the subgroup modulo $`b d`$ generated by $`e A`$ and $`q(dM_0+t'A)`$ and take its full preimage in $`\mathbb Z^2`$. Primitivity here means that the two entries together with $`bd`$ have gcd one, so Bézout gives the complement. In the basis $`A,M_0`$ modulo $`bd`$, the generators have coordinates $`(e,0)`$ and $`(qt',qd)`$. The first generates $`qd`$ elements and the second has order $`e`$ in the quotient by the first. Thus the subgroup has index $`bd`$ and the preimage has determinant $`bd`$. Every other complement differs by $`zA`$, which replaces $`t'`$ by $`t'+dz`$ in this formula and therefore preserves uniformity regardless of $`(d,e)`$. For an actual primitive $`A`$ the lattice is exactly the earlier one since the latter has determinant $`b d`$. If $`A`$ is not primitive modulo $`bd`$, define the test below to be zero.

By (10) we may restrict to $`\lambda_1(\Lambda_d(t'))>L e d`$. Use the test, with values in $`[0,1]`$, which averages over $`t'`$ the indicator of this restriction and existence of some nonzero $`Y\in\Lambda_d(t')`$ with $`|Y|_\infty\le H\delta q`$ and $`\det(A,Y)=0\bmod r`$. For actual pairs it bounds the surviving event by (13). This test uses only the two label residues $`a,b'`$ of $`A`$ modulo $`e q D`$. Here $`b'`$ is the second coordinate of $`A`$, distinguished from the initial modulus $`b`$ in (11).

Under independent uniform lifts from $`eqd`$ to $`eqD`$, the two entries of $`A`$ modulo $`r`$ are independent uniform residues by $`(r,eqd)=1`$. They are independent of the residual lattice. For fixed $`Y`$, the linear map $`A\mapsto\det(A,Y)\bmod r`$ has image the multiples of $`(Y_1,Y_2,r)`$, so the final congruence has probability $`(Y_1,Y_2,r)/r`$. For each $`k\mid r`$ dividing both coordinates we can divide $`Y`$ by $`k`$ without leaving $`\Lambda_d(t')`$ since $`(k,e q d)=1`$. Using $`(Y_1,Y_2,r)\le\sum_{k\mid(Y_1,Y_2,r)}k`$ and summing over nonzero candidate vectors gives the bound for the expectation $`I_{\mathrm{lift}}`$ of the lifted test,

```math
\begin{aligned}
  I_{\mathrm{lift}}&\ll \frac1r\sum_{k\mid r} k\left(
    \frac{(H\delta q)^2}{k^2 e q d}
    +\frac{H\delta q}{k L e d}\right)\\
  &\ll \frac{\delta}{\xi}\sigma_{-1}(r)+\frac{\tau(r)}{\xi L}
    \ll \frac{\delta}{\xi}+\frac{O_\eta(1)}{\xi L}.
\end{aligned} \tag{14}
```

For the counting bound use the same elementary planar lattice estimate as in (9). For the second line use $`dr=D\ge\xi\delta T`$ and $`q=eT`$. Since $`r\le H\delta T\ll U`$ and every prime of $`r`$ exceeds $`U^\eta`$, the number of prime factors of $`r`$ with multiplicity is bounded in terms of $`\eta`$, and $`\sigma_{-1}(r)=1+o(1)`$ uniformly for each fixed $`\eta`$. In particular the implicit coefficient of $`\delta/\xi`$ in the final bound is independent of $`\eta`$.

## 8. Retaining the correct pair weights under the lift

For clarity this section verifies that (14) can be used with the original mass of pairs, without a divisor loss. Work in one dyadic band $`U\le T<2U`$ as in §7, always imposing (12). Constants can depend on fixed $`\delta,\xi,\eta`$ in any errors that decay as a power of $`U`$.

Group labels by the denominators $`R=R_v`$, $`S=R_u`$ in (8), so $`q=[R,S]\ll U^9`$ is fixed. Sum over eligible $`e\ll U^8`$, necessarily coprime to $`q`$. The corresponding two input lists for $`A`$ consist of the integers

```math
a=(z_v/e)(q/R),\quad b'=(z_u/e)(q/S),
  \qquad e\mid z_v,z_u.
```

Their sizes as integers are $`O(NU)`$. In fact $`\gcd(A)=(z_v/e,z_u/e)`$. For each prime dividing $`q`$, its full power in $`q`$ occurs in $`R`$ or $`S`$. The corresponding entry is a unit at the prime by reduction. Away from $`q`$ the multipliers $`q/R,q/S`$ are units. Thus the exact coprimality condition is $`h=(z_v/e,z_u/e)=1`$. The diagonal $`v=u`$ never satisfies $`\gcd(A)=1`$ for $`U`$ large. After the deletion described below we will relax coprimality at the primes dividing $`r`$ by inserting

```math
\sum_{\substack{k\mid h\\ (k,r)=1}}\mu(k),
```

which is one if all prime divisors of $`h`$ divide $`r`$, zero otherwise. This costs nothing in an upper bound for the nonnegative test.

We will remove a negligible number of labels within this dyadic band. Set $`J_*=U^{80}`$. Among labels with $`R_v\ll U^9`$ we may require that $`z_v`$ have at most $`U^\epsilon`$ divisors $`\le U^{90}`$, for any fixed $`\epsilon>0`$. Here $`\sum_{R_v\ll U^9} CNR_v\ll NU^{18}`$ when summing over distinct denominators. The truncated divisor moment bound of §4 with moment order greater than $`21/\epsilon`$ therefore gives $`O_\epsilon(N U^{-3})`$ exceptions. Such a removal costs $`O_\epsilon(U^{-3})`$ on the **original** pair measure because each label has at most $`N`$ partners and the determinant measure per pair is bounded. We make the removal before relaxing the coprimality.

After expansion of the Möbius sum, the terms $`k>J_*`$ cost $`O(U^{-20})`$ in absolute value even with a bounded test. Indeed there are $`O(U^{18+8})`$ choices of $`R,S,e`$, and for each $`k`$ each side has at most $`O(N U^9/k)`$ possibilities. Sum the squares and use $`\sum_{k>J_*} k^{-2}\ll 1/J_*`$. The same bound applies if the test is averaged over uniform lifts.

For $`k\le J_*`$ take the sublists additionally requiring $`ek\mid z_v,z_u`$. There are $`O(U^{106})`$ choices of $`(R,S,e,k)`$. Normalize each list's mass by $`N`$. If either mass is below $`U^{-150}`$ the total cost of such groups is $`O(U^{106-150})=O(U^{-44})`$ on either side of the lift. On all other lists use (11) with initial modulus $`e q\le U^{20}`$ separately on the two sides. Their elements are distinct integers and $`\delta T\asymp_\delta U`$ within this band, so the absolute total error after summation over $`D`$ for each group is

```math
O_{\delta,\eta}(U^{-\eta/4})
  \frac{\#\{v:R_v=R,\ ek\mid z_v\}}N
  \frac{\#\{u:R_u=S,\ ek\mid z_u\}}N.
```

The difference for a bounded test on the two independent lists is at most the sum of the two absolute mass differences, by replacing one marginal at a time. The restriction $`(k,r)=1`$ may depend on $`D`$, since we take absolute values before summing over $`D`$. Summed over the groups, the product of the two fractions costs at most $`U^{2\epsilon}`$. In fact for a fixed label $`v`$ there are at most $`U^\epsilon`$ possible products $`ek\le U^{90}`$, each admitting at most $`U^\epsilon`$ factorizations for large $`U`$. Its denominator is fixed, and similarly the partner's denominator is fixed. Take $`\epsilon<\eta/20`$.

Now restore the omitted small lists and the Möbius tail with their preceding error bounds, and recombine the signed sums. The lifted test for a pair depends only on its original residues modulo $`e q d`$, the grouping parameters and $`D`$, so this restores precisely the relaxed coprimality with the lifted test. Only now use the uniform upper bound (14), since the recombined weights are nonnegative.

In this final measure, contributions with $`h>1`$ are negligible. Some prime $`p>U^\eta`$ must divide $`h`$ and $`D`$ simultaneously. Since $`D\ll U`$, for each fixed label pair there are at most $`U^\epsilon`$ choices for $`e`$ and at most $`U^\epsilon`$ such prime candidates dividing $`z_v`$, by the deletion above. Each costs $`O(U^{-\eta})`$ in determinant mass. Thus across this band they cost $`O(U^{2\epsilon-\eta})`$. The terms $`h=1`$ use exactly the true value $`e=(z_v,z_u)`$ and belong to only one dyadic band for each pair. Consequently their total mass over all bands is bounded independently of every cutoff.

## 9. Completion

Apply §§7–8 only to $`T>T_0`$ for a fixed large $`T_0`$ at fixed $`\delta`$. The total error from replacing the residues and restoring the pair measure is

```math
O_{\delta,\eta,\epsilon}\left(
  \sum_{\substack{U\ \mathrm{dyadic}\\ U>T_0/2}}
(U^{-3}+U^{-20}+U^{-44}+U^{-\eta/4+2\epsilon}
  +U^{2\epsilon-\eta})\right).
```

It tends to zero as $`T_0\to\infty`$ since $`\epsilon<\eta/20`$. The $`O_\eta(U^{-\eta})`$ exclusion in (12) also vanishes, and the logarithmic moment there gives $`O(\eta/\theta)+O(1/(\theta\log T_0))`$ in total, using the unique true band per pair.

For $`T\le T_0`$ in the remaining range, $`e<T^8`$ gives $`R_v\le q\le T_0^9`$. Each such $`R_v`$ divides $`Q`$, and $`v`$ lies in $`(Q/R_v)\{1,\ldots,\lfloor CNR_v\rfloor\}`$. These boundedly many progressions contain $`o_{T_0}(N)`$ labels by sparsity. Since the determinant mass per pair is bounded, this part tends to zero as $`N\to\infty`$ for every fixed $`T_0`$. We can therefore take the inner upper limit in $`N`$ first, then let $`T_0\to\infty`$ at fixed $`\delta`$ before decreasing $`\delta`$.

Combining §§3–8, the upper limit of $`\delta^{-2}\mathbb E Y_\delta`$ is bounded, after taking $`N\to\infty`$ and then $`\delta\downarrow0`$, by

```math
O(\xi)+O(\eta/\theta)+O_\eta(1)/(\xi L).
```

Indeed the contributions $`O(\delta/\xi)`$ and $`O(\delta)`$ vanish. Exceptional directions were estimated for every fixed $`L,\xi`$ by first taking the height cutoff large. Send $`L\to\infty`$, then $`\eta\downarrow0`$, and finally $`\xi\downarrow0`$. This proves (2).

## The intermediate range without a cutoff

In the range $`N^{1/2000}<T`$, $`q<N^{1+\gamma}`$, $`e<T^8`$ the full uniform residue lift in §6 can be far too strong. For instance when $`Q>N`$ the sparse labels can have pairwise different residues modulo $`Q`$. Conditioning on those residues would identify the labels completely. Conversely, summing the directional probability (6) up to $`h=N/\delta`$ can exceed the desired estimate through its term of size $`N^{1+o(1)}/q`$. The [intermediate-range proof](middle.md) instead uses the sparse count cap and a second marginal. The passage to higher-rank progressions is a separate issue, since (3) relies on the single common row multiplier $`Q`$.
