<!-- Sprint 10 (29 December 2026) source file, copied on import. Links to files outside this package were reduced to their text. Where it disagrees with blueprint.md, the blueprint wins. -->

# Detecting a consecutive race by testing collisions at a smaller radius

29 December 2026. Candidate paper proof for independent review. The new reduction is §§4–11. The general threshold at one quarter in §§12–14 uses the two specified bounded-height results in the project, including the **corrected** version of the saturation argument. No initial safe point, smaller-count case, or assumption on zeros of an L-function enters. This reading copy incorporates the audit notes (sprint file `AUDIT-NOTES.md`, not shipped).

## 1. Statement

Let $`V_N`$ be at most $`N`$ distinct positive integer speeds of arbitrary heights. Let $`p_N`$ be the length where all distances exceed $`1/N`$. At radius $`c/N`$ in phase let $`X_c`$ count **different rational centers** active at uniform time. The center $`a/v`$ has an open real interval of radius $`c/(Nv)`$, choosing the least speed at each shared center. Write $`D_c=\Pr(X_c\ge2)`$. For integer $`g>0`$ put $`P_g=g[1,N-1]`$. Then the proposed equivalence is

```math
p_N+D_{1/4}\to0\quad\Longleftrightarrow\quad
\min_g |V_N\triangle P_g|=o(N).
\tag{1}
```

The reverse holds even with $`D_{1/2}`$ since the full ladder covers up to null length at radius $`1/N`$, and different reduced centers cannot overlap at radius $`1/(2N)`$. Edits change the event probabilities by $`O(1/N)`$ apiece. For $`N-1`$ labels, the forward direction and the pinned replacement theorem (`archive/legacy/bounded-height/replacement.md` at c87e930c) give a **closed** safe time for all sufficiently large $`N`$ on such a sequence. Conversely, any hypothetical failures with $`\max_t\min_{v\in V}\|vt\|<1/N`$ at arbitrarily large counts would satisfy $`D_{1/4-\epsilon}\ge\epsilon`$ for some absolute $`\epsilon>0`$ eventually. This follows by contradiction on a sequence and $`|D_c-D_{c'}|\le2|c-c'|`$. No effective $`\epsilon`$ is claimed.

More generally, if $`p_N+D_c\to0`$ at **any** fixed $`0<c\le1/2`$, there is a sublist on an integer grid of length $`C_c N`$, for a fixed $`C_c`$, whose own miss tends to zero. The step is allowed to vary. This is a reduction to bounded normalized height. The project’s open case at bounded height remains an issue for small $`c`$.

## 2. The two statistical inputs

The following uses only the full-circle versions. At radius $`c/N`$ forgetting a shared center is not permitted. The probability of two hits **at that same center** is irrelevant here.

* INPUT_DISTINCT_UI, Theorem 1 (`archive/legacy/cluster-pairs/README.md` at c87e930c) gives uniform integrability of $`X_c^2`$ for any lists of at most $`N`$ speeds. Thus $`D_c=o(1)`$ implies $`\mathbb E[X_c(X_c-1)]=o(1)`$.
* THM_RETAINED_PAIRS §§1–2 (`native/blueprints/THM_RETAINED_PAIRS.md` at c87e930c) gives the product of the two first moments up to $`o(1)`$ for summed ordered overlaps at different centers when bounded-height pairs carry negligible weight as in its (1). Use the downward gcd masks electing the least speed internally in each list. The product test applies to the phase intervals $`(-c,c)`$ in scaled variables. Its condition (2) suffices for the self-test under sparsity on every $`d[1,CN]`$, and (3) suffices against a prescribed $`d[1,CN]`$ when the other side escapes every fixed rational enlargement there. A sublist of this prescribed grid only reduces the pair weight in condition (1).

These are research inputs recorded as AUDITED and DOUBLE_AUDITED at c87e930c. The full proof of either is outside this note. One can equivalently use the global half of Transfer (sprint file `chair/pairs/transfer.md`, not shipped). No need for the stronger conditional conclusion or the profile argument in Packing (sprint file `chair/pairs/packing.md`, not shipped).

## 3. Capturing the union in a rational family

Assume $`p_N+D_c\to0`$. The mean at radius $`c/N`$ is $`c`$ times the mean at $`1/N`$, hence at least $`c-o(1)`$. Pass to subsequences as needed. There must be $`A\subset V_N\cap d[1,CN]`$ of size $`\ge\delta N`$ for some fixed $`C,\delta>0`$. Otherwise the self-test in §2 contradicts vanishing factorial moment. This sublist has mean bounded below at $`c/N`$, by counting primitive numerators of its indices and using $`\sum_{q\le CN}q/\varphi(q)=O_C(N)`$.

