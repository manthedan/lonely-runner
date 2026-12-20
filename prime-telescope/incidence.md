# The incidence and the correction terms

[Statement](README.md) · [Prime scores](scores.md) · [Pairings](pairings.md)

## 1. Lists and tests

Fix a small $`\delta>0`$. By (2) choose constants $`K\ge1`$ and
$`Y_0`$ such that $`b_y(\xi)\le K\log\log y`$ for every $`y\ge Y_0`$
outside a set of $`\mu`$-measure at most $`\delta`$. The tests up to
any fixed cutoff are cylinder tests. As in
[the prime-count argument](../prime-counts/application.md#1-profiles-and-the-incidence),
delete at most $`2\delta N`$ sparse labels and impose, for every
retained $`w`$,

```math
\#\{p\in\mathcal P:p\mid w,\ p\le y\}
  \le K\log\log y\qquad(Y_0\le y\le Y_N), \tag{4}
```

where $`Y_N\to\infty`$ sufficiently slowly. Use a fresh election on
the retained list. We work with this condition and remove it in
[the conclusion](pairings.md).

Start with fixed intervals, tests on two sparse sublists using this
election, and a bit selection in the structural layer. Take
[the limiting incidence](../marked-annuli/incidence.md#3-removing-the-diagonal)
and use its form (14) divided by two. Recall that it is a self-adjoint
contraction $`C`$ over the structural horizontal position $`X`$, finite
horizontal index $`u\in\widehat{\mathbb Z}^{\,d}`$, vertical error $`z`$
and vertical numerator $`\ell\in\mathbb A_f`$. It commutes with all
base multipliers and with the unitary pullbacks

```math
(y,a,z,\ell)\longmapsto(q y,q a+b,qz,q\ell+v b),
  \qquad q\in\mathbb Q_{>0},\quad b\in\mathbb A_f, \tag{5}
```

where $`v=s_*u+h_*`$ is the profinite structural speed from
subsequential coefficient limits. The sparse variables $`y,a`$ occur
on sequences with measure $`dy\,da/N`$ in the limiting Gram space.

Take one sign of $`z`$ and write $`s=\log |z|`$, $`\omega=y/z`$,
using the unitary change of variables with factor $`e^s`$ and the
positive Fourier exponent in $`s`$. By
[the real frequency reduction](../marked-annuli/profiles.md#3-the-real-tests)
it suffices to show

```math
\langle C f,g\rangle=0 \tag{6}
```

on tests in disjoint compact frequency intervals $`I_R,I_L`$ of
positive length. These intervals are respectively for $`f,g`$. We use
tests

```math
\widehat b(\tau)1_{m\widehat{\mathbb Z}}(\ell) F_N(\omega,a),
  \qquad F_N(\omega,a)=
  \sum_w\phi(w\omega)1_{\{wa\in\widehat{\mathbb Z}\}}R_w(wa), \tag{7}
```

where $`R_w`$ is the winner mask, and the sum uses the label sublist
on the side under consideration. Take smooth compactly supported
$`\phi`$ and the smooth frequency tests from the reduction with
$`|b(s)|\ll \exp(-c\sqrt{|s|})`$. These suffice by density. Keep
fixed numerator restrictions and affine copies available in the
Gram space. We will also include certain reduced lists in §3.


## 2. A fixed starting scale

Take large integers $`B,L`$ with $`L>2B`$ and put
$`R=\exp(\exp B)`$. For a prime write $`t(p)=\log\log p`$.
All estimates take the limiting law in $`N`$ with $`B,L`$ fixed.
We will then send $`L\to\infty`$ at fixed $`B`$, followed by
$`B\to\infty`$. Extract the countably many limits together.

Keep the horizontal event

```math
\mathcal U_B=\left\{u:
\sum_{\substack{p\in\mathcal P,\ p>R\\v_p\notin\mathbb Z_p^\times}}
  \frac1p\le1\right\}.
```

It is independent of $`L`$. Its complement has measure $`O(1/R)`$ since
each prime in the sum occurs with probability at most $`1/p`$ by the
hypothesis on $`\mathcal P`$. Restrict the tests to this event.
Partition it by the finite set

```math
G=\{p\in\mathcal P:B<t(p)\le L,\ v_p\in\mathbb Z_p^\times\}.
```

Consequently for all integers $`B\le i\le L`$,

```math
i-B-M\sqrt i\le H_i=\sum_{p\in G,\ t(p)\le i}\frac1p
  \le i-B+O(1) \tag{8}
```

for a fixed $`M`$, by (1) and the prime reciprocal sum.

On each piece use
[the unit coefficient reduction](../prime-counts/application.md#2-the-good-primes-on-a-piece).
Conjugate by adding $`\ell_p/v_p`$ to $`a_p`$ at each $`p\in G`$.
The transformed $`C`$ acts independently of these $`\ell_p`$, so
we drop them, restoring integral indicators and undoing these shifts
when mapping back. Initial tests are unchanged on the integral
indicators by invariance under integral translations in $`a_p`$.
Write $`C`$ again for the transformed operator. There are commuting
unitaries $`U_p`$ commuting with $`C`$ and with frequency multipliers,
acting at frequency $`\tau`$ as

```math
e^{-i\tau\log p} Z_p,\qquad (Z_p f)(a_p)=p^{-1/2}f(p a_p) \tag{9}
```

up to unit rotations at the other finite places. These rotations
preserve the tests in (7) and all the local operations below on them.

At $`p\in G`$ use the orthonormal family

```math
h_0=1_{\mathbb Z_p},\qquad
h_j=\frac{1_{\{\nu_p(a_p)=-j\}}}{\sqrt{p^j-p^{j-1}}}\quad(j\ge1)
```

with closed span $`V_p`$. Use $`Q_p`$ for projection onto the
positive indices in this family. Use $`L_p`$ for the operator
sending $`h_1`$ to $`h_0`$ and annihilating its orthogonal complement.
These letters denote operations on sequences. No commutation of
$`Q_p,L_p`$ with $`C`$ is required.


## 3. Lowering operations in the original space

For $`B\le t\le L`$ use $`g^{(t)}`$ for $`g`$ in (7) with the additional
condition $`p\nmid n`$ on a sparse numerator $`n`$ whenever

```math
p\in\mathcal P,\qquad B<t(p)\le t,\qquad p\mid w.
```

Use this on all the horizontal pieces, even at primes outside $`G`$.
By (4) and the fraction $`1/p`$ of excluded numerators,

```math
\|g^{(t)}-g\|\ll_K \sqrt{B/R}. \tag{10}
```

Indeed the squared loss against an enclosing test is bounded by a
constant times
$`\sum_{j\ge B}(j+1)K\exp(-e^j)`$ by grouping primes with
$`j<t(p)\le j+1`$.

For $`D\subseteq G`$ put $`a_D=\prod_{p\in D}p`$ and
$`L_D=\prod_{p\in D}L_p`$. On $`g^{(L)}`$ the lowering can only apply
to labels with $`\nu_p(w)=1`$ for all $`p\in D`$. Its images are in the
original space. In detail, use
[the change of annulus](../marked-annuli/realization.md#2-realizing-a-change-of-annulus)
with typical exponent zero. On imposing the numerator condition,
each label at $`p`$ has just the shell $`h_{\nu_p(w)}`$, up to scalar
and outside factors. The replacement of $`h_1`$ by $`h_0/\sqrt{p-1}`$
takes the unnormalized first shell to the integral indicator.
Thus

```math
a_D^{-1/2} L_D g^{(L)}
```

uses the reduced speed $`w/a_D`$ with the original real test evaluated
at $`a_D`$ times the new error, times the scalar
$`\prod_{p\in D}\sqrt{1-1/p}`$. It uses the election on
$`\{w/a_D:w\in W,\ a_D\mid w\}`$ with the indicated sublist and the
other numerator conditions retained. Indeed at the removed shells
all old competitors needed $`a_D\mid w`$, and the reduced candidate
is now a unit there. This election has the required energy bound
by scaling. The argument also applies to $`g^{(2B)}`$ with $`t(p)\le2B`$
throughout $`D`$.

Include all these reduced tests and their fixed affine copies
in the Gram extraction from §1. The original sparse factors in
(7), $`g^{(L)}`$ and all the lowered tests are unchanged by the shifts
in §2 on the restored integral indicators, because their masks are
constant on denominator shells at every $`p\in G`$.

In particular all the polynomial operations in (9) on these inputs
and their lowered versions have the Gram identities of the sequence
operations, as in
[the transfer of the prime scores](../prime-prefixes/application.md#2-transferring-estimates).
At any fixed block, continuous functions of the commuting bounded
scores are obtained by polynomial approximation. When computing
norms or testing against a fixed vector we may omit the outside
rotations on these inputs. This remains valid for unbounded valuation
indices, since the inequalities on the sequences will be uniform.
For an affine copy used as a fixed comparison test in a mixed
inner product, at all sufficiently large primes the affine multiplier
is a unit and the shift integral, so that test too uses $`V_p`$ there.
The sparse support of any such fixed test still has at most $`Ki`$
nonintegral coordinates at those primes through $`t(p)\le i`$, by (4).
Passing to a reduced label cannot add any prime divisors.
