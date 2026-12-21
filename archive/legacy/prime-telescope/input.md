# The input at a matched frequency

[Theorem](README.md) · [Scores](scores.md) · [Rows](rows.md)

## 1. The terminal test

Use the [prime scores](scores.md) on each piece of the horizontal
partition in [Incidence](incidence.md). Set

```math
\Psi(t)=\min(1,\max(0,t)),\qquad
E_L=\Psi((S^{(L)}-2V_L)/\sqrt L - b).
```

The constant $`b>0`$ will be chosen sufficiently large but fixed.
This and all subsequent score cutoffs use the joint spectral
calculus. Let $`\beta=\mathbb E\Psi(\sqrt2 Z-b)>0`$ for a standard
real normal variable $`Z`$.

Given the initial right test $`f`$ of (7) on the piece, use the
following new right test. On the part $`f_J`$ of the test in a
finest interval $`J\subset I_R`$, apply $`E_L`$ at the centers
$`c_i`$ of the ancestors of $`J`$, including its own center. Add the
results over $`J`$. Undo all coordinate changes and sum over pieces,
using zero off $`\mathcal U_B`$. Call this $`f_{\mathrm{term}}`$. It has
norm at most $`\|f\|`$ by orthogonality of the intervals and pieces.
At fixed $`B`$ we have

```math
f_{\mathrm{term}}\rightharpoonup
\beta\,1_{\mathcal U_B} f \qquad (L\to\infty). \tag{18}
```

Indeed in the norm calculations at frequency $`\tau\in J`$, (16)
applies to the moment generating function at any fixed real
parameter $`t`$ of $`(S^{(L)}-2V_L)/\sqrt L`$, with
$`\alpha_i=t v_i/\sqrt L`$. The limit on a sparse input $`F`$
is $`e^{t^2}\|F\|^2`$ up to a uniform $`o(1)`$ in this comparison,
since $`W_L/L\to1`$ and $`Z^{(L)}=V_L+O(1)`$ there. The input has
bounded $`L^1,L^\infty`$ norms by the election, using (7) with
the scalar frequency weight omitted. Its support satisfies
(4). Thus the spectral measure integrates $`\Psi(\cdot-b)`$ to
$`\beta\|F\|^2+o(1)`$. This follows along any subsequence with
convergent mass by the continuity theorem for moment generating
functions, or by tightness and the bounds at twice each fixed
parameter. The conclusion is uniform.


For a mixed inner product against a fixed dense comparison test,
omit a fixed initial segment of primes through a sufficiently
large stage for that test. This changes the multiplier by
$`O_{\mathrm{test}}(L^{-1/2})`$ in norm by the Lipschitz property, since
the omitted scores commute with the others and have fixed bounded
norms. The conjugation and removal of the corresponding vertical
variables may be undone on the tested vector before taking the
inner product. The remaining operations there are only unit
rotations, preserving the original inputs. In particular the
comparison may use an arbitrary fixed finite-level cylinder in
the vertical numerators, and any of the fixed affine copies
listed in Incidence, including the reduced tests.

At the other primes use polarization in the preceding estimate,
on sequences with local operators given by (9) without the
outside rotations. This is valid by
[Incidence §3](incidence.md#3-lowering-operations-in-the-original-space).
The support and norm hypotheses of (16) hold with fixed constants
for the finite linear combinations, by the same section. Thus the
mixed estimate holds up to a uniform $`o(1)`$ at each $`\tau`$, apart
from scalar frequency and base weights. Integrate against these
weights and sum the pieces. The total error tends to zero by
Cauchy–Schwarz. Density proves (18).

## 2. Restrictions at earlier stages

On the right now require also

```math
S^{(i)}\ge 3V_i/2 \quad (2B\le i\le L).
```

For definiteness multiply $`E_L`$ by
$`\prod_{2B\le i\le L}\Psi(S^{(i)}-3V_i/2)`$ before using it on
each $`f_J`$. Call the resulting vector $`f_{\mathrm{new}}`$. Then

```math
\|f_{\mathrm{new}}-f_{\mathrm{term}}\|
  \ll_{\lambda,K,f} e^{-\gamma B} \tag{19}
```

where $`\gamma>0`$ depends on $`K`$ and can be chosen **independently**
of $`\lambda`$ and $`b`$.

To see this, apply (16) on the matched frequency to
$`-a S^{(i)}/v_i`$ with $`a=a(K)>0`$ sufficiently small. The parameters
satisfy its bound since the weights increase. On the event
$`S^{(i)}\le 3V_i/2+1`$ the exponential is at least
$`\exp(-a(3V_i/2+1)/v_i)`$. Since $`W_i\le v_i V_i`$ and
$`Z^{(i)}=V_i+O(1)`$, the event has spectral mass at most

```math
O_{\lambda,K,f}(1)\exp(-a V_i/(4v_i)).
```

Use (12) to sum over all $`i\ge2B`$ and take a square root.
This proves (19) on the sequences and in the limiting space by
continuous functional calculus, using the exponential estimate
as a majorant. The available exponent in (19) is uniform because
the number of stages through $`i_*`$ is $`O_\lambda(B)`$ and the
lower bound on $`V_i/v_i`$ in (12) has an absolute constant.

The two successive limits matter here. At each fixed $`B`$, the
terminal multiplier tests weakly as a scalar. The restrictions
at earlier stages have only the norm estimate (19).