Write $`V_j=\{v\in V_N:j!v/d\in\mathbb Z,\ v/d\le jN\}`$. Fix limits of $`|V_j|/N`$ along the subsequence, and choose $`j_N\to\infty`$ sufficiently slowly to attain their increasing limit. Write $`S=V_{j_N}`$. The first moment of the complement $`W=V_N\setminus S`$ tends to zero. Indeed every fixed rational enlargement at $`d`$ is eventually absent from $`W`$, so the $`W,A`$ product test applies. Internally elected active centers on either side are still active for the whole list. Thus the different-center sum is dominated by $`X_c(X_c-1)`$. Since the mean of $`A`$ stays positive the mean of $`W`$ must vanish. Scaling back to radius $`1/N`$ gives

```math
p_N(S)\to0,\qquad
  \lim_{j\to\infty}\limsup_N |S\setminus V_j|/N=0.
\tag{2}
```

No small **raw** count is required of $`W`$.

## 4. A test for multiples near order $`N`$

Here is the elementary sampling assertion we need. It is adapted from the selective orders in Rows §§6–12 (sprint file `prior/dec27/round11/fresh/ROWS.md`, not shipped). The details follow to make the arbitrary-height tail and the order of limits explicit.

Let $`G=G_N`$ be any positive integer, let $`p_N(S)\to0,\ |S|\le N`$, and suppose the representation $`v/G=u/b`$ in lowest terms is tight in the following sense:

```math
\lim_{H\to\infty}\limsup_N N^{-1}\#\{v\in S:\max(b,u/N)>H\}=0.
\tag{3}
```

Fix $`0<\delta<1/4`$. If all but $`\tau N`$ speeds of $`S`$ are in $`G[1,CN]`$, for fixed $`C\ge1`$ and $`\tau\le1/100`$, then for every fixed sufficiently small $`\xi>0`$ there is a positive proportion of integers $`q`$ in

```math
(1-\delta)N<q<(1-\delta/2)N,\qquad \varphi(q)/q>1-\xi
\tag{4}
```

with $`Gkq\in S`$ for some integer $`k\le K(C,\delta)`$. The proportion may depend on the sequence, $`C,\delta,\xi`$. In particular this is a test of actual speeds. We can insist that the least prime factor of $`q`$ exceed any prescribed fixed bound.

## 5. Sampling and the small integral speeds

Fix $`\eta>0`$ with $`2\eta C<\delta/2`$. Take $`q`$ uniformly from (4) avoiding all primes $`\le P`$, for $`P`$ large fixed, then $`A`$ uniformly modulo $`Gq`$ subject to $`(A,q)=1`$ and avoidance of primes $`\le P`$ dividing $`G`$. Use $`z`$ uniform on $`[\eta,2\eta]`$ and $`t=(A+z/N)/(Gq)`$. For each fixed $`P`$ this has bounded density independent of $`N,G`$. Write $`A=A_0+jq`$, $`1\le A_0<q`$, $`(A_0,q)=1`$, $`0\le j<G`$. The reduced fractions $`A/q`$ on a length $`G`$ interval have spacing $`\ge1/N^2`$ including the wrap by an integer multiple of $`G`$, since two distinct positions of denominators $`q_1,q_2`$ have a nonzero integer difference after multiplication by $`q_1q_2`$ even after wrapping. Thus spacing in the original time is at least $`1/(GN^2)`$, and each receives probability $`O_P(1/(GN^2))`$ spread on length $`\asymp_\eta1/(GN^2)`$ in actual time. Here and below the constants suppress fixed $`\xi,\delta`$. Thus a hit occurs with probability $`1-o_N(1)`$.

In detail, for each fixed small $`\gamma>0`$, the eligible $`q`$'s number $`\gg N P^{-\gamma}`$ for large $`P`$ then sufficiently large $`N`$. Indeed $`\beta_P=\prod_{p\le P}(1-1/p)\gg_\gamma P^{-\gamma}`$. To see this, bound the prime harmonic sum above a large fixed cutoff by the harmonic sum on integers avoiding its primes, of logarithmic coefficient the finite product, which can be made arbitrarily small by the harmonic series. Excluding orders with totient deficit $`\ge\xi`$ after the sieve costs $`O(N/(\xi P))`$, since the weighted count over the entire range satisfies $`\sum_{P<p\le N}\lfloor N/p\rfloor/p\le N\sum_{j>P}j^{-2}\le N/P`$ for integer $`P`$. For a shorter interval of length $`L`$, using $`L/p+1`$ in place of the floor gives $`L/P+\log N`$. Consequently $`\Pr(e\mid q)\ll P^\gamma/e`$ for every $`e`$. We take $`\xi<1/4`$.

