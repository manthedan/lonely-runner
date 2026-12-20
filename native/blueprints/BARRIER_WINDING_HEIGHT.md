# [BARRIER_WINDING_HEIGHT](../claims.jsonl) — sharp winding length on a primitive triple

AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_W12C_TEST_DEPTH, THM_W12C_WINDING_DUAL].** For distinct positive integer speeds of maximum $`H`$, the sufficient length $`B_*`$ for every sign is at most $`2H-1`$. Indeed every primitive two-speed relation has length at most that. Equality occurs for every $`H\equiv2\bmod4`$, $`H\ge6`$, even on pairwise coprime triples. The obstructing sign is realized in an open chamber, the successful shorter tests use the winding from that chamber, and every proper restriction admits strict half phases at clearance $`1/4`$.

2. **Step 2 [uses 1].** Take $`V=(1,H-1,H)`$, sign $`(-,+,+)`$ and intervals $`[1/2,3/4]`$, $`[1/4,1/2]`$, $`[1/4,1/2]`$. Write the phases $`x,y,z`$. The integer $`x+y-z`$ lies in $`[1/4,1]`$, so feasibility requires

```math
(x,y,z)=P=(3/4,1/2,1/4).
```

But $`(H-1)x-y=(3H-5)/4`$ would be nonintegral. The last two intervals are passed strictly at $`t=3/(8H)`$. For the first and either other interval use that $`(1/2,3/4)`$ has length greater than the reciprocal of either other speed.

3. **Step 3 [uses 2].** Use $`d=(3H-6)/4`$ and $`t=(d+7/16)/(H-1)`$. This gives $`x=3/4-9/(16(H-1))`$, $`y=7/16`$, $`z=x+y-1`$, strictly inside the prescribed halves before imposing clearance. Every relation has the form

```math
m=j(H-1,-1,0)+l(1,1,-1),
  \qquad j,l\in\mathbb Z.
```

The phase winding $`w(m)=m\cdot(x,y,z)`$ equals $`jd+l=m\cdot P-j/4`$.

4. **Step 4 [uses 1,3].** For $`\|m\|_1<2H-1`$, we have $`|j|H=|m_1-m_2|\le\|m\|_1`$. When $`j=0`$, the corner $`P`$ witnesses the test $`w(m)\in m\cdot\text{box}`$. Otherwise negate $`m`$ if needed to get $`j=1`$. Then $`l>1-H`$, since at and below $`1-H`$ the length is at least $`H+|l|`$. Thus $`m_1=H-1+l\ge1`$. Decreasing the first coordinate of $`P`$ by $`1/(4m_1)`$ witnesses the test. This verifies every shorter relation with a common winding, proving equality in Step 1. The corner displacement may depend on the relation.

5. **Step 5 [exact check].** The oracle checks all $`6\le H\le150`$, $`H\equiv2\bmod4`$, by enumerating the relation parameters through length $`2H-1`$. The only failures at that length or below for the displayed winding are $`\pm(0,-H,H-1)`$. Ordinary unsigned clearance is not obstructed by this calculation.
