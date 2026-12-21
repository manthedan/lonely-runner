# THM_ADELIC_FRONTIER

[THM_ADELIC_FRONTIER](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_KEFF].** For $`0<\lambda\le1`$ let

```math
B_\lambda(V,N)=\frac{\lambda|V|+(1-\lambda)k_{\mathrm{eff}}(V)}N,\qquad
c_\lambda=\inf\liminf B_\lambda(V_N,N),
```

over $`N\to\infty`$, $`|V_N|\le N`$, $`p_N(V_N)\to0`$, allowing subsequences of integers. Assume $`c_\lambda\le0.752`$. This includes every $`0<\lambda\le1/3`$ unconditionally, by $`V_N=[N]`$ and $`k_{\mathrm{eff}}([N])=\sum_{j\le N}\varphi(j)/j\sim6N/\pi^2`$ by Möbius inversion. Minimizing sequences with $`B_\lambda\to c_\lambda`$ exist by diagonalization. The full list covers by the $`N+1`$ point pigeonhole argument.
2. **Step 2 [uses THM_ADELIC_ATLAS, INPUT_GRID_BESSEL].** Every such minimizing sequence has, after extraction, a single tight chart containing all but $`o(N)`$ labels. Indeed $`k_{\mathrm{eff}}/N\le B_\lambda`$, so for each $`\epsilon>0`$ some fixed $`L`$ suffices to get $`p_N(V_N\cap h_N[LN])\le\epsilon`$ eventually with integer steps $`h_N`$. Otherwise diagonalize a slowly diverging length factor contradicting [Grid Bessel §1](../../archive/legacy/grid-bessel/README.md#1-result). In the atlas, pass further so the ratios to $`h_N`$ of all chart steps are fixed or separated. At most one is fixed. The remainder and each separated chart meet $`h_N[LN]`$ in $`o(N)`$ labels by Atlas Step 2, and class tails cost arbitrarily little. Thus for $`\epsilon<1/2`$ one chart has miss at most $`\epsilon`$ and mass at least $`1/4`$. Only finitely many such charts exist, so one has zero miss. Its label list $`U`$ is itself an almost cover. Since each center contributes to $`k_{\mathrm{eff}}`$ the largest reciprocal speed there,

```math
B_\lambda(V_N,N)-B_\lambda(U,N)\ \ge\ \lambda |V_N\setminus U|/N.
```

By minimality $`|V_N\setminus U|=o(N)`$.
3. **Step 3 [uses 2].** Call $`g`$ an anchor for fixed $`C,\xi>0`$ if $`|V\cap g[CN]|\ge\xi N`$. For some fixed $`C`$ all minimizing sequences admit anchors with $`\xi=1/3`$ eventually. Otherwise diagonalize minimizing examples with no such anchor for diverging $`C`$. The tight chart in Step 2 has mass at least $`1/2`$ by the union bound, and any compact aperture fits a fixed-length grid by Atlas Step 2, contradiction. For any fixed $`C,\xi`$, any chosen anchors yield tight charts after extraction since their step ratios to the chart of Step 2 must become fixed. All limiting profiles so obtained have zero miss.
4. **Step 4 [uses 3].** These limiting anchored profiles are uniformly tight as a family at fixed $`C,\xi`$. If a positive mass escapes the apertures $`[1/j,j]\times(j!)^{-1}K`$ along a sequence of such profiles, choose one finite approximant for each $`j`$. Preserve that much escape up to $`o(1)`$ by convergence of total mass and zero boundary mass, with anchors retained, $`N\to\infty`$, $`B_\lambda\to c_\lambda`$ and $`p_N\to0`$. This contradicts Step 3 along the diagonal.
5. **Step 5 [uses 4, THM_ADELIC_TANGENT].** Fix $`A,\eta,C,\xi>0`$. For each sufficiently small fixed $`X>0`$ there are $`\delta_X>0,N_X`$ such that

```math
\left.
\begin{gathered}
|V|\le N,\quad N\ge N_X,\quad p_N(V)\le\delta_X,\quad B_\lambda(V,N)\le c_\lambda+\delta_X,\\
|V\cap g[CN]|\ge\xi N
\end{gathered}
\right\}
  \quad\Longrightarrow\quad
|V\cap bg[XN/b]|\ \ge\ \frac{X^{1+\eta}N}b
  \qquad(1\le b\le X^{-A},\ b\in\mathbb N).
```

Apply Tangent with $`\eta/2`$ uniformly to the family in Step 4. Failure of the finite conclusion at any such fixed $`X<1`$ gives a minimizing sequence with one fixed witness $`b`$ after extraction. The normalized count converges to the integral of the anchored profile on $`(0,X]\times bK`$ by tightness and zero boundary mass, contradicting the strict gap between exponents. No estimate uniform in $`N`$ for shrinking $`X=X_N`$ is asserted.
