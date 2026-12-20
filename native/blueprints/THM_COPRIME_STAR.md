# THM_COPRIME_STAR

[THM_COPRIME_STAR](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_COPRIME_STAR].** Let $`V`$ consist of $`N-1`$ distinct pairwise coprime positive integers, $`N\ge 5`$. We exclude $`L(V)=1/N`$ at $`N=7,11,13`$ and obtain just $`\{1,3,4,7\}`$ at $`N=5`$. This is nonattainment. It assumes no LRC bound and does not exclude smaller values.

**Step 2.** Suppose equality. At any maximizing time $`x`$ two speeds attain opposite phases $`\pm 1/N`$ since the lower envelope has opposite active slopes. Thus $`Nx`$ is integral by coprimality, and the denominator is exactly $`N`$ by either active phase. So no speed is divisible by $`N`$. Every unit $`j\bmod N`$ gives another maximizing time $`j/N`$, forcing all unit classes among the speeds. Every integer $`1\le d<N`$ divides some speed by testing $`1/d`$. In particular there is a unique even $`e`$, with $`2d\mid e`$ whenever $`2d<N`$.

**Step 3 [2].** Necessarily $`N`$ is a prime power or twice an odd prime. For distinct prime factors $`p,q`$, if $`N/(pq)>1`$, multiples of $`N/p,N/q`$ in $`V`$ must be the same speed. If $`N=pq`$ with both odd, $`p,q`$ both divide $`e`$. Each case is impossible.

**Step 4 [2].** Now suppose $`N=p`$ prime. Write $`H=\max V`$. At $`1/2+1/(pe)`$ the even speed has distance $`1/p`$, and this time has denominator different from $`p`$ since $`e\ge4`$. Hence some odd speed exceeds $`(p-2)e/2`$. Thus $`H`$ is odd. Label each speed $`v_i`$ by $`i\equiv v_i H^{-1}\pmod p`$. Each $`1\le i<p`$ occurs once, $`v_1=H`$, $`v_h=e`$ for some $`h\ne 1`$. Put $`\alpha_i=v_i/H`$, so $`0<\alpha_i<1`$ for $`i\ne1`$, $`\alpha_h<2/(p-2)`$.

**Step 5 [2,4].** For any $`D\mid e`$, put $`w_i=v_i H^{-1}\bmod D`$. Thus $`w_1=1`$, $`w_h=0`$, all others units. For all integers $`j,s`$ and real $`y`$ with $`psH^{-1}/D+y/H\notin\mathbb Z`$ (inverse modulo $`D`$), some $`i`$ satisfies

```math
\left|\alpha_i y-ji+p s w_i/D\right|_{p}<1, \qquad |x|_p=\min_{l\in\mathbb Z}|x-pl|.
```

Indeed take the time $`-J/p+s\lambda/D+y/(pH)`$ with $`JH\equiv j\bmod p,\ \lambda H\equiv1\bmod D`$. This cannot maximize. If $`H>2p`$, every $`y=t/2`$, $`1\le t\le2p`$ integer, is allowed, since integrality would give $`H\mid t`$.

**Step 6 [5, multiplicative growth].** From any $`v_i>2`$ take $`s=0,j=i^{-1}\bmod p,y=2/\alpha_i`$. Some label $`l`$ gives an integer $`a\equiv l/i\bmod p`$ with

```math
1\le a,\qquad (a-1)v_i<2v_l<(a+1)v_i.
```

In fact $`a\ge2`$, since $`a=1`$ forces $`l=i`$ and violates strictness. Starting from $`H`$, any $`k`$ such steps satisfy $`\prod(a-1)<2^k`$ by telescoping, hence $`\prod a<4^k`$. The labels through step $`\lfloor\log_4 p\rfloor`$ are all distinct since the partial products are increasing positive integers below $`p`$. These steps exist since the speed after $`j`$ positive steps exceeds $`H/2^j`$, and $`H>(p-2)e/2\ge 2(p-2)>2\sqrt p`$. In particular $`v_2>H/2`$.

