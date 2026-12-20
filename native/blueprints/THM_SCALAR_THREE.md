# [THM_SCALAR_THREE](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [statement]. Suppose $`V_N\subset[1,3N]`$, $`|V_N|\le N+o(N)`$ and $`p_N(V_N)=o(1)`$. Suppose along a subsequence the weak density on $`\mathbb R_{>0}\times\widehat{\mathbb Z}`$ is $`f(x)`$ independent of residue. It is impossible that $`f=1`$ almost everywhere on any two-sided neighborhood of 2. In particular the Case 1 near-unit saturation alternative is impossible for this limit. Indeed any fixed near-unit threshold has positive profinite measure by forcing unit residues up to a large prime and then using $`\sum_{p>P}p^{-2}\to0`$. The same estimate on integer samples follows by counting multiples. Near 2 only the first multiple fits inside 3. A scalar density must then be one there by first testing those finite cylinders and then letting the tail disappear.

Step 2 [uses THM_ALL_RAYS Steps 8–9]. Extend $`f`$ by zero above 3. For $`0<x<1`$, write $`u_j=f(jx)`$, $`1\le j\le 3/x`$. For any fixed rational $`\beta\in[0,1/2]`$, use the indices satisfying $`|j\beta-n|<x`$ for some integer $`n`$, grouped by $`n/j`$. Use $`\beta=0`$ alone when $`x>1/2`$, so that $`n`$ is always unique. For almost every $`x`$,

```math
\text{some group }G\text{ satisfies }\sum_{j\in G}u_j\ge1
  \qquad\text{or}\qquad \sum_{j\text{ used}}u_j\ge2. \tag{1}
```

Take the basis $`(x,\beta/x),(\epsilon,(1+\epsilon\beta/x)/x)`$, using the frame in THM_ALL_RAYS with denominator $`x`$, input $`\epsilon`$ and shear $`\beta/x`$. As $`\epsilon\to0`$, no nonzero vertical row qualifies. Off a null set the finite list stabilizes at the rows $`(j,-n)`$ above. In the original test each ray activation is bounded by the sum of its individual row marginals $`f(|jx-n\epsilon|)`$ by scalarity. Indeed any fixed nonzero integral form pushes profinite Haar to a measure absolutely continuous with respect to Haar. Take good $`\epsilon\downarrow0`$ by Fubini and a subsequence giving a.e. convergence for every $`j,n`$ by translation continuity in $`L^1`$. The alternatives are closed. For the countably many $`\beta`$ they hold simultaneously.

Step 3 [uses 2]. Put $`m=120`$, $`z_i=m\int_{i/m}^{(i+1)/m} f`$, $`0\le i<3m`$, and put later $`z_i=0`$. For $`20\le i<120`$, set $`b=(i+1)/m`$ and $`J=\lfloor(3m-1)/i\rfloor`$. On this cell enlarge the lists in (1) to $`j\le J`$ and $`|j\beta-n|<b`$ while keeping $`u_j=f(jx)`$. This preserves (1). Use the phases in scalar_phases, namely 0 and $`1/2`$ and all $`(n\pm b)/j`$ in that range when $`b\le1/2`$, only 0 otherwise. A pointwise lower bound $`B`$ for $`\sum w_j u_j`$ with nonnegative weights now gives

```math
\sum_{j=1}^J \frac{w_j}j\sum_{v=ij}^{ij+j-1} z_v\ge B. \tag{2}
```

The branch decisions in (1) are made before integration.

Step 4 [uses THM_ALL_RAYS, THM_MIDPOINT_RETURN]. Under the forbidden saturation, use these additional rows in SCALAR_DUAL.

- S gives $`z_i=1`$ on $`210\le i<240`$. P uses $`180\le i<j\le240`$ with even difference and gives $`\sum_{v=i}^{j-1}z_v+\sum_{v=0}^{(j-i)/2-1}z_v\ge(j-i)/2`$ by the midpoint theorem.
- Q uses $`\sum_{k=1}^3 f(kx)\ge1`$ for $`0<x<1/3`$. Use shear zero, input $`x`$, denominator $`3+3x<q<4`$. Only those three rows fit.
- L uses $`q=(i+t)/m,\ h=(j+st)/m`$ with $`0<t<1,\ 1<q<2,\ 0<h<q,\ s=\pm4`$. Use the shear-zero necessary bound

```math
f(q)+f(2q)+\sum_{k=-3}^3 f(|h+kq|)\ge1.
```

Indeed these include every possible row. The bound holds for almost every $`(q,h)`$. Translate the line by a small constant in $`h`$, use good translates by Fubini and pass to the stated line by $`L^1`$ continuity since $`s+k\ne0`$ throughout. Each Q or L row integrates over a whole parameter cell. A term with image endpoints $`a/m,b/m`$ on one side of zero costs exactly $`\sum_{\min(|a|,|b|)\le v<\max(|a|,|b|)} z_v/|b-a|`$.

Step 5 [exact dual, oracle.py]. Lines D in SCALAR_DUAL specify $`i`$, a stopping hint and $`w_1,\ldots,w_J`$ in (2). Start with the valid rows $`\sum_{j\text{ used}}u_j\ge1`$ for each phase. At any node with rows $`(S,d)`$ representing $`\sum_{j\in S}u_j\ge d`$, scalar_packing supplies integer multipliers $`a_{S,d}\ge0`$ and scale $`D>0`$, explicitly checking $`\sum_{S\ni j,d}a_{S,d}\le D w_j`$. Hence $`B=\sum a_{S,d}d/D`$ is valid there. The tableau only searches for multipliers. To split at a phase, add one group row with demand one in each child and a total row with demand two in a further child. With at most two groups the latter child is redundant. Take the minimum of child bounds, using (1). This certifies (2) regardless of the splitting heuristic.

Step 6 [uses 3–5]. The last integer of each S,P,Q,L line multiplies that inequality. Add them and all certified D lines, obtaining $`\sum c_i z_i\ge A`$. The exact check scalar_three gives 30 S, 8 P, 126 L, 15 Q, 50 D, 1,570 phase partitions and 5,340 nodes through depth nine. With $`T=10000`$ it gives $`A=31366185/26`$ and $`\sum(c_i-T)_+=40604787/680680`$. Since $`0\le z_i\le1`$,

```math
\int f\ \ge\ \frac{A-\sum(c_i-T)_+}{mT}
  =\frac{273708706171}{272272000000}>1.
```

This contradicts the mass bound. Residue dependence is essential to the remaining open case, since Step 2 matches the same $`u_j`$ across phases.
