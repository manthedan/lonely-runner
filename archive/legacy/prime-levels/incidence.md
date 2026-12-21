# Reducing the incidence to unit balls

[Main statement](README.md) · [Prime operators](orientations.md)

## 1. Normalization

Work toward Theorem 2 with the hypotheses imposed directly. First test
a horizontal selection by a bit $`r_N(j)`$ on one fixed layer, with one
scaled structural error interval. Use fixed scaled error intervals on
two sparse sublists retaining the election in $`W`$. Suppose (1) fails
for these tests. Put $`\Delta=\mathbb E[YT]-m_1m_2\mathbb E T\ne0`$.

After taking a subsequence, at each $`p\in\mathcal P`$ the minimum
$`e_{N,p}`$ of the coefficient valuations of $`v_N`$ is either eventually
less than $`k_{N,p}`$, or eventually at least $`k_{N,p}`$. Take the
normalized residue limits of [marked profiles](../marked-profiles/README.md#1-counts-and-profiles)
and use its extractions for the sublist tests, adding the single bit
event for $`\nu_p(w)\ge k_{N,p}`$ if needed. At each fixed prime of the
first kind with $`p\nmid m`$ we have

```math
|\Delta|\ll p^{-c}+\delta_p+1/p,\qquad c>0. \tag{4}
```

Indeed remove labels with valuation below $`k_{N,p}`$ from either test
only, keeping the election unchanged. The cost is $`O(\delta_p)`$ by
the [bounded cylinder discrepancy](../marked-profiles/README.md#3-proof),
whose proof also permits arbitrary sublists. Omit progression labels
with $`p^{e_{N,p}+1}\mid v_N(j)`$ at cost $`O(1/p)`$ by the same argument
and the normalized horizontal distribution. The remaining two sparse
positions are high, so use [the high-label bound](../marked-profiles/shifts.md#2-two-high-labels-and-a-unit-after-normalization).
Its constants are independent of the sublist tests. This proves (4)
even for growing exponents.

Consequently all sufficiently large primes of the first kind have
$`\delta_p\gg_{\Delta}1`$. We may omit all primes of that kind from
$`\mathcal P`$, at cost $`O_\Delta(\sqrt L)`$ in (3). None belonged to
$`\mathcal D`$.

For each remaining prime put $`b_{N,p}=(k_{N,p}-r_p)_+`$ and pass to
a subsequence where $`k_{N,p}-b_{N,p}`$ is eventually a fixed $`d_p`$.
By (2), up to $`o(N)`$ deletions we may impose the bounds

```math
b_{N,p}\le\nu_p(w)\le b_{N,p}+d_p
```

for all remaining primes up to a cutoff tending to infinity sufficiently
slowly. Use only cutoffs for which all the eventual coefficient
divisibilities used there also hold. Deletion changes neither the limiting
counts nor their means, even with fresh elections, by the
[deletion estimate](../relative-allocation/application.md#4-the-mixed-identity).
Here and below deletion from the sparse election can first be compared
on fixed enclosing intervals.

Divide all speeds in $`W`$ and all the coefficients of $`v_N`$ by the
product of $`p^{b_{N,p}}`$ over those primes. Multiplying time by the
same product leaves the laws unchanged, including every fixed vertical
divisibility. For this argument the single layer alone suffices.
On a nonzero layer use its offset as a single generator with integral
multiples, and on the zero layer use only the horizontal generators.
Absence of relations on fixed enlargements follows by substitution in
the original presentation and is unchanged by common division. The
horizontal boxes and polynomial upper bounds remain valid. The
normalized list has the same energy bound. We thus have the setting

```math
\begin{array}{ll}
  p^{d_p}\mid v_N\ \text{coefficientwise},
  &\nu_p(w)\le d_p\quad(w\in W),\\
  \displaystyle \limsup_N N^{-1}\#\{w\in W:\nu_p(w)<d_p\}\le\delta_p,
  &p^{d_p+1}\mid v_N\ \text{coefficientwise for }p\in\mathcal D.
\end{array} \tag{5}
```

All divisibilities and upper bounds here hold eventually at each fixed
$`p\in\mathcal P`$.

## 2. The operator

Use [the marked incidence and Gram operator](../marked-annuli/incidence.md)
on this normalized presentation, keeping the sparse list, sublists,
intervals and all their fixed affine copies in the extraction. Recall
the horizontal position $`X`$ and finite horizontal index $`u`$, the
vertical error $`z`$, and vertical numerator $`\ell`$. The incidence
measure is $`dX\,du\,dz\,d\ell`$ on the fixed horizontal window,
$`\widehat{\mathbb Z}^{\,d}`$, $`\mathbb R`$ and the finite adèles
$`\mathbb A_f`$. Write $`v=s_* u+h_*`$ for the profinite speed from the
limiting coefficients. Additive Haar gives each $`\mathbb Z_p`$ measure one.

On sparse tests the Gram space $`\mathcal V`$ uses the limiting inner
products in $`L^2(dy\,da/N)`$ of the sequences

```math
F_N(y,a)=\sum_w \psi(wy)
1_{\{wa\in\widehat{\mathbb Z}\}}R_w(wa),
  \qquad (y,a)\in\mathbb R\times\mathbb A_f, \tag{6}
```

and their fixed affine copies. Here $`R_w`$ is the election mask and
the sum can be restricted to any of the chosen sublists. It suffices
to use the normalized list for all these vectors. In particular, no
other list need be included to define the operator. The squared norm
is at most the mass per $`N`$ of the tested labels times $`\|\psi\|_2^2`$
by the election. Fixed numerator conditions are allowed.

Let $`C`$ be **half** the operator of
[Incidence (14)](../marked-annuli/incidence.md#3-removing-the-diagonal)
on the space of $`\mathcal V`$-valued functions over this measure. Thus
$`C`$ is a contraction commuting with the base multipliers and the
unitary pullbacks

```math
(y,a,z,\ell)\mapsto(qy,qa+b,qz,q\ell+vb),
  \qquad q\in\mathbb Q_{>0},\quad b\in\mathbb A_f. \tag{7}
```

Its form tests the difference of the structural bit from its
one-column conditional expectation against a product of two centered
sparse counts with the common-center term subtracted.

By [the frequency reduction](../marked-annuli/profiles.md#3-the-real-tests)
it suffices to prove

```math
\langle C f_R,f_L\rangle=0 \tag{8}
```

on the following two tests. Use either sign of $`z`$, with
$`\omega=y/z`$, $`s=\log|z|`$ and multiplier $`|z|`$ for the unitary
coordinate change. Take the unitary Fourier transform in $`s`$ with
positive sign and variable $`\tau`$. On each side use (6) in variable
$`\omega`$, multiplied by a scalar $`L^2`$ function of $`\tau`$ and by
$`1_{m\widehat{\mathbb Z}}(\ell)`$. Use fixed disjoint compact intervals
$`I_R,I_L`$ as the respective frequency supports. In these coordinates
the simultaneous normalized real dilation by $`q`$ is multiplication by
$`e^{-i\tau\log q}`$.

For clarity, the frequency change uses a genuine Hilbert space in
the other variables. One can form it by the limiting Gram construction
in [Realization §4](../marked-annuli/realization.md#4-limiting-compressions).
Take (6) in $`\omega`$, its affine copies, and their real dilations with
a countable dense set of parameters. The substitutions at fixed $`s`$
take the original generators into this family on completion. Their
dependence on $`s`$ is norm continuous by the common election estimate
and interval approximation. The inverse substitution gives the reverse
inclusion at each $`s`$, so there is no restriction on the scalar
frequency functions. Equivalently, before Fourier transformation one
applies a strongly continuous real unitary dilation in the sparse space
depending measurably on $`s`$, and the usual real change in $`z`$.

## 3. The lower valuation errors

Along (3) put $`R=\exp(L^2)`$, and use the block
$`\mathcal Q=\mathcal P\cap[R,x]`$. All statements about a finite block
are made after passage to the limiting Gram space. We take $`R`$
above the primes dividing $`m`$. Write

```math
a'_p=p^{d_p}a_p,\qquad v'_p=v_p/p^{d_p}\in\mathbb Z_p
  \quad(p\in\mathcal Q).
```

Include the factor $`p^{d_p/2}`$ for the unitary change in (6).
For each $`p\in\mathcal Q`$ let $`E_p`$ average (7) at that prime over
the shifts $`p^{-d_p}\mathbb Z_p`$. Use the commuting orthogonal
projections

```math
\Pi_J=\prod_{p\in J}(1-E_p)
\prod_{p\in\mathcal Q\setminus J}E_p,
  \qquad J\subseteq\mathcal Q.
```

They sum to one and commute with $`C`$. On either test, $`\ell_p`$ has
factor $`1_{\mathbb Z_p}`$ unchanged by those shifts. The support
in $`a'_p`$ is integral by (5), so averaging makes its dependence a
multiple of $`1_{\mathbb Z_p}(a'_p)`$. In particular at each
$`p\in\mathcal Q\setminus J`$ the projected tests have the unit vector

```math
h_p=1_{\mathbb Z_p}(a'_p)\,1_{\mathbb Z_p}(\ell_p). \tag{9}
```

This observation applies also to each fixed test in a dense linear
span independent of the block, once $`R`$ is sufficiently large for that
test. Use the affine generators of (6) times finite cylinder factors
in the base, extended by the integral cutoff in $`\ell`$ outside
finitely many primes. At large active primes, the affine dilation is
a unit and the shift in $`a'_p`$ is integral. These tests still have
integral support there.

For $`f=f_R`$ or $`f_L`$ we have
$`\|(1-E_p)f\|^2\ll\delta_p+1/p`$, uniformly in $`p`$. Indeed use the
norm bound following (6) for the labels below $`d_p`$. At equality use
[the shift estimate (17)](../marked-annuli/profiles.md#2-the-typical-exponent-at-a-prime)
when $`d_p>0`$. It follows there by omitting the $`1/p`$-fraction of
numerators divisible by $`p`$ and then averaging the constant-on-units
factor. At $`d_p=0`$ the election is invariant under integral shifts.
Thus with $`H_J=\sum_{p\in J}1/p`$,

```math
\sum_J H_J\|\Pi_J f\|^2\ll \sqrt L \tag{10}
```

by (3). This is the only use of the first bound in (3) after normalization.

Fix a positive constant $`M`$. We can retain just $`J`$ with
$`H_J\le M\sqrt L`$, at squared norm cost $`O(1/M)`$.
Further partition the horizontal coordinate $`u`$ according to which
remaining $`v'_p`$ are units. These finitely many choices are base
projections commuting with $`C`$ and the $`\Pi_J`$. In each such piece
call the primes of $`\mathcal Q\setminus J`$ with unit $`v'_p`$ good
and the others bad, writing $`G,B`$ for their sets and $`H_g,H_b`$
for the sums of their reciprocals. In particular every remaining
prime from $`\mathcal D`$ is bad. By (3) and the reciprocal prime sum,

```math
H_g+2(\log 2)H_b\ \ge\ L-O_M(\sqrt L). \tag{11}
```

Here the primes below $`R`$ cost $`O(\log L)`$ and the loss to $`J`$ is
at most $`2(\log 2)H_J`$. Each piece retains (9).
