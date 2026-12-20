# One exponent for all the sums

[Results](README.md) · [Quotient](quotient.md) · [Prediction](prediction.md)

## 1. Repeated rows

Use the branches of [the exchange](quotient.md#1-a-change-of-products). A row is a rational linear functional on the direction space $`U`$. Use the [dual norm](../phase-returns/README.md#1-setting) $`\|w\|_*=|wu|+b(w)`$ in which $`u`$ denotes the real drift and $`b(w)`$ uses the real body. For fixed $`B`$ we may discard a vanishing mass of targets to have the following estimate. Fix the source data. For any fixed nonzero row $`w`$, the number of distinct products $`q\in\mathcal D`$ for which some retained branch satisfies

```math
w=(q/d)w_q,\quad w_q\in\Gamma^*(X'),\quad
\|w_q\|_{*,X'}\le B
```

is at most

```math
2^{(2+4r)H}. \tag{7}
```

To see this, require the [array lemma](../phase-lists/windows.md#1-the-array) in the target component and at most $`2rH`$ primes $`t\in I`$ with

```math
w'/t\in\Gamma^*(D_tX')
```

for each nonzero $`w'\in\Gamma^*(X')`$ of norm at most $`B`$. This costs vanishing mass by the [uniform upper bound on returns](../phase-returns/README.md#2-results) and absolute continuity of the fixed target component marginal with respect to ordinary component law.

Fix one branch $`q,b_q`$ realizing the row. Write its target as $`X'_q`$. The argument for [repeated frequencies](../phase-lists/exchange.md#3-counting-repeated-frequencies) puts aside at most $`2rH`$ primes, independently of every other choice $`v,b_v`$ giving the same row. For clarity, put aside the users of the defined exceptional places $`l_{X_0}(s)`$ for primes $`s\mid q`$. With $`Q=q/(q,v),V=v/(q,v)`$, each $`t\mid V`$ prime that was not put aside satisfies

```math
w_q/t\in\Gamma^*(D_t X'_q).
```

Indeed at its exceptional place $`l=l_{X'_q}(t)`$ none of the primes dividing $`Q`$ is exceptional at $`X'_v`$ by [invariance of the one-label index](../phase-lists/windows.md#1-the-array). Thus

```math
(V/t) K_l(D_t X'_q)\subseteq K_l(D_V X'_q)
  =K_l(D_Q X'_v)=QK_l(X'_v).
```

Use $`w_q/t=(V/t)w_v/Q`$, and at every other place the ordinary scalar inclusion is an equality. In particular we always test the same row $`w_q`$ at $`X'_q`$. The prime divisors of $`v`$ therefore lie among the at most $`2H`$ factors of $`q`$, the primes put aside and at most $`2rH`$ returns. Squarefreeness proves (7).

## 2. Singular convolutions

Fix $`n\ge1`$. For almost every datum the convolution $`\rho_z^{*n}`$ on the compact phase group is singular. Indeed [the nearly constant character theorem](../phase-rigidity/README.md#2-results) gives a sequence of distinct characters with absolute Fourier coefficients tending to one for $`\rho_z`$, hence for this convolution. Any absolutely continuous mass would make this impossible by the Riemann–Lebesgue lemma. Apply this also in the doubled window. By (4), $`\rho_z^{*n}`$ is carried to $`\rho_{z'}^{*n}`$ by $`x\mapsto(q/d)x+n c_\omega`$.

As in [the single-digit tests](../phase-rigidity/concentration.md#1-the-tests), choose measurable trigonometric polynomials at the target satisfying

```math
0\le f_{z'}\le1,\qquad
\int f_{z'}\,dm_{\mathrm{Haar}}\le\epsilon,\qquad
\int(1-f_{z'})\,d\rho_{z'}^{*n}\le\epsilon. \tag{8}
```

Use any small fixed $`0<\epsilon<1/12`$. Choose fixed $`B,N`$ and a fixed factorial $`m`$ sufficiently large that up to mass $`\epsilon`$ in the exchange we may require at most $`N`$ nonconstant terms, all their frequencies $`v_q`$ satisfying

```math
m v_q\in\Gamma^*(X'),\qquad
\|m v_q\|_{*,X'}\le B.
```

This uses domination by fixed target data measure. At the source discard mass at most $`\epsilon`$ to have a uniform bound in the chosen basis on all rows of dual norm at most $`2B`$ by finite dimensionality. Impose also (5), (6) and the cuts giving (7), with vanishing additional losses. All cuts use the data and branch alone.

Average the pulled tests over the exchange retaining the original weights and using zero on discarded choices. Thus

```math
F_z(x)=\frac1{|\mathcal D|}\sum_q\frac1q\sum_{b=0}^{q-1}
1_{\mathrm{retained}}\, f_{z'}((q/d)x+n c_\omega)
```

on retained profiles. Use zero elsewhere. With $`x`$ drawn from $`\rho_z^{*n}`$ the probability of $`F_z(x)<1/2`$ has upper limit $`O(\epsilon)`$, by (8), transport and the bounds on the mass lost. Here the normalization is by the fixed positive mass of the source data measure.

## 3. The list cost

For every retained source, the Haar mean of $`F_z`$ is at most $`\epsilon`$. Its nonconstant Fourier coefficients have sum of absolute values at most $`N`$. Each has magnitude at most $`2^{(2+4r)H}/|\mathcal D|`$ by (7), applied to $`m`$ times the frequency. Indeed one branch contributes at most one coefficient at that frequency before averaging and each coefficient has magnitude at most one. Thus by Parseval and (3)

```math
m_{\mathrm{Haar}}\{F_z\ge1/3\}
  \ll N\,2^{(2+4r)H}/|\mathcal D|
  \ll N\,2^{(2+4r)H}e^{2H}/d. \tag{9}
```

On representatives, each pulled frequency $`v=(q/d)v_q`$ has

```math
m v\text{ integral on } dK_f(X_0),\qquad
\|m v\|_{*,X}\le2B.
```

For the first assertion use integrality on $`K_f(X')`$ and (5). For the second, $`q/d\le2`$ on the drift term, and the change of real body in (5) cancels this scale on the hidden term.

It follows that the finite dependence is only through the digits indexed by $`A`$ and the residue modulo $`m`$. Indeed the finite character is trivial on $`md K_f(X_0)`$, the intersection of $`mK_f(X)`$ and $`dK_f(X_0)`$ since $`(m,L)=1`$ for large $`T`$. These two quotient coordinates are independent uniform under Haar. The real dependence is uniformly Lipschitz in the source unit box by the coordinate cut and the bound on the number of terms per test. Partition this box into a fixed number of equal subboxes small enough for oscillation at most $`1/12`$.

List a digit vector if for some residue and some subbox center the test is at least $`5/12`$. This is a measurable choice and includes every vector of a representative with test at least $`1/2`$. Each listed vector contributes at least $`c/L`$ to (9) for fixed $`c>0`$, by using that subbox and residue. Hence the number of listed vectors is at most

```math
C\, 2^{(4+4r)H} e^{2H} \tag{10}
```

by (6).

The representative of the sum of the $`n`$ phases differs from the sum of their representatives by a diagonal integer vector of real carries, with entries from $`0`$ to $`n-1`$. Since the digits are linear on finite representatives, appending all $`n^r`$ possible corrections to the list makes it a list for $`S_A`$, with the same success bound. The conditional probability of listed outcomes of mass below $`e^{-C_r H}`$ is at most $`C n^r e^{-2H}`$ by (10). First take the limit in $`T`$, then send $`\epsilon`$ to zero. The constants in this proof may depend on $`\epsilon,n`$ and the process, while the exponent in (10) stays fixed. This proves Theorem 1.
