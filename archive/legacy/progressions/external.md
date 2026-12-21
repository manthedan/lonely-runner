# First-moment independence of a progression-sparse list

[Main results and proof index](README.md)

**Setup.** Let $`W`$ be progression-sparse in the sense of [Shared rational centers](coincidence.md). Select the winners at its rational centers, either internally or in a containing list. Write $`A_p`$ for their count at radius $`1/(pN)`$ and $`M_W=\mathbb E A_1`$. We require only the usual property that retention of a target numerator at a speed implies retention of every preimage under multiplication of the numerator by a prime, and uniqueness of the selected label at each center.

Use the observations with full congruence labels of [Bases §§1–2](bases.md) from finitely many pairwise noncomparable bases. For a basis of horizontal dimension $`d\ge2`$ include any number of offsets satisfying the no-bounded-relation hypothesis. For horizontal dimension one use only the linear lattice and its levels. Denote the joint observation by $`Z`$.

**Theorem.** In every joint limit,

```math
\mathbb E[A_1\mid Z]=\lim M_W, \tag{1}
```

passing to a subsequence for the right side. Increasing finite systems gives the same assertion for countably many such bases, levels and offsets. No size bound on any integer values is imposed.

## 1. Reducing to a conditional prime step

Take a common principal level $`m`$ and time modulo $`T_N`$ divisible by $`m`$ as in [Bases §1](bases.md). Use $`p\equiv1\bmod m`$ throughout prime sums. Write $`r_v(j)`$ for the retention indicator at $`j/v`$, periodic in $`j`$ modulo $`v`$. The second factorial moment bound below follows by summing the distinct-center estimate from [Shared rational centers](coincidence.md) over the ordered pairs of labels. This also works for any real $`p\ge1`$ as a radius parameter.

```math
\mathbb E A_p=M_W/p,\qquad \mathbb E A_p(A_p-1)\le 4/p^2,\qquad
\mathbb E A_p^2\le 2/p+4/p^2. \tag{7}
```

**Prime averaging identity.** For any bounded measurable $`b`$ of sup norm at most one, and $`H_P=\sum_{p\le P}1/p`$ over the indicated primes,

```math
\left|\frac1{H_P}\sum_{p\le P}\mathbb E A_p(t)b(pt)
  -\mathbb E A_1(t)b(t)\right|\le4/\sqrt{H_P}. \tag{8}
```

To see this push the small intervals forward by $`t\mapsto pt`$. At an original center indexed by $`j\bmod T_N v`$, the number of preimage centers with the same label is

```math
c_{v,p}(j)=
\begin{cases}
  1 & p\nmid T_N v,\\
  p\mathbf1_{p\mid j}&p\mid T_N v.
\end{cases}
```

When the target is retained, every such preimage is retained, since any slower speed sharing it would share the target. Hence the pushforward density is the sum of the retained large interval indicators multiplied by $`c_{v,p}(j)/p`$, plus a nonnegative error. The total mass of the pushforward equals $`M_W/p`$. After averaging as in (8), the $`L^1`$ difference of the first sum from $`A_1`$ is at most

```math
\frac{2}{NH_P}\sum_{v\in W}\mathbb E_{j\bmod T_N v}
  \left|\sum_{p\le P,\ p\mid T_N v}(\mathbf1_{p\mid j}-1/p)\right|
  \le\frac2{\sqrt{H_P}}
```

by CRT and Cauchy–Schwarz, dropping $`r_v(j)\le1`$. The error has integral at most the same bound, proving (8).

**Application.** Test products $`B(t)=\prod_i F_i(Z_i(t))`$ of bounded continuous functions of the separate observations at the old level, of sup norm at most one, with at least one centered factor $`F`$. For fixed primes, $`B(pt)`$ is the evaluation on the transformed observations with their additional prime lines. Their conditional means in the Haar model are $`\prod_i T_pF_i`$, using [Bases §3](bases.md). Call this function of the old observations $`D_p`$, with $`D_{p,N}`$ its evaluation at the actual observations. At different primes the transformed tests are independent conditionally on the old observations.

For the centered remainder write $`Z_{p,N}=B(pt)-D_{p,N}`$. Since $`A_p`$ decreases pointwise in $`p`$, summation by parts gives

```math
\left|\sum_{Q\le p<2Q} A_p Z_{p,N}\right|
  \le A_Q\max_{Q\le R<2Q}
  \left|\sum_{Q\le p\le R} Z_{p,N}\right|.
```

