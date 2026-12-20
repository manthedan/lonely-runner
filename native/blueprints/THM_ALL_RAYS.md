# [THM_ALL_RAYS](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [uses OBJ_PROFINITE_LIMIT]. Fix primitive pairwise nonparallel integer rows $`L_i=(m_i,n_i)`$, $`1\le i\le k`$. Let $`a_{i,N}`$ be unary bits on $`\mathbb Z`$ with weak density limits $`\bar a_i`$ under $`n\mapsto(n/N,n)`$ in $`\mathbb R\times\widehat{\mathbb Z}`$, using mass $`1/N`$. On a bounded open real input region, and with any open finite residue restrictions, suppose $`\prod_i a_{i,N}(L_i(v))=0`$ apart from $`o(N^2)`$ primitive $`v\in\mathbb Z^2`$ there. Then almost everywhere on the corresponding real and primitive profinite inputs $`u`$,

```math
\min_i b_i=0\quad\text{or}\quad \sum_i(1-b_i)\ge2,\qquad b_i=\bar a_i(L_i(u)). \tag{1}
```

The statement still holds when restricted to the zero set of any subsequential joint density, without the $`o(N^2)`$ hypothesis. We use the latter form for vanishing additional rays.

Step 2 [uses 1 setup]. Sample $`v`$ uniformly on a large scaled box containing the region. Independently sample $`h`$ uniformly on the multiples of $`J!`$ in $`[1,N/J]`$, with $`J\to\infty`$ sufficiently slowly. Pass to a weak limit of

```math
\left((v/N,v),\ (a_{i,N}(L_i(v)+l h))_{i,l\in\mathbb Z}\right),
```

where the second index ranges over $`\mathbb Z`$ and $`1\le i\le k`$. Conditionally on almost every base $`u`$, the binary sequences have a joining invariant under $`T_i^{L_i(r,s)}`$ for every integer pair $`(r,s)`$, where $`T_i`$ is shift. Indeed replacing $`v`$ by $`v+h(r,s)`$ has vanishing boundary cost and leaves the limiting base unchanged.

Step 3 [uses 2]. At this base each coordinate at time zero has mean $`b_i`$, and any two distinct times of that coordinate have product expectation $`b_i^2`$. For the latter fix $`J`$ and $`l\ne l'`$. Complete $`L_i`$ to an integral unimodular basis. Use the two shifted arguments and the other basis coordinate as variables. This linear change has determinant $`\pm(l-l')`$, so its image including $`J!\mid h`$ is specified by finitely many congruences. The normalized correlation against a continuous real and finite-cylinder base test therefore tends to the integral with the two bits replaced by their weak densities. This follows by product convergence in the new variables and the null real boundary of the transformed box. In original variables the two densities are evaluated at $`L_i(u)+l w`$ and $`L_i(u)+l'w`$ with $`w`$ independent uniform in $`[0,1/J]\times J!\widehat{\mathbb Z}`$. As $`J\to\infty`$ both approach $`\bar a_i(L_i(u))`$ in $`L^1`$ by translation continuity and bounded pushforward densities. Diagonalize over countably many times and a dense family of tests.

Step 4 [uses 2–3]. Conditional on the base, the expectation of the product of time-zero bits is the joint weak density. Primitivity can be imposed afterwards by cutting common primes at $`P`$, with error $`O(1/P)+o(1)`$ from the integer box by summing over common divisors and discarding the origin. Thus this expectation vanishes on the specified region by countable exhaustion with closed interior boxes. At almost every such base pass to an ergodic component of the joining. The product remains zero there. For each coordinate the averages over $`0,d,\ldots,(H-1)d`$ tend in mean square before decomposition to $`b_i`$ for each $`d\ge1`$, since their variance is at most $`1/H`$. By the mean ergodic theorem and disintegration (or a common subsequence with summable errors), this holds on almost every component for every $`d`$. Its individual shifts are ergodic by primitivity. If $`k=1`$ this proves (1) directly. For $`k=2`$ invariance along the kernel of one row and this mean-square convergence give independence of the time-zero bits.

