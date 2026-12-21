# THM_AMPLITUDE_DESCENT

[THM_AMPLITUDE_DESCENT](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_MARKED_PAIR_SAMPLE, OBJ_ANGULAR_FLOOR]. Keep [Transverse Sample](THM_TRANSVERSE_SAMPLE.md) Step 1 up to the choice of the prime exponents, in particular the exclusion of a centered rank-two progression, and $`P=h/(A g)`$ with $`[P]>1/3`$. For the full list $`V`$, call $`(W,D)`$ admissible on a subsequence if

```math
1\le W\le h,\qquad N^\epsilon\le D\le W
```

for some fixed $`\epsilon>0`$, and on measure $`\gtrsim W/(N D^3)`$ at least $`\gtrsim ND/W`$ hits at width $`\lesssim1/W`$ survive deletion of all hits of a most populated center. The infimum $`\lambda`$ of all limiting $`[W/D]`$ is finite as $`(h,A)`$ is admissible. All comparisons with stars or $`\lesssim,\gtrsim`$ allow uniform $`N^{o(1)}`$.

Step 2 [uses THM_PRIME_NORMAL_SAMPLE]. Then either

```math
\lambda<[P]=[h]-[A]-[g],
```

or for **every** sufficiently small fixed $`\gamma>0`$ the character alternative of Prime Normal Sample Step 2 holds on a further subsequence, with its Step 15 conductor lower bound. Thus, in the absence of this spectral obstruction, a high sample at the full multiplier forces another one at a strictly smaller quotient of multiplier by amplitude, even measured against the reduced height.

Step 3 [uses Step 1]. Suppose $`\lambda\ge[P]`$. Put $`\beta=[h/g]`$ and fix any $`0<\alpha\le[P]`$. Thus $`\alpha<\beta\le1/2`$, $`\alpha+\beta<1`$, and $`2\alpha<1`$. We first show that for some fixed prime exponents of arbitrarily small positive total, transverse records as defined in Transverse Sample Step 2 are impossible at any scale $`H=N^{\alpha+o(1)}`$. The choice works on all subsequences.

Step 4 [uses Steps 1,3]. Divide the labels in such records by the common $`gG`$, obtaining integer lists with labels $`v_i\in[Y/2,Y]`$, $`Y=Nh/(gG)=N^{1+\beta+o(1)}`$. Order the lists as $`z,x,y`$ and keep a fixed choice of two positions having coprime reduced labels. Write $`d`$ for the product witnessing transversality, so

```math
d\mid m_1,\qquad (d,m_2v_2v_3)=1.
```

The three lists are ordinary, meaning for some fixed $`\kappa>0`$ each grid $`f[1,N^{1+\kappa}]`$ with positive integer step contains fewer than $`N^{1-\kappa}`$ labels. Indeed a violation up to subpower losses would lift by $`gG`$ to a forbidden progression. The same holds on further multiplying each list by a separate subpower integer $`e_i`$, since the grid pulls back to one of step $`f/(e_i,f)`$. A high event on any such transformed list at $`W=N^{w+o(1)}`$, $`0<w\le\alpha`$, is impossible. For the transformed angle first remove $`e_i`$ by Haar invariance, then pull back by multiplication by $`gG`$. In each case centers correspond injectively within a list. Adding the omitted labels cannot decrease the number surviving one deletion. This would give $`\lambda\le w-[D]<[P]`$, with $`D`$ the positive-power amplitude (cap it at $`W`$ if necessary, losing only subpowers).

Step 5 [uses THM_TAGGED_DICHOTOMY, Step 4]. Fix $`0<\tau<\min(.01,\alpha/10,(1-\alpha-\beta)/10)`$. Use the exponent intervals of Tagged Dichotomy, say with $`\omega=\alpha/2`$. Their common scale may be taken arbitrarily small. Choose nonnegative smooth compactly supported profiles $`\psi_i`$ away from zero majorizing the records on dyadic bands $`|m_i|\asymp P_i`$, $`P_i\asymp_*H`$, retaining $`\gtrsim N^2H`$ records. Impose the chosen pair coprimality by independently assigning each prime to one of the two roles with equal probability, keeping a label only if assigned all its prime factors and multiplying it by $`2^{\#\{p:p\mid v_i\}}\lesssim1`$. Averaging these weights gives precisely the desired indicator. Impose $`(v_2v_3,d)=1`$ separately in each summand.

Step 6 [uses Step 5]. For the resulting weights $`c_{i,v}`$ put

```math
G_i(t;L)=N^{-1}\sum_v c_{i,v}\sum_m\psi_i(m/L)e^{2\pi i mvt}.
```

