# THM_DENSE_CONDUCTOR

AI-assisted proof for independent review.

[Card THM_DENSE_CONDUCTOR](../claims.jsonl) · [OBJ_DENSE_CONDUCTOR](../objects.yaml) · [All-modulus norm](THM_DET_DELTA.md)

1. **[OBJ_DENSE_CONDUCTOR]** Fix $`\delta,C>0`$. Let $`T\le N^C`$ nonparallel primitive integer pairs lie in a centered ellipse of area $`V\le N^C`$. Require $`1\le R<Q\le T N^{-\delta}`$ and $`R\ge V N^\delta/T`$. Use counting measure on projective classes $`\mathcal P_q`$, $`\nu_q=q\prod_{p\mid q}(1+1/p)`$. Write $`S_q`$ for the cell counts, $`P_q`$ for projection as in [Step 1](THM_DET_DELTA.md), and use arbitrary weights $`0\le w_{q,c}\le1`$ after seeing all samples. This includes averaging any pair score within each cell.

2. **[1, CRT]** For $`d\mid q`$ conditional averaging gives $`(\nu_d/\nu_q)S_d`$ lifted to $`q`$. Hence

```math
S_q=\sum_{d\mid q} (\nu_d/\nu_q) P_d S_d,\quad
\|S_{q,>R}\|_2^2=\sum_{d\mid q,\ d>R}(\nu_d/\nu_q)\|P_d S_d\|_2^2.
```

The sum is orthogonal since any two terms differ in a local prime exponent and the term with larger exponent has zero fiber sum there.


3. **[2, THM_DET_DELTA]** For $`q\sim Q`$ the sum of $`\nu_d/\nu_q\le d/q`$ over multiples of $`d`$ is bounded. Thus

```math
\sum_{q\sim Q}\|S_{q,>R}\|_2^2\le N^{o(1)}(Q+V/R)T\le T^2 N^{-\delta+o(1)}
```

by applying the all-modulus norm on dyadic shells to the all-ones vector. Also $`\sum_{q\sim Q}\|S_q\|_2^2\le T^2 N^{o(1)}`$ by the divisor bound on nonzero determinants and diagonal $`O(QT)`$. Cauchy–Schwarz changes $`\sum_{q,c} w_{q,c} S_q(c)^2`$ by at most $`T^2 N^{-\delta/2+o(1)}`$ upon replacing either or both factors by $`S_q-S_{q,>R}`$.

4. **[2,3]** If the score on cells $`S_q(c)\ge T N^\delta/q`$ is $`\ge T^2 N^{-o(1)}`$, the same lower order survives deleting $`|S_{q,>R}(c)|>S_q(c)/2`$. Every remaining pair there has some $`r\mid q`$, $`r\le R`$, with

```math
S_r(c\bmod r)\ge N^{-o(1)}(q/r)S_q(c)\ge T N^{\delta-o(1)}/r.
```

Indeed expand $`P_d`$ by Möbius inversion in Step 2. There are $`N^{o(1)}`$ terms with coefficients at $`S_r`$ of size $`\nu_r/\nu_q\le r/q`$. The diagonal costs $`O(QT)`$ and distinct pairs occur only $`N^{o(1)}`$ times, so $`\ge T^2 N^{-o(1)}`$ distinct pairs have this witness.


5. **[4, [intermediate triangles](../../archive/legacy/tagged-grid/README.md#2-scores-on-triples)]** At any angle $`t`$, take distinct rational centers $`n/v`$ with $`v\le Nh`$ and $`|vt-n|\le1/W`$. Their primitive representatives lie in a centered ellipse of area $`O(Nh/W)`$ by the shear $`(v,n)\mapsto(v,n-vt)`$. If there are $`T=NA/W`$ centers and all scales are polynomial, then the witness in Step 4 costs at most $`R\asymp N^\delta h/A`$ whenever $`R<Q\le TN^{-\delta}`$ and $`R\ge1`$. On each pair with coordinates prime to $`q`$ in the first position, the congruence of directions is exactly existence of the same digit $`j\bmod q`$ with $`n+jv\equiv0\bmod q`$ on the primitive representatives. Hence high-multiplicity pair lifts, even with adaptive restrictions on third hits, localize to smaller divisors. This leaves the low-conductor obstruction open.
