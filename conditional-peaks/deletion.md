# Low individual values and rational subtraction

[The width estimate](README.md) · [Joint levels](joint.md)

## 1. Statement

Use the exponent $`\alpha>4/11`$ from [Active Lifts](../active-lifts/README.md#1-results), with $`\alpha<.37`$. Fix $`C>3`$, $`0<\gamma<1`$ and $`0<\eta<\min(1/20,\gamma)/4`$. Suppose

```math
H^{1/\alpha}\le N\le H^C,\qquad
H^\gamma\le M_i\le H,\qquad M_i\asymp_*M=M_1,\qquad
0<h_i\le H.
```

Use at most $`N^{o(1)}`$ roles $`i`$, writing $`Y_i=Nh_i`$, $`X_i=Y_i M_i`$, $`K_i=h_i M_i^2`$. Each $`V_i\subset[Y_i/2,Y_i]`$ has at most $`N`$ positive integers. Put

```math
F_i(s)=\frac1N\sum_{v\in V_i}c_{i,v}e(vs),
  \qquad G_i(t)=\sum_m\psi_i(m/M_i)F_i(mt),
```

with complex coefficients $`|c_{i,v}|\lesssim1`$. The smooth profiles $`\psi_i`$ have common compact support away from zero and $`\|\psi_i^{(j)}\|_\infty\lesssim1`$ for every fixed $`j\ge0`$.

On the arcs

```math
t=a/q+u/X_i\bmod1,\qquad (a,q)=1,\qquad
1\le q\le h_i M_i H^\eta,\qquad |u|\le H^\eta
```

let $`Z_i`$ be the portion of $`G_i`$ on the labels with $`q\mid v`$. The arcs for each role are disjoint as $`h_i M_i H^{3\eta}=o(N)`$. Elsewhere set $`Z_i=0`$ and write $`R_i=G_i-Z_i`$ throughout. For fixed $`\xi>0`$ set

```math
G_{i,\mathrm{low}}(t)=
  \sum_{m:\,|F_i(mt)|\le H^{-\xi}}\psi_i(m/M_i)F_i(mt).
```

For a measurable set $`S`$ put

```math
\mathcal A(S)=\sup_{\mathcal F}
  \frac{|S\cap\mathcal C(\mathcal F)|}
{M/N+\sum_{(q,w)\in\mathcal F}q w}
```

with [arbitrary widths](README.md#1-assignments-of-arbitrary-widths).

**Theorem 2.** Suppose for fixed $`\kappa>0`$ no translated arithmetic progression of length at most $`N^{1+\kappa}`$ contains $`N^{1-\kappa}`$ labels in $`V_1`$. The other lists have no progression hypothesis.

1. For some fixed $`a>0`$, the set

```math
S_1=\{t:|R_1(t)|\ge H^{-a}\}
  \quad\text{satisfies}\quad
\mathcal A(S_1)\lesssim H^{-a}. \tag{4}
```

2. On any measurable $`S`$ satisfying $`\mathcal A(S)\lesssim H^{-d}`$ for fixed $`d>0`$, for some fixed $`b>0`$ one has

```math
\left|\left\{t\in S:
\max_i\big(|G_{i,\mathrm{low}}(t)|+|Z_i(t)|\big)
  \ge H^{-b}\right\}\right|
  \le H^{-b}M/N \tag{5}
```

eventually. This second conclusion is independent of all progression hypotheses. It still holds if the summands of $`G_{i,\mathrm{low}}`$ are multiplied by arbitrary measurable factors bounded by a common subpower.

In particular taking $`S=S_1`$ and $`c=\min(a,b)`$ gives

```math
\left|\left\{t: |R_1(t)|\ge H^{-c},\
\max_{i\ge2} (|G_{i,\mathrm{low}}(t)|+|Z_i(t)|)\ge H^{-c}
\right\}\right|\le H^{-c} M/N. \tag{6}
```

The exponent $`a`$ is independent of $`\xi`$. In (5) one can take $`b`$ uniformly as long as $`\xi`$ is bounded below by a fixed positive constant.

## 2. From one large residual to assignments

The derivative bounds allow division of all profiles by a common subpower so that every fixed derivative is bounded uniformly. Indeed take $`j_H`$ tending to infinity so slowly that the original bounds through order $`j_H`$ are at most $`H^{1/j_H}`$, and divide by that factor. Each fixed order is then bounded eventually. One may also use this normalization along any diagonal sequence, choosing the instances so the derivatives through successively more fixed orders have the required subpower bounds. It scales $`G_i,R_i,Z_i,G_{i,\mathrm{low}}`$ together without changing any test on $`F_i`$. Any fixed power saving survives after a slight decrease of its exponent.

First suppose $`h_1\ge1`$. By Theorem 1 there exist fixed $`\delta,c_0>0`$ such that $`\mathcal A(E_\delta)\lesssim N^{-c_0}`$ for the event there with $`F=F_1`$ and multipliers covering the support of $`\psi_1(m/M_1)`$. Indeed $`h_1 M\le H^2\le N^{.74}`$, so its scales apply.

Use [Assigned Peaks Corollary 4](../assigned-peaks/deletion.md#1-statement) on this role with a fixed cutoff exponent $`\xi_0>0`$ sufficiently small for that corollary and with $`\xi_0\le\delta`$. This need not be the exponent used in (5). Off $`E_\delta`$, every term in $`G_1`$ on its support has $`|F_1(mt)|\le H^{-\xi_0}`$, since $`N^{-\delta}\le H^{-\xi_0}`$. Thus the sum after this cutoff equals the full sum there. Consequently, for some fixed $`b_0>0`$ the part of $`\{|R_1|\ge H^{-b_0}\}`$ off $`E_\delta`$ has measure at most $`H^{-b_0}M/N`$. Any such exceptional set has $`\mathcal A`$ at most $`H^{-b_0}`$ by definition. This gives (4) by subadditivity and monotonicity, decreasing $`a`$ if necessary.

For $`h_1<1`$, $`|V_1|/N=\rho\le N^{-\kappa}`$ since $`V_1\subset[1,N]`$. We have

```math
\int(|G_1|^2+|Z_1|^2)\lesssim \rho M/N.
```

For $`G_1`$ this follows by Parseval since each nonzero frequency has subpower multiplicity by the divisor bound. For the central part in any role, write

```math
\mu_{i,q}=N^{-1}\#\{v\in V_i:q\mid v\},\qquad
q\mu_{i,q}\le h_i,\quad \sum_q\mu_{i,q}\lesssim |V_i|/N.
```

On its arc Poisson summation gives for every fixed $`j`$

```math
|Z_i|\lesssim M_i\mu_{i,q}(1+|u|)^{-j}. \tag{7}
```

Indeed $`q\mid v`$ makes $`a v/q`$ an integer and the corresponding dual frequency has scaled distance $`|u|v/Y_i\in[|u|/2,|u|]`$, while all other terms decay arbitrarily rapidly in $`M_i\ge H^\gamma`$. Thus the integral for $`Z_1`$ is $`\lesssim M^2\sum_q q\mu_{1,q}^2/X_1\lesssim \rho M/N`$, as claimed. Markov's inequality gives (4) for small enough $`a>0`$.

## 3. Conditional deletion in any role

For a contradiction to (5), let $`b`$ tend to zero and extract a role with a subset of $`S`$ of measure $`\gtrsim M/N`$ on which either $`|Z_i|\gtrsim1`$ or $`|G_{i,\mathrm{low}}|\gtrsim1`$. In the first case (7) for arbitrarily large fixed $`j`$ gives

```math
|u|\lesssim1,\quad q\lesssim h_i M_i,\quad
\mu_{i,q}\gtrsim1/M_i.
```

Thus there are $`\lesssim M_i`$ possible denominators and their arcs of radius $`\lesssim1/X_i`$ have total cost $`\lesssim M_i/N\asymp_* M/N`$.
This contradicts the bound on $`\mathcal A(S)`$.

For the second case write

```math
h'=\max(1,h_i),\qquad Y'=N h',\quad X'=Y'M_i,\quad
K'=h'M_i^2.
```

Take one sign of multiplier and one dyadic band $`|F_i(mt)|\asymp1/\ell`$ carrying total absolute contribution $`\gtrsim1`$ at each point of a further subset $`S'`$ of measure $`\gtrsim M/N`$. This is possible since terms below $`H^{-3}`$ have negligible total magnitude, and the allowed coefficients of individual terms are subpower. Thus there are $`\gtrsim\ell`$ distinct multipliers at each point of $`S'`$, with

```math
H^\xi\lesssim\ell\lesssim M_i.
```

If the sign is negative, reflect $`S'`$. The assignment bound is unchanged.

Because $`K'/X'=M_i/N\asymp_*M/N`$, the continuous assignment ratio at $`(X',K')`$ in [Assigned Peaks](../assigned-peaks/README.md#2-large-fourier-values) on $`S'`$ is $`\lesssim H^{-d}`$. Indeed dividing numerator and denominator of that ratio by $`X'`$ gives the same comparison with the allowed widths restricted to $`w\ge1/X'`$. This step works for all relative sizes of $`X'`$ and $`X_1`$.

By [the measurable sampling lemma](../assigned-peaks/sampling.md), take $`\asymp_*K'`$ rows in $`S'`$ with spacing $`\gtrsim1/X'`$ and the discrete assignment bound there with some fixed exponent. Here $`K'\ge H^{2\gamma}\ge N^{2\gamma/C}`$. For an equal partition into bins $`B`$ of width comparable to $`1/Y'`$,

```math
\sum_B\sup_{s\in B}|F_i(s)|^2
  \ll Y'\int_{\mathbb T}(|F_i|^2+(Y')^{-2}|F_i'|^2)
  \lesssim h'
```

by the fundamental theorem of calculus and Parseval since $`V_i\subset[1,Y']`$. Thus only $`\lesssim h'\ell^2`$ bins are needed for all the images used at these rows.
Apply [Active Lifts Theorem 1](../active-lifts/README.md#1-results) with $`P=M_i`$ and $`h'`$ there. It forces $`\ell\lesssim1`$, a contradiction since $`\xi`$ is bounded below by a fixed positive constant. This proves (5).

## 4. Subpower changes of support and scale

There is also a version with varying supports. Fix any $`0<\alpha_0<\alpha`$, and impose $`H^{1/\alpha_0}\le N\le H^C`$. In §1 we may replace the scale and compact support conditions by

```math
H^\gamma\lesssim M_i\lesssim H,\qquad M_i\asymp_* M,\qquad
0<h_i\lesssim H,\qquad
1\lesssim |x|\lesssim1\quad(x\in\operatorname{supp}\psi_i)
```

with the same derivative bounds. Thus a fixed exponent strictly above $`4/11`$ is still available. The definitions of $`G_i,Z_i,R_i`$ use the original $`M_i,H,\eta`$ without rounding, and the cutoff still tests $`|F_i(mt)|\le H^{-\xi}`$.

To verify this, split each test by a smooth dyadic partition away from zero, into profiles at scales $`M_{i,l}=2^l M_i`$ with $`2^l\asymp_*1`$ and one common compact support away from zero after rescaling. There are subpower many pieces, with each fixed derivative still bounded by a subpower since the change of variable costs a fixed power of $`2^l`$. Choose $`\gamma'<\gamma`$ sufficiently close that $`\eta<\min(1/20,\gamma')/4`$. One may enlarge $`H`$ to $`H'\asymp_*H`$ to have

```math
(H')^{\gamma'}\le M_{i,l}\le H',\qquad h_i\le H',\qquad
(H')^{1/\alpha}\le N\le (H')^C
```

for every piece, by the slack in $`\alpha_0`$.

Give each piece its own subtraction at $`M_{i,l},H'`$ with the same $`\eta`$. The difference from its contribution to the original subtraction has magnitude $`O(H^{-\eta+o(1)})`$ uniformly. Indeed any two overlapping arcs for the role, allowing both definitions, have identical reduced center by the same spacing inequality with subpower losses.
If the center occurs in only one definition by its denominator, then $`q\gtrsim h_i M_i H^\eta`$, so the contribution costs $`\lesssim M_i\mu_{i,q}\lesssim H^{-\eta}`$. Otherwise on the difference one has $`Y_i M_{i,l}|t-a/q|\gtrsim H^\eta`$ and $`\lesssim H^\eta`$ with a suitable lift. Thus (7) for the piece gives arbitrary power decay. This use of (7) holds also just outside the new arc since the scaled distance is still smaller than $`M_{i,l}`$ by a power.

Consequently (4) follows by a union over the pieces of role 1, decreasing $`a`$ to absorb the comparison error, the subpower number of pieces and the subpower change of $`M`$ in $`\mathcal A`$. In (5) use the same approximation for $`Z_i`$. Each low sum splits over the dyadic profiles with no change to its test. At the scale $`H'`$ the cutoff exponent is $`\xi\log H/\log H'`$, still bounded below. The continuous assignment bound for $`S`$ survives the changes in $`M`$ after a slight decrease of $`d`$. Thus (5) follows from the corresponding version for the pieces by taking $`b`$ sufficiently small. This gives (6) as before.
