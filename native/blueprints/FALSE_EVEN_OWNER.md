# [FALSE_EVEN_OWNER](../claims.jsonl) — fixing the even weight

AI-assisted proof for independent review.

1. **Step 1 [uses EX_EVEN_OWNER].** For pairwise coprime positive speeds $`V`$ of size $`k`$, with exactly one even speed $`e`$, fix its weight $`p_e=2/(k+1)`$ in a strictly positive probability vector. Consider

```math
E_p(t)=\sum_i p_i\|v_i t-1/2\|^2/v_i^2.
```

   Even with $`2\operatorname{lcm}(1,\ldots,\lfloor(k+1)/2\rfloor)\mid e`$, every odd speed can be uniquely nearest to the origin with distance strictly below $`1/(k+1)`$ at some global minimizer.

2. **Step 2 [uses 1].** Take $`V=(4,9,13)`$ and $`p=(1/2,x,1/2-x)`$ where $`x`$ is the root of $`352x^2-676x+81=0`$ in $`(128/1000,129/1000)`$. By reflection it suffices to minimize on $`[0,1/2]`$. For each cell with left endpoint $`l`$ cut by the multiples of $`1/v_i`$, put $`c_i=(\lfloor lv_i\rfloor+1/2)/v_i`$ and $`T=p\cdot c`$. On the closed cell

```math
E_p(t)=(t-T)^2+\sum_i p_i c_i^2-T^2.
```

   The least constant term is $`23/36608-5x/1716`$. The two minimizing cells, indexed by $`936l=104,312`$, have $`1872T=225+96x,675+80x`$ respectively. Both critical points are interior. At them the unique nearest speeds are $`9,13`$ respectively, both closer than $`1/4`$. The ordinary unsigned clearance is $`7/22`$.

3. **Step 3 [uses 1–2].** With rational weights and ties allowed, take $`V=(4,5,7,9,11)`$ and $`p=(944,275,441,567,605)/2832`$. Here only the even weight and pairwise coprimality are prescribed. The least constant term is $`5/5664`$ and is attained at interior critical points $`1/8,3/8`$ in the cells starting at $`3080/27720,10080/27720`$. The nearest speed sets there are $`\{7,9\},\{5,11\}`$ with distances $`1/8<1/6`$. Ordinary unsigned clearance is $`4/15`$.

4. **Step 4 [exact certificate].** The [oracle](../oracle.py) function `verify_even_owner` enumerates all 12 and 16 cells respectively. For Step 2 it substitutes $`x^2=(676x-81)/352`$ to compare the constant terms by affine signs at both isolating endpoints. Within a cell nearest speeds maximize $`|v_i(T-c_i)|`$. The winning signed residual has constant sign on the isolating interval, so comparison with both signs of each competing affine residual also reduces to the endpoints.
