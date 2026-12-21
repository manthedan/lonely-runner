# THM_ATLAS_CLOSURE

[THM_ATLAS_CLOSURE](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_ATLAS_CLOSURE].** Write $`K=\widehat{\mathbb Z}`$ of Haar volume one, $`A=\mathbb R\times\mathbb A_f`$, $`A_+=\{x>0\}`$ in $`A`$. Take a compact metric color space with an extra isolated symbol $`\bot`$ for absence. A mask $`f`$ on $`A`$ takes constant colors on finitely many disjoint products of positive bounded rational intervals and compact open rational cosets, is $`\bot`$ elsewhere, and has occupied volume at most one. Use two independent uniform points $`y=(X,J),z=(Z,H)`$ of $`[0,1]\times K`$. Form the weak closure $`\mathcal C`$ of the laws

```math
(y,z,T),\qquad T_{a,b}=f(ay+bz),\qquad (a,b)\in\mathbb Q^2. \tag{1}
```

This is a compact metrizable space in the product weak model. In particular no vertical coordinates or polynomial systems enter (1).

2. **Step 2 [uses 1, THM_ADELIC_ATLAS]. Theorem.** The laws in $`\mathcal C`$ are in natural one-to-one correspondence with *all* ordinary marked chart limits of [Atlas](THM_ADELIC_ATLAS.md) on rationally tight lists with $`|V_N|\le N`$, allowing zero mass. The auxiliary colors are freely assigned, keeping the horizontal adèle separately. Requiring a color to equal the actual unscaled speed modulo every modulus would be extra data outside this assertion. Each law is attainable along all large $`N`$ at heights $`\max V_N\le N T_N`$ for any prescribed $`T_N\to\infty`$. The correspondence identifies joint laws on *every* rational frame column, including marks on columns that cannot enter the gate. It does not specify a joining to a remainder.

3. **Step 3 [uses 1]. Readout.** Weight (1) by

```math
\frac{1_{\{X+Z>1,\ (J,H)=1\}}}{XZ}. \tag{2}
```

Independently given this triple, choose $`(j,k)`$ Haar subject to $`Jk-Hj=1`$ in $`K`$ and $`u`$ uniform in $`[0,1]`$. In the sign convention of [Pairs](THM_ATLAS_PAIRS.md) use real columns $`(X,u/Z),(Z,-(1-u)/X)`$ and finite columns $`(J,j),(H,k)`$ with marks $`T`$. At radius $`r>0`$, take all indices $`(a,b)`$ with $`T_{a,b}\ne\bot`$, $`x=aX+bZ>0`$ and $`aj+bk\in K`$. Retain the intervals

```math
\left(\frac{bZ-rXZ}{x},\frac{bZ+rXZ}{x}\right)\cap [0,1]. \tag{3}
```

Then the chart miss $`p(r)`$ equals the expected uncovered length. Raw mass $`\sigma`$ is half the expected sum of lengths at $`r=1`$ and effective mass $`\kappa`$ half the expected sum of union lengths taken separately on each rational line. Thus zero miss is equivalent to almost sure full-length coverage in (3).

4. **Step 4 [uses 1,3]. Horizontal changes.** The fixed base law makes weak convergence stable against any fixed integrable base weight and bounded measurable base dependence in continuous mark tests, by $`L^1`$ approximation and finite product tests. Formula (2) has mass one since the coprimality probability is $`1/\zeta(2)`$ and $`\int_{X+Z>1}dX\,dZ/(XZ)=\zeta(2)`$. Rational changes of basis carry the entire array by the same substitution as on its two arguments. For any piecewise fixed invertible rational change with transformed points in the original square this assertion passes from masks to limits. Indeed on each piece the transformed base law is absolutely continuous by change of variables. Sum over countably many pieces by probability truncation. This includes pieces defined using all primes.

5. **Step 5 [uses 4].** Hence the weighted law determines (1). Almost surely $`d=\gcd(J,H)`$ is finite, by $`\sum_p p^{-2}<\infty`$ and finite local valuations. Send the base to

```math
y'=y/d,\qquad z'=(z+\ell y)/d,\qquad
\ell=\lfloor(d-Z)/X\rfloor.
```

The new finite pair is primitive and $`1-X/d<(Z+\ell X)/d\le1`$. Its law on every piece is absolutely continuous with respect to (2). Recover $`T_{a,b}`$ at that input from $`T'_{d(a-\ell b),db}`$. This proves the inverse at the level of joint distributions, without requiring a simultaneous realization for different inputs.