Orthogonality gives a lower bound $`\gtrsim1`$ for the average over the pair coloring of

```math
\frac NH\sum_d\sum_{b\mid d}\mu(b)
\int\prod_{i=1}^3 G_i(e_i t;P_i/e_i)\,dt,\qquad
(e_1,e_2,e_3)=(d,b,1).
```

Indeed the divisor sum implements $`(d,m_2)=1`$, and repeated choices of $`d`$ can only increase the count. Expand each factor as a residual and a central term, using exactly the deterministic cutoff in Tagged Dichotomy. The term of three residuals saves a power after summation by that theorem: the joint exclusion follows from Step 4, the labels satisfy its height and ordinary hypotheses and its per-product coprimality variant applies. All bounds are uniform in the colors by subsequence selection.

Step 7 [uses Step 6]. All terms with a central factor save a common power **per** $`d,b`$ for small enough total exponent $`u`$, uniformly as $`u\to0`$, before paying for $`\lesssim N^u`$ choices. It suffices to prove this by contradiction on a diagonal $`u\to0`$, with all $`e_i\lesssim1`$. Indeed failure of any such common saving gives an individual sequence with lower bound $`\gtrsim H/N`$ on the integral, still after taking any required color average. All multiplier and weight subpowers can be kept subpower on the diagonal.

Step 8 [uses Step 7]. Put $`w_i=e_i v_i,\ Y_i=e_iY,\ M_i=P_i/e_i,\ X=YH`$. Regard each factor as a full sum $`G_i`$ on these scaled labels. Call $`Z_i`$ its contribution from $`q\mid w_i`$ on

```math
t=a/q+\theta,\quad (a,q)=1,\quad q\le Y_i M_i N^{\tau-1},\quad
|\theta|\le N^\tau/(Y_i M_i).
```

Use zero off these arcs and write $`R_i=G_i-Z_i`$. All three systems have disjoint arcs at different reduced centers by $`YH N^{3\tau}/N^2=o(1)`$. With $`\nu_{i,q}=N^{-1}\#\{v_i:q\mid w_i\}`$ we have

```math
q\nu_{i,q}\le Y_i/N,\quad \sum_q\nu_{i,q}\lesssim1,\qquad
|Z_i|\lesssim_j M_i\nu_{i,q}(1+Y_i M_i|\theta|)^{-j}
```

for each fixed $`j`$ by divisors and summation by parts. The full and central terms have square integrals $`\lesssim H/N`$, respectively by divisor multiplicity at nonzero frequency and by $`\sum_q q\nu_{i,q}^2\lesssim Y/N`$. These central terms extend the original ones: the old test uses $`q'=q/(q,e_i)`$ instead of $`q`$ with height $`Y`$ and multiplier $`M_i`$. Arc radii agree and $`q'\mid v_i`$ iff $`q\mid w_i`$. Extra terms have size $`\lesssim N^{-\tau}`$ by the old denominator threshold, so incur a power saving by the squared bounds.

Step 9 [uses Steps 5,8]. For at least two central terms replace a possible third residual by $`G_k-Z_k`$. Take the color average before estimating, so $`(v_1,v_2,v_3)=1`$. Then $`(w_1,w_2,w_3)=1`$ since $`(v_3,d)=1`$. Three central terms use only denominator one. For $`Z_i Z_j G_k`$, at fixed labels $`q\mid(w_i,w_j)`$, so there are $`\lesssim1`$ choices of denominator and $`(w_k,q)=1`$. The central factors do not depend on the reduced numerator at fixed offset. Summing the phase of the remaining multiplier $`m`$ over all reduced numerators costs $`\le(m,q)`$ by the Ramanujan sum formula, with sum $`\lesssim H`$ over nonzero $`|m|\lesssim H`$ by divisors. Integration of the central decay gives in either case, after normalization, $`\lesssim (N/H)H^3/X\asymp_*N^{\alpha-\beta}`$.

Step 10 [uses THM_LIFT_TAIL, Steps 4,8]. For $`Z_i R_j R_k`$ we can use any separate weights. Each residual has $`\int|R_j|^3\lesssim H/N`$. Indeed apply the square bound below level one. On any level $`D`$ growing by a power, $`|R_j|\gtrsim D`$ gives $`\gtrsim ND/H`$ hits at width $`\lesssim1/H`$ after deleting a largest center. This follows by summation by parts on each label, truncating the tails past a sufficiently large subpower enlargement. Any single center with half the contributing hits would have denominator $`\lesssim Y_j H/(ND)`$ and be within $`\lesssim1/X`$ by comparability, and all its labels would already be removed. The raw cubic tail at this level proves the bound by dyadic selection.