Here $`Q`$ can be an integer power of two, with $`A_Q`$ defined exactly as in (7). By joint Haar convergence the fourth moment of the maximum tends to the corresponding moment on the Haar product. Its fourth root is $`O(\sqrt Q)`$ by bounded conditional independence, the fourth moment expansion and the Doob maximal inequality for martingales. On the other hand $`\|A_Q\|_{4/3}=O(Q^{-3/4})`$ by (7), since $`A_Q`$ is integer valued. Thus the upper limit of the absolute expectation over the block is $`O(Q^{-1/4})`$. These bounds are summable over dyadic $`Q`$.

Use (8), first taking $`N\to\infty`$ at each fixed prime cutoff and then letting the cutoff tend to infinity. Since $`H_P\to\infty`$ and $`|D_p|\le |T_p F|`$, it suffices to show for this one centered factor

```math
\limsup_N \mathbb E A_p\,|T_p F(Z_i)|
  =o_{p\to\infty}(1/p), \tag{2}
```

where $`T_p`$ averages over the extra prime line and the other factors have norm at most one. We need (2) only for a dense span of bounded tests. The original mixed first moment extends by Cauchy–Schwarz from such a span using $`\mathbb E A_1^2=O(1)`$ and the Haar limit of the observations. We use compact base chart functions with finite Fourier expansions in the free offset tori, and centered base functions.

In one factor put $`D=d+1`$, $`J=\operatorname{diag}(1,\ldots,1,p)`$ and

```math
L^0=p^{-1/D}J L.
```

The good source set is $`\mathcal K_\epsilon=\{\lambda_1(L^0)\ge\epsilon\}`$. By the small-window estimate (1) of [Shared rational centers](coincidence.md),

```math
\limsup_N\mathbb E A_p\mathbf1_{\mathcal K_\epsilon^c}
  \ll_d \epsilon^D/p. \tag{3}
```

Indeed a witness has horizontal coordinate bounded by $`R=\epsilon p^{1/D}`$ and vertical coordinate bounded by $`R/p`$. For fixed $`p`$ these give a bounded union of progressions with total volume $`O_d(R^d N)`$ by the last paragraph there, and hit radius $`R/(pN)`$. There is no zero label except the origin by the no-bounded-relation condition, and pure vertical vectors other than zero cannot occur in this window for large $`N`$. Constants are independent of $`p`$ and $`\epsilon`$ after $`N\to\infty`$. It suffices to prove (2) on each $`\mathcal K_\epsilon`$, then send $`\epsilon\downarrow0`$.

For centered base functions the prime-step mean is the usual index-$`p`$ superlattice average evaluated at $`L^0`$ with the same level basis, since $`p\equiv1\pmod m`$. On compacta it tends uniformly to zero for continuous compact tests with their means subtracted. In fact the proof of [Bases (4)](bases.md) for the base gives $`L^2`$ convergence also without the left diagonal drift by Haar invariance. The undrifted operators commute with left translations. Thus they have a common modulus of continuity under near-identity translations for each such test, and $`L^2`$ convergence yields uniform convergence on compact sets by the positive measure of fixed neighborhoods. Mahler compactness, including the finite cover, now proves (2) for these tests, in particular all that is needed when $`d=1`$.

## 2. Offset frequencies of rank at least two

From now on $`D\ge3`$. Write $`e(s)=\exp(2\pi i s)`$. A chart test has target offset character

```math
e\!\left(\sum_j\langle\nu'_j,Y'_j\rangle/m\right),
  \quad \nu'_j\in (L')^*,\quad Y'=JY,
```

with bounded physical target frequencies and bounded compactly supported coefficients. The prime correspondence is $`L'=J(L+\mathbb Z\widetilde w_p/p)`$ with the target basis adjusted by a superlattice basis congruent to the identity modulo $`m`$. Hence the indicated formula is valid on the level cover, where a free column has periods $`mL`$. The pulled-back tuple is $`\nu_j=J^T\nu'_j\in L^*`$, annihilating the chosen line modulo $`p`$.

