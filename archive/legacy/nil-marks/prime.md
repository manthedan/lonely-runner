# A first moment with nilpotent coefficients

[Main results and proof index](README.md)

## 1. Statement

Let $`W`$ be a list of at most $`N`$ distinct positive integers with $`E_+(W)=o(N^3)`$. Equivalently $`W`$ meets every bounded-rank progression of volume $`O(N)`$ in $`o(N)`$ terms uniformly, by [Progressions §1](../progressions/README.md#1-separating-the-speeds). At a rational center keep only the least label having that center, either within $`W`$ or in a containing list. Write $`A_p`$ for the count of these retained hits of $`W`$ at phase radius $`1/(pN)`$, $`A=A_1`$, $`M_W=\mathbb E A`$. Radii with real $`p\ge1`$ use the same retention. All times are uniform modulo $`N!`$.

Consider any fixed family of the noncomparable presentations in [the setup](reduction.md#1-setup) and any fixed finite list of the indicated marks. In any joint limit,

```math
\mathbb E[A\mid Z,\ \text{all the marks}]=\lim M_W, \tag{1}
```

passing to a subsequence with the limit on the right. Here $`Z`$ includes the ordinary linear and affine lattices and all principal levels. The marks at all columns in a local frame, also at rational columns of any fixed denominators, may be observed jointly. This assertion has no almost-cover assumption and no bound on the growth of the speeds.

To prove it we may take any finite collection of columns, which uses only finitely many layers and denominators. Pass to a further subsequence with the factorization of [the reduction](reduction.md#3-reduction-along-the-lower-central-series) and the joint limit for the enlarged observations of [the coefficient group](coefficients.md#2-the-observation). Indeed the latter recover all these marks by (3) there, with locally continuous limiting maps. The original joint limit can be read on charts with null boundaries, taking all the column indices along with the changes of frame. Increasing finite observations and the countable family of levels imply (1) by the conditional expectation identity. It suffices, therefore, to prove the assertion for the coefficient group at each fixed principal level $`m`$.

## 2. Changing time by a prime

Write $`\mathcal L=M\mathbb Z^{D+r}`$ for the extended lattice of a source frame $`M`$, and $`\mathcal J=\operatorname{diag}(I_d,p,I_r)`$ for a prime $`p\equiv1\bmod m`$. Use [the prime operation of Bases §3](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step). After choosing the new line in the linear lattice modulo $`p`$ the target frame is $`M'=\mathcal J M C`$, where $`C`$ extends a basis of the index-$`p`$ superlattice defined by the line and is the identity on the layer variables. In particular $`pC`$ is integral and $`\mathcal J^{-1}\mathcal L'\subset p^{-1}\mathcal L`$ for the target lattice $`\mathcal L'`$. In the actual observations this is precisely the operation from $`t`$ to $`pt`$ at level $`m`$.

Let $`B_0`$ be an integer at least one and at least every occurring homogeneous degree in (1) of [the coefficient chapter](coefficients.md#1-the-coefficient-group-and-its-lattice). Lift the old coefficient to level $`mp^{B_0}`$ and use

```math
u'=\pi(\mathcal J)u
\pmod{\pi(M')\Lambda(m)} \tag{2}
```

where the notation denotes a right coset. This is well defined because

```math
\pi(C^{-1})\Lambda(mp^{B_0})\subset\Lambda(m)
```

by monomial substitution. In particular the actual observation gives the actual target, since $`\pi(\mathcal J)u_N=u_N`$ in physical variables. Equivalently in the actual lifted frame the old coefficient differs from $`u_N`$ on the right by a factor in $`\pi(M)\Lambda(mp^{B_0})`$, which goes into the target period group. This also shows that no choice of representatives in a chart affects the operation when the line and lifted data are changed to the same frame.

Under the joint Haar law of [the coefficient lemma](coefficients.md#3-the-limiting-measure), conditionally on the old level, the extra line and the coefficient lift are independent and uniform among their possibilities. These choices are conditionally independent at distinct new primes as well. Indeed for $`Q`$ a product of the indicated prime powers, the higher-level representatives over $`(M,u)`$ have the form

```math
(M\gamma,\ u\,\pi(M)w),\qquad
\gamma\in\Gamma_G(m)/\Gamma_G(mQ),\quad
w\in\Lambda(m)/\Lambda(mQ).
```

Each such pair represents a different higher-level point and every lift occurs, since $`\pi(\gamma)`$ preserves $`\Lambda(mQ)`$. They are equally weighted. The ordinary congruence choices separate by CRT as in Bases. The coefficient choices separate by ordinary CRT on the scaled logarithm coordinates, since the group law there is integral polynomial. In particular agreement of those coordinates modulo $`mQ`$ is exactly equality modulo the higher coefficient subgroup. The line and the target in (2) depend only on their respective prime data and the old point. All operations described are continuous in local frame charts of these finite covers.

## 3. A central Fourier mode

We may work with any quotient by a lower central term of the coefficient group, or with the group itself. In the product of the current coefficient groups let $`Z_*`$ denote the final nontrivial lower central term, if present. It is central in the coefficient group. In local ordinary frame charts its action on the coefficient coordinates by translation has compact torus orbits at level $`m`$. Indeed the periods of this action are the intersection with $`\pi(M)\Lambda(m)`$, by centrality, hence just the final layer of the scaled coefficient lattice in the chosen frame. Use a continuous bounded test supported over a compact ordinary frame chart which transforms by one nontrivial character on that torus. The character index in the frame is fixed. Its Haar mean is zero.

In at least one factor and some homogeneous degree $`b\ge1`$ a character component is nonzero. In that factor, choose a basis vector of the corresponding multiplicity space with nonzero component. Suppress it in notation and represent the character there, in physical coordinates at the target, by

```math
v\longmapsto e\big(\langle Q',v\rangle/(mL)\big),
  \qquad 0\ne Q'\in\mathcal P_b(\mathcal L')^*.
```

Here $`v`$ is the physical logarithm in this component of the central group, $`e(t)=\exp(2\pi i t)`$, and $`\mathcal P_b(\mathcal L')`$ consists of polynomials with integer coefficients in an integral frame of that lattice. The star is its dual for the linear pairing. The norm of $`Q'`$ is bounded by a constant on the compact target chart, independently of $`p`$.

Average the target test over the lifts in §2, conditioning also on the extra lines. Multiplying the source lifts on the right by all possible central periods at level $`m`$ permutes their uniform distribution. These multiplications act on the target by central translations by $`mL`$ times arbitrary polynomials in $`\mathcal P_b(\mathcal J\mathcal L)`$. Indeed these periods commute with every coefficient lift, and (2) applies the indicated change of variables. The conditional mean is therefore zero unless

```math
Q'\in\mathcal P_b(\mathcal J\mathcal L)^*. \tag{3}
```

The target lattice and the ordinary target frame chart do not change in this averaging.

For a lattice $`\Lambda_0`$ in fixed dimension and a nonzero element $`Q'`$ of $`\mathcal P_b(\Lambda_0)^*`$ we have

```math
\|Q'\|\gg \lambda_1(\Lambda_0)^b,
```

where $`\lambda_1`$ denotes shortest nonzero vector length. This is [Polynomial phases (5)](../polynomial-marks/polynomial.md#4-the-conditional-prime-average). In a basis of bounded orthogonality defect each dual vector has length $`O(1/\lambda_1)`$, and at least one degree-$`b`$ monomial in those dual vectors pairs to a nonzero integer. Hence the conditional prime average of our test is supported on

```math
\lambda_1(\mathcal J\mathcal L)\le C, \tag{4}
```

where $`C`$ is independent of $`p`$. At the actual source this requires a nonzero extended point with bounded horizontal and layer coordinates and vertical coordinate $`O(1/p)`$. Exactly [Polynomial phases (7)](../polynomial-marks/polynomial.md#4-the-conditional-prime-average) now gives

```math
\limsup_N\mathbb E[A_p\mathbf1_{\text{(4)}}]\ll_C p^{-2}. \tag{5}
```

In detail the speed labels of these points lie in finitely many bounded-rank progressions of volume $`O_C(N)`$ by the lattice window estimate. For fixed $`p`$ and large $`N`$ the labels are nonzero by absence of bounded relations and escape of the pure vertical vectors. Apply the small-window estimate in [Shared rational centers](../progressions/coincidence.md) with phase radii $`O_C(1/(pN))`$ and $`1/(pN)`$. This use of the actual source needs no independence between $`A_p`$ and the prime lifts.

## 4. Completing the first moment argument

Use [External §1](../progressions/external.md#1-reducing-to-a-conditional-prime-step) with a bounded continuous test $`F`$ as in §3, scaled to have supremum norm at most one. We recall why its hypotheses suffice. With $`H_P=\sum_{p\le P}1/p`$ over the indicated primes, the prime averaging identity there gives

```math
\left|\mathbb E[A(t)F(t)]-
  \frac1{H_P}\sum_{p\le P}\mathbb E[A_p(t)F(pt)]\right|
  \le4/\sqrt{H_P}.
```

Here $`F(t)`$ means evaluation at the actual observations. At each fixed prime write $`F(pt)=D_{p,N}(t)+R_{p,N}(t)`$ by subtracting the finite average in §2 over all lifts above the actual old data. For each fixed finite collection of primes the remainders converge jointly to bounded, conditionally independent centered variables by the higher-level Haar law. On any dyadic block $`Q\le p<2Q`$, summation by parts with the decreasing counts $`A_p`$ bounds the absolute value of the sum of $`A_p R_{p,N}`$ by $`A_Q`$ times the largest absolute partial sum of remainders. Its expectation has upper limit $`O(Q^{-1/4})`$, since $`\|A_Q\|_{4/3}=O(Q^{-3/4})`$ by the second moment and the limiting maximum has fourth norm $`O(\sqrt Q)`$ by conditional independence and the martingale maximal inequality. This is the remainder estimate of External, which applies to a joint test because the whole extra data tuple is conditionally independent across primes. For the means, (5) gives

```math
\limsup_N|\mathbb E[A_pD_{p,N}]|\ll p^{-2}.
```

Both errors are summable over their respective blocks or primes. Let $`N\to\infty`$ first and then $`P\to\infty`$, using $`H_P\to\infty`$. This proves that $`A`$ has zero limiting correlation with the nontrivial mode.

Continuous tests supported over compact ordinary charts can be approximated by finite Fourier sums for the central torus, for example by convolution with product Fejér kernels in the frame. This is uniform on compacta, and the fibers above compacta are compact. The zero mode descends to the quotient by $`Z_*`$, with the same lattice and lift construction there. Iterate until no coefficient group remains. On the ordinary observations the assertion is the unmarked theorem of [External](../progressions/external.md) with [the affine extension in dimension one](../polynomial-marks/plane.md). Chart tests span a dense subspace of $`L^2`$ under the limiting Haar law. Since $`\mathbb E A^2\le6`$ uniformly by the distinct-center estimate, the limiting first moment identity passes to all such tests. This proves (1).

As in [Clipping the winning intervals](../polynomial-marks/application.md#clipping-the-winning-intervals), one may restrict the normalized error at each winning hit to any deterministic subinterval of $`[-1,1]`$ depending on the speed, using the new count and its mean in (1). For a common interval from zero to either side the prime averaging identity remains valid after scaling the interval by $`1/p`$. The counts still decrease and all the absolute estimates are dominated by the old counts, including those on the ordinary quotient. Subtraction, restriction to sublists with the same masks and approximation of the interval endpoints on a common finite mesh give the assertion.
