# Approximating the component tests

[Main results and proof index](README.md)

Use the [components and test events](components.md#3-test-events-on-a-component). For fixed $`C`$ suppress its index when convenient. We use two different low-frequency projections in the cyclic variable $`n`$. All orthogonal projections use probability measure, also averaging the independent variable $`u`$.

## 1. First witnesses

In each of the one or two raw unions fix a priority order. At $`(n,u)`$ take the first successful test in each union, or record that the union is empty. If $`S_C=1`$, there is a unique nonempty union. Write $`M_{Ci}`$ for the indicator that $`S_C=1`$ and its first witness is $`i`$. Thus

```math
S_C=\sum_i M_{Ci},\qquad M_{Ci}\le A_{Ci}.
```

For each prime power $`p^j\mid B`$, resample $`n`$ uniformly preserving all other prime components and the digits modulo $`p^{j-1}`$ in the $`p`$ component. Write $`n'`$ for the new value. At a fixed $`(n,u)`$, if the first witness in one union disappears during this resampling, its modulus $`b_i`$ must be divisible by $`p^j`$. Any change of first witness in that union entails a disappearance in one direction, by priority. Hence by exchangeability

```math
\sum_{p^j\mid B}(\log p)\Pr(\text{some first witness changes})
  \le 2\sum_i(\log b_i)\Pr(A_{Ci})
  \le 2(\log T)m_C.
```

Here and below the sum is over $`j\ge1`$. The same event bounds change of $`S_C`$ and bounds the sum of squared changes in all $`M_{Ci}`$ by twice its indicator.

Let $`P_q`$ project in $`n`$ to characters of order exactly $`q\mid B`$. The expected squared change of any function $`f`$ under this resampling is twice

```math
\sum_{q:\ p^j\mid q}\|P_q f\|_2^2
```

by orthogonality, since the conditional mean retains the characters with $`p`$-part of order at most $`p^{j-1}`$. Summing with the stated weights gives

```math
\sum_{q\mid B}(\log q)\left(\|P_q S_C\|_2^2+
  \sum_i\|P_q M_{Ci}\|_2^2\right)\ll (\log T)m_C. \tag{4}
```

## 2. Two projections

Set

```math
F_C=\sum_{q\mid B,\ q\le R}P_q S_C,\qquad
J_{Ci}=\sum_{q\mid B,\ [q,b_i]\le R}P_q M_{Ci},
```

where brackets denote lcm. These functions are real. Both projections preserve expectations. By (4) and $`[q,b_i]\le qT`$,

```math
\sum_C\|F_C-S_C\|_2^2+
  \sum_{C,i}\|J_{Ci}-M_{Ci}\|_2^2
  \ll \frac{\log T}{\log(R/T)}\sum_C m_C=o(1). \tag{5}
```

Crucially $`J_{Ci}`$ is supported on $`A_{Ci}=1`$. The projection defining it commutes with multiplication by functions of $`n\bmod b_i`$ for fixed $`u`$. Indeed multiplication by a character of order dividing $`b_i`$ sends order $`q`$ to some order $`q'`$ with $`[q',b_i]=[q,b_i]`$, using multiplication and its inverse. Apply this to the raw indicator. There is no claim of positivity or of uniform pointwise approximation.

We will also use $`F_C^2`$. Its expectation equals $`\mathbb E[S_C F_C]`$ and is at most $`\mathbb E S_C`$. In particular

```math
\sum_C\mathbb E|F_C^2-S_C|=o(1) \tag{6}
```

by Cauchy on the difference of squares and (5). We keep $`F_C`$ as a projection of the entire component so the sum of its squared norms has this bound independently of the number of simultaneous witnesses.

## 3. Interval representation

For each component the tests

```math
A_{Ci},\quad J_{Ci},\quad F_C,\quad F_C^2 \tag{7}
```

are linear combinations of indicators

```math
1_{\{(w_C/e)\cdot s\ \bmod1\in I\}},\qquad
e\mid B,\qquad e\le R^2,\qquad |I|\le2T/N. \tag{8}
```

The sum of absolute coefficients for all tests in (7) together at one component is $`\le N^{10\rho+o(1)}`$. On a singleton it is $`O(1)`$ and $`e=1`$ suffices.

Indeed $`P_q`$ is the sum over $`e\mid q`$ of conditional expectations given $`u,n\bmod e`$, with coefficients $`\mu(q/e)`$ by Möbius inversion. On each active cell of $`u`$ a conditional expectation of the indicator being projected is constant in $`[0,1]`$ on each of $`e`$ residues. There are at most $`R^3`$ terms per cell using $`q\le R`$. For a raw test itself use the defining residue with $`e=b_i`$. In the square of $`F_C`$, intersect residues by the Chinese remainder theorem and use the common cells, now with $`\le R^6`$ terms and moduli at most $`R^2`$. The number of cells and witnesses is subpower. Each cell with $`n\equiv r\bmod e`$ is exactly a test of form (8) since $`(w_C/e)\cdot s\bmod1=(r+u)/e`$. For a singleton all the moduli are one, so that the projections leave the tests unchanged.