Step 5 [uses 4]. For $`k\ge3`$ and any bounded real functions $`|g_i|\le1`$ of their respective sequences on the ergodic joining,

```math
\left|\int\prod g_i\right|^{2^k}\le
  \left(\prod_{i=2}^k |\det(L_1,L_i)|\right)\|g_1\|_{U^k(T_1)}^{2^k}.
```

Here $`U^j`$ denotes the Host–Kra seminorm. For one function the squared mean is $`U^1`$ squared. For the induction act along $`(n_k,-m_k)`$, fixing $`g_k`$. Cauchy and the mean ergodic theorem bound the squared integral by the limiting average over $`l=1,\ldots,H`$ of the joined integrals of $`g_i\cdot T_i^{l\det(L_i,L_k)}g_i`$ for $`i<k`$. Apply Jensen and induction. Bounding the resulting average of nonnegative seminorm powers on this subsequence by $`|\det(L_1,L_k)|`$ times the full average gives the claim by the defining recursive identity of the seminorms. Negative steps give the same seminorm by invariance.

Step 6 [uses 5]. Replace the time-zero bits by their conditional expectations on the respective $`Z_{k-1}`$ factors. This keeps the product integral zero by Step 5 and [Host–Kra, Lemma 4.3](https://sites.math.northwestern.edu/~kra/papers/convnil.pdf#page=14). By [their Structure Theorem 10.1](https://sites.math.northwestern.edu/~kra/papers/convnil.pdf#page=46) these factors are inverse limits of nilsystems. Approximate by conditional expectations on finite stages to arbitrary $`L^1`$ accuracy. The projected joining is ergodic with Haar marginals. Each projected function still has mean $`b_i`$ on every connected component since the component is invariant by some power and Step 4 holds. Approximate each by continuous functions into $`[0,1]`$ retaining these means exactly. On each component blend the approximation towards zero or one to restore its mean, costing at most the original $`L^1`$ error again.

Step 7 [uses 6, LEM_NIL_PENCILS]. If (1) fails, choose fixed $`\tau>0`$ with $`b_i\ge\tau`$ and $`\sum_i(1-b_i)\le2-\tau`$. The joined product integrals at all approximating continuous stages have a common positive lower bound by LEM_NIL_PENCILS. Their limit is zero by the telescoping $`L^1`$ estimate. This contradiction proves (1).

Step 8 [application]. For $`V_N\subset[1,CN]`$ with $`p_N(V_N)=o(1)`$ consider for $`z>0`$ the frame

```math
X=mx+nz,\qquad Y=(m+tX)/z \qquad(m,n\in\mathbb Z).
```

Use the nonzero rows in $`|X|\le C, |Y|\le1`$ modulo sign. Along any primitive ray with primitive row $`L_i`$ and $`d_i`$ eligible positive multiples, take $`a_{i,N}(v)=1`$ when none of $`|v|,\ldots,d_i|v|`$ belong to $`V_N`$. Pass simultaneously to weak density limits for all $`d_i`$, a countable list. For almost every real frame and primitive profinite input, some ray activates with certainty or total activation probability is at least two. The conclusion also holds almost everywhere in the real and profinite inputs for **every** $`t`$ in a fixed strict cell of rows.

Step 9 [uses 1,8]. Indeed cover the strict frame locus by countably many bounded open product boxes in $`(x,z,t)`$ of constant row list with $`z`$ bounded away from zero. Only boundedly many rows need checking on each compact box. For primitive $`v=(a,q)`$ with $`(a/N,q/N)`$ there, choose $`j a\equiv1\bmod q`$. At time $`j/q+t/(Nq)`$ every hit is precisely a listed row $`m a+n q`$ up to sign, since $`m`$ is chosen modulo $`q`$ to give $`|m+tX|\le q/N`$. Joint misses therefore give missed intervals of length $`\gg N^{-2}`$. Their overlap multiplicity is bounded by reduced-fraction spacing and the bounded number of $`a`$ in a fixed residue modulo $`q`$ in the box. Hence at most $`o(N^2)`$ primitive inputs miss, giving Step 8. Interior zero-activation rays can be dropped at the given base by a union bound, using Step 1's joint-density version.
