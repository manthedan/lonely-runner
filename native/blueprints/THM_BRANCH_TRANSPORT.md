# THM_BRANCH_TRANSPORT

AI-assisted proof for independent review.

[Card](../claims.jsonl) · [OBJ_BRANCH_SQUARE](../objects.yaml)

1. **[OBJ_BRANCH_SQUARE]** Use $`\ll_*`$ for $`D^{o(1)}`$ losses and $`\doteq`$ for additive $`o(\log D)`$. In particular $`2^k\ll_*1`$ for $`k`$ prime positions. Rows and bins have representatives in $`[0,1)`$, partitioning at the indicated meshes. We may enlarge incidences by $`\ll_*1`$ neighboring bins. All variables below are discrete. Suppose $`\log L\gg\log D`$.

2. **[1]** For $`J`$ points $`u`$ spaced $`\gg_*1/B`$, labels $`a\asymp_* A`$ positive integers, target cells $`v`$ at mesh $`A/B`$, edges with $`\|au-v\|\ll_* A/B`$, assume $`JA/B\le N^{-b}`$, fixed $`b>0`$. For $`b_u\ge0`$

```math
\sum_{a,v}\left(\sum_{u\to_a v} b_u\right)^2\ll_* A\sum b_u^2. \tag{1}
```

Indeed use periodized fixed smooth bumps centered at $`u`$ of width $`\asymp_*1/B`$, large enough to cover preimages of the full cell, with weights $`b_u`$, summing to $`f`$. The left side is at most $`\ll_*(B/A)\sum_a a^2\sum_j|\widehat f(aj)|^2`$ by averaging the preimage sum over each cell. At zero use $`\|f\|_1^2\ll_* J\sum b_u^2/B^2`$. Else use rapid decay beyond a sufficiently large polynomial, the divisor bound, and $`\|f\|_2^2\ll_*\sum b_u^2/B`$.

3. **[2]** For any law on those edges, entropy $`\mathsf h`$ satisfies

```math
\mathsf h(v)+\mathsf h(a\mid v)\ge \mathsf h(u)+2\mathsf h(a\mid u)-\log A-o(\log D). \tag{2}
```

Use $`b_u=\sqrt{\Pr(u)}`$ and $`M_{a,v}=\sum_{u\to_a v}b_u`$. By relative entropy,
$`\mathsf h(u\mid a,v)-\mathsf h(u)/2\le\mathbb E\log M_{a,v}\le(\log A-\mathsf h(a,v))/2+o(\log D)`$, giving (2). In particular $`\mathsf h(v)\ge\mathsf h(u)+2\mathsf h(a\mid u)-2\log A-o(\log D)`$, with equality up to the error forcing $`\mathsf h(a\mid v)\doteq\log A`$.

4. **[1]** On a subsequence, use any $`\asymp_* K`$ original rows with their original $`m`$ labels. Permit replacing the $`d`$ family at each row, using a common subset of the original prime positions, retaining the hypotheses on $`Y`$ with these new scales, and keeping $`\lim\log L/\log D_{\mathrm{orig}}`$ at least a fixed positive lower bound. First minimize $`\lim\log D/\log D_{\mathrm{orig}}`$, then maximize $`\lim\log L/\log D_{\mathrm{orig}}`$ there. Diagonal selection works by retaining one sufficiently late system for each approaching sequence, bounding all losses by powers tending to zero. Rename the scales $`L,D`$.

5. **[4]** At least $`\gg_* K L H`$ triples $`(t,d,m)`$ satisfy $`(d,m)\ll_*1`$. Otherwise for some $`\eta>0`$ we retain that many with gcd $`\ge D^\eta`$ by a slow diagonal. For $`\gg_*K`$ rows fix a single $`m`$ witnessing this for $`\gg_* L`$ labels, then a divisor $`g_t\mid m`$ common to those labels by the divisor bound. Fix the corresponding positions on $`\gg_*K`$ rows, $`g_t\asymp_* G`$. Dividing by $`g_t`$ preserves the degree and costs $`\ll_*G^2`$ target bins per old bin at the new mesh, by counting divisors in the entire size range and all branches. This contradicts minimality.

6. **[2,5]** At cells $`z`$ of mesh $`DM/X`$ count pairs $`(y,m)`$ and $`(w,d)`$ mapping near $`z`$ by $`A_z,B_z`$, using all allowed labels of each scale. By (1) and Cauchy,

```math
\sum A_z^2\ll_* K(L/D)^2 M^2,\qquad \sum B_z^2\ll_* K(H/M)^2 D^2.
```

