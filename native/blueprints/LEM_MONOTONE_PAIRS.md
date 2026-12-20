# [LEM_MONOTONE_PAIRS](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [setup]. Let $`I,J`$ be bounded intervals and $`\alpha:I\to[0,1],\ \beta:J\to[0,1]`$ measurable with positive integrals $`a,b`$. Let $`f_j`$ be nonnegative measurable functions, and $`u_j,v_j>0`$ for finitely many indices. Suppose

```math
\sum_j f_j(u_j x+v_j z)\ge\max(\alpha(x),\beta(z))
```

for a.e. $`(x,z)\in I\times J`$ with $`\alpha(x)\beta(z)>0`$. Then

```math
1\ \le\ \sum_j\frac1{u_j a+v_j b}\int_{u_j I+v_j J} f_j. \tag{1}
```

Step 2 [uses 1]. Use increasing quantiles $`X(t),Z(t)`$ of $`\alpha/a,\beta/b`$. For a.e. $`t\in(0,1)`$ one has positive density at both images and $`X'=a/\alpha(X), Z'=b/\beta(Z)`$ by differentiating their absolutely continuous distribution functions at typical image points and inverting. Use $`x=X(t),z=Z(t+\epsilon)`$ for $`0<t<1-\epsilon`$. By product absolute continuity and Fubini the hypothesis holds a.e. in $`t`$ for a.e. $`\epsilon\in(0,1)`$. For $`h_j(t)=u_j X(t)+v_j Z(t+\epsilon)`$ one has $`h_j'\max(\alpha(x),\beta(z))\ge u_j a+v_j b`$. Divide the hypothesis by that maximum and integrate. Since $`h_j`$ increases, $`\int f_j(h_j)h'_j\le\int_{u_j I+v_j J} f_j`$ by first testing intervals. Thus the right side of (1) is at least $`1-\epsilon`$. Let $`\epsilon\downarrow0`$ through good values.

Step 3 [uses 1–2, THM_ALL_RAYS Steps 8–9]. For almost covers at fixed height, fix $`I,J\subset(0,\infty)`$ with $`1<x+z<2`$ throughout. At almost every primitive profinite pair $`(r,s)`$ apply (1) with $`\alpha(x)=1-f(x,r),\ \beta(z)=1-f(z,s)`$. Use all positive forms $`(u,v)=(l,l),(l+1,l),(l,l+1)`$, $`l\ge1`$, reaching the height cutoff, with $`f_j(t)=f(t,ur+vs)`$. Indeed the unshifted test at denominator $`x+z`$ requires a hit at $`x,z`$ or one of those forms. At each base the bits of any two nonparallel forms have independent pair laws. This follows by changing to those two forms as coordinates, decomposing the image sublattice into finitely many residue classes as in THM_ALL_RAYS Step 3. Condition on missing $`x`$ to obtain the lower bound $`\beta(z)`$ by union bound. Exchange the two inputs to obtain $`\alpha(x)`$. All terms $`(l,l)`$, including $`(2,2)`$ when eligible, must be retained.

Step 4 [finite checks]. The oracle quantile_transport checks 5,400 branch inequalities on positive fractional inputs and 1,536 slope comparisons.