6. **Step 6 [uses 3, THM_SOLENOID_WINDOWS]. Farey coordinates.** For an integer step $`G=G_N`$ put $`\theta=Gt`$ with $`t`$ uniform modulo $`N!`$. Use the consecutive Farey fractions $`j_0/q<k_0/q'`$ of order $`N`$ bracketing the fractional part, as in [Windows](THM_SOLENOID_WINDOWS.md) Step 11. Set $`X=q/N,Z=q'/N,J=q,H=q'`$ and $`j=j_0+q\lfloor\theta\rfloor,k=k_0+q'\lfloor\theta\rfloor`$. The first-row law tends to (2) by that step. At every fixed finite level the second row conditional on denominators is uniform on the affine solutions for all large $`N`$, since the period shift ranges over complete residue systems and $`qk_0-q'j_0=1`$. These finite conditional laws depend only on first-row residues. The gap parameter $`u`$ is uniform independently. All rational marks are functions of $`q,q'`$ alone, read at speed $`G(aq+bq')`$. Thus the same vertical sampling holds after every subsequential horizontal marked limit.

7. **Step 7 [uses 6].** The ordered basis is intrinsically determined almost surely in the limiting frame. Integral vectors are characterized by both finite coordinates integral. The two columns bracket slope zero among primitive integral vectors with real horizontal coordinate in $`(0,1]`$. Any strictly intermediate column would be a positive integral combination with first coordinate greater than one. Existence follows from Step 6 by the displayed sampling there and unmarked convergence in Atlas. Boundaries have measure zero. Equivalently the strict inequalities of this section persist locally on a full-measure open set, and uniqueness on that set identifies the basis. Reading its array and assembling the marked frame are therefore inverse operations in law. Here and below a fixed finite residue level or finite list of columns suffices at a time.

8. **Step 8 [uses 4,6,7]. Deterministic masks.** For a fixed mask take $`G`$ clearing every finite denominator of its support. Select precisely the positive integers $`v`$ with $`f(v/(NG),v/G)\ne\bot`$, assigning that color. The count divided by $`N`$ tends to the occupied volume by Atlas Step 1. Every rational index in Step 6 reads the mask exactly, since support implies $`G(aq+bq')\in K\cap\mathbb Q=\mathbb Z`$. Endpoints are null for nonzero rational forms, and the origin always has mark $`\bot`$. Trimming any excess above $`N`$ costs $`o(N)`$ labels, changing each fixed probe with probability $`o(1)`$. In fact on $`X,Z\ge\delta>0`$ there are $`O(N)`$ possible denominator pairs for a prescribed probe value, each of mass $`O_\delta(N^{-2})`$. Then let $`\delta\downarrow0`$. This proves the claimed limit for each mask.

9. **Step 9 [uses 4,8]. Tight realization.** For masks converging in (1), their single-location occupation measures $`1_{\{f\ne\bot\}}\,dy`$ converge against all bounded tests on each

```math
B_D=(0,D]\times (D!)^{-1}K,\quad D\in\mathbb N.
```

Indeed the form $`(D,1/D!)`$ maps the base onto a real range containing $`(0,D]`$ with positive density there and uniformly onto $`(D!)^{-1}K`$ in the finite variable. Thus any bounded test on $`B_D`$ pulls back via the reciprocal density to an integrable base weight. The limits define a density $`0\le f_*\le1`$ of total mass $`\sigma\le1`$. There is no requirement of tightness of the original masks.

10. **Step 10 [uses 5–9].** Truncate each approximating mask to $`B_D`$ with $`D\to\infty`$ sufficiently slowly for the truncated volumes to converge to $`\sigma`$. Each fixed probe with positive real argument is eventually unaffected by the support cut, since the base is bounded and that probe has fixed denominator. Apply Step 8 along a slow diagonal, preserving the size limits on every fixed aperture, total mass and the marked frame law. Each fixed stage has height at most a constant times $`N`$, giving the asserted height control. Total mass and all aperture limits give rational tightness, because bounded $`x`$ and finite denominator bound the reduced numerator by a fixed multiple of $`N`$. This realizes every law in $`\mathcal C`$, and Steps 5 and 7 give injectivity.

11. **Step 11 [uses 6,7, THM_SOLENOID_REALIZATION]. Clearing all probes.** Conversely fix a subsequential marked chart, any finite set of nonzero rational probes, and an integer $`D`$ clearing all their coefficients. Approximate compact colors uniformly by finite colors while keeping absence separate. On the original lists use the auxiliary integral color at $`s>0`$

```math
C_N(s)=\operatorname{mark}_{V_N}(G_N s/D)\quad (s\le CN),
  \qquad C_N(s)=\bot\quad (s>CN),
```

where nonpositive, nonintegral and absent arguments give $`\bot`$. Here $`C`$ is an integer larger than all $`D(|a|+|b|)`$ in our tests. At most $`N`$ positive indices are occupied by injectivity. In Step 6 every probe is now the integral probe $`(Da,Db)`$ in this single coloring, even if $`aj+bk`$ is nonintegral. Horizontal sampling still uses the identical $`q,q'`$ because the period in $`\theta`$ consists of whole unit periods.