A pair of these incidences determines the original triple up to $`\ll_*1`$ choices, since $`d(t-t')`$, $`m(t-t')`$ approximate integers to $`\ll_*D/X,\ll_*M/X`$ for another possible row $`t'`$. Cross products coincide as $`DM/X`$ saves a power, leaving $`\ll_*(d,m)`$ rows. Choose a common dyadic band carrying $`\gg_* K L H`$ triples, possible since $`\log N\ll_*1`$. Thus both squares saturate there. Write

```math
|\mathcal Z|=K(L/D)^2(H/M)^2 E^2,\qquad A_z\asymp_* M^2/(H E),\quad B_z\asymp_* D^2/(L E).
```

By (3) below $`E\gg_*1`$ as well.

7. **[3,6]** Give the retained triples the uniform law. Use $`T,Y,W,Z`$ for the corresponding row and cell variables. Then
$`\mathsf h(T)\doteq\log K,\ \mathsf h(P\mid T)\doteq\log L,\ \mathsf h(m\mid T,P)\doteq\log H`$
by the degree upper bounds, also in the other order. Apply (2) to $`T\to Y\to Z`$:

```math
\mathsf h(Z)\ge \mathsf h(Y)+2\mathsf h(m\mid Y)-2\log M-o(\log D)
  \ge\log\big(K(L/D)^2(H/M)^2\big)-o(\log D). \tag{3}
```

Use $`\mathsf h(m\mid Y)\ge\mathsf h(m\mid T,P)`$ since $`Y`$ depends on $`T,P`$. The same holds through $`W`$.

8. **[2,4,6]** In fact $`E\ll_*1`$. Each $`(w,d)`$ contributes $`\ll_* M^2/(HE)`$ triples to the band by the $`A_z`$ bound. Discard $`w`$ having fewer than a sufficiently small $`D^{-o(1)}`$ times $`L E`$ such distinct $`d`$, retaining $`\gg_* K L H`$ triples by $`|W|\ll_* K(H/M)^2`$. Thus on $`\gg_*K`$ rows we have $`\gg_* H`$ first labels $`m`$ into the remaining $`w`$. At each such edge attach $`\asymp_* L E`$ labels $`d`$ sending $`w`$ near the band, independently of their presence at that row. On each row group $`d`$ by their number of $`m`$ partners. Choose a common dyadic multiplicity $`H/R`$, $`R\gg_*1`$, retaining $`\gg_* H L E`$ pairs per row at $`\gg_* K`$ rows. Hence $`\gg_* L E R`$ distinct $`d`$ per such row. Their new $`d t`$ bins have $`\gg_*H/R`$ distinct $`m`$ taking each near $`\mathcal Z`$. If there are $`J`$ such bins then $`J\ll_* K D`$, so (1) and Cauchy give

```math
J^2(H/R)^2\ll_* J M^2 |\mathcal Z|,\qquad J\ll_*K(L E R/D)^2.
```

This is an admissible replacement, so $`E R\ll_*1`$ by maximality.

9. **[3,7,8]** Both paths in (3) now have equality up to $`o(\log D)`$, including both applications of (2). Thus

```math
\mathsf h(P\mid Y)\doteq\mathsf h(P\mid Z)\doteq\log D,\qquad
\mathsf h(J\mid P,Y)\doteq\mathsf h(J'\mid P,Z)\doteq\log(D/L). \tag{4}
```

Here $`dT=Y+j+O_*(D/X)`$ and $`dW=Z+j'+O_*(DM/X)`$ using integer branches, $`J,J'`$ their residue vectors modulo the $`p_i`$. Indeed given $`P,Y,J`$ there are $`\ll_*1`$ choices of $`T`$ by spacing, and conversely the digit is determined by $`T,P`$; likewise for $`W,P,Z,J'`$ allowing $`\ll_*1`$ choices of the target. The support of $`W`$ has $`\ll_*K(H/M)^2`$ points. Every intermediate set used below has $`\ll_*K D^{O(1)}`$ points, so (1) always applies.

10. **[3,9]** Uniformly for a subset $`A`$ of positions and $`R=A^c`$, $`D_R=\prod_{i\in R} D_i`$,

```math
\mathsf h(P_R\mid Y,P_A,J_A)\doteq
\mathsf h(P_R\mid Z,P_A,J'_A)\doteq\log D_R. \tag{5}
```

For the first identity factor $`T\to Y`$ through $`V`$ binning $`d_R T`$ at mesh $`D_R/X`$ with $`d_R=\prod_{i\in R}p_i`$. The two inequalities (2) telescope since $`\mathsf h(P_A\mid V)\ge\mathsf h(P_A\mid T,P_R)`$. Equality at the ends forces $`\mathsf h(P_R\mid V)\doteq\log D_R`$ and $`\mathsf I(P_A;T,P_R\mid V)\doteq0`$. The tuple $`(V,P_A)`$ determines $`(Y,P_A,J_A)`$ up to $`\ll_*1`$ choices by multiplication. Indeed $`d_A V=Y+j_A+O_*(D/X)`$, $`j_A\equiv j\bmod d_A`$. This gives the first identity. Apply the same argument to $`W\to Z`$, even though $`Z`$ may have a subpower ambiguity given $`W,P`$.

