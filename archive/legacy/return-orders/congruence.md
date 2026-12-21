# Simultaneous congruence tests on an interval

[Main results and proof index](README.md)

## 1. The estimate

Let integers $`A,H\to\infty`$ satisfy $`(\log A)^2=o(\log H)`$. Consider any collection of tests $`m\equiv a\bmod q`$ with $`1\le q\le A`$, and let $`F(m)`$ indicate avoidance of all the tests. Write $`L=\operatorname{lcm}(1,\ldots,A)`$ and take uniform averages $`\mathbb E_*`$ over $`m\bmod L`$ and $`\mathbb E_H`$ over integers $`0\le m<H`$.

Take any $`B`$ with $`\log A=o(\log B)`$ and $`\log B=o(\log H)`$. There is a real trigonometric polynomial

```math
T(m)=\sum_{\alpha\in\mathcal R_B} c_\alpha e(m\alpha),
```

where $`\mathcal R_B`$ consists of reduced fractions modulo one of denominator at most $`B`$, each nonzero coefficient has frequency of denominator dividing $`L`$, and

```math
\boxed{\displaystyle
  \sum_\alpha |c_\alpha|^2\le1,\qquad
  \mathbb E_*|T-F|^2+\mathbb E_H|T-F|^2=o(1).
  } \tag{1}
```

In particular

```math
\mathbb E_H F=\mathbb E_* F+o(1). \tag{2}
```

All errors are uniform in the collection. Arbitrarily many residues per prime are allowed.

## 2. Comparing the two averages

Put $`J=1-F`$. We use [the polynomial argument for disjunctions](https://homepage.mi-ras.ru/~razborov/bazzi.pdf#page=3) of Bazzi and Razborov, with the fixed ordering mentioned in the remark on pages 4–5 there. Here our polynomials are in characters of the finite cyclic group. The role of degree is played by the logarithm of the reduced denominator. It is subadditive on products of characters.

For the distinct test indicators $`E_1,\ldots,E_n`$, $`n\le A^2`$, let $`J_i`$ indicate that one of the tests before $`i`$ succeeds. By [the high-order tail (2)](spectral.md), each $`J_i`$ has an approximation $`P_i`$ with

```math
\mathbb E_*|J_i-P_i|^2\le A^{-20},\qquad
\operatorname{den}(\alpha)\le\exp(C(\log A)^2)
```

on all its frequencies. Take the orthogonal projections onto these frequencies, so they are real. Use

```math
J=\sum_{i=1}^n E_i(1-J_i),\qquad
P=\sum_{i=1}^n E_i(1-P_i).
```

The identity counts just the first satisfied test. We have $`\|J-P\|_{L^2(*)}\le nA^{-10}`$ and $`P=0`$ wherever $`J=0`$. Pointwise this implies

```math
(J-P)^2\le R:=\sum_{i=1}^n E_i(1-P)^2\le n(J-P)^2.
```

In particular $`\mathbb E_*R\le n^3 A^{-20}`$.

All characters in $`R`$ have denominators at most

```math
B_0=A^3\exp(2C(\log A)^2)
```

because each $`E_i`$ has period at most $`A`$. All periods divide $`L`$. Each coefficient of $`R`$ has magnitude at most $`\mathbb E_* R`$ by nonnegativity. There are at most $`B_0^2`$ different frequencies for large $`A`$, and each nonconstant character averages to $`O(B_0/H)`$ under $`\mathbb E_H`$ by the geometric sum. Hence

```math
\mathbb E_H R\le(1+O(B_0^3/H))\mathbb E_* R=o(1).
```

Thus $`1-P`$ approximates $`F`$ in squared mean under both laws.

Now let $`T`$ be the projection of $`F`$ onto the characters of denominator at most $`B`$. By Parseval and [the first order moment (1)](spectral.md#1-charging-one-test),

```math
\mathbb E_*|T|^2\le1,\qquad
\mathbb E_*|T-F|^2\le\log A/\log B=o(1).
```

Consequently $`\mathbb E_*|T-(1-P)|^2=o(1)`$. The nonnegative polynomial in this last average has all denominators at most $`(BB_0)^2=H^{o(1)}`$. The same geometric sum estimate therefore gives $`\mathbb E_H|T-(1-P)|^2=o(1)`$. This proves (1). Finally the signed difference of expectations of $`T`$ under the two laws is $`o(1)`$ by the same frequency bound, giving (2).

## 3. A weighted version

Let the collection depend measurably on uniform time $`t`$ modulo one. Only finitely many different collections occur after duplicate removal, so the approximants can be chosen measurably. Suppose $`C`$ is a real count with mean $`\mu`$, $`\int C^2=O(1)`$ and

```math
\int\sum_{\alpha\in\mathcal R_B}
  \left|\mathbb E_H (C(t+m\psi)-\mu)e(-m\alpha)\right|^2\,dt=o(1).
```

Then

```math
\int\mathbb E_H F(t,m)C(t+m\psi)\,dt
  =\mu\int\mathbb E_H F(t,m)\,dt+o(1). \tag{3}
```

Indeed replace $`F`$ by its polynomial in the centered expression by (1) and Cauchy. Another Cauchy inequality on the frequencies and $`t`$ gives $`o(1)`$ by the energy bound. The same holds for any common translation of $`C`$, uniformly.

No interval-length condition involving the entire period $`L`$ was used.
