# THM_FACTOR_SAMPLES

AI-assisted proof for independent review.

[Card](../claims.jsonl) · [OBJ_BRANCH_SQUARE](../objects.yaml)

1. **[THM_BRANCH_TRANSPORT, Step 2](THM_BRANCH_TRANSPORT.md)** Keep its $`\ll_*`$ convention, allowing $`D^{o(1)}`$ losses. The bins $`Y`$ at $`dt`$ each have $`\gg_*H/L`$ distinct integer multipliers $`m/d`$ of size $`\asymp_* M/D`$ into the bins $`W`$ with neighboring cells allowed. If $`M/D`$ is slightly below one round up to one within the stated slack. Thus $`J=|Y|\ll_*KD`$ satisfies

```math
J^2(H/L)^2\ll_* J |W| (M/D)^2,\qquad J\ll_* K(L/D)^2
```

by (1) there and Cauchy, since $`J M/X`$ saves a power. This step works whenever $`KM/X`$ saves a power and $`M`$ dominates all $`d`$ up to $`D^{o(1)}`$.

2. **[1, THM_BRANCH_TRANSPORT]** If $`L\ge D^\delta`$ for fixed $`\delta>0`$, pass to a subsequence. By Step 1 and Branch Transport $`H=N^{o(1)}`$. At each row fix any $`m_0`$ in its list. For each $`d`$ choose the most frequent $`g=(m,m_0)`$ among $`m`$ divisible by $`d`$. There are $`\ll_*1`$ choices of $`g`$ at that row. Retain one $`g=g_t`$ for $`\gg_* L`$ labels $`d`$, each with $`\gg_* H/L`$ of its original $`m`$ having this gcd. Thus $`g_t=M N^{o(1)}`$ by the ratio hypothesis. Make the positions of $`(d,g_t)`$ common to the retained $`d`$ for $`\gg_*K`$ rows, retaining $`\gg_*L`$ labels per row by pigeonholing among $`2^k\ll_*1`$ choices. On these rows restrict $`g_t\asymp G`$ dyadically. Each reduced $`d'=d/(d,g_t)`$ has $`\ll_*1`$ preimages by the divisor bound on $`g_t`$. Put $`D'`$ equal to the product of the remaining dyadic prime scales. Thus $`\gg_* L`$ distinct $`d'\asymp_*D'`$ remain at each row, and $`D'\ge D^{\delta-o(1)}`$. Retain the union of the corresponding $`m`$. Its size is $`\asymp_* H`$ by divisors, and $`m'=m/g_t`$ is divisible by the associated $`d'`$.

3. **[1,2]** Put $`M'=M/G=N^{o(1)}, X'=X/G, K'=K/G^2`$. Group these rows by $`g_t t`$ at mesh $`1/X'`$, giving $`J`$ occupied bins. Each group contains $`\ll_*G^2`$ rows by branch counting and spacing. The representative of each bin has $`\gg_* H`$ labels $`m'`$ sending it to $`W`$ up to $`\ll_*1`$ neighbors. Since $`J\ll_* K`$ and $`J M'/X'=J M/X`$ saves a power, (1) of Branch Transport gives

```math
J^2 H^2\ll_* J |W| (M')^2,\qquad J\ll_*K'.
```

Thus $`\gg_* K'`$ groups contain $`\gg_* G^2`$ rows. At each of these keep one row's data for the representative. An assignment $`(q,U)`$ at mesh $`1/X'`$ covers all the old rows of a covered group at $`(gq,D^{o(1)}U)`$ for some $`g\asymp G`$ per old row. The total numerator bound on old rows from the assignments multiplies both the parameter $`K'`$ and the cost by $`\ll_*G^2`$. Dividing by the minimum group size preserves the assignment bound up to $`N^{o(1)}`$. Apply Step 1 with $`M',D'`$ to the representatives and get $`\ll_* K'(L/D')^2`$ target bins for $`d'`$ at mesh $`D'/X'`$.

4. **[THM_PRODUCT_PATH_INPUT]** [Product Residuals, Paths](../../archive/legacy/product-residuals/paths.md) holds for $`D'=N^{o(1)}\to\infty`$ beating polynomial divisor counts and arbitrary polynomial $`K',X'`$ with $`(K')^3/(X')^2`$ saving a power. Indeed replace the threshold $`N^{.01}\sqrt K`$ by $`N^\eta \sqrt{K'}`$ with $`0<\eta`$ fixed sufficiently small, and the divisor-height cutoff by a sufficiently large polynomial. The constants and divisor losses per move remain $`(D')^{o(1)}`$, hence $`N^{o(1)}`$ after $`O(\log N/\log D')`$ steps. The three required savings in §4 are $`K'/B^2,\ K' B/X',\ B^2/X'`$ where $`B=N^{\eta+o(1)}\sqrt{K'}`$, followed by the same mixed estimate at $`(K')^3/(X')^2`$. One may replace $`K'<1`$ by one within subpower losses since bins exist. Here $`(K')^3/(X')^2=K^3/(X^2G^4)\le N^{-c+o(1)}`$, so the extended lemma contradicts Step 3.
