# [FALSE_TWO_SHIFTED_LEAVES](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [hypothesis under test]. Let $`0<x<N<z`$, $`(x,z)=1`$, $`2N<q=x+z<3N`$. Suppose $`V\subset[1,q)`$ omits $`x,z`$, $`|V|\le N`$. At every time $`x^{-1}/q+t/(Nq)`$ with $`|t|\le4`$, some $`v\in V`$ has $`\|v(x^{-1}/q+t/(Nq))\|\le1/N`$, with inverse taken modulo $`q`$. Test whether $`V`$ must contain both $`2x`$ and $`z-x`$.

Step 2 [uses EX_SHIFTED_PAIR]. For $`N=6,x=4,z=11`$ take $`V=\{3,5,7,9,12,13\}`$, omitting $`2x`$. For $`N=7,x=6,z=11`$ take $`V=\{7,10,12,13,16\}`$, omitting $`z-x`$.

Step 3 [checks]. In either case use the intervals with endpoints $`(-q-kN)/v,(q-kN)/v`$ over all $`v\in V`$ and integers $`k\equiv v x^{-1}\bmod q`$ with $`|k|\le q+4v`$. By multiplication these cover only blocked times. The shifted_deletions check sorts the exact rational intervals and extends the covered prefix from $`-4`$ to at least 4, taking 15 extensions across the two examples.