Suppose two target frequencies are linearly independent. Their pullbacks in the normalized dual $`(L^0)^*`$ have size $`O(p^{1/D})`$. Over $`\mathcal K_\epsilon`$ they have integer coordinates of size $`O_\epsilon(p^{1/D})`$ in a reduced basis. Some two-by-two minor is nonzero and its absolute value is $`O_\epsilon(p^{2/D})<p`$ for large $`p`$. Thus annihilating both costs $`O(1/p^2)`$ over the random line. As in [Bases §3](bases.md), apply Cauchy–Schwarz to each averaged Fourier coefficient, then Parseval in the source offsets, using injectivity of the frequency pullback for a fixed line. This yields

```math
\|\mathbf1_{\mathcal K_\epsilon} T_p F\|_2=O_\epsilon(1/p)
```

in the Haar model. Since $`\|A_p\|_2=O(1/\sqrt p)`$, (2) follows. Here and below Haar $`L^2`$ bounds for fixed $`p`$ pass to the upper limit of mixed integrals by Cauchy–Schwarz and the observation limit. Sharp compact cutoffs can be used with null boundary, or enlarged slightly.

## 3. Rank one and the dual incidence fiber

A remaining chart test is a sum of the form

```math
F(L',Y')=\sum_{\nu'\in (L')^*_{\mathrm{prim}}}
f(L',\nu')\, e(\langle\nu',Y'k\rangle/m),
\tag{4}
```

with fixed nonzero integer $`k`$ and continuous coefficient on the primitive incidence space compactly supported in the base and the nonzero physical frequency. All old levels are implicit. Let $`g(z,\eta)`$ denote its coefficient $`f`$ averaged on the fiber with prescribed physical covector $`z`$ and prescribed primitive residue $`\eta`$ in the dual basis modulo $`m`$. This is continuous of compact support away from zero, by the local frame description of the fibers. A smooth approximation would also suffice.

On $`\mathcal K_\epsilon`$ for large $`p`$, every contributing $`\nu=J^T\nu'`$ is primitive in $`L^*`$. The only possible extra common factor is $`p`$, since $`J^T(L')^*`$ has index $`p`$ in $`L^*`$. But a nonzero multiple of $`p`$ in normalized dual coordinates cannot have size $`O(p^{1/D})`$ on the compact set. Conversely each primitive $`\nu\in L^*`$ occurs if and only if the new line is annihilated by it. This has probability

```math
a_p=(p^{D-1}-1)/(p^D-1).
```

In the principal-level basis the old residue $`\eta(\nu)`$ is unchanged. We claim that

```math
\left\|\mathbf1_{\mathcal K_\epsilon}\left(
  T_p F-a_p\sum_{\nu\in L^*_{\mathrm{prim}}}
g(J^{-T}\nu,\eta(\nu)) e(\langle\nu,Yk\rangle/m)
\right)\right\|_2=o(p^{-1/2}).
\tag{5}
```

Here is the fiber calculation. On the dual lattices, given a primitive source vector $`\nu`$, the conditional correspondence chooses a uniform index-$`p`$ **sublattice** containing that vector, then applies $`J^{-T}`$. The real source and target fibers at $`\nu`$ and $`J^{-T}\nu`$ have the same stabilizer model as in [Incidence §3](incidence.md) with homogeneous layer, now with no free offsets. The old primitive residue can be prescribed as there. Between real frames taking $`e_D`$ to the prescribed points the acting matrix fixes $`e_D`$ and has determinant $`1/p`$. As before absorb a right stabilizer element by changing Haar source variables, leaving diagonal $`\operatorname{diag}(p^{-1/d} I_d,1)`$.

In this model an index-$`p`$ sublattice containing the last vector is precisely the inverse image of an index-$`p`$ sublattice of the horizontal quotient. Choose its integral basis matrix $`C`$ of determinant $`p`$, congruent to $`I`$ modulo $`m`$. The correspondence on base and shear is

```math
(A,\xi)\longmapsto(p^{-1/d}A C,\ \xi C),
  \quad A\in\mathrm{SL}_d(\mathbb R),\quad
\xi\bmod m\mathbb Z^d.
```

It mixes to the invariant probability in $`L^2`$. For the base this is the same diagonal-orbit proof of [Bases §3](bases.md), now using ordered distinct hyperplanes modulo $`p`$. For a nonzero target shear Fourier mode $`n`$ in a compact target chart, reduce by a right matrix $`\delta\in\Gamma_d(m)`$ to the chosen chart. The pulled-back integral frequency is $`C\delta n`$. For fixed source $`A`$ its norm is $`O_A(p^{1/d})`$ uniformly when the target is in this chart. Thus it is not divisible by $`p`$ for large $`p`$, since $`d\ge2`$. For any such frequency the chance the random quotient sublattice contains it is $`O(1/p)`$. Applying Cauchy–Schwarz to each averaged coefficient and Parseval in $`\xi`$ as before proves the assertion first pointwise in source $`A`$ for the squared shear norm, then by bounded convergence. The averaging is a contraction by equivariance and transitivity, so density finishes the proof for every fixed target fiber test.

