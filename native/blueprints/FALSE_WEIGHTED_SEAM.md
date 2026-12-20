# FALSE_WEIGHTED_SEAM

[FALSE_WEIGHTED_SEAM](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_WEIGHTED_SEAM].** For $`0<s<1`$ let $`W(s)`$ be the infimum of $`\sum_m |S_m|/M`$ over positive integer moduli $`M`$ and finite systems of sets $`S_m\subseteq\mathbb Z/M`$, $`m\ge1`$. Unlisted sets are empty. For every real $`\theta`$ and every primitive pair $`(i,j)\bmod M`$ require

```math
\exists m\ge1,\ n\in\mathbb Z:\quad
|m\theta-n|<s,\qquad mi+nj\in S_m.
```

The equivalent convention with $`+n`$ in the inequality follows by negating $`j`$.

**Step 2 [1].** Take $`M=4`$ and

```math
S_1=S_3=S_5=S_7=\{1,3\},\qquad
S_2=S_6=\{0\},\qquad S_4=\{0,2\},\qquad S_8=\{2\}.
```

The cost is $`13/4`$. For $`0\le\theta\le1`$ let $`v_{ij}`$ be the least $`|m\theta-n|`$ over allowed pairs with $`0\le n\le m`$. Then

```math
\max_\theta v_{ij}(\theta)=
\begin{cases}
  2/9 & j\text{ odd},\\
  2/11 & j=0,\\
  1/9 & j=2.
\end{cases}
```

This finite identity is certified in Step 3. Numerators outside that range give distance at least one. Subtracting an integer from $`\theta`$ changes $`i`$ by a multiple of $`j`$ and preserves primitivity. Thus the strict coverage threshold for these masks is exactly $`2/9`$. Throughout $`2/9<s<4/17`$, including $`s=3/13`$, one has $`W(s)\le13/4<1/s-1`$.

**Step 3 [2].** At a positive interior maximum of the minimum of finitely many absolute affine functions with nonzero slopes, some active slopes have opposite signs. Otherwise moving slightly increases all active functions with a positive gap to the others. Thus it suffices to evaluate the endpoints and $`(n+k)/(m+r)`$ for pairs $`(m,n),(r,k)`$ in the list. The [oracle](../oracle.py) checks 540 candidate angles across 12 primitive pairs using their 260 admissible pairs $`(m,n)`$.

**Step 4 [1].** For any finite nonempty list $`R`$ of positive integer speeds, if $`L(R)<s/M`$, assigning just $`S_{Mq}=\{0\}`$ for $`q\in R`$ works. Indeed at any $`\theta`$ take $`q\in R`$ and $`a\in\mathbb Z`$ with $`|q\theta-a|<s/M`$, then $`n=Ma`$ works regardless of the marks. Hence $`W(s)\le |R|/M`$. In particular every such list of small positive clearance $`L`$ satisfies $`|R|L\ge(s-L)W(s)`$, by choosing $`M=\lceil s/L\rceil-1`$ when $`L<s`$. A uniform lower bound on $`sW(s)`$ therefore also yields an unrestricted asymptotic clearance bound for large lists.
