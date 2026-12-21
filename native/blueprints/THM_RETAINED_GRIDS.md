# THM_RETAINED_GRIDS

[THM_RETAINED_GRIDS](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses THM_RETAINED_SIZE, THM_RETAINED_PAIRS]. Theorem.** Fix $`A,K>0`$. For $`N\to\infty`$ take arbitrary distinct positive integer labels in a finite list $`W`$, with masks as in [Retained Size](THM_RETAINED_SIZE.md) and $`\sum_{v\in W}\alpha_v\le A N`$. At retained centers $`n/v`$ count the hits $`N(vt-n)\in I_v`$ for arbitrary deterministic intervals $`I_v\subset[-K,K]`$. Write $`X`$ for this count, $`\mu=\mathbb E X=\sum_v\alpha_v |I_v|/N`$, with uniform time modulo one.

   Use any fixed finite collection of pairwise separated positive integer steps $`G_i`$ (pairwise reduced heights tend to infinity). Suppose (3) of [Retained Pairs](THM_RETAINED_PAIRS.md) holds for each $`G_i`$. Take $`H_N`$ any Boolean combination of a bounded number of tests

```math
\exists j\in B_N:\quad \|j(G_i t+\phi_N)\|\le1/N,\qquad
B_N\subset[1,CN]\cap\mathbb N \tag{1}
```

for fixed $`C`$, varying sets and phases. Then

```math
\mathbb E (X-\mu) H_N=o(1). \tag{2}
```

We extend [Grid Remainder, Shifts](../../archive/legacy/grid-remainder/shifts.md) without assuming $`|W|\le N`$. The replacement for the ordinary prime averaging identity is needed since the conditional distribution of a retained numerator may avoid every fixed prime.

2. **Step 2 [uses 1, THM_RETAINED_SIZE, THM_RETAINED_PAIRS]. Inputs.** Let $`X_p`$ use $`I_v/p`$, and $`A_p`$ the enclosing count using $`[-K,K]/p`$. For $`p\ge1`$ we have

```math
\mathbb E A_p=O_{K,A}(1/p),\qquad \mathbb E A_p^2=O_{K,A}(1/p).
```

Indeed use Retained Size with the integer $`\lfloor pN/K\rfloor`$ and displacement at least twice its reciprocal, for large $`N`$. Also for each observed $`G`$, fixed $`p\ge1`$ and $`R,L>0`$,

```math
\limsup_N\mathbb E A_p\,1_{\{\exists j\le RN,\ j\ge1:\|Gj t\|\le L/(pN)\}}
  \le 4 A K R L/p^2. \tag{3}
```

For distinct centers use Retained Pairs with unmasked labels $`Gj`$ (multiplicities allowed across these labels). The overlap length is a decreasing trapezoid of distance on each sign and the two integrals give the product of the lengths. The first and second list masses are at most $`2AK/p`$ and $`2RL/p`$. This is valid at fixed parameters even if $`R,L`$ are chosen as functions of $`p`$.