A hit at $`v=G u/b`$ means for some integer $`l`$

```math
r=b q l-u A,\qquad |r-zu/N|< bq/N.
\tag{5}
```

Allowing equality does not matter in this sampling. A nonzero $`r`$ is impossible on the integral part $`b=1,u\le CN`$ by the choice of $`\eta`$. If $`r=0`$, then $`u=kq,\ b\mid A,\ k<b/\eta`$. Consequently $`b=1`$ gives exactly the type of multiple we seek with $`K=\lceil1/\eta\rceil`$. We next bound all other hits.

## 6. The elementary divisor moment

For $`T\ge2`$, let $`D_T(u)=\#\{e\le C_0T:e\mid u\}`$ with $`C_0`$ any fixed constant sufficient in the uses below. For each fixed $`a\in\mathbb N,\rho>0`$,

```math
\sum_{u\le 2TN}D_T(u)^a\ll_{a,\rho,C_0}TN\,T^\rho.
\tag{6}
```

Expand, and group by the lcm $`l\le(C_0T)^a`$. The cost is $`\le2TN/l`$ each with at most $`\tau(l)^a`$ tuples. The elementary $`\tau(l)\ll_\epsilon l^\epsilon`$ follows from the prime power factors at large primes and a finite constant for the others. In a dyadic box $`T\le\max(2,b,u/N)<2T`$, at most $`O_{\eta,B}(N T^{-B})`$ labels have $`D_T(u)>T^{1/4}`$ for any fixed $`B>0`$, by (6) with a sufficiently high fixed moment and the $`O(T)`$ choices of $`b`$. No growth cutoff in $`N`$ enters.

## 7. Central exceptions

If $`b>1,\ r=0`$, then all prime factors of $`b`$ exceed $`P`$. The probability of $`b\mid A`$ is at most $`1/b`$, since it vanishes at common primes with $`q`$ and otherwise has the uniform law there. For fixed $`v`$ the admissible orders lie among $`u/k`$, $`k<b/\eta`$. On the dyadic band $`T\le b<2T,\ u<2TN/\eta`$, this costs

```math
\ll \frac{P^\gamma D_T(u)}{T N}
```

for the constant in $`D_T`$ chosen in terms of $`\eta`$. In (6) enlarge the range of $`u`$ by the fixed factor $`1/\eta`$ as needed. For $`D_T\le T^{1/4}`$, summing over at most $`N`$ labels costs $`O(P^\gamma T^{-3/4})`$. For the rest use $`D_T\ll_\eta T`$ and (6) with $`C_0=\max(3,\lceil 2/\eta\rceil)`$, $`a=16,\rho=1`$. There are $`O_\eta(NT^{-1})`$ exceptional labels after allowing $`O(T)`$ choices of $`b`$, since $`T^{1+1+1-16/4}=T^{-1}`$. This suffices in §7. For §8 take $`a=20,\rho=1`$ to obtain $`O_\eta(NT^{-2})`$. Summing over $`T>P/2`$ gives $`o_P(1)`$, uniformly for sufficiently large $`N`$, taking $`\gamma=1/32`$.

## 8. Noncentral exceptions

Condition on $`q,z`$ and fix $`v`$, and put $`e=(u,q)`$, $`M`$ the product of primes of $`b`$ through $`P`$, $`\beta(M)=\varphi(M)/M`$. The chance for a specified residue of $`uA\bmod bq`$ is at most

```math
\frac{e}{bq\,(\varphi(q)/q)\,\beta(M)}.
\tag{7}
```

Indeed $`A`$ projects uniformly modulo $`bq`$ before restriction. Restrictions at primes of $`G`$ not dividing $`bq`$ are independent, and the multiplication kernel has size $`e`$. Necessarily $`e\mid r,\ (r,M)=1`$. When $`e=1`$, the window in (5) has length $`2bq/N<2b`$. Its integers fit into $`2b`$ consecutive positions, of which exactly $`2b\beta(M)`$ are coprime to $`M`$, since $`M\mid b`$. Thus the cost is at most $`2/\varphi(q)\le4/N`$, and only the $`\le\tau N`$ exceptional labels matter.

