# The projections with exceptional coordinates

[Theorems](README.md) · [Exponential moments](moments.md)

## 1. Lower valuations and the choice of block

Assume the hypotheses of Theorem 2 directly and suppose (1) fails
for a fixed structural bit selection, two sparse sublists with their
original election, and fixed intervals on all three. Follow [the
normalization](../prime-levels/incidence.md#1-normalization).
The estimate (4) there only compares the coefficients with the
**lower** threshold $`k_{N,p}`$. In particular, with a nonvanishing
discrepancy, after subsequence extraction the primes where this
threshold exceeds the minimum coefficient valuation have
$`\delta_p\gg 1`$ except at finitely many primes. They have reciprocal
sum $`o(L)`$ up to $`x`$ by (3), and none are in $`\mathcal D`$. Remove
them from $`\mathcal P`$.

Apply the diagonal common division there with exponents
$`(k_{N,p}-r_p)_+`$ up to a slowly increasing cutoff, using (2) here
for the $`o(N)`$ deletions on the lower side. Thus we may take
$`k_{N,p}=d_p`$ fixed, where $`p^{d_p}`$ divides every coefficient
eventually. Indeed at each fixed prime the new exponent is
$`\min(k_{N,p},r_p)`$ eventually, constant along a subsequence.
This preserves the bounds on the lower masses and for each fixed
$`x`$ does not increase the limiting upper mass in (4). The extra
divisibility on $`\mathcal D`$ persists.

Use [the Gram space and operator](../prime-levels/incidence.md#2-the-operator)
on the normalized lists, with the same notation. Thus $`C`$ is a
contraction commuting with base multipliers and the affine pullbacks
(7) there. It suffices to prove

```math
\langle C f_R,f_L\rangle=0 \tag{5}
```

on tests in disjoint compact real frequency intervals $`I_R,I_L`$.
At fixed sign use $`\omega=y/z`$, $`s=\log|z|`$, where $`y`$ is the
sparse real Gram variable and $`z`$ the vertical error. The coordinate
change includes the unitary multiplier $`|z|`$. Take Fourier transform
in $`s`$ with positive sign and use $`\tau`$ for frequency. The initial
tests use the local numerator variable $`a\in\mathbb A_f`$, horizontal
position $`X`$, profinite index $`u`$, structural numerator $`\ell`$ and
the factors

```math
g(\tau)1_{m\widehat{\mathbb Z}}(\ell)
\sum_{w}\phi(w\omega)
1_{\{wa\in\widehat{\mathbb Z}\}}R_w(wa), \tag{6}
```

where $`R_w`$ is the winner mask. The real factor $`g`$ is square
integrable in its frequency band, and $`\phi`$ smooth with compact
support. Recall that the squared norm of a sublist test is at most
a fixed constant times its mass in units of $`N`$, by the election.

Use $`R=\exp(L^2)`$ and the block $`\mathcal Q=\mathcal P\cap[R,x]`$.
Always take limits in $`N`$ first, including any further convergences
on the countably many fixed blocks. In (6) keep only labels with
$`b_x(w)\le\eta L`$, and there require

```math
p\nmid n\qquad
(p\in\mathcal Q,\ \nu_p(w)>d_p). \tag{7}
```

All labels still use the original normalized election. By (4) and
the norm bound this change costs $`o(1)`$, since (7) alone removes
at most the fraction $`\eta L/R`$ of the numerators at any retained
label. These are fixed residue conditions for each block and can
be included in the extraction.

Use $`a'_p=p^{d_p}a_p`$ and $`v'_p=v_p/p^{d_p}`$, with $`v`$ the
profinite limiting value of $`v_N`$ at $`u`$. Use the unitary factors in
[Incidence §3](../prime-levels/incidence.md#3-the-lower-valuation-errors).
Let $`E_p`$ average over simultaneous translations in $`a'_p,\ell_p`$
by $`(b,v'_p b)`$ with $`b`$ uniform in $`\mathbb Z_p`$. Split by the
projections

```math
\Pi_J=\prod_{p\in J}(1-E_p)
\prod_{p\in\mathcal Q\setminus J}E_p.
```

As in [the projection of the lower levels](../marked-annuli/realization.md#3-separating-the-smaller-valuations),
the squared norm after applying $`1-E_p`$ is $`O(\delta_p+1/p)`$.
The upper shells are fixed by $`E_p`$, and the lower and equal levels
obey exactly the estimates there. Hence by (3) the sum of squared
norms times $`\sum_{p\in J}1/p`$ is $`o(L)`$. Omit $`J`$ with that sum
above $`\nu L/10`$, at squared norm cost $`o(1)`$.

On each remaining component split the horizontal variables by the
set $`G`$ of $`p\in\mathcal Q\setminus J`$ where $`v'_p`$ is a unit.
Write $`B`$ for the other primes of $`\mathcal Q\setminus J`$ and
$`H_g,H_b`$ for the respective reciprocal sums. These piece projections
commute with $`C`$. Every remaining prime from $`\mathcal D`$ lies in
$`B`$. Thus for all large $`x`$

```math
H_g+2(\log 2) H_b \ \ge\ (1+\nu/2)L \tag{8}
```

by (3), since $`J`$ costs at most $`2(\log2)\nu L/10`$ and the initial
primes cost $`O(\log L)`$. Also $`H_g+H_b\le L+O(1)`$.

## 2. The allowed local factors

On a piece use the orthonormal functions at $`p\in B\cup G`$

```math
h_0=1_{\mathbb Z_p}(a'_p),\qquad
h_j=\frac{1_{\{\nu_p(a'_p)=-j\}}}{\sqrt{p^j-p^{j-1}}}
  \quad(j\ge1).
```

Before removing any vertical coordinate, include
$`1_{\mathbb Z_p}(\ell_p)`$ in each of these factors. By (7) the
local factor at a higher label, $`\nu_p(w)=d_p+j`$, is proportional
to $`h_j`$. Indeed the numerator on that shell is a unit so that its
part of the winner mask is constant. At all other labels the support
in $`a'_p`$ is integral and the average gives the factor $`h_0`$.
Consequently, in the finite sequence representation of our projected
vectors, the number of factors with positive index in each summand
is at most $`\eta L`$. There is no bound on those indices. This
subspace condition will be used directly in a norm estimate.

We call the simultaneous rotations by local units on $`(a'_p,\ell_p)`$
unit rotations. All initial vectors are invariant under unit rotations,
also at the omitted primes where one uses the same rotations in the
original variables. Those rotations preserve the projections. Outside
coefficients of the displayed local expansions include the remaining
variables and can be arbitrary subject to this invariance.

## 3. A two-dimensional space at each active bad prime

Use the [prime operators](../prime-levels/orientations.md#1-local-coordinates)
with the following details for unbounded indices.

At $`p\in G`$ conjugate by adding $`\ell_p/v'_p`$ to $`a'_p`$.
As in [the vertical argument](../relative-allocation/channels.md#2-removing-the-good-vertical-coordinates)
this turns the simultaneous shifts into translations of $`\ell_p`$
alone, so we may omit those vertical coordinates. It fixes all
the initial factors of §2 since the added term there is integral.
Write $`C`$ again for the resulting operator. For $`p\in G`$ the
normalized dilation $`U_p`$ is the product of $`e^{-i\tau\log p}`$,
the local operator

```math
Z_p h(a'_p)=p^{-1/2}h(p a'_p),
```

and unit rotations elsewhere. The $`U_p`$ commute with $`C`$ and with
one another. They also commute with multiplication in $`\tau`$, although
we assume no such commutation for $`C`$.

At $`p\in B`$ use the [three orthogonal projections](../relative-allocation/channels.md#3-three-outcomes-per-bad-prime)
for coefficient $`v'_p\in p\mathbb Z_p`$ on the integral vertical
piece fixed by $`E_p`$. Denote them by $`P_N,P_A,P_D`$ in the order
$`N_p,A_p,L_p`$ of that argument. They commute with $`C`$. Append a
coordinate with orthonormal basis $`0,A,D`$ and take as the three
components of the image of $`f`$

```math
P_N f,\qquad U_{1/p}P_A f,\qquad P_D f. \tag{9}
```

Here $`U_{1/p}`$ is the original unitary dilation at the bad prime.
The map is an isometry on the indicated piece, intertwining $`C`$
with its componentwise action. All other primes' projections and
dilations commute with (9). Call this prime active in the last two
components. The full isometry $`V`$ obtained by doing this at all
$`p\in B`$ thus has a direct sum indexed by active subsets $`T\subseteq B`$.
In each summand the new coordinates form $`(\mathbb C^2)^{\otimes T}`$
with ordered basis $`A,D`$ at each prime. In particular the operator
testing the pairing still acts identically on every copy. We keep
$`C`$ as its name. The tested vectors after (9) are denoted by
$`F_R,F_L`$.

At fixed $`\tau`$ and horizontal data, on vectors invariant by the
unit rotations these are tensor product maps, with a phase
$`e^{i\tau\log p}`$ in the $`A`$ component. Denote the local isometry
by $`V_{p,\tau}`$. In the two active coordinates use the direction

```math
b_p(t)=(e^{it\log p},1)/\sqrt2. \tag{10}
```

On $`h_0`$ the active part of the local image differs from
$`\sqrt{2/p}\ b_p(\tau)\otimes g_p`$ by $`O(1/p)`$ in norm for the unit
vector $`g_p=\sqrt p\,1_{\{\ell_p\in p\mathbb Z_p\}}h_0(a'_p)`$.
Its squared norm is $`2/p+O(1/p^2)`$. These are exactly
[the local estimates (9) and (11)](../marked-annuli/annuli.md#3-exact-prime-projections).
No approximation is made to (9) on our full vectors.

## 4. Passage of quadratic inequalities

We explain precisely where the local variables are needed. In the
limiting space the shift by $`b`$ in $`a'_p`$ is by definition the shift
by $`p^{-d_p}b`$ in the sparse Gram space, with its corresponding change
on $`\ell_p`$. The conjugation in §3 uses a measurable such shift
depending on the unchanged base, available by strong continuity.
The proof of independence from the good vertical coordinates uses just
this shift action and base multipliers. Omitting those coordinates
leaves normalized dilations, as required.

To estimate a squared norm or a quadratic form of our tests involving
(9), multipliers in $`\tau`$, and polynomials in the $`U_p,U_p^*`$ for
$`p\in G`$, compute on the sequences before Gram passage. Each fixed
block uses finitely many such operations. For (9) and the preceding
projections the averages can use finitely many residues, by the
fixed open stabilizer of the sparse generators. On the initial
projected vectors the good vertical conjugation has left the good
integral indicators unchanged. The remaining good dilations use just
fixed rational pullbacks with those vertical variables omitted.
Equivalently restore the good integral indicators and account separately
for their elementary dilation factors. All these operations are
computed by the limiting Gram inner products, first on real simple
tests and then by the real Hilbert space identification in
[the incidence argument](../prime-levels/incidence.md#2-the-operator).
As in [the sequence construction](../marked-annuli/realization.md#4-limiting-compressions)
one may use the limiting profinite coefficients in the local maps
before Gram passage. The horizontal data are part of the base measure
and all the shifts applied at this stage need only fixed residue
levels. The bounds below are uniform in those data.

On these sequences one may drop the unit rotations in (9) and in the
good dilations by the invariance in §2, which is preserved throughout.
The finite calculations therefore use actual tensors of the local
spaces in §2. Uniform quadratic inequalities pass to the limit.
Continuous functions of the finitely many commuting unitaries are
allowed by norm approximation by Laurent polynomials. For measurable
spectral cuts we use upper bounds by such continuous functions in
the limiting space. This avoids needing any tightness of the indices
$`j`$ in §2. The operator $`C`$ itself is used only in the limiting space.