11. **[7–10]** Let $`mY=Z+I+O_*(DM/X)`$, $`I`$ integral. Then $`J'=mJ+I`$ coordinatewise exactly since rounding errors are $`o(1)`$ after composition. Let $`B`$ denote $`(Y,m,I,Z)`$ plus a list of $`(i,p_i,J_i)`$ at $`p_i\mid m`$. The list costs $`o(\log D)`$ bits even in the worst case by Step 5 and $`k=o(\log D)`$. Thus

```math
\mathsf I(P,J;B\mid Y)\doteq\mathsf I(P,J';B\mid Z)\doteq0. \tag{6}
```

For the first, $`\mathsf h(m\mid Y)\doteq\mathsf h(m\mid T,P)`$ by (3), and $`Z,I`$ have $`\ll_*1`$ choices given $`m,Y`$. For the second, given $`B`$ the tuples $`(P,J)`$ and $`(P,J')`$ determine one another, so use (4).

12. **[10,11]** Order the positions by a uniform permutation, with $`A_i`$ those preceding $`i`$. Some order satisfies

```math
\sum_i \big[\log(2D_i)-\mathsf h(p_i\mid Y,P_{A_i},J_{A_i})\big]=o(\log D). \tag{7}
```

At a given prefix set $`A`$ the sum of the nonnegative deficits over all remaining choices is $`o(\log D)`$ uniformly by (5) and subadditivity. Up to the first $`\lfloor(1-\eta)k\rfloor`$ choices the expected sum is $`o_\eta(\log D)`$ by division by the remaining count. For the rest the trivial average cost is $`\le(\eta+1/k)\log(2^kD)`$, and bounded $`k`$ uses the estimate from (5) throughout. Send $`\eta`$ down to zero.

13. **[4,9,11,12]** Write $`Y_i=(Y,P_{A_i},J_{A_i})`$, $`Z_i=(Z,P_{A_i},J'_{A_i})`$, $`B_i=(B,P_{A_i},J_{A_i})`$, the latter equivalently using $`J'_{A_i}`$. By the chain rule in (6) and (7),

```math
\sum_i\big[\log(2D_i)-\mathsf h(p_i\mid B_i)
  +\mathsf I(J_i;B_i\mid p_i,Y_i)+\mathsf I(J'_i;B_i\mid p_i,Z_i)\big]=o(\log D).
```

Also $`\sum_i[\log(2D_i)-\mathsf h(J_i\mid p_i,Y_i)]\doteq\log L`$ by (4) and (7), and $`\sum_i\Pr(p_i\mid m)\log D_i=o(\log D)`$. Hence some $`i`$ has all four losses $`o(\log D_i)`$, counting divisibility with its weight, and
$`\mathsf h(J_i\mid p_i,Y_i)\le(1-\epsilon)\log D_i`$ for fixed $`\epsilon>0`$. This follows by discarding positions whose losses exceed a slowly decreasing fraction of $`\log D_i`$ before averaging the deficit.

14. **[13]** Put $`Q=D_i`$, $`p=p_i`$, $`\alpha=\mathcal L(J_i\mid p,Y_i)`$, $`\beta=\mathcal L(J'_i\mid p,Z_i)`$. On a set of probability bounded below,

```math
p\nmid m,\qquad
\Pr(p\mid B_i)\le Q^{-1+o(1)},\qquad
\alpha(J_i),\ \beta(J'_i)\ge Q^{-1+\epsilon/3}
```

and both masses differ by $`Q^{o(1)}`$ factors from $`\Pr(J_i\mid p,B_i)`$. Here probabilities at random arguments mean their actual conditional masses. Indeed the entropy deficit gives $`\alpha(J_i)\ge Q^{-1+\epsilon/2}`$ with probability bounded below. A likelihood ratio of true to comparison mass with mean log $`o(\log Q)`$ has absolute log $`o(\log Q)`$ off an $`o(1)`$ set, since the negative tail is at most $`e^{-s}`$ at depth $`s`$. Apply this to the two conditional digits and to the prime against the uniform distribution on $`1,\ldots,\lfloor2Q\rfloor`$. The two digits given $`p,B_i`$ have identical masses at corresponding points when $`p\nmid m`$.