Consider $`e>1`$, necessarily $`e>P`$. On the dyadic box of §6, $`r\ne0`$ gives $`P<e\le |r|<(2+4\eta)T<3T`$, using $`4\eta<\delta/C`$. Thus $`T>P/3`$ and for each $`r`$ the $`z`$-probability in (5) is $`O_\eta(b/T)`$. Thus the crude cost from (7) by counting multiples of $`e`$ is $`O_\eta(P^\gamma/N)`$. For $`e\le\sqrt T`$, inclusion-exclusion improves this to $`O_\eta(1/N)`$ since $`(e,M)=1`$ and the number of possible $`r`$'s is $`O_\eta(T\beta(M)/e+\tau(M))`$, using $`\tau(M)/\beta(M)\ll T^{1/4}`$. The sum over this part is $`o_P(1)`$ in the iterated limit by (3), because $`T\gg_\eta P`$.

For $`e>\sqrt T`$, outside the exceptions of (6), the probability over $`q`$ of such an $`e\mid u`$ with $`e\ll_\eta T`$ is $`O_\eta(P^\gamma T^{-1/4})`$, by §5 and $`D_T\le T^{1/4}`$. Multiply by the crude cost and sum over at most $`N`$ labels per band to get $`O_\eta(P^{2\gamma}T^{-1/4})`$. The exceptional labels cost $`O_\eta(P^\gamma T^{-2})`$ per band by (6). Summing over dyadic $`T>P/3`$ gives $`O_\eta(P^{2\gamma-1/4}+P^{\gamma-2})=O_\eta(P^{-3/16})`$ at $`\gamma=1/32`$. Consequently the total hit probability outside the desired central integral terms is at most $`4\tau+o_P(1)`$ after taking upper limits in $`N`$. Fixing a sufficiently large $`P`$ now proves §4.

## 9. Restricting the remaining speeds using one of these orders

Use (2) and a large fixed $`j`$ leaving at most $`\tau N`$ labels of $`S`$ outside $`V_j`$. Set $`G=d/(d,j!)`$, $`C=j!j`$. Then $`V_j\subset G[1,CN]`$, and (3) holds for $`S`$ relative to $`G`$. Indeed $`d/G\le j!`$, and (2) approximates $`S`$ by each sufficiently large fixed further box. Apply §4. By pigeonhole there are linearly many orders supplied by a single $`k\le K`$ (allowed to vary with $`N`$).

For all but $`o(N^2)`$ pairs among integral labels in $`G[1,C'N]`$, $`C'=\max(C,K)`$, we have, for any fixed $`\alpha>0`$,

```math
c(v+w)\le (1+\alpha)N\gcd(v,w).
\tag{8}
```

Otherwise use the pair proof of Packing §4 (sprint file `chair/pairs/packing.md`, not shipped) with phase radius $`c/N`$. In integer coordinates $`v=G i,\ w=G l`$ the overlap length for determinant $`(i,l)`$ is bounded below by a constant times $`1/N^2`$ since $`c(i+l)-(i,l)N>\alpha N`$, for $`i,l\ge\epsilon N`$. Indices below $`\epsilon N`$ give $`O_{C'}(\epsilon N^2)`$ pairs. Distinct centers at such overlaps have reduced denominators at least a fixed multiple of $`N`$, so each time is counted only boundedly often. This contradicts $`D_c\to0`$.

10. Choose a supplied $`q`$ with only $`o(N)`$ exceptions in (8) against $`V_j`$. Discard also all $`w=G i`$ with $`(q,i)>1`$, at most $`CN(1-\varphi(q)/q)`$ up to the cost of one incomplete period, more precisely at most $`(C N/q+1)q\xi\le(C+1)\xi N`$. For the rest let $`l=(k,i)`$. Then

```math
k(1-\delta)+i/N \ \le\ (1+\alpha)l/c,
  \qquad k/l\le (1+\alpha)/(c(1-\delta)).
\tag{9}
```

Writing $`b=Gk,\ L_0=\operatorname{lcm}[1,\lceil 2/c\rceil]`$, take $`d'=b/(b,L_0)`$. For $`\alpha,\delta<1/4`$, $`i/k`$ has denominator dividing $`L_0`$, so all these speeds are multiples of $`d'`$ of normalized size at most $`C_c N`$, $`C_c=2 L_0/c`$.

11. For each desired error take $`\tau`$ small first, then $`j`$, then $`\xi\ll\tau/(C+1)`$, then a sufficiently large $`P`$ as in §8, then $`N`$ large. The constant $`C_c`$ in §10 is the same throughout. Thus by diagonalization there are $`d'_N`$ and sublists $`S'_N\subset V_N\cap d'_N[1,C_cN]`$ with $`p_N(S'_N)\to0`$, since we discarded arbitrarily small normalized cardinality from $`S`$, and $`p_N(S)\to0`$. This proves the bounded-height reduction. All its sequences and choices can be taken on a further subsequence of any subsequence, which suffices.