Finally Parseval in $`Y`$ separates the different $`\nu`$ in (5) because $`k\ne0`$. For the sum of squared coefficient errors one can drop the compact source restriction after writing the error at each primitive $`\nu`$. Unfold over the source dual primitive vector by Siegel, remembering the finite residue, and change variables $`z=J^{-T}\nu`$. This bounds the squared norm in (5) by $`a_p^2 p/\zeta(D)`$ times the integral over the fixed target frequency support of the fiber squared errors, averaged over residues. Those errors tend to zero by the preceding calculation for every fixed target position and are bounded uniformly. This proves (5).

## 4. Poisson summation and the shifted windows

By (5) and Cauchy–Schwarz against $`A_p`$ only the explicit primitive Fourier sum needs testing on $`\mathcal K_\epsilon`$. Approximate $`g`$ by smooth compactly supported functions away from zero. The Haar $`L^2`$ cost is $`O(p^{-1/2})`$ times their $`L^2`$ approximation error in position and residue, by the same Parseval and Siegel calculation. Expand the residue dependence in finitely many characters by extending it arbitrarily (say by zero) to all residue vectors. Replace the primitive indicator by Möbius inversion truncated at divisors $`b\le B`$. The squared Haar error is

```math
\ll_m \frac1p \sum_{n>B}\tau(n)^2/n^D,
```

with constants also depending on the fixed coefficient bounds and support. Indeed distinct frequencies are orthogonal over the free offsets, and at a vector of content $`n`$ the coefficient error is at most $`\tau(n)`$, zero for $`n\le B`$. Unfold the primitive generator. The series converges. These two approximation costs may be made arbitrarily small after multiplying the tested integral by $`p`$.

Each remaining term, up to bounded scalar factors, is

```math
\frac1p\sum_{\mu\in L^*}
\psi(b J^{-T}\mu)
e\!\left(\frac b m\langle\mu,Lr+Yk\rangle\right)
  =
  b^{-D}\sum_{z\in L}
\widehat\psi\!\left(\frac J b
  \left(z-\frac b m(Lr+Yk)\right)\right),
\tag{6}
```

where $`Lr`$ denotes the vector indexed by an integral column $`r`$ in the chosen level basis of $`L`$. We used $`\psi(0)=0`$ and Poisson summation. The level expression is independent of representative. On $`\mathcal K_\epsilon`$ the mesh on the right has shortest vector at least $`\epsilon p^{1/D}/b`$. For fixed $`b`$ and large $`p`$ the sum is uniformly bounded, and its part beyond any large radius $`R`$ is uniformly small by Schwartz decay and elementary packing. That part uses only $`\mathbb E A_p\le2/p`$.

If a point on the right is within radius $`R`$, evaluate it at the actual observations, using the actual basis and offset lifts. Clearing $`m`$ leaves a vector of layer $`-bk\ne0`$ in the extended lattice with horizontal length at most $`mbR`$ and vertical coordinate of absolute value at most $`mbR/p`$. Consequently the time belongs to $`B_{p,mbR}(P)`$ for a bounded union of progressions of volume $`O_{m,b,R,d}(N)`$, by the lattice window observation of [Shared rational centers](coincidence.md). Every such speed is nonzero for sufficiently large $`N`$ by the no-bounded-relation hypothesis. Thus its cost against $`A_p`$ in upper limit is $`O_{m,b,R,d}(p^{-2})`$ by (1) there. This proves (2) for each fixed approximation, first letting $`p\to\infty`$ and then $`R\to\infty`$. The approximation errors vanish on taking the cutoff $`B`$ large and the smoothing accurate.

All the $`L^2`$ bounds here were used at fixed $`p`$ before sending $`p`$ to infinity. For instance the primitive Fourier sums with compact source cutoff are bounded at each fixed $`p`$, by compactness of the base and bounded frequency range. Thus no finite-time second-moment convergence for unbounded lattice counts is implicit in this use of the Haar bounds. This completes the proof of (1).
