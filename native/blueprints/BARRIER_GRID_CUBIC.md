# BARRIER_GRID_CUBIC

AI-assisted proof for independent review.

[Claims](../claims.jsonl) · [OBJ_PRIME_LIFT_CUBIC](../objects.yaml)

1. **[OBJ_PRIME_LIFT_CUBIC]** Write $`f_b=|I_b|`$. For $`r\ge2`$,

```math
\int_{\mathbb T}\binom{F(z)}r\,dz
  =\frac2X\sum_{b=1}^{q-1}
\sum_{\substack{U\subset I_b\\ |U|=r}}\frac1{\max U}.
```

Indeed $`p z=a_p/q+O(1/X)`$ with integral $`a_p\bmod q`$ in $`S`$, the implied constant one. Any two successes give $`|p'a_p-p a_{p'}|\le4Mq/X<1`$, so $`a_p=p b`$ for a common integer $`b`$ by coprimality. The common interval is exactly the indicated one about $`b/q`$, with distinct residues giving disjoint intervals.

2. **[1]** With $`H=\int F^3`$, combining the arcs of radius $`1/(2MX)`$ and $`F^3=F+6\binom F2+6\binom F3`$ gives

```math
\max\left(J|E|,\frac{\sum_b f_b^3}{XM}\right)\le H
  \le J|E|+\frac{2\sum_b f_b^3}{XM}.
```

Set $`\lambda=J K/(q-1)`$. By convexity $`\sum_b f_b^3\ge(q-1)\lambda^3`$. A uniform $`K`$-subset gives expectation at most $`(q-1)(\lambda^3+3\lambda^2+\lambda)`$ by counting ordered distinct successes of sizes one through three, each fixed size-$`j`$ list having probability at most $`(K/(q-1))^j`$. Since $`|E|=2K/X`$, this proves the minimum with absolute comparison constants.

3. **[1]** One has

```math
K/(K+q)\le A_X\le\max(K/q,2q/X).
```

Use $`(q,1)`$ below. Above, a denominator divisible by $`q`$ already costs $`q`$. Otherwise $`a b\bmod q`$ are distinct nonzero residues as $`b`$ runs over $`S`$, so at most $`2qaU/X`$ representatives are covered by $`(a,U)`$.

4. **[2,3, THM_DENSE_CONDUCTOR Step 5]** Thus with $`K\asymp M^3`$, $`J=M^{1+o(1)}`$, $`q=M^{3+\eta+o(1)}`$, $`0<\eta<1/2`$, the ratio for every mask exceeds $`M^{1-2\eta-o(1)}`$ despite $`A_X`$ saving a power. At and above $`1/2`$ there are masks with ratio $`M^{o(1)}`$. This obstructs removing high-multiplicity directions from dense triangle samples by the unweighted inequality $`\int F^3\lesssim M|E|`$ using only assignment sparseness. Indeed on a level of $`F`$ of height $`L`$ and measure $`\gtrsim M |E|/(C^2 L)`$ that inequality would give $`L\lesssim C`$. This barrier concerns angular sets alone.

## 5. The contact test

5. **[THM_GRID_CONTACT_TEST hypotheses]** Remove multiples of $`q`$ at cost $`\le Nh/q\le N/(16M)`$. Keep $`V'`$ and define

```math
G(a)=h^{-2}\sum_{v\in V'}\left|\sum_{i=1}^h e(i a v/q)\right|^2,\qquad
C(r)=\#\{(v,m)\in V'\times[1,h-1]: m v=r\bmod q\}.
```

Each hit contributes at least $`4/\pi^2>1/4`$ by the geometric sum. Hence $`G(a)-|V'|/h\ge N/(8M)`$ on the designated residues. The two nonconstant halves have coefficients majorized by $`C(r)/h`$ and $`C(-r)/h`$. Additive Parseval gives the upper count $`256 M^2 q\|C\|_2^2/(N^2 h^2)`$ in counting norms.

6. **[5]** In the multiplicative group mod $`q`$ let $`V_q`$ count $`V'`$ by residues and $`I`$ indicate $`[1,h-1]`$. Thus $`C=V_q*I`$. By Parseval with character averages and Hölder,

```math
\|C\|_2^{2k}\le N^2\|V_q\|_2^{2k-2}\|I^{*k}\|_2^2,\quad
\|V_q\|_2^2\le N(1+Nh/q).
```

For $`k>1`$ use exponents $`k/(k-1),k`$ and $`|\widehat V_q|\le N`$. For $`k=1`$ use that supremum directly. The number of $`k`$-fold products in one residue, with multiplicity, is $`\le q^{o(1)}(1+h^k/q)`$ by the divisor bound. Thus $`\|I^{*k}\|_2^2\le q^{o(1)} h^k(1+h^k/q)`$. Substitute in Step 5 for the stated bound. No arithmetic structure of $`V`$ beyond its height was used.

7. **[4–6]** For example let $`h\le N^{1/2-\epsilon}`$, $`M`$ grow by a fixed power, $`M^3/h^2\ge N^\epsilon`$, $`h\ge16M`$ and $`q=M^{3+\eta+o(1)}\le Nh`$ with $`0<\eta\le1/2`$. Then $`q\gg hM`$ by a power and $`k=3`$ suffices since $`h^2+q/h`$ is power-small relative to $`M^3`$. This rules out a single prime-grid mask at the critical population for these true hit sets. Sums over many grids and unassigned angles remain open.