15. **[14]** On both marked vertices use $`\sqrt{p\alpha}`$ and $`\sqrt{p\beta}`$ cut to masses $`\ge Q^{-1+\epsilon/3}`$ and centered. They have normalized $`L^2`$ norm at most one. Centering costs $`O(Q^{-\epsilon/3})`$ in correlation by the support sizes. For a positive fraction of $`B_i`$ by mass there are $`Q^{1-o(1)}`$ primes for which the event of Step 14 has conditional probability bounded below given $`B_i,p`$. Sum $`\sqrt{\alpha(j)\beta(mj+I)}`$ over those good digits to see that every such prime has transported correlation $`\ge Q^{-o(1)}`$.

16. **[6,15]** Forget the extra list at $`B_i`$ and record $`(Y_i,m,I,Z_i)`$ on good edges. Any geometric edge $`(Y,m,I,Z)`$ accounts for at most $`D^{O(1)}`$ triples by counting $`d`$ and branches, so there are $`\ge K H N^{-o(1)}`$ such edges. Choose one marking at each geometric vertex independently and uniformly from its list of size $`D^{O(1)}`$, retaining $`\ge K H N^{-o(1)}`$ distinct edges for some choice. On any $`J`$ rows the edge count is $`\ll_* M\sqrt{J|\mathcal Z|}\ll_* H\sqrt{J K}`$ by (1), so we may trim degrees above a sufficiently large $`N^{o(1)}H`$ while retaining that lower bound.

17. **[1,16]** These are multiplier edges with row parameter $`K'=K(L/D)^2`$, mesh $`D/X`$ and bin parameter $`K'(H/M)^2`$, allowing $`N^{o(1)}`$ slack. Assignment cost still saves a power. If $`Y`$ is covered by $`(q,U)`$ then some $`T`$ lies within $`\ll_* U/X`$ of a fraction of denominator $`dq`$ for one of $`D^{O(1)}`$ possible $`d`$, and each $`T`$ accounts for $`D^{O(1)}`$ choices of $`Y`$. The losses in the numerator and cost are $`N^{o(1)}`$. Step 18 now gives the contradiction.

18. **[THM_DIGIT_GRAPHS_INPUT]** In [Digit Graphs](../../archive/legacy/digit-graphs/README.md#1-the-result), replace its prime scale by $`Q=N^{o(1)}\to\infty`$ beating polynomial divisor counts as in Step 1. No graph with $`\ge K'H N^{-o(1)}`$ edges under the other hypotheses can have, on each edge, correlations $`\ge Q^{-o(1)}`$ at $`\ge Q^{1-o(1)}`$ primes $`p\in[Q,2Q]`$ not dividing $`m`$. Here are the changes to the proof.

19. **[18, [Walks §§1–4](../../archive/legacy/digit-graphs/walks.md)]** Minimize the limiting multiplier exponent as there, imposing the per-edge property instead of the prime-scale lower exponent. On the diagonal preserve both prime thresholds with exponent loss tending to zero relative to $`Q`$, and the divisor condition for each fixed polynomial. Trimming (7) does not change those properties; (8) holds because dividing common factors in §2 transports all successful prime tests by permutation. Average the successful correlations in degree measure over the remaining edges. Thus (9) holds with right side $`Q^{-o(1)}`$ for $`Q^{1-o(1)}`$ primes, by the same operator argument for any fixed sufficiently large $`n`$. Removing the exceptional gcd events of fixed power-saving probability in $`N`$, then taking the diagonal in that cutoff, preserves this estimate. The slope atom bound (10) is $`\le N^{-b}`$ for some fixed $`b>0`$ by choosing $`n`$ large.

20. **[19, [Local inverse](../../archive/legacy/digit-graphs/inverse.md)]** For starting rows of degree mass $`Q^{-o(1)}`$ the loop law satisfies (5) there at $`Q^{1-o(1)}`$ primes with lower bound $`Q^{-o(1)}`$, by Fubini. Two distinct maps coincide, or three noncollinear maps become collinear, at only $`Q^{o(1)}`$ primes by the divisor condition on the cleared determinants of polynomial height. Thus the proof of Lemma 2 there gives a rational line of mass $`Q^{-o(1)}`$ by running its local §§1–3 with size parameter $`Q`$. Indeed, if all rational lines have mass $`\le Q^{-b'}`$ for fixed $`b'>0`$, the mean reduced collision probability is $`\le Q^{-1+o(1)}`$ and the mean collinearity probability saves a power of $`Q`$, impossible by the finite-field observation. The line cannot have constant slope by (10). Hence event (11) has probability at least $`N^{-o(1)}`$ for arbitrarily large fixed $`n`$. [Assignment §§1–4](../../archive/legacy/digit-graphs/assignment.md) from that event uses only $`N`$-scale quantities and contradicts Step 17.
