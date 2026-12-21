# Affine offsets over a one-dimensional progression

[Main results and proof index](README.md)

We extend [first-moment independence](../progressions/external.md) to include the affine offsets also when the horizontal dimension is one. Two small calculations on Fourier coefficients give the extra cancellation needed in this dimension.

**Statement.** Take the theorem of [External](../progressions/external.md) with all its hypotheses except the restriction on offsets in horizontal dimension one. At every such base allow finitely many offsets with the same absence of bounded relations as in [Bases §1](../progressions/bases.md). Then the conclusion still holds, also for countably many observations by finite approximation. In particular for a progression-sparse list of at most $`N`$ speeds with selected winners, in every joint limit with limiting mean $`M`$ its count $`A`$ at radius $`1/N`$ has

```math
\mathbb E[A\mid Z]=M \tag{1}
```

with $`Z`$ the full unmarked observation including all offsets and all congruence levels. As in the cited theorem, time is uniform over periods divisible by each fixed level eventually. The extension also works for a fixed enlargement of the centered error window by a constant, with $`M`$ changed accordingly, by the same first and second moment bounds with that constant. For an enlargement by $`C`$ one uses the coincidence bound below with parameter $`p/C`$ and rescaled window constant for $`p\ge C`$. Finitely many smaller primes do not affect the argument.

