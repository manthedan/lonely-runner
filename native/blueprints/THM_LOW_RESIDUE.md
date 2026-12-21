# [THM_LOW_RESIDUE](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [finite tests]. There exist absolute $`D,A,n_0\in\mathbb N`$ and $`\eta,c>0`$. Let $`n\ge n_0`$, $`|V|\le(1+\eta)n`$ for distinct positive integer speeds. Suppose all but at most $`\eta n`$ lie in some arithmetic progression of step $`g\ge1`$, arbitrary offset and at most $`(3+\eta)n`$ terms. Define $`W=\{1\le w\le3n:gw\in V\}`$ and $`W_m=W\cap[1,3mn/D]`$.

- Qualify $`j=1`$ if for all integers $`1\le d,m\le D`$,

```math
\left||W_m\cap d\mathbb Z|-|W_m|/d\right|\le\eta n.
```

- Qualify $`j=2,3`$ respectively if $`|W\setminus j\mathbb Z|\le\eta n`$.

For each qualified $`j`$, with $`r_{jg}=|jg[1,n-1]\setminus V|`$,

```math
p_n(V)\ge \frac c{n^2}
  \left[r_{jg}-\log^* n-A(1+(|V|-n)_+)\right]_+^2. \tag{1}
```

All exceptional speeds and the step itself may have arbitrary height. In particular every hypothetical nongrid almost cover up to $`3n`$ has a fixed-size positional bias in the multiples of a bounded divisor, and a fixed positive fraction outside each of the multiples of two and three.

Step 2 [compactness]. Take $`A`$ at least the cutoff of THM_QUADRATIC_ISOLATION and at least $`1/\xi`$ there. If the claim fails, choose successive failures for $`D=l!,\eta=1/l,n_0=l,c=1/l`$ and a fixed qualified $`j`$ by extraction. Necessarily $`p_n(V)\to0`$. Retain only positive terms of the progression and take its first such term as offset $`h`$. It has positive terms since the whole set has size at least $`(1-o(1))n/2`$ by the union bound. The miss measure of the full progression is at most $`p_n(V)+2\eta`$. Apply [Replacement §9](../../archive/legacy/bounded-height/replacement.md#9-translation-of-the-progression) to get $`g\mid h,\ h/g=o(n)`$. Thus $`|V|-|W|=o(n)`$. Deleting these exceptions and scaling to $`W`$ preserves vanishing miss measure by the same union bound and circle invariance.

Step 3 [divisor test, uses THM_DIVISOR_PROFILE]. For $`j=1`$ pass to a weak profinite-real limit for $`W`$. Each rational endpoint in $`[0,3]`$ occurs eventually in all the tested partitions, and all boundaries have zero limiting mass by domination by Lebesgue measure. The tests give (1) of THM_DIVISOR_PROFILE by equality of all prefix integrals. Hence $`r_g=o(n)`$.

Step 4 [other tests, uses THM_CASE2_ALL_HEIGHT]. For $`j=2,3`$ delete all terms outside $`j\mathbb Z`$ and divide by $`j`$. This gives an almost-cover up to $`3n/j`$ with size $`\le n+o(n)`$. Case 1 is excluded by THM_TWO_SIDED_NEAR_UNIT_SAT since $`3/j<2`$. Case 2 gives the unit grid up to $`o(n)`$ edits since $`3/j<2`$. Hence $`r_{jg}=o(n)`$.

Step 5 [uses 2–4]. In every failure the bracket in (1) is strictly positive, so $`s=r_{jg}-\log^* n>A`$ and $`|V|\le n+\xi s`$. Apply THM_QUADRATIC_ISOLATION directly to the original $`V`$, using $`r_{jg}=o(n)`$. This contradicts failure as $`c\to0`$.

Step 6 [checks]. The qualified_prefix replay checks 270 scaled grids, 3,240 prefix counts, 540 divisibility tests and 42 exact deletion and rescaling bounds.
