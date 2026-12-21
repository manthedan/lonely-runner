# A second rational solution

[Main results and proof index](README.md)

We prove [Theorem 1](README.md#1-statement) on further subsequences of any given sequence. This suffices by taking a diagonal choice, or by contradiction with a fixed positive tolerance on the exponent losses. Call $`N^{3-o(1)}`$ edges a family of full exponent and say that a quantity is subpower if it is at most $`N^{o(1)}`$ in absolute value. Write $`[v]=\lim\log_N |v|`$ for any uniform limiting exponent, using dyadic restrictions and passage to subsequences. Use the same convention along the ultrafilter in the projective argument below.

## 1. Normalization

We use the following elementary fact repeatedly. If an integer attached to each edge divides polynomially bounded nonzero integers attached to two endpoint labels, we may fix its positive absolute value on a family of full exponent. Indeed count the labels divisible in this sense by each $`d>0`$, with the two modes counted separately, obtaining counts $`n_d`$ with $`\sum n_d\le N^{1+o(1)}`$ by the divisor bound. Edges assigned values $`d`$ with $`n_d<N^{1-\sigma}`$ number at most

```math
\sum_{d:n_d<N^{1-\sigma}} N n_d^2\le N^{3-\sigma+o(1)}.
```

Take $`\sigma\downarrow0`$ sufficiently slowly, so the deletion is negligible and only subpower many values remain. We call this the common divisor selection.

Apply it to $`G`$ in (1) of the statement. Fix $`G`$, divide all speeds by $`G`$, and denote the divided speeds by $`x_0,y_0,z_0`$. Next fix

```math
d_x=\gcd(y_0,z_0),\qquad d_y=\gcd(x_0,z_0),\qquad d_z=\gcd(x_0,y_0).
```

These are pairwise coprime and $`d_x\mid A`$, $`d_y\mid B`$, $`d_z\mid C`$ by the equation. Put

```math
\begin{aligned}
  X&=x_0/(d_y d_z),&Y&=y_0/(d_x d_z),&Z&=z_0/(d_x d_y),\\
  A_0&=A/d_x,&B_0&=B/d_y,&C_0'&=C/d_z.
\end{aligned}
```

Thus $`A_0 X+B_0Y+C_0' Z=0`$. The speeds $`X,Y,Z`$ are pairwise coprime on edges and the coefficient vector is still primitive. Labels remain distinct within each mode. No coprimality between individual coefficients is asserted.

Take exponents

```math
[A_0]=\alpha,\quad [B_0]=\beta,\quad [C_0']=\gamma,\qquad
[X]=\chi,\quad [Y]=\psi,\quad [Z]=\zeta.
```

All three coefficient exponents are at most one, and all three speed exponents are at least one by distinctness and the full edge exponent. We have

```math
L=\max(\chi+\alpha,\psi+\beta,\zeta+\gamma)
\ \ge\ \alpha+\beta+\gamma+\epsilon. \tag{3}
```

Indeed, before dividing by the pair factors this follows by using the largest speed and the bounds on the other two coefficients. The divisions subtract the same exponent $`[d_x d_y d_z]`$ on both sides.

## 2. The input from the dense quadratic theorem

We describe precisely the earlier argument we use. Let $`E`$ be the field of rational sequences of polynomial height modulo a nonprincipal ultrafilter, and $`K`$ its subfield of subpower height, as in [the projective construction](../cube-charts/README.md#3-from-a-projective-representation-to-a-sample). Height of a rational means the maximum of the absolute numerator and denominator in lowest terms. We have the following outputs on a further family of full exponent.

* There are three geometrically integral varieties, one for each mode, carrying the labels with their speed functions $`X,Y,Z`$. There are rational functions $`G_1,G_2,G_3`$ on the product, regular and nonzero on suitable opens in the sense of [the modular sample](../cube-charts/sample.md), satisfying

```math
XG_1+YG_2+ZG_3=0.
```

On edges their evaluations are proportional to $`(A_0,B_0,C_0')`$. Proper closed exceptional loci on one mode or on the product can be discarded at a power saving.
* The [modular sample](../cube-charts/sample.md#3-rectangles-and-cancellation) supplies Zariski dense sets on the modes augmented by scalars $`a,b,c`$. Their alternating cube ratios of $`F=aG_1+bG_2+cG_3`$ belong to $`K`$. At sampled triples the scalars are positive integers of subpower size. The speeds come from the respective lists with subpower pair gcds, $`F\ne0`$, and there is an integral vector $`U`$ of size $`N^{1+o(1)}`$ orthogonal to the speed vector and with $`U\cdot(a,b,c)\ne0`$.

For the hypotheses, use [the unequal-exponent calculation](../one-multiplier/charts.md#1-the-rectangle-determinant). It proves vanishing of the required determinants in all permutations using (3), the speed gcds, polynomial heights, full exponent and nonzero coefficients. The [chart construction](../cube-charts/chart.md#4-applying-the-observation-to-all-pairs) then gives bounded multilinear rank projective coordinates. Use [the pair factorization](../cube-charts/pair.md), [comparison of heights](../cube-charts/metric.md) and [sample](../cube-charts/sample.md) as in [the unequal-exponent proof](../one-multiplier/charts.md#2-the-final-argument). These steps use primitivity for the whole vector in the tensor identity and apply the gcd test to the speeds. There is no application of an opposite multiplier bound or of a pairwise gcd bound on coefficients here.

In particular $`\theta=\max(\alpha,\beta,\gamma)`$ must be one. For $`\theta<1`$ the sample contradiction in the cited proof applies directly. The integer $`a A'+b B'+c C''`$ there is nonzero and divisible by a prime of size $`N^{1-\sigma+o(1)}`$, yet has size at most $`N^{\theta+3\tau+\sigma+o(1)}`$ with $`\tau,\sigma>0`$ chosen sufficiently small. Therefore $`\max(\chi,\psi,\zeta)>1`$ by (3). Otherwise all speed exponents are one and at least two coefficient exponents must equal one by the equation, contradicting (3).

Suppose now that the only rational functions $`r_1,r_2,r_3`$ on the individual modes satisfying

```math
XG_1 r_1+YG_2 r_2+ZG_3 r_3=0 \tag{4}
```

are a common constant. The [descent proposition](../cube-charts/descent.md#1-statement) applies and gives the subpower cross ratios on suitable opens. As in [the final contradiction](../cube-charts/README.md#4-the-contradiction), take a sampled triple with distinct parameters $`a/X,b/Y,c/Z`$. By [the affine ratio calculation](../cube-charts/fraction.md#1-from-a-projective-chart-to-an-affine-one) there is an integral relation of subpower height on these speeds annihilating $`(a,b,c)`$ too. Its cross product with $`U`$ is nonzero of size at most $`N^{1+o(1)}`$, impossible since the largest sampled speed has exponent greater than one and the triple gcd is subpower.

Thus there is a solution of (4) other than a common constant. This is where we take a different conclusion from the earlier argument, which had a multiplicity hypothesis to exclude such a solution.

## 3. Directions in each mode

No two of the $`r_i`$ in the new solution agree identically, since by separation of variables they would both be constant and then (4) would force the same value for the third one. Remove poles and edges with any equal pair of values. These have power-saving count by [nonconcentration](../cube-charts/rigidity.md). We thus have rational numbers

```math
X'=X r_1,\qquad Y'=Y r_2,\qquad Z'=Z r_3
```

of polynomial height depending separately on the three labels. They obey

```math
A_0 X'+B_0 Y'+C_0' Z'=0
```

on the retained edges.

Pairwise distinctness at each edge is all that is needed. A ratio can be constant within an individual mode.
