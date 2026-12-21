# The marked mixed count

[Theorem](README.md) · [Scores](scores.md) · [Frequency sum](rows.md) · [Matched input](input.md)

## 1. Profiles and incidence

Fix $`\epsilon>0`$. Use (2) and a diagonal exhaustion as in
[the prime-count application](../prime-counts/application.md#1-profiles-and-the-incidence).
After deletion of at most $`\epsilon N`$ sparse labels we may use a
fresh election and impose the following bounds on each remaining
label.

```math
b_y\le t-D_*(t)\sqrt{t\log t},\qquad t=\log\log y,\qquad t\ge T_0, \tag{23}
```

up to a cutoff tending to infinity sufficiently slowly with $`N`$.
Here $`D_*(t)`$ increases to infinity as slowly as needed. Indeed
for each positive integer $`k`$ choose $`T_k`$ increasing so that the
bound with $`k`$ instead of $`D_*`$ holds for all $`t\ge T_k`$ outside
a set of limiting profile mass at most $`2^{-k-1}\epsilon`$. Use
the resulting staircase, starting at $`T_1`$ and setting $`T_0=T_1`$.
For each finite cutoff the tests use just finitely many coordinates,
hence give a cylinder set even with a continuum of $`y`$.

Take first a bit selection of the progression layer, fixed intervals
on all three positions and arbitrary sparse sublists retaining this
election. Use the [incidence operator and frequency reduction](../prime-levels/incidence.md#2-the-operator)
directly on this setting. It suffices to show

```math
\langle C f_R,f_L\rangle=0 \tag{24}
```

for that contraction $`C`$ and tests in disjoint compact real
frequency intervals $`I_R,I_L`$. Take the intervals of positive
length. The frequency $`\tau`$ is dual to $`\log|z|`$ separately on
each sign of the structural error $`z`$. As in
[the tests (18)](../prime-counts/application.md#1-profiles-and-the-incidence),
at each frequency the test uses a sparse factor given by sequences

```math
F_N(\omega,a)=\sum_{w} \phi(w\omega)
1_{\{wa\in\widehat{\mathbb Z}\}}R_w(wa)
  \quad\text{in measure }d\omega\,da/N,
```

with $`R_w`$ the winner mask, $`\phi`$ bounded and compactly supported,
and the sum on any chosen sparse sublist. The additional factors
are a scalar $`L^2`$ function of $`\tau`$ and
$`1_{m\widehat{\mathbb Z}}(l)`$ on the progression numerator in
the finite adèles.

Take $`x\to\infty`$ along (1), with $`L=\log\log x`$. Each such
choice uses only finitely many primes and the limit in $`N`$ is
taken first. Use [the split into good primes](../prime-counts/application.md#2-the-good-primes-on-a-piece)
within $`\mathcal P\cap(R,x]`$, $`R=\exp(\exp(L^{1/3}))`$. Thus the
horizontal profinite index is split by the set $`G`$ of those primes
at which the profinite speed is a unit. Each prime is left out
with probability at most $`1/p`$. We may discard pieces losing
more than one in reciprocal mass, at squared norm cost $`o(1)`$
on either test. On retained pieces (4) holds with a fixed $`M`$
by (1), since the primes up to $`R`$ cost $`O(L^{1/3})`$.

After conjugation to remove the vertical variables at $`G`$ we have
on each piece commuting unitaries $`U_p`$ at these primes commuting
with $`C`$ and with $`\tau`$-multipliers. On the sparse tests the
$`U_p`$ have the form $`e^{-i\tau\log p}Z_p`$ up to outside unit
rotations, as in the cited split. We keep the name $`C`$ in these
coordinates. The tests are unchanged since the sparse masks at
every such prime use only the denominator shell, invariant under
integral translations. In particular use (5) by putting
$`r_p(e^{ic_j\log p}U_p+e^{-ic_j\log p}U_p^*)`$ in the $`p`$th
summand.

## 2. Transferring estimates

The sparse factor has uniformly bounded $`L^1,L^\infty`$ norms
because of election. Indeed each term costs $`O(1/N)`$ in $`L^1`$
and at any finite center only one term contributes. At all $`p\in G`$
the factor uses $`V_p`$. On its support a nonintegral coordinate
requires $`p\mid w`$ at the contributing label. Thus (9) and
(13) hold by (23), taking
$`D(L)\le D_*(L^{1/3})`$ tending to infinity as slowly as needed.
Fixed affine copies used as dense tests have the same properties
for large $`L`$ since their active local changes are units and
integral shifts. Their norm bounds may depend on the chosen
fixed test.

Use the [passage from sequences](../prime-counts/application.md#3-using-the-exponential-estimates)
for the scores (5). More explicitly, continuous functions of the
finite family of commuting scores are approximable in norm by
polynomials on the bounded spectral box for each fixed $`x`$.
Testing such a function applied to the original sparse factor, we
may omit the outside rotations in computing the sequence inner
products, by the invariance of this factor and all its local
dilations under unit rotations. This also holds for a mixed
inner product with a fixed affine test, since it suffices to omit
the rotations on the original vector before pairing. The mixed
estimate on sequences uses polarization for the local operators
without these rotations. These computations are uniform at each
frequency and are integrated against the remaining scalar and
base factors, as in the cited passage. Consequently (21) and its
mixed version pass to the Gram space, as does (14) by using the
continuous majorants there. This argument allows the prime-power
shell indices to be unbounded as $`N\to\infty`$.

## 3. Weak approximation on the right

Divide $`I_R`$ by the nested [mesh](rows.md#1-the-mesh-and-the-crossing)
and let $`f_J`$ be the part of $`f_R`$ in interval $`J`$, in the reduced
space on the piece in use. On each retained piece take

```math
f_R^{\mathrm{new}}=\beta_G^{-1}
\sum_{J\text{ at stage }n}D(c_J) f_J \tag{25}
```

with $`D(c_J)`$ from (20). Restore the vertical coordinates and
undo the conjugation, taking zero on discarded pieces. Denote
the resulting vector in the original space by $`f_R^{(x)}`$.

The norm of this vector is at most $`\|f_R\|/\beta_0(M)`$, by
orthogonality of the input intervals. Moreover

```math
f_R^{(x)}\rightharpoonup f_R. \tag{26}
```

Indeed for $`\tau\in J`$ and the center $`c_J`$, the hypothesis of (21)
holds. Against a fixed dense test with scalar frequency weight and
fixed cylinders in the base as in
[the earlier weak test](../prime-counts/application.md#4-the-upper-tail-on-the-right),
the mixed version of (21) gives the original pairing on each
piece and interval up to $`o(1)`$ times its horizontal measure and
the integral of the absolute product of the frequency weights.
The estimates are uniform. The sum of the errors is $`o(1)`$ by
Cauchy–Schwarz and the discarded norm is $`o(1)`$. Density gives (26).

## 4. The pairing on the left

On one piece, (20) expresses (25) as

```math
\beta_G^{-1}\int_1^2\sum_{j=1}^n
\sum_{J\text{ at stage }j}
P_j(c_J,b)f_J\,db. \tag{27}
```

Indeed all the tests in (12) are constant across the finer cells
inside that $`J`$. Transfer the projections through $`C`$, which
commutes with them. At fixed $`b`$ the absolute pairing of the
sum with $`f_L`$ after applying $`C`$ is at most

```math
\sqrt n\,\|f_R\|
  \left(\sum_{j=1}^n \sum_{J\text{ at stage }j}
  \|P_j(c_J,b) f_L\|^2\right)^{1/2}.
```

This uses piece norms and Cauchy–Schwarz on the column of $`C f_J`$.
We use no commutation of $`C`$ with frequency projections.
The sum of squares has bound (14) integrated against the squared
frequency weight and the remaining base factors by §2. Thus it
is $`O_A(L^{-A})`$ times the piece measure in the horizontal
variables. Since $`n=O(L^2)`$ and $`\beta_G`$ is bounded below, after
integration in $`b`$ and another Cauchy–Schwarz across pieces we have
$`\langle C f_R^{(x)},f_L\rangle\to0`$. Now (26) gives (24).

The [real dilation and final passage](../prime-counts/README.md#2-proof)
give (3). In detail (24) implies invariance of the pairing under
simultaneous real dilation, and the physical size bound sends the
pairing to zero. This gives (3) on the selected bits, intervals
and sublists by the definition of $`C`$ with the common centers
subtracted. Use linearity and mesh approximation for the general
weights and intervals, and fixed divisibilities for the finitely
many structural competitors after truncation. The conditional
$`L^1`$ error on the ordered sparse pair from deleting $`\epsilon N`$
labels is $`O(\sqrt\epsilon)`$ before multiplication by the enclosing
ordinary progression count, by the cited passage. Letting $`\epsilon`$
tend to zero justifies (23) and the approximation statement.