12. **Step 12 [uses 11].** Use [Realization](THM_SOLENOID_REALIZATION.md) Step 4 at step one on these bounded integral lists, taking a further subsequence. Only the $`b=1`$ column of its table occurs. For finite colors include the indicator tests of every prescribed joint pattern at multiples of a positive index in [horizontal transport §1](../../archive/legacy/shifted-diagonal/transport.md#1-reading-a-horizontal-index). These bounded tests in the same countable family have the conditional factorization across different primitive lines and consistency under taking multiples proved there. The resulting law is a probability kernel $`P_{x,J,Z_0}`$ on the colored sequence of positive multiples, where $`Z_0`$ is the one-variable coefficient. Its integrated first-symbol occupancy is at most one, supported on $`x\le C`$. In particular the limiting probes on a primitive direction $`v`$ with $`X_v>0`$ read positions $`l`$ of this same sequence at $`(X_v,J_v,R_v z_0)`$ with the notation of Realization. This applies in our section by Step 7.

13. **Step 13 [uses 12, THM_SOLENOID_WINDOWS].** The Boolean approximation of Windows Steps 4–8 applies also to *joint marks*. Cut to $`X,Z\ge\delta`$, losing vanishing probability as $`\delta\downarrow0`$. The finitely many integral probes now have bounded vertical coordinate, so all their positive primitive bases are in a fixed box. Choose $`A`$ above all their multipliers $`l`$. As there, skip bases with $`d(J_v)=\prod_{p\le A}p^{\nu_p(J_v)}>P`$ at cost tending to zero for fixed $`A`$. On $`0<x\le C`$, approximate the kernel of the first $`AP`$ colored symbols by a continuous finite-stage probability vector to integrated total variation $`\eta`$. Use the polynomial seeds and coefficient evaluations of Windows Steps 5–7, with degree at least the number of distinct primitive directions. Their joint limit supplies one independent uniform seed per such line, conditional on the frame and coefficient point.

14. **Step 14 [uses 13].** In detail, the deterministic integral mask at $`(w,I)\in(0,C]\times K`$ uses $`e=d(I)`$, returning $`\bot`$ for $`e>AP`$ and otherwise symbol $`e`$ of the array sampled at $`(w/e,I/e)`$, with coefficients and seed evaluated at $`w/e`$. Along a retained primitive line $`e=l d(J_v)`$, so all probes on it read a common array. In the limit its projected law differs from the desired law by at most $`O_{\delta,C,A}(P\eta)`$ in integrated total variation by Windows Step 8. This uses only the one-column formula on a bounded box, substitution consistency and the Haar lift at $`v/d`$, unchanged for a finite color alphabet. Sum the line errors by conditional independence. For the volume include also the expected raw count on *all* integral columns in $`0<w\le C`$ and vertical radius one. Choose $`A`$ large and use the same cuts as in Windows Steps 4 and 8 for this comparison, enlarging the charts and degree for those retained columns as needed. The additional $`O_C(1/A)`$ error for large multiples and the $`d>P`$ error there vanish in successive limits. Thus the occupied volume is at most $`1+o(1)`$ by the raw mean identity. Take $`\eta`$ sufficiently small after the cutoffs.

15. **Step 15 [uses 13,14].** Approximate this mask in horizontal $`L^1`$ by finite rational boxes, trimming any excess over one. Every fixed nonzero probe has an absolutely continuous horizontal marginal by a rational linear change of variables, even under (2), so the probability of a changed probe tends to zero. Convert the resulting integral mask $`H_0`$ to $`f(x,J)=H_0(Dx,DJ)`$, using absence outside its stated domain. Scalar multiplication on the horizontal adèles has modulus one, and this inversion gives exactly the desired rational probes. Consequently the weighted law of the given chart is a limit of the weighted mask laws. Compactness and Step 4 supply a preimage in $`\mathcal C`$. This proves the correspondence. The finite approximation works separately for each probe list and needs no uniform absolute continuity in the height or level.

16. **Step 16 [uses 3,10,15, THM_ADELIC_FRONTIER].** Formula (3) follows from the vertical inequality after multiplying by $`XZ`$. On the realizations from Step 10 the first moment and line identities follow from [Realization](THM_SOLENOID_REALIZATION.md) Step 4 and tightness, giving also $`\sigma=\int f_*`$. At every weight $`\lambda`$ allowed in [Frontier](THM_ADELIC_FRONTIER.md) Step 1, whenever $`c_\lambda\le0.752`$, it equals the attained minimum of $`\lambda\sigma+(1-\lambda)\kappa`$ on laws in (1) with almost sure full-length coverage at radius one. Indeed Frontier Step 2 gives the minimizing tight sequence, and Step 10 realizes every candidate as an almost cover. Full-length coverage allows individual exceptional times.
