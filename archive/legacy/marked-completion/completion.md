# Completing the choices at forced primes

[Main results and proof index](README.md)

## 1. Cardinalities and vertical restrictions

Use the parts remaining after [the coincidence test](aliases.md#3-discarding-parameters-with-many-coincidences). We localize the pair by the two cardinalities $`b=|B|`$, $`b'=|B'|`$ and one vertical count $`h`$. We may restrict to

```math
|b-b'|\le 2H^{2/3},\qquad |h-H|\le H^{2/3}. \tag{14}
```

All errors below are for fixed $`C_0`$ and go to zero with the block. There are polynomially many admissible cardinalities.

For the first restriction, by [the actual projections](projections.md#3-the-common-vectors), $`|A|`$ on each piece has mean $`b+H+O_{C_0}(H/R)`$ and is a forced count plus independent Bernoulli counts. The probability of a discrepancy larger than $`H^{2/3}`$ from $`b+H`$ is $`O(\exp(-cH^{1/3}))`$ by exponential Markov. For example, the centered exponential moment at $`|t|\le1`$ is at most $`\exp(O(t^2 H))`$ by the Bernoulli generating function. The tail bound applies to the whole vector of size $`b`$ by orthogonality in the group parameter. The projections commute with $`C`$, so the omitted pairings cost $`o(1)`$ in total.

For the second restriction let $`h=L_B(l)`$ on the first vector, as defined in [Projections §4](projections.md#4-a-physical-count-of-vertical-divisibilities). This restriction is applied in physical coordinates, before any projections of the retained pairings. The same Bernoulli estimate gives (14). We may then truncate both real tests to $`|\log|z||\le H_0^5`$. Even after summing over cardinalities this costs $`o(1)`$ by the real tail bounds.

## 2. Inserting negligible terms

Write $`r_0,d,s,u_0>0`$ for four numerical parameters from a fixed compact subset of the positive range at each $`C_0`$. They may depend on $`b,b',h`$ and $`H`$. Define two real symmetric matrices, indexed by bits,

```math
X=\begin{pmatrix}1&u_0\\u_0&2r_0 u_0-r_0^2\end{pmatrix},
  \qquad
Y=\begin{pmatrix}1&r_0\\r_0&r_0^2\end{pmatrix}.
```

In a pairing of pieces $`B,B'`$ of sizes $`b,b'`$, sum terms indexed by $`D\subseteq B\cup B'`$ with $`|D|\le h`$. Its coefficient is

```math
u_0^{-b-b'}\prod_{p\in (B\cup B')\setminus D}
X_{1_B(p),1_{B'}(p)}
\prod_{p\in D}Y_{1_B(p),1_{B'}(p)}. \tag{15}
```

Use the following pairing in this term, with the truncated tests:

```math
\left\langle C D_{P(D)}
\big(1_{\{L_B=h-|D|\}} f_B\big),
D_{P(D)}g_{B'}\right\rangle. \tag{16}
```

Here $`D_c`$ is simultaneous real dilation, so it leaves $`l`$ unchanged.

The total change is negligible. For $`D=\varnothing`$ the coefficient equals one unless $`B\cap B'`$ is nonempty. The sum of $`\mu_B\mu'_{B'}`$ on such pairs is $`O(1/R)`$ by (6). Every nonempty $`D`$ has $`P(D)\ge R`$. Hence by the [physical bound (4)](incidence.md#2-a-physical-bound) each of these terms before its coefficient is at most

```math
\exp(O(H_0^5))\,\mu_B\mu'_{B'}/R.
```

Both the coefficients and the number of terms per pair are bounded by $`\exp(O(H))`$, which proves the assertion. In particular these insertions have been made without any test depending on the unknown projected set $`T`$.

## 3. Moving to the common vectors

Use (8) on both sides of (16), including the vertical restriction on the first. We give details of the error bookkeeping. The exact and approximate entries are supported on $`B\cup B'\subseteq A`$ for a pairing at $`(T,A)`$. The real dilations commute with all the prime operations. For either side the norm of an entry, or its approximation error, is unchanged by a real dilation. Its only additional dependence on $`D`$ on the first side is through the chosen integer $`h-|D|`$, with $`O(H)`$ possibilities.

For $`|T|\le C_1 H`$ there are at most $`2^{3|T|}`$ choices of $`B,B',D`$ at one entry. Thus Cauchy–Schwarz on the direct sum bounds the total replacement error by $`\exp(O_{C_0,C_1}(H))O(R^{-1/2})`$ times a polynomial in $`H`$. In this bound sum the squares first on each piece of fixed $`B`$ or $`B'`$ and fixed integer restriction, using [Projections §§3–4](projections.md#3-the-common-vectors), and then sum the masses. For $`|T|>C_1 H`$ use the same counting bound $`2^{3|T|}`$ and the exponential moments from those sections. For instance insert an extra weight $`e^{|T|-C_1H}`$ before Cauchy–Schwarz. The total contribution, actual or approximate, is at most $`\exp(O_{C_0}(H)-C_1 H)`$ up to a polynomial factor. We choose $`C_1`$ sufficiently large. These arguments use only a bound for the coefficients fixed in terms of $`C_0`$. After replacement we can restore the full real tests by the same argument, with the norm error $`O(\exp(-c_1 H_0^{5/2}))`$ in place of $`O(R^{-1/2})`$ on the retained patterns.

## 4. The resulting matrix

Fix $`T`$ of cardinality $`n\le C_1 H`$. The two weights attached to indices $`B,B'\subseteq T`$ are

```math
s_B=\sqrt{\kappa_T P(B)\mu_B},\qquad
s'_{B'}=\sqrt{\kappa_T P(B')\mu'_{B'}}.
```

Let $`\tau,\tau'`$ denote the respective real frequencies in [Profiles §4](profiles.md#4-the-remaining-operator-assertion) and $`\sigma=\tau-\tau'`$. Apart from the weights and $`u_0^{-b-b'}`$, the matrix pairing the common vectors has kernel

```math
K_T(B,\tau;B',\tau')
  =[z_0^h]\bigotimes_{p\in T}
(e^{-i\sigma\log p} X+z_0Y) \tag{17}
```

on the $`b,b'`$ subset levels. Here $`z_0`$ is a formal variable. At a prime outside $`B\cup B'`$ the ordinary assignment uses either $`A_p`$ with the phase or $`L_p`$ with one unit in the vertical count. At a forced prime the ordinary choice is $`A_p`$. Including $`p`$ in $`D`$ exactly cancels that phase by the extra real dilations in (16), contributing one unit to $`h`$ instead. This is (17).

For precision, let $`M,M'`$ denote the diagonal operators of the two weights on the corresponding subset indices. Use $`L^2`$ of each fixed compact frequency interval with Lebesgue measure. The absolute contribution at this $`T`$ is bounded by a constant times

```math
u_0^{-b-b'}\|M K_T M'\|_1, \tag{18}
```

where the norm is the sum of singular values. Indeed the map from the first frequency space with subset multiplicity to the common vectors multiplies by the fixed bounded real transform, attaches the other real and finite factors and sums over $`B`$. Its norm is bounded by (8) and orthogonality across $`B`$. The same holds on the other side. Expanding (17) into separable terms and applying trace duality against the contraction $`C`$ gives (18). Equivalently one uses the adjoint matrix if reversing the convention for rows and columns. All the kernels in (17) have finite rank.

It remains to sum (18), using [the trace estimate](trace.md).