3. **Step 3 [uses 1,2]. Coincidences.** Keep only the smallest $`j`$ per center on the grid. Label pairs at common centers with $`j<\delta N`$ cost $`O_{L,p}(\delta)`$ by uniqueness in $`W`$. Pairs with $`v/(Gj)`$ outside a fixed comparison range cost an arbitrarily small amount by charging the shorter length against the longer, using uniqueness on both sides.

   Now $`v/G=b/c\asymp N`$ in lowest terms, $`d=(b,j)`$, $`r=b/d,\ q=j/d`$. At a common center $`n/v=m/(Gj)`$ we have $`r\mid n,\ q\mid m`$. As in [Grid Remainder §2](../../archive/legacy/grid-remainder/moment.md#2-coincident-centers), the cost of $`q>T`$ is at most $`2LR\sum_{q>T}1/q^2`$ on the grid side. For bounded $`q`$ one has $`r\asymp c`$, and $`r\mid v`$. For large $`c`$ the probability of such a divisor of the numerator tends uniformly to zero for unrestricted numerators, by [the divisor window](../../archive/legacy/scale-mass/README.md#2-reduction-to-large-reduced-ratios), restricting to divisors of $`v`$ so that the probability modulo $`v`$ equals the natural density. It cannot increase on conditioning on retention: the event is increasing in the tuple of capped valuations while the mask is decreasing, so their covariance is nonpositive. This last fact follows by conditioning one independent coordinate at a time, using the two-copy covariance identity in one coordinate. Thus the cost tends uniformly to zero relative to the bounded retained mass. For bounded $`c`$ apply hypothesis (3) of Retained Pairs. This proves (3).

4. **Step 4 [uses 1]. Centered products.** Expand (1) into products over the steps, allowing products of several tests with arbitrary phases at one step. Subtract the individual step means and expand again. It suffices to show

```math
\mathbb E X H=o(1),\qquad H(t)=\prod_{i\in I} H_i(G_i t),
```

where $`I`$ is nonempty and every factor is centered, one-bounded, and a centered product of finitely many tests at that step. Indeed $`\mathbb E H=o(1)`$ by [separation with phases](../../archive/legacy/grid-independence/separate.md#1-phases-and-observations), merging rationally close phases within steps by [Shifts §1](../../archive/legacy/grid-remainder/shifts.md#1-phase-classes).

5. **Step 5 [uses 4]. A vanishing mean over shifts.** For each prime $`p`$ put $`e=\min_{i\in I}\nu_p(G_i)`$. Then

```math
\lim_{p\to\infty}\limsup_N
  \left\|\frac1p\sum_{z=0}^{p-1} H(t+z/p^{e+1})\right\|_2=0. \tag{4}
```

Indeed suppose otherwise. Choose $`p\to\infty`$ and $`N\to\infty`$ with $`N\ge p^2`$ witnessing the failure. Squaring and translating uses shifts by $`r/p^{e+1}`$ with $`r=z-z'`$ for independent uniform indices. Pass to a subsequence fixing a minimizing step. Every cross difference $`\psi+G_i r/p^{e+1}`$ at that step between phases in the two copies satisfies

```math
N^2\|l(\psi+G_i r/p^{e+1})\|\longrightarrow\infty
```

in probability for each fixed $`l\ge1`$: its added term after multiplication by $`l`$ is uniform modulo one on the $`p`$-grid for large $`p`$. Thus there would be deterministic shifts witnessing nonvanishing correlation and meeting all these conditions by diagonalization. Merge phases as in Step 4. The unshifted observations at the minimizing step are jointly independent in the limit of all observations outside that copy of that step, by separation. The centered factor there has mean zero, a contradiction.

6. **Step 6 [uses 2,4,5].** If Step 4 fails, select one sign and a sublist (freeze every mask) such that

```math
\sum_v\alpha_v\gg N,\qquad
\mathbb E X_v H\ge c\,\alpha_v/N\quad\text{at every label}, \tag{5}
```

after changing sign of $`H`$ if needed, where $`c>0`$ is fixed and $`X_v`$ is the individual summand. This follows by $`|\mathbb E X_v H|\le 2K\alpha_v/N`$. Use the sublist from now on.

   For $`\nu_p(v)>e`$, shifting time by $`z/p^{e+1}`$ translates the numerator by an integer divisible by the full prime-to-$`p`$ part of $`v`$. Under this shift the mask changes on a fraction at most $`2\alpha_v/(p-1)`$: fix the other local coordinates. A change requires the old or new numerator divisible by $`p`$, and each mask is bounded by its value at local units, which costs at most $`p/(p-1)`$ times the conditional mean. Thus the corresponding $`X_v`$ changes in $`L^1`$ by at most $`4K\alpha_v/(N(p-1))`$. Apply (4) with the second moment of Step 2 to the sum on these labels. By (5),

```math
\lim_{p\to\infty}\limsup_N
  \frac1N\sum_{\nu_p(v)>e}\alpha_v=0. \tag{6}
```

7. **Step 7 [uses 6].** Fix a positive integer $`m`$ and a one-bounded test $`B(t)`$ periodic under shifts by $`m/G_i`$ for a single factor, or a product of such tests at the steps in $`I`$. Take time uniform modulo $`m`$. For $`p\nmid m`$, on each label $`v`$ with $`r=\nu_p(v)\le e`$ we have the exact identity

```math
p\,\mathbb E X_{p,v}(t)B(pt)=\mathbb E X_v(t)B(t).
```

Indeed at a common error $`x\in I_v`$ the two tests are evaluated at $`(pn+x/N)/v`$ and $`(n+x/N)/v`$, respectively, with $`n`$ uniform modulo $`mv`$ and the same mask on $`n`$. The value of $`B`$ is insensitive to $`n`$ modulo $`p^r`$ with the other coordinates fixed, since $`p^r`$ divides every observed step. Average that coordinate in the mask. What remains depends only on the prime-to-$`p`$ gcd data of $`n`$, unchanged by multiplication by $`p`$, a permutation modulo $`mv/p^r`$.

   Sum over the selected sublist. Labels in (6) cost $`O_K(\sum_{\nu_p(v)>e}\alpha_v/N)`$ for this identity. Thus for primes $`p\equiv1\bmod m`$ with any fixed finite omissions, $`H_P=\sum_{p\le P}1/p`$ on that list, we have

```math
\lim_{P\to\infty}\limsup_N
  \left|\mathbb E X B-\frac1{H_P}\sum_{p\le P}\mathbb E X_p(t) B(pt)\right|=0. \tag{7}
```

This uses the divergence of $`H_P`$ as in [External §1](../../archive/legacy/progressions/external.md#1-reducing-to-a-conditional-prime-step). It applies also to bounded subinterval restrictions or sublists by domination in (6).

8. **Step 8 [uses 2,3,7]. Unshifted factors.** On the selected sublist apply [Grid Remainder, Moment §§3–4](../../archive/legacy/grid-remainder/moment.md#3-ordinary-and-nilmanifold-data) for observations at the steps in $`I`$. We specify the substitutions since the size hypothesis is absent here.

   * All finite unshifted tests there, including the structured approximants and coefficient tests, can use a common fixed level $`m`$. The shift by $`m`$ in a grid argument is an integral shear equal to the identity modulo the level and leaves all horizontal indices unchanged. This also preserves the coefficient evaluations, which use the horizontal projection of frame columns. Thus these tests are eligible in (7), using time modulo $`m`$ or any multiple, in particular $`N!`$ eventually. This replaces the cited prime identity throughout. The order of limits in (7) suffices since the proof first fixes the prime cutoff in taking limits of the charts and their lifts.
   * For centered ordinary factors the exceptional compactness cost is $`O_{A,K}(\epsilon^2/p)`$ using (3) at $`R=L=\epsilon\sqrt p`$. The uniform small mean on the compact range is applied against $`\mathbb E A_p=O_{A,K}(1/p)`$. The proof for structured marks by [Nil Marks §§3–4](../../archive/legacy/nil-marks/prime.md#3-a-central-fourier-mode) uses instead a fixed window in (3), at cost $`O_{A,K}(p^{-2})`$ for the central mode. The mean-zero remainders use conditional independence at distinct primes in each fixed block, exactly as there. For a block $`[Q,2Q)`$, $`\|A_Q\|_{4/3}=O_{A,K}(Q^{-3/4})`$ by integrality and Step 2. This suffices against the fourth norm $`O(\sqrt Q)`$ of the maximal partial sum.

9. **Step 9 [uses 8].** In [Moment §4](../../archive/legacy/grid-remainder/moment.md#4-arbitrary-marks) the discarded multiplied columns cost $`O(p^{-2})`$ by (3). Its cancellation along isolated lines and sixth moment concern the chart laws alone. Step 2 gives $`\|A_Q\|_{6/5}=O_{A,K}(Q^{-5/6})`$ against the sixth norm $`O(\sqrt Q)`$ there. A fixed hit contributes on an interval of primes because $`I_v`$ is an interval, so maximal partial sums suffice. Both block estimates are summable on dyadic blocks. The fixed-test approximation errors use Step 2 before prime averaging. These checks give the same independence of the first moment for all unshifted finite grid tests. The claim is applied only on the sublist selected by (5), for which (7) holds.

10. **Step 10 [uses 4,6–9].** For the shifted tests use [Shifts §2](../../archive/legacy/grid-remainder/shifts.md#2-prime-dilations-of-the-nonzero-classes). The zero classes reduce to Step 9, including their fixed rational columns and bounded convergent shears. The products of nonzero classes, after subtracting their mean, give conditionally independent centered terms after prime dilation with finitely many primes omitted. As in that reference the conditioning includes all zero-class terms at the fixed set of primes. These tests are periodic at a common level, and (7) with the fourth norm block bound of Step 8 applies. Expanding linear combinations recovers $`\mathbb E X H=o(1)`$ on the selected sublist, contradicting (5). This proves Step 4 and the theorem.
