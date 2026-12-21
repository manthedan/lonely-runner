# Translated progressions in a list with no dense centered grid

[THM_AFFINE_QUARTER](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [THM_AFFINE_MEDIAN].** There is an absolute $`\eta>0`$ with the following property. Fix any $`k,C\ge1`$. There exist $`D<\infty`$ and $`\xi>0`$, depending only on $`k,C`$, such that for all sufficiently large $`N`$ the following holds. Let $`V`$ contain at most $`N`$ distinct positive integers. If

```math
p_N(V)<\xi,\qquad \sup_{g\ge1}|V\cap g[DN]|<\xi N,
\tag{1}
```

then for every union $`A`$ of at most $`k`$ translated arithmetic progressions of lengths at most $`CN`$,

```math
M(V\setminus A)\ge 3/2+\eta,\qquad
M((V\setminus A)\cap[B/D,DB])\ge1+\eta. \tag{2}
```

Use the original election of [Affine Scale Cut](THM_AFFINE_SCALE_CUT.md) also in $`M`$ on sublists. One may take $`B`$ to be **any ordinary median of the entire list**, simultaneously for all the choices of $`A`$. In particular if $`|V\cap A|\ge(1/4-\eta/4)N`$ and $`p_N(V)<\xi`$, some centered grid of length $`DN`$ contains at least $`\xi N`$ speeds. No bound on speeds or translates is assumed.

**Step 2 [1].** Otherwise, with $`\eta>0`$ less than half the constant in [Affine Median](THM_AFFINE_MEDIAN.md), take $`D\to\infty`$, $`\xi\downarrow0`$, $`N\to\infty`$, and lists failing the conclusion. Extract the decomposition $`G\sqcup W`$ of Affine Scale Cut. For completeness take successively one progression of length $`jN`$ maximizing the number of unassigned labels at stage $`j`$, and assign its new labels. Extract the limiting proportions $`\rho_j`$ for all stages and take an increasing cutoff sufficiently slowly that the sum of absolute size-fraction errors through the cutoff tends to zero. The assigned list $`G`$ is tight since $`\sum_j\rho_j\le1`$. Every progression of length $`C'N`$ meets the remainder $`W`$ in limiting upper proportion at most $`\rho_j`$ for each fixed $`j\ge C'`$, hence zero.

**Step 3 [2].** Apply Affine Median. All such $`A`$ together have a uniform bound $`o(N)`$ on their individual intersections with $`W`$. The limits for $`m,\mu`$ therefore imply both bounds of (2) with a fixed finite ratio $`D'`$ around the **weighted** median of $`W`$, by choosing continuity endpoints. The latter interval contains more than half of $`N`$ labels since $`m_v\le 2/N`$. Every ordinary median lies in that interval, so replacing $`D'`$ by $`(D')^2`$ suffices around any such median. This contradicts the choice $`D\to\infty`$. The final assertion follows from $`M(V\setminus A)\le2|V\setminus A|/N`$.

**Step 4 [checks].** The [exact replay](../oracle.py) integrates finite smoothing kernels, checks their diagonal costs, verifies the clipping identity for unequal lengths, and tests the two median conventions on weighted lists. The stationary limit and its absolute gap use the arguments in Affine Median.