**Step 7 [5, exact search].** For $`(p,D)=(5,2),(7,2),(11,2),(13,6)`$, $`D\mid e`$. Suppose $`H>2p`$. Impose all $`2p^2D`$ tests in Step 5 with $`j,s`$ modulo $`p,D`$ and $`y=t/2`$ as above. Eliminate tests already won by label 1. For each possible $`h`$ solve the finite open constraints over the other $`\alpha_i,w_i`$ with only the restrictions in Steps 4–5. For fixed $`i,w_i`$ a test admits the intervals

```math
\frac{2(c-D)}{tD}<\alpha_i<\frac{2(c+D)}{tD},
  \quad c\equiv jiD-p s w_i\bmod pD,\quad -D<c<(p+1)D.
```

Cut the allowed open range of $`\alpha_i`$ by every such endpoint. Only open cells need be retained since any finite set of strict tests simultaneously won persists on a neighborhood. Cell choices include the unit choice, or zero if $`i=h`$.

**Step 8 [7].** The exact [oracle](../oracle.py) stores label domains as bit sets. A test vanishes when one domain is contained in its winning mask. Otherwise if zero or one labels can win, fail or intersect the sole domain with its winning mask. Repeat until stable. For a pending test branch over its winning labels, imposing the first winner in the branch order and excluding earlier ones. This exhausts the possibilities, shrinking some finite domain strictly at each branch. The four searches including all $`h`$ return empty in $`3,5,745,3941`$ nodes respectively. Thus $`H\le2p`$, impossible for $`p\ge7`$ since $`e\ge12`$. At $`p=5`$ the exact oracle enumerates all four-element sets of height at most ten under coprimality, leaving just Step 1's equality.

**Step 9 [8, THM_COPRIME_NEAR_BRANCHES].** For $`n=7,11,13`$, assuming pairwise coprime LRC at all sizes $`<n`$, there are therefore only effectively bounded pairwise coprime $`n`$-sets with $`L(V)<1/n`$. Indeed the unbounded case would require a coprime equality base of size $`n-1`$.

**Step 10 [barrier to using just $`D=2`$].** At $`p=13`$, $`h=8`$, let

```math
(\alpha_i^{-1})_{i=1}^{12}=
  (1,24/13,35/13,1241/364,57/13,171/52,52,52,342/65,57/13,6317/1820,1213/364).
```

These ratios from Adversary satisfy Step 5 for $`D=2`$, every $`s,j`$, even for all real $`0<y\le13`$. The oracle sorts the intervals $`(\alpha_i^{-1}(c-2),\alpha_i^{-1}(c+2))`$ in $`2y`$ for each of the 26 choices, adjoining any strictly overlapping next interval from the right endpoint of the covered prefix. An initial interval may start at zero. The right endpoint exceeds 26 each time. The initial sign of the left endpoint is independent of the positive ratio, so this persists under sufficiently small perturbations with $`\alpha_1=1`$.

**Step 11 [10].** Actual pairwise coprime lists meeting these tests can even have $`L`$ arbitrarily close to $`1/2`$. Choose any prime $`q>13`$. Take a positive integer vector $`A`$ proportional to the displayed $`\alpha`$. Choose positive integers $`b_i\equiv i\bmod13`$, $`b_i\equiv1\bmod q`$, and modulo 27720 prescribe 0 at $`h`$ and 1 elsewhere. Make them pairwise coprime and $`b_i/A_i`$ distinct by choosing successively, prescribing 1 at every additional prime dividing a previous choice. Set $`v_i=R A_i+b_i`$ for large positive multiples $`R`$ of $`13\cdot27720 q`$ and all nonzero $`A_i b_j-A_j b_i`$. Any common prime divides $`R`$ and would divide both corresponding $`b`$'s. The labels in Step 4 and required divisibilities hold. The ratios approach $`\alpha`$, and time $`(q-1)/(2q)`$ gives clearance at least $`(q-1)/(2q)`$. Thus the translations at a divisor beyond two in Step 8 have genuine force.
