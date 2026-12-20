# Counting earlier agreements

[Main results and proof index](README.md)

We use [the paired measure](pairing.md) and [the bounds at its output](windows.md). Write $`z_i,z_j`$ for the two extensions. Recall $`M=\Pi(1)\gg H^{-6}`$, whereas the discarded mass in passing to $`\Pi_*`$ is $`O(P^{-\epsilon/3})`$.

## 1. Equal levels

Fix $`q\in\mathcal A`$ and put $`e=\min(\nu_q(x),\nu_q(y))`$. At the fixed pair and state retain for a moment only indices satisfying

```math
q\nmid S,\qquad \nu_q(z_i)=e.
```

Let $`F_q`$ be the sum defining $`F`$ over these indices. Then uniformly in $`q`$,

```math
N^{-2}\sum_{x,y}\int F_q^2\,d\sigma
  \ge (1-o(1))M. \tag{20}
```

Indeed the single-input mass with $`q\mid S`$ is $`O(1/q)`$ by $`q\mid J`$ and the pair bound. The mass with $`\nu_q(z_i)<e`$ is $`O(K^2 q^{-1/100})`$ by (6), since the original narrow configuration would be irregular at $`q`$ and the selected labels have ranks at most $`K`$. Multiplication by $`F\ll H^{O(1)}`$ bounds the cost of these two deletions in the square.

For the higher valuations let $`F^+`$ denote the part of $`F`$ with $`\nu_q(z_i)>e`$. Its integrated square, with the $`N^{-2}`$ normalization, is at most

```math
O(P^{-\epsilon/3})+H^{O(1)}q^{-1/200}.
```

In fact two higher choices surviving the deletions give two distinct centers on the output with higher levels. Together with an anchor of level $`e`$, they force irregularity, so use (19). Apply Cauchy to the product of $`F^+`$ and $`F`$ to finish (20).

## 2. Additional agreements

Use the same anchor $`w`$ of valuation $`e`$ for all indices in $`F_q`$. For any such index assign the color in $`\mathbb F_q`$ given by

```math
\frac1{U_i}\left(
  \frac{n_{z_i}}{z_i/q^e}-\frac{n_w}{w/q^e}
\right)\pmod q.
```

The division by $`U_i`$ is valid since every prime factor of $`U_i`$ exceeds $`B`$. This color is determined by the state and index even if several input branches contribute. Indeed, as a rational number before reduction it is

```math
\frac{q^e \gamma S}{w z_i c_i}
\begin{cases}
  -b_i,& w=x,\\
  a_i,& w=y.
\end{cases}
```

Use the determinant identities of [the output construction](pairing.md#2-the-output-radius) with $`J_i=S U_i`$. The expression is unchanged on the output with $`U'`$ in place of $`U_i`$. Thus equal colors for $`i,j`$ give $`q\mid D'_{z_i z_j}`$, since both extensions have valuation $`e`$.

By Cauchy on at most $`q`$ colors and (20), the measure of matched choices in $`\Pi`$ is at least $`(1-o(1))M/q`$. On $`\Pi_*`$ let $`D^+`$ count the primes in $`\mathcal A`$ dividing $`D'_{z_i z_j}`$ but not $`S`$. Then

```math
\int D^+\,d\Pi_*\ge (1-o(1))h M. \tag{21}
```

Indeed the total error in summing (13) over the test primes is $`O(|\mathcal A|P^{-\epsilon/3})=o(M)`$ since $`\log|\mathcal A|\le\exp(2h)=o(\log P)`$. Their reciprocal sum is $`h+o(1)`$.

## 3. Inherited agreements

On each retained pair of choices, all primes of $`\mathcal A`$ dividing the input common displacement for $`i`$ divide $`S`$ and still divide the three displacements of the corresponding output triangle. In fact these displacements are each scaled by $`U'/U_i`$ by the determinant identities, a unit at these primes. The same holds for $`j`$. Thus at least

```math
h-6h^{9/10}
```

primes are common to both output triangles by (3), since $`\omega_{\mathcal A}(S)\le h+2h^{9/10}`$.

Except for the last negligible event of [Windows §3](windows.md#3-consequences-for-the-output), the extensions at each such prime both have level at least the smaller anchor level $`e`$. Otherwise agreement with the lower extension forces divisibility of both labels and both numerators at the two anchors. Agreement of both extensions with the anchor at level $`e`$ therefore gives agreement with one another. This follows by expansion at the least level as in [the content identity](../common-factors/README.md#1-the-estimates).

Consequently off that event

```math
V_{s'}\ge h-6h^{9/10}+D^+.
```

The excluded event contributes $`o(M)`$ to (21) since $`D^+\le V_{s'}`$. By (18), on $`V_{s'}\ge 3h/2`$ the integral of $`D^+`$ is also $`o(M)`$. On the rest the integral is at most $`(h/2+6h^{9/10})M`$, contradicting (21). This proves Theorem 1.
