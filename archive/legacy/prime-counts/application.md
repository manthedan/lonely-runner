# Frequency separation for the elected lists

[Theorem](README.md) · [Exponential estimates](moments.md)

## 1. Profiles and the incidence

Fix the subsequence of Theorem 1. For arbitrarily small
$`\epsilon>0`$ choose $`\kappa<c_*`$ positive and $`Y_0>e`$ large so that
outside a set of $`\mu`$-mass at most $`\epsilon`$,

```math
b_y(\xi)\le \kappa\log\log y\qquad (y\ge Y_0).
\tag{16}
```

This follows by exhaustion in (2). For any fixed finite upper limit
on $`y`$ the test in (16) is a cylinder event. Thus discarding at most
$`2\epsilon N`$ labels allows us to impose (16) on every remaining
label up to a cutoff tending to infinity sufficiently slowly with $`N`$.
We prove (3) under this uniform hypothesis, using a fresh election
on the retained list. The [final passage](README.md#2-proof) lets
$`\epsilon`$ tend to zero.

Assume first a bit selection on one structural layer, with fixed
intervals on this and the two chosen sparse sublists. Use
[the incidence operator and the real frequency reduction](../prime-levels/incidence.md#2-the-operator)
directly on these lists. Recall the operator $`C`$, half the centered
conditional form with the common-center term removed. It is a
contraction commuting with the base multipliers and the affine
pullbacks (7) there. In the sign and real frequency coordinates
of that argument we must prove

```math
\langle C f_R,f_L\rangle=0 \tag{17}
```

for tests in disjoint compact real frequency intervals $`I_R,I_L`$.
On each fixed sign of the vertical error $`z`$, the ratio of the
sparse time error variable to $`z`$ is denoted by $`\omega`$, and
$`\tau`$ is the Fourier variable of $`\log|z|`$ with positive sign
convention. On one side the test is

```math
g(\tau)1_{m\widehat{\mathbb Z}}(\ell)\, F_N(\omega,a),
  \qquad
F_N(\omega,a)=\sum_w
\phi(w\omega)1_{\{wa\in\widehat{\mathbb Z}\}}R_w(wa).
\tag{18}
```

Here $`g`$ is square integrable on its interval, $`\ell`$ is the
vertical numerator, $`R_w`$ the election mask and $`a\in\mathbb A_f`$
the finite variable of the sparse Gram space. The sum can be restricted
to the chosen sublist. We may use bounded compactly supported
$`\phi`$. As in the cited reduction it suffices for all sparse
generators to come from this one election and its fixed affine
copies, with fixed numerator residue tests allowed.

## 2. The good primes on a piece

Use (1) with $`x,L,R`$ as in [Lemma 1](products.md#1-local-operators-and-a-bound),
so the prime block is
$`\mathcal Q=\mathcal P\cap[R,x]`$. Limits in $`N`$ always precede
limits in $`x`$. We can extract all Gram limits for the countably many
fixed blocks in use. In the profinite horizontal index $`u`$ write
$`v=s_*u+h_*`$ for the limiting structural speed, with coefficients
taken at the profinite limit. Split into pieces by the subset

```math
G=\{p\in\mathcal Q:v_p\in\mathbb Z_p^\times\}.
```

These piece projections commute with $`C`$. On the uniform horizontal
index the probability of omitting $`p\in\mathcal Q`$ is at most $`1/p`$
by the coefficient assumption. Hence the pieces omitting a reciprocal
sum above one have total base probability $`O(1/R)`$. We discard them,
at norm cost $`o(1)`$ on (18). On all other pieces,

```math
L-M\sqrt L\le H_G\le L+O(1) \tag{19}
```

for some fixed $`M`$, by (1) and the reciprocal prime sum since
$`\log\log R=L^{1/3}`$.


As in [the local operator construction](../prime-exceptions/blocks.md#3-a-two-dimensional-space-at-each-active-bad-prime),
at these good primes conjugate by adding $`\ell_p/v_p`$ to $`a_p`$,
turning simultaneous shifts into translations of $`\ell_p`$ alone.
This leaves our tests unchanged as they carry the integral indicator
in $`\ell_p`$ at sufficiently large $`p`$ and are invariant under
integral translations in $`a_p`$. In this case the latter invariance
follows since adding $`w\mathbb Z_p`$ preserves integrality and
all the election tests at $`w`$. Indeed eligibility of any competing
label $`w'`$ at this finite center is the integrality of $`w'a`$.
The conjugated $`C`$ acts independently of these vertical coordinates,
which we drop. Write $`C`$ again for the resulting operator. It
commutes with the normalized unitary dilations $`U_p`$ in the reduced
space. The $`U_p`$ commute with each other and with real frequency
multipliers. In the tests (18) the dilation $`U_p`$ has the form

```math
e^{-i\tau\log p} Z_p \tag{20}
```

up to unit rotations at all other finite places, with $`Z_p`$ as in
[Lemma 2](moments.md#1-a-moment-comparison). These rotations fix
the tests and their images under the dilations, since their
numerator masks are divisibilities or elections.

## 3. Using the exponential estimates

At the finite sequence level equip $`(\omega,a)`$ in (18) with measure
$`d\omega\,da/N`$. The functions $`F_N`$ have uniformly bounded $`L^1`$
and $`L^\infty`$ norms. The first bound follows by summing the
individual estimates $`\|\phi\|_1/N`$, and the second by uniqueness
of the winner. At $`p\in G`$ each term uses only the span of the
$`h_j`$. Indeed the integrality and election tests depend on $`a_p`$
only through its valuation when nonintegral and are constant when
integral. The local factors need not be supported in a fixed finite
collection of shells. Whenever $`a_p\notin\mathbb Z_p`$ at a contributing
point, the label has $`p\mid w`$. Thus (5) is satisfied by (16).

The same assertions apply to fixed affine copies used for testing
weak convergence, once $`R`$ is sufficiently large for each fixed test.
Indeed the dilation and any fixed real scaling leave uniform norm
bounds. In an active coordinate an affine change uses a unit
multiplier and an integral shift, and there are no additional
residue tests at those primes. Fixed finite sums of such vectors
still satisfy the hypotheses.

Use the following score in the limiting space for each real $`c`$,

```math
S(c)=2\sum_{p\in G}p^{-1/2}
\operatorname{Re}(e^{ic\log p}U_p),
\tag{21}
```

with $`\operatorname{Re} A=(A+A^*)/2`$. Thus Lemma 2 applies to (18)
with $`\zeta_p=e^{i(c-\tau)\log p}`$. It applies at fixed $`\tau`$
before integrating the scalar frequency weight. In particular
the error in (11) is uniform for the sparse part and independent
of the scalar weight.


For precision, these assertions use the
[sequence Gram calculation](../prime-exceptions/blocks.md#4-passage-of-quadratic-inequalities).
For each fixed block, every Laurent monomial in the $`U_p`$ has its
inner products against our tests given by (20) applied before Gram
passage. The good vertical indicators were unchanged in the
conjugation. They can be restored as separate tensor factors when
computing these inner products. The finite operations use just
rational substitutions, fixed shifts or shifts determined by a
finite base level on each of the test generators. The first argument
in each monomial calculation is always (18). The fixed tests on
the other side may include its affine variants even when those
variants are not invariant under outside rotations. The rotations
have already dropped out on (18). Consequently for a mixed inner
product one uses the local $`Z_p`$ on the sequences, without rotations
there, and can polarize the moment estimate for those local operators.

Continuous functions of the score are allowed by uniform approximation
on the bounded spectral interval for the fixed block. For (15) we
can use the same weak limit argument from the exponential estimates
after the Gram passage. In detail, at each fixed block in the sequence
the diagonal spectral measures computed with the local operators have
weak limits on a fixed compact interval after extraction. Only the
mixed measure against the fixed test and the diagonal on (18) need
coincide with the original ones. The four polarized diagonal limits
all satisfy (11), so the argument for (15) applies to each. This
proves the mixed assertion in the original space as well. One may
work at fixed $`\tau`$ by using the moments of the finitely many
unitaries with the scalar frequency phases removed. Their coefficients
are independent of $`\tau`$, and the continuous functions are then
integrated against the tests' scalar frequency functions. Equivalently
one can apply (11) directly on intervals of $`\tau`$ with the indicated
uniform bounds, before taking limits. This justifies the use of
(15) without a finite bound on the prime-power indices.


## 4. The upper tail on the right

Put $`r=(L^2\log x)^{-1}`$ and divide $`I_R`$ into equal intervals of
length between $`r/2`$ and $`r`$, assuming the interval has positive
length. Use centers $`c_j`$ and write $`f_j`$ for the parts of $`f_R`$ in
the reduced space on the piece in use. For fixed $`b>M+1`$ set

```math
D_j=1_{\{S(c_j)\ge2H_G+b\sqrt{H_G}\}},
  \qquad f_{R}^{\mathrm{new}}=\pi_b^{-1}\sum_j D_j f_j \tag{22}
```

with $`\pi_b`$ as in (15). Restore the good vertical factors and undo
the conjugation. Sum this modification over all retained pieces and
take zero on the others. This defines a vector $`f_R^{(x)}`$ in the
original Hilbert space. Indeed one uses the joint spectral
projections of unitaries on the reduced space, obtained after
removing ordinary vertical factors. They preserve the horizontal
piece. The norm is at most $`\pi_b^{-1}\|f_R\|`$ by orthogonality of
the input intervals.

We have

```math
f_R^{(x)}\rightharpoonup f_R. \tag{23}
```

On an interval $`j`$, $`|\tau-c_j|\le r`$, so the mixed version of (15)
gives this assertion against a fixed test of the dense span used
above. For clarity take the test to be a fixed sparse generator,
a scalar $`L^2`$ frequency function, bounded horizontal factors and a
finite cylinder factor of $`\ell`$ with integral cutoff elsewhere.
The error after division by $`\pi_b`$ is $`o(1)`$ times the integral
of the absolute product of the two scalar functions on the interval,
times a constant and the horizontal measure of the piece. This
follows from the uniform estimate in §3 on the fixed sparse factors,
with the remaining base integrals bounded absolutely. The error
therefore sums to $`o(1)`$ by Cauchy–Schwarz across the intervals
and disjointness of the horizontal pieces. Discarded pieces cost
$`o(1)`$ by §2. Density and the norm bound prove (23).


## 5. The sum on the left

On a retained piece the squared pairing of (22) with $`f_L`$ after
applying $`C`$ is at most

```math
\pi_b^{-2}\|f_R\|^2 \sum_j \|D_j f_L\|^2 \tag{24}
```

using piece norms. Indeed $`D_j`$ commutes with $`C`$, so we may
use Cauchy–Schwarz with the column of $`C f_j`$ against that of
$`D_j f_L`$. No commutation of $`C`$ with interval projections is used.

For $`C_G(s)=\sum_{p\in G}p^{-1}\cos(s\log p)`$, estimate the summand
on the left test at fixed $`\tau\in I_L`$ by

```math
\begin{aligned}
  \langle D_j F_L,F_L\rangle
  &\le e^{-2H_G-b\sqrt{H_G}}
    \langle e^{S(c_j)} F_L,F_L\rangle\\
  &\ll e^{-H_G-b\sqrt{H_G}+2C_G(\tau-c_j)}.
\end{aligned} \tag{25}
```

Here $`F_L`$ is the sparse part of (18) at that frequency before
including the scalar function or the vertical indicator. This
uses (11) with $`v=1`$ as justified in §3.

The [endpoint cosine estimate](../prime-levels/separation.md#3-joint-integration)
gives

```math
\sup_{\tau\in I_L}\sum_j e^{2C_G(\tau-c_j)}
  \ll_{I_R,I_L}(1+L)/r.
```

It applies to every subset $`G`$ since the intervals are disjoint
and the centers are spaced by at least $`r/2`$. Together with (19),
the logarithm of the resulting bound for the sum of (25) is at most

```math
(M-b+o(1))\sqrt L + O(\log L).
```

This tends to minus infinity. Integrate with the squared scalar
weight and the vertical and horizontal factors, and sum over
the retained pieces. Thus the total sum of the squared left norms
in (24) over all pieces tends to zero. Another Cauchy–Schwarz over
those pieces proves $`\langle C f_R^{(x)},f_L\rangle\to0`$. By (23)
this proves (17).