## 12. Why one quarter suffices

Here use $`c=1/4`$. Divide $`S'_N`$ by $`d'_N`$. This leaves its miss probability and its different-center collision probability unchanged. Use the following alternative for actual lists of at most $`N`$ positive integers in $`[1,C_cN]`$ with miss tending to zero. On a subsequence with a limiting profile either the list differs in $`o(N)`$ speeds from $`M[1,N]`$ for an integer $`M\le C_c`$, or there are fixed $`\epsilon_0,\eta_0>0`$ such that, apart from $`o(N)`$ exceptions, every $`Q`$ with

```math
|Q/N-2|<\epsilon_0,\qquad 1-\varphi(Q)/Q<\eta_0
```

divides a speed of the list. These are exactly the two cases of Wave 9B §§1–7 (`native/replays/wave9b/report.md` at c87e930c) with Wave 10A §§1–2, especially the multiplicity repair (`native/replays/wave10a/blueprint.md` at c87e930c), recorded as THM_CASE2_ALL_HEIGHT and THM_TWO_SIDED_NEAR_UNIT_SAT, both DOUBLE_AUDITED. Their hypotheses are on the actual miss, with no power rate, conductor restriction or minimality. The second branch is used only on the **upper** side of 2. It is essential here that $`C_c`$ was made fixed.

13. In the second branch choose linearly many such $`Q`$ in $`(2+\epsilon,2+2\epsilon)N`$ with no prime factors through a large fixed $`P>C_c`$, and with totient deficit as small as desired. The count follows as in §5. Two independent choices from the resulting set are coprime with positive probability. Indeed even over all integers in that interval, pairs sharing a prime above $`P`$ number $`O_\epsilon(N^2/P)`$, whereas the set has size $`\gg_\epsilon NP^{-1/32}`$ once $`P`$ is sufficiently large. Choose a supplying speed $`aQ`$ for each order. For such coprime pairs its gcd with $`bQ'`$ is $`(a,b)`$ since $`a,b\le C_c`$. But

```math
\frac{aQ+bQ'}{N(a,b)}> 2(2+\epsilon).
```

At most $`\lceil C_c\rceil`$ orders can supply a given label, hence at most $`\lceil C_c\rceil^2`$ ordered pairs can supply a given ordered label pair. Since $`c=1/4`$, these linearly many choices of orders yield quadratically many violations of (8). Apply the §9 pair argument afresh on the divided sublist with $`G=1`$, box constant $`C_c`$ and $`\alpha=\epsilon/2`$ to obtain the contradiction. Thus the first branch holds. The recovered progression already consumes all but $`o(N)`$ available labels, so restoring the omitted labels and the dilation gives (1).

## 14. An independent finish at one half

For $`c=1/2`$ the bounded-height alternative in §12 is unnecessary. In (9) let $`\delta,\alpha`$ be arbitrarily small. If $`l=k`$ then $`i/k\le (1+2\alpha+\delta)N`$. Otherwise $`k/l=2`$ and $`i/k\le(\alpha+\delta)N`$, so at most $`2(\alpha+\delta)N`$ indices in that branch. Therefore the part on $`b[1,N-1]`$ alone has miss tending to zero after diagonalizing, as in §11.

Any subset of that progression with a linear number of omissions has miss bounded below. Divide out $`b`$, and keep linearly many missing $`q`$ with $`q/N`$ bounded away by $`\kappa>0`$ from $`0,1/2,1`$. Use reduced $`a/q`$ and $`t=(a+z/N)/q`$. For $`q<N/2`$ take $`1/2<z<1/2+\kappa/2`$, otherwise $`0<z<\kappa/2`$. Nonmultiples have distance at least $`1/q-z/q>1/N`$. Multiples $`kq\le N-1`$ with $`k\ge2`$ occur only for $`q<N/2`$, where $`1<2z\le kz<(N/q)z<1/\kappa<N/2`$ for sufficiently large $`N`$. Their scaled distance is therefore $`kz>1`$. The forward intervals are disjoint by reduced-fraction spacing, and their total length is bounded below by the totient estimate in Packing §14. This proves (1) at half radius independently of the two case theorems.

The unrestricted gap is substantial. A near cover could have many distinct-center collisions at **every** fixed positive fraction of the target radius. A nonstandard bounded-height profile could already have many collisions at one quarter. Neither possibility is excluded by this argument.