Step 11 [uses Step 8]. Also $`\int |Z_i|^2|R_j|\lesssim H/N`$. Restrict to $`|\theta|\lesssim1/X`$ at a sufficiently large subpower cutoff, using arbitrarily many fixed orders of decay on a slow diagonal. The multiples of $`q`$ in role $`j`$ are removed or contribute $`\lesssim N^{-\tau}`$ by the denominator bound. For each nonmultiple $`w_j`$ the absolute full sum over multipliers, summed over reduced numerators, is

```math
\lesssim M_j\sum_{(a,q)=1}(1+M_j\|a w_j/q\|)^{-2}\lesssim q.
```

The first inequality absorbs $`M_j w_j|\theta|\lesssim1`$ by summation by parts. For the second use nonzero residues in steps of $`(w_j,q)`$ with multiplicity at most this gcd and the integral test. Integration gives the asserted bound by the central square calculation. Tail errors can instead be bounded outside $`N^\eta/X`$ for each fixed $`\eta>0`$ to arbitrary power precision, absorbing $`N^{O(\eta)}`$ in the displayed calculation and then letting $`\eta\downarrow0`$.

Step 12 [uses Steps 4,8,10,11]. If the integral of $`|Z_i R_j R_k|`$ were $`\gtrsim H/N`$, take dyadic levels $`B,D_j,D_k`$ with this contribution. The two preceding steps give

```math
B\lesssim\min(D_j,D_k),\qquad D_j^2\lesssim B D_k,\qquad D_k^2\lesssim B D_j.
```

All levels thus coincide up to subpowers and are $`\gtrsim1`$ by the squares. If they grow by a power, their measure $`\gtrsim H/(NB^3)`$ contradicts Step 4 by the residual inference of Step 10.

Step 13 [uses THM_TAGGED_DICHOTOMY Step 11, Steps 4,8,12]. In the remaining case all levels are $`\asymp_*1`$. Over measure $`\gtrsim H/N`$, role $`i`$ supplies a reduced fraction with

```math
\nu_{i,q}\gtrsim1/H,\qquad q\lesssim YH/N,\qquad |\theta|\lesssim1/X.
```

There are $`\lesssim H`$ possible denominators, each accounting for $`\lesssim1/N`$ measure. Hence we may restrict to $`q\asymp_*YH/N`$, with total covering cost $`\lesssim H/N`$ and $`|\theta|\asymp_*1/X`$, by discarding narrower bands on a slow diagonal. Apply the one-residual implication of [Rational Products, Ordinary §1](../../archive/legacy/rational-products/ordinary.md#1-a-common-geometry), with its range extension in Tagged Dichotomy Step 11, to role $`j`$. Here the auxiliary multiplier is one, the assigned fraction and the cutoff are exactly Step 8, $`Y_j\asymp_* Y`$ is polynomial and $`H^2/N`$ saves a power. The only input needed is $`|R_j|\gtrsim1`$ on the assigned set. It gives a fixed $`f\asymp_*Y/N`$ with $`f\mid q`$ on measure $`\gtrsim H/N`$. Thus $`\gtrsim H`$ such denominators each divide $`\gtrsim N/H`$ labels $`w_i`$. Since each label has subpower many divisors, $`\gtrsim N`$ labels lie on $`f[1,N^{1+o(1)}]`$, contradicting Step 4.

Step 14 [uses Steps 5–13]. This proves the per-term saving in Step 7. Shrink $`u`$ to be smaller than half its exponent and retain the choices in Step 5. After summation Step 6 is contradicted, proving Step 3.

Step 15 [uses Steps 2,3,14, THM_TRANSVERSE_SAMPLE]. Choose the exponents $`s_i`$ given by Step 3 at $`\alpha=[P]`$, with positive total below $`[P]`$. Take disjoint pools of the required sizes. Suppose the character alternative is absent for arbitrarily small fixed $`\gamma>0`$. For any such $`\gamma<\min_i s_i`$, the shorter alternative of Transverse Sample is impossible: use Step 3 at $`\alpha=[P]+\gamma-s_i`$ with a fresh family of total exponent below $`\gamma`$. Hence transverse records occur for the original pools at scale $`P N^\gamma`$. Taking $`\gamma\downarrow0`$ diagonally keeps these fixed pools and all subpower statements, giving transverse records at limiting exponent $`[P]`$, also impossible by Step 3. This proves Step 2.