We use the prime reduction of [External §1](../progressions/external.md#1-reducing-to-a-conditional-prime-step). In particular the conditional independence of the new lines at different primes holds including all offsets, by the full Haar law of [Bases §2](../progressions/bases.md#2-joint-haar-law). With a principal level $`m`$, $`p\equiv1\bmod m`$ prime and $`T_p`$ the conditional average of the transformed test, it suffices for a dense family of centered tests on the new single factor to prove

```math
\limsup_N\mathbb E A_p |T_pF|=o_{p\to\infty}(1/p). \tag{2}
```

Here $`A_p`$ is the count at radius $`1/(pN)`$ using the same winner masks. In that expectation we may restrict the normalized source lattice $`L^0=p^{-1/2}JL`$, $`J=\operatorname{diag}(1,p)`$, to a fixed compact range of the level cover, with error $`O(\epsilon^2/p)`$ when excluding $`\lambda_1(L^0)<\epsilon`$, by External (3). The compactness includes the principal level. Tests assume the source and target law just in the sense of External, taking $`N\to\infty`$ first. The centered base tests are already done there.

## 1. Coordinates

Use a small base chart and a continuous compactly supported coefficient multiplying a nonconstant offset character. Write $`L`$ also for a level basis of the source, $`Y_j`$ for its lifted offset columns and $`A_0=(p^{-1/2}JL)^{-T}`$ for the normalized dual basis. We can keep $`A_0`$ and its inverse bounded uniformly on the indicated compact set. The offsets have periods $`mL`$. For a uniform line modulo $`p`$, let $`\Lambda\subset\mathbb Z^2`$ be its annihilator. This is a uniform index-$`p`$ sublattice. The transformed dual lattice and the transformed offset character are

```math
(L')^*=p^{-1/2}A_0\Lambda,\qquad
e\left(\sum_j\langle\nu'_j,JY_j\rangle/m\right)
  = e\left(\sum_j v_j\cdot y_j\right),\qquad
\nu'_j=p^{-1/2}A_0 v_j,\quad y_j=L^{-1}Y_j/m,
```

where $`e(t)=\exp(2\pi i t)`$. In fact $`p^{-1/2}A_0=J^{-T}L^{-T}`$. An oriented basis of $`\Lambda`$ of determinant $`p`$ records the new dual frame at level $`m`$ simply by its residue in the old dual basis. The ordinary basis is $`J L C`$ with $`C`$ the rational change of basis on the index lattice, so its dual is $`J^{-T}L^{-T} C^{-T}`$, with $`C^{-T}`$ integral of determinant $`p`$ and congruent to the identity modulo $`m`$. This follows by inverse transpose in [Bases §3](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step), since $`J\equiv I\bmod m`$. Conditionally on the linear frame in the Haar model, the $`y_j`$ are independent uniform torus variables. All target frequencies in a given test are bounded in physical coordinates.

## 2. Two independent target frequencies

In one target chart let the frequencies have rank two. When expressed in an oriented target dual frame, their indices are fixed integral columns. Two of them are independent, so the tuple of pullbacks determines the lifted frame $`B`$ in

```math
p^{-1/2}A_0 B,\qquad
B\in\operatorname{Mat}_2(\mathbb Z),\quad\det B=p.
```

Its entries are $`O(\sqrt p)`$ since the target frame is in a compact chart. Each matrix can occur for only one sublattice. We take a chart with one specified frame per target point, so the prime average is a trigonometric polynomial in the $`y_j`$ with at most $`p+1`$ terms and coefficients $`O(1/p)`$. Equality of two sums of its frequencies forces equality of the corresponding matrix sums.

**Claim.** Any such set of matrices has additive energy $`o(p^3)`$, uniformly for a fixed entry bound on $`B/\sqrt p`$.

Indeed the counting measures

```math
\frac1{p+1}\sum_{\det B=p}\delta_{B/\sqrt p}
```

converge vaguely to a Haar measure on $`\mathrm{SL}_2(\mathbb R)`$. For a compactly supported continuous function, periodize on the right by $`\mathrm{SL}_2(\mathbb Z)`$ and average over the index-$`p`$ sublattices of the standard lattice after normalization. This is exactly the indicated integral. Apply the compact-uniform base convergence of [External §1](../progressions/external.md#1-reducing-to-a-conditional-prime-step), or its dual. Periodization is continuous and compactly supported on the quotient. Its Haar integral unfolds to Haar on the group.

On each fixed compact set every proper affine hyperplane of matrix space therefore contains $`o(p)`$ of the normalized matrices, uniformly. A contrary sequence would have a convergent subsequence of intersecting hyperplanes after normalizing the equations. Compact neighborhoods of the limiting section have arbitrarily small Haar measure. Indeed a nonconstant affine linear functional cannot vanish on the whole determinant-one variety, and its zero set there is null by real analyticity. Concretely one can also substitute $`d=(1+bc)/a`$ in an entry chart and use the resulting nonzero polynomial.

For a fixed nonzero sum $`S=B_1+B_2`$, the condition $`\det(S-B_1)=\det B_1=p`$ imposes

```math
\operatorname{tr}((\operatorname{adj}S) B_1)=\det S,
```

a proper affine hyperplane even if $`S`$ is singular. Thus the nonzero sums contribute $`o(p)`$ times $`O(p^2)`$ to the energy. The zero sum contributes only $`O(p^2)`$. This proves the claim.

The conditional fourth moment of $`T_pF`$ in the offsets on the chosen compact range is consequently $`o(1/p)`$ by orthogonality. Since $`\|A_p\|_{4/3}=O(p^{-3/4})`$ by External (7), Hölder gives (2) there. For fixed $`p`$ the fourth-moment estimate transfers by the Haar limit with a compact cutoff on the normalized base. One may use a continuous cutoff supported on a slightly larger compact range.

## 3. One direction of target frequencies

A chart test of rank one unfolds as

```math
\sum_{\nu'\in (L')^*_{\mathrm{prim}}} f(L',\nu')
e\big(\langle \nu', JY k\rangle/m\big), \tag{3}
```

with a fixed nonzero integral column $`k`$ on the offsets. The continuous coefficient includes the base level and has compact support on the primitive incidence space, with the physical position bounded away from zero. To represent a chart coefficient, support $`f`$ on the indicated primitive column of the chart. Such columns in charts and their finite Fourier sums suffice by the same density argument as in External.

On the compact source range, any primitive point $`\nu'=A_0 v/\sqrt p`$ in the support comes from a primitive $`v\in\mathbb Z^2`$ when $`p`$ is large. Its content can gain at most a factor $`p`$ on passing from $`\Lambda`$ to $`\mathbb Z^2`$, whereas $`|v|\ll\sqrt p`$. Conversely a primitive $`v`$ belongs to exactly one index-$`p`$ sublattice, and is primitive in it.

Group $`v`$ according to its primitive residue modulo $`m`$. Choose once per residue a matrix $`R\in\mathrm{SL}_2(\mathbb Z)`$ whose first column has that residue, using elementary matrices and CRT. Put

```math
v=R(a,b)^T,\qquad a\equiv1,\quad b\equiv0\pmod m.
```

Choose $`w=(\alpha,\beta)^T`$ with $`a\beta-b\alpha=1`$, $`w\equiv e_2\bmod m`$. This is possible by adding an integer multiple of $`(a,b)^T`$ to any complement. The sublattice has basis $`[v,p R w]`$. Thus the marked target dual frame is given by its first column $`z=A_0v/\sqrt p`$, with fixed residue data $`R\bmod m`$, and the second column $`\sqrt p A_0 R w`$. At fixed $`z`$ a complement has the form

```math
z^\perp/|z|^2+s z,\qquad z^\perp=(-z_2,z_1).
```

The shear $`s`$ has period $`m`$ at this level since the residue of the full frame is fixed. In these coordinates uniformly approximate $`f`$ by finite sums of smooth compactly supported functions of $`z`$ away from zero times $`e(ns/m)`$ for integers $`n`$. Use the shear average for the $`n=0`$ coefficient. The uniform error is harmless even pointwise in the prime average, since only $`O(p)`$ input vectors $`v`$ are in the enlarged position window.

### Zero shear mode

The shear average is exactly the fiber average $`g(z,\eta)`$ in [External (4)–(5)](../progressions/external.md#3-rank-one-and-the-dual-incidence-fiber). Its prime average on our compact source range equals

```math
\frac1{p+1}\sum_{\nu\in L^*_{\mathrm{prim}}}
g(J^{-T}\nu,\eta(\nu))e(\langle\nu,Y k\rangle/m).
```

The residue is unchanged by the prime step. This is the explicit sum in [External §4](../progressions/external.md#4-poisson-summation-and-the-shifted-windows), with $`D=2`$. Its proof gives (2) unchanged. In detail, the squared Haar error of the Möbius truncation there is bounded by

```math
\frac{C}{p}\sum_{j>B}\tau(j)^2/j^2,
```

which suffices by Cauchy–Schwarz against $`A_p`$. After any fixed truncation and smooth approximation, Poisson summation gives shifted lattice tests with mesh $`\gg_\epsilon\sqrt p`$ up to fixed factors. A non-negligible term requires a bounded nonzero layer return with vertical error $`O(1/p)`$, which costs $`O(p^{-2})`$ against $`A_p`$ in the upper limit by [Shared rational centers (1)](../progressions/coincidence.md). Let the truncation and approximation errors tend to zero. This argument only uses the convergent divisor series in dimension two. It requires no mixing on the one-dimensional shear fiber.

### Nonconstant shear modes

Here the gain is uniform in **all** source offsets. Fix $`n\ne0`$. Terms with $`|a|<\delta\sqrt p`$ cost $`O(\delta+p^{-1/2})`$ by the trivial count, uniformly for fixed compact range. On the remaining terms the target complement is

```math
\sqrt p A_0 R w = (p\alpha/a)z+(\sqrt p/a) A_0 R e_2.
```

Hence $`s-p\alpha/a`$ is a smooth function of $`a/\sqrt p,b/\sqrt p,A_0`$ with bounded derivatives there. The remaining character is

```math
e\big(n p \alpha/(m a)\big)
  =e_{|a|}\big(-\operatorname{sgn}(a)\,n p\,\bar m\,\bar b\big), \tag{4}
```

where $`e_q(x)=e(x/q)`$ and the bars denote inverses modulo $`|a|`$. In fact $`m\mid\alpha`$, $`b\alpha\equiv-1\bmod a`$ and $`(m,a)=1`$.

For fixed $`a`$ of absolute value $`q\asymp_\delta\sqrt p`$, we sum over units $`b\bmod q`$ in an interval of length $`O_\delta(q)`$ with the congruence $`b\equiv0\bmod m`$. Besides (4) the summand consists of a bounded smooth weight of uniformly bounded total variation in $`b`$ and an arbitrary additive character $`e(\theta b)`$ from the offsets. The congruence modulo $`m`$ can be inserted by averaging additive characters, changing only $`\theta`$. Completion and partial summation bound this $`b`$-sum by

```math
O_\delta(\log(2q))\max_{t\bmod q}
  \left|\sum_{b\in(\mathbb Z/q)^\times}e_q(tb+c\bar b)\right|,\qquad
(c,q)\le |n|.
```

Indeed on an interval of length at most $`q`$ the normalized discrete Fourier coefficients of a truncated $`e(\theta b)`$ have absolute sum $`O(\log(2q))`$ by the geometric series. Split a longer interval into boundedly many such intervals. The gcd assertion uses $`q<p`$.

For completeness an elementary power saving on typical moduli suffices. On a prime modulus $`\ell`$ with $`c\ne0\bmod\ell`$, the sum is $`O(\ell^{3/4})`$. The fourth moment over both coefficients is $`\ell^2`$ times the number of unit quadruples with equal sums and equal sums of inverses. The latter count is $`O(\ell^2)`$ since a nonzero sum then determines the product given the inverse sum, and the zero sum case gives at most $`(\ell-1)^2`$ quadruples. Dilation gives $`\ell-1`$ coefficient pairs with the same value at any one pair with $`c\ne0`$, proving the bound.

Write $`d(q)=\prod_{\ell^j\parallel q,\ j\ge2}\ell^j`$. Discard $`d(q)>B`$. This costs

```math
O_\delta\left(\sum_{d>B,\ d\ {\mathrm{squarefull}}}1/d\right)
```

in the normalized prime average, by counting multiples among the $`a`$'s and $`O(\sqrt p)`$ possible $`b`$'s per $`a`$. This tends to zero since a squarefull number is of the form $`x^2 y^3`$. For $`d(q)\le B`$, CRT and trivial estimates at the prime powers in $`d(q)`$ and the primes of $`n`$ now give $`O_{B,n}(q^{3/4+o(1)})`$ for the maximum above. There are $`O(\sqrt p)`$ choices of $`a`$, so after the factor $`1/(p+1)`$ the remaining contribution tends to zero. Take $`p\to\infty`$, then $`B\to\infty`$, then $`\delta\downarrow0`$.

This proves $`T_p F=o(1)`$ uniformly on the normalized compact source range for the nonconstant shear modes. Multiplying by $`\mathbb E A_p=O(1/p)`$ gives (2) there. Combining the three calculations and removing the compact cutoff proves (1).
