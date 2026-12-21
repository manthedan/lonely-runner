# A reduction to sparse lists of integers with divisibility covers

[Statements and proof index](README.md)

Take a prime $`N^2/5\le p\le N^2/4`$, $`K=\lfloor p/N\rfloor`$ and nonzero residues $`A\subset\mathbb F_p`$ with $`|A|\le N`$. Assume

```math
E_+(A)=o(N^3),\qquad E_\times(A)\le N^{2+o(1)},\qquad
|\pm[1,K]/A|=(1-o(1))p.
```

The energies count ordered additive and multiplicative quadruples, respectively. Replacing $`A`$ by $`B=A\cup(-A)`$ preserves both bounds by first majorizing the indicator by the sum of the two indicators and then using the Fourier $`L^4`$ triangle inequality on the respective groups. Write $`\lambda_N=|B|/N`$. By the last assumption, $`1-o(1)\le\lambda_N\le2`$.

## 1. Exact cells

Work modulo signs and choose one representative in each class of $`B`$. Use the orientation $`x=a/r`$. Among representations with $`a\in B`$ and $`1\le r\le K`$ choose the least $`r`$. It determines $`a`$ uniquely modulo signs. Put

```math
D_a=\{v:\exists u,\ 1\le u<v\le K,\ (u,v)=1,\ au/v\in B\},
  \qquad R_a=[1,K]\setminus\bigcup_{v\in D_a}v\mathbb Z.
```

The cells are exactly $`a/R_a`$. Indeed a representation with smaller $`r'`$ exists precisely if $`r'/r=u/v`$ of the indicated kind is available. Consequently these sets are disjoint, with $`R_a`$ divisor-closed and mean density at least $`1/2-o(1)`$. Their union is the inverse of the quotient set in the hypothesis, modulo signs.

## 2. Simultaneous divisibility

Fix $`0<\sigma<1`$, $`T=\lfloor N^\sigma\rfloor`$. For uniform $`y\in\mathbb F_p^\times`$ take the integer set

```math
U=U_y=yB\cap[1,TK]
```

using positive representatives. Then in probability

```math
|U|=(\lambda_N+o(1))T,\qquad E_+(U)=o(T^3).
```

It lies in an interval of length $`T^{1+1/\sigma+o(1)}`$. For the energy assertion use [local sparsity](local.md) when $`\sigma\le1/2`$. For **any** prescribed probability measure on $`1\le d\le T`$ we have, again in probability over $`y`$,

```math
\Pr_d\{U\cap d[1,K]=\varnothing\}=o(1). \tag{1}
```

Indeed the event on the left for each fixed $`d`$ is a missed residue at $`y/d`$. This proves (1) by averaging. We can take finitely many such laws simultaneously, or a countable family with pointwise convergence for each law by weighting their mixture by positive summable weights.

There is a uniform version of the first two assertions. Put

```math
U(d,h)=\{r:1\le r\le hK,\quad dr\in U\}
  \qquad(1\le dh\le T).
```

For any fixed $`\epsilon>0`$ and any prescribed laws of $`d,h`$ with $`h\ge N^\epsilon`$,

```math
\mathbb E_{y,d,h} \left||U(d,h)|/h-\lambda_N\right|^2
  \le N^{-\epsilon+o(1)}. \tag{2}
```

If $`h\ge N^{1/2+\epsilon}`$ we also have

```math
\mathbb E_{y,d,h} E_+(U(d,h))/h^3
  \ll E_+(A)/N^3+N^{-2\epsilon+o(1)}. \tag{3}
```

The count estimates in (2) apply to any arithmetic progression of length $`\lfloor hK\rfloor`$ in $`\mathbb F_p`$, omitting zero. For prescribed sublists the count and energy estimates use the corresponding mass and energies.

## 3. Dilation moments

For $`C\subset\mathbb F_p^\times`$ put $`r_C(a)=|C\cap aC|`$. For an interval $`I`$ of length $`L\gtrsim\sqrt p`$ omitting zero and allowing wraparound we have

```math
\sum_{a\ne0}\big|r_I(a)-|I|^2/(p-1)\big|^2\ll L^2\log p.
```

In fact let $`s(a)`$ be the shortest nonzero Euclidean length of an integer pair $`u,v`$ with $`u\equiv av\bmod p`$. Then $`s(a)\ll\sqrt p`$ by the pigeonhole principle, and the number of $`a`$ with $`s(a)\le s`$ is $`O(s^2)`$ for $`s<p`$, since a shortest vector determines $`a`$. The discrepancy at $`a`$ is $`O(1+L/s(a))`$ by counting along parallel translates of a shortest vector of this determinant $`p`$ lattice in an interval square. Indeed the line spacing is $`p/s(a)\gg s(a)`$. On each line the count differs by $`O(1)`$ from chord length divided by $`s(a)`$. The chord length has variation $`O(L)`$, giving error $`O(L/s(a))`$ when comparing its sum to its integral over the perpendicular coordinate divided by the spacing and $`s(a)`$. This proves the discrepancy bound relative to area divided by $`p`$. Removing zero and replacing the mean cost $`O(1)`$. Now sum on dyadic lengths.

The same holds for any nonzero dilate of an interval. Thus for such $`I`$ of length $`hK`$ the variance of $`|yB\cap I|`$ is at most

```math
\frac{1}{p-1}\sqrt{E_\times(B)}\,O(hK\sqrt{\log p})
  \le h N^{o(1)}
```

by the pair formula and Cauchy–Schwarz on $`r_B`$ and the centered $`r_I`$. This proves (2), since the mean is $`|B||I|/(p-1)`$ and $`K=p/N+O(1)`$.

To prove (3) it suffices to use $`d=1`$ by changing $`y`$. Write $`H=N/h`$. For the first three positions of an additive quadruple majorize $`1_{[1,hK]}(r)`$ by a nonnegative constant times

```math
L^{-2}\bigg|\sum_{j=1}^L e^{2\pi i j r/p}\bigg|^2,
  \qquad L=\lfloor H/10\rfloor.
```

Indeed $`H\ge N^{1-\sigma}`$, and all phases lie in an arc of length at most $`\pi/5`$ on the tested interval. Drop the fourth restriction and average over all $`y`$ including zero, at a bounded cost by nonnegativity. Orthogonality gives

```math
\mathbb E_y E_+(U(1,h))\ll H^{-3}\big(E_+(B)+S\big)
```

with $`S`$ the number of triples $`a,b,c\in B`$ and integers $`u,v,w`$ of magnitude at most $`L`$, not all zero, satisfying $`ua+vb+wc=0\bmod p`$. Here the fourth label was determined by the first three.

Put $`f(z)=\#\{(u,a):0<|u|\le L,\ a\in B,\ ua=z\}`$. Then

```math
\sum_z f(z)^2\ll\sqrt{E_\times(B)E_\times(\pm[1,L])}
  \le L N^{1+o(1)}.
```

We used the ratio formula and the divisor bound, since equality of products from $`\pm[1,L]`$ is integer equality. For three nonzero coefficients, specifying the first pair $`u,a`$ leaves at most $`\sum_z f(z)^2`$ choices by Cauchy–Schwarz. With just two nonzero coefficients we have the same bound times the number of free third labels. Thus $`S\le H^2 N^{2+o(1)}`$, proving (3).

It remains open here whether these conditions suffice to force a missed proportion bounded below.
