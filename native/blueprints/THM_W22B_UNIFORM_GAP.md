# THM_W22B_UNIFORM_GAP

[THM_W22B_UNIFORM_GAP](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses THM_KEFF_BOUND, THM_W22B_PAR_GE_2]. Theorem.** For a nonempty finite set $`V`$ of positive integers write

```math
f(t)=\min_{v\in V}\|vt\|,\quad L=\max f,\quad
\bar L=\int_0^1 f,\qquad U(d)=\Pr(f<d),\quad R=L/\bar L
```

with uniform $`t`$ modulo one. Write $`K=k_{\mathrm{eff}}(V)`$. For **any** sequence of such sets the following are equivalent.

   * $`2KL\to1`$.
   * $`R\to2`$.
   * For some fixed real $`p>0`$, $`\mathbb E(f/L)^p\to1/(p+1)`$.
   * The law of $`f/L`$ tends to uniform on $`[0,1]`$.
   * Eventually each $`V`$ has the form $`\{g\}`$ or $`\{g,2g\}`$ with $`g`$ a positive integer depending on $`V`$.

   Thus outside the last two forms we have both $`\inf 2KL>1`$ and $`\inf R>2`$, without any height restriction. This resolves OPEN_W22B_NEAR_TILING and the strict asymptotic part of OPEN_W22B_PAR_GAP. The value of the sharp gap, including the proposed $`21/10`$ for $`R`$, is not determined.

2. **Step 2 [uses 1].** At each distinct center $`j/v\bmod1`$ keep the smallest speed giving that center. Its selector is nonincreasing under divisibility of $`\gcd(j,v)`$, since each smaller speed competes exactly when it is divisible by $`v/\gcd(j,v)`$. Then $`K=\sum_v\alpha_v`$ for the retained fractions of [Retained Size](THM_RETAINED_SIZE.md), by the primitive arcs formula. For $`n=|V|`$,

```math
K\ge\sum_{i=1}^n 1/i.
```

Indeed at the $`i`$th speed $`v`$ in increasing order avoid, for each earlier $`u`$, one prime divisor of $`v/\gcd(v,u)>1`$ in the numerator $`j`$. These distinct primes divide $`v`$. The surviving proportion is a product of at most $`i-1`$ factors $`1-1/p`$, at least $`\prod_{l=2}^i(1-1/l)=1/i`$ by ordering the primes.

3. **Step 3 [uses 1,2, THM_RETAINED_SIZE]. No near tilings as $`n\to\infty`$.** If $`2KL\to1`$ and $`n\to\infty`$, then $`L\to0`$. Take $`N=\lfloor1/L\rfloor`$. The count $`X`$ retained as in Step 2 at radius $`1/N`$ has

```math
X\ge1\ \text{almost surely},\qquad M=\mathbb EX=2K/N\to1.
```

Indeed the longest interval covers every rejected interval at its center, and level sets of $`f`$ have measure zero. Thus $`X\to1`$ in probability. Take a fixed sufficiently small $`\sigma>0`$ and $`h>0`$ with $`S_f=\sigma`$ by continuity. In (1) of Retained Size use $`A=2`$ and denote its change count by $`Y`$ to avoid collision with $`K`$. For all large $`N`$,

```math
\Pr(Y=1)\ge\mathbb E Y-\mathbb E[Y(Y-1)]\ge\sigma,
```

by choosing $`\sigma`$ before taking $`N`$ large. A single change forces unequal counts, impossible since both locations are uniform modulo one and both counts tend to one in probability.

4. **Step 4 [uses 1, THM_W22B_STAR_PROFILE].** For $`0\le x\le1`$,

```math
x\le U(xL)\le2KL x.
```

Consequently $`2KL\to1`$ implies the uniform-law assertion. So does saturation of any one of the moments in Step 1: the nonnegative difference $`U(xL)-x`$ then tends to zero in integral against $`px^{p-1}\,dx`$. Monotonicity of $`U`$ forces convergence to zero at each $`x`$, since a positive discrepancy persists to the right on an interval of comparable length. Conversely weak convergence gives all these moments by compact support. This includes the assertion on $`R`$ via $`p=1`$.

5. **Step 5 [uses 1].** Suppose the uniform-law assertion holds and $`n\to\infty`$. Then $`L\to0`$. Indeed $`\bar L\to0`$ since for each fixed $`d>0`$ almost all $`t`$ have some $`\|vt\|<d`$ in the sense that the probability tends to one. To see this, average a fixed continuous nonnegative bump of positive integral supported in $`\{\|x\|<d\}`$ over $`x=vt`$. The average tends in mean square to its integral, by uniform trigonometric approximation and orthogonality of the $`n`$ distinct frequencies $`hv`$ for each fixed nonzero integer $`h`$. Now $`\bar L/L\to1/2`$.

6. **Step 6 [uses 2–5, THM_RETAINED_SIZE].** Pass to a subsequence on which $`2KL\ge1+2\epsilon`$ for some $`0<\epsilon<1/2`$, possible by Steps 3–4. Fix small $`\eta>0`$ and take $`N=\lceil1/(\eta L)\rceil`$. The mean of the full retained count is at least $`(1+\epsilon)\eta`$ eventually. Keep whole labels until their mean first reaches $`(1+\epsilon)\eta`$, leaving their original selectors unchanged. Then

```math
(1+\epsilon)\eta\le M\le(1+\epsilon)\eta+2/N.
```

Their union is inside the event for $`U(\eta L)`$ up to a null set, so (2) of Retained Size with $`A=2`$ gives

```math
\liminf U(\eta L)\ge(1+\epsilon)\eta-O(\eta^{1+\gamma}),
  \qquad\gamma=1/10000.
```

Choose $`\eta`$ small enough in terms of $`\epsilon`$. This contradicts convergence to the uniform law.

7. **Step 7 [uses 1,4]. Bounded sizes.** If the final assertion of Step 1 fails, take a subsequence avoiding both forms. In view of Steps 5–6 it suffices to treat $`n`$ fixed. Extract so $`L\to L_*>0`$ (use $`L\ge1/(2n)`$), and for each pair of indices the speed ratio is fixed or its reduced height tends to infinity. Group by fixed ratios. Each group has the same joint law of its phases for the entire subsequence, since its speeds are a common integer times a fixed primitive tuple. At all sufficiently small fixed radii $`d>0`$ the group's union therefore has measure exactly $`2K_i d`$ for its own fixed effective size $`K_i`$. Indeed unequal rational centers of the fixed tuple have positive minimum separation.

8. **Step 8 [uses 4,7].** Across distinct groups two phases converge in law to independent uniform phases, by testing characters: there is eventually no vanishing nontrivial fixed integer combination of the two speeds. Their simultaneous hit probability tends to $`4d^2`$ by null boundaries. Thus if there are at least two groups,

```math
2d\sum_iK_i-4n^2 d^2
  \le \liminf U(d)\le\limsup U(d)
  \le 2d\sum_iK_i-4d^2
```

by Bonferroni on the groups for the lower bound and subtracting one cross pair for the upper. Convergence to the uniform law gives $`\lim U(d)=d/L_*`$ for each small fixed $`d`$. Divide by $`d`$ and take $`d\downarrow0`$ to identify $`2\sum_i K_i=1/L_*`$. Returning to a fixed $`d`$ violates the upper bound.

9. **Step 9 [uses 1–8, THM_W22B_PAR_GE_2].** One group would give constant $`R>2`$ by the equality classification, also impossible. Thus convergence to the uniform law forces the eventual two forms. Conversely each such set has $`2KL=1`$ directly, using $`K=1,L=1/2`$ or $`K=3/2,L=1/3`$. This proves all the equivalences. The two strict infima follow by taking minimizing sequences.

**Verification of the two profile inputs.** Here is a short check of the implications of THM_W22B_STAR_PROFILE and THM_W22B_PAR_GE_2 used below. Between consecutive endpoint crossings each connected component of the strict sublevel set for $`0<d<L`$ lifts to an interval with endpoints $`x-d/v`$ and $`y+d/w`$ at two fixed centers. Necessarily $`x\le y`$ since the opposite order would require each of the two endpoint intervals to be strictly wider than the other. Thus $`U(d)/d`$ is nonincreasing by continuity. Its value for small $`d`$ is $`2K`$, and $`U(L)=1`$.

If $`R=2`$, integrating $`U(xL)\ge x`$ forces equality everywhere, so $`2KL=1`$. Thus the longest arcs at the distinct centers tile at $`L`$. For any different speeds $`u,v`$, distinct centers of their raw arcs have separation at least $`L(1/u+1/v)`$, so $`\gcd(u,v)\ge L(u+v)`$ by the minimum positive separation. The singleton is immediate. Otherwise take $`a=\min V<H=\max V`$. The neighboring centers $`0,1/H`$ give $`L=a/(a+H)`$, whence $`a\mid H`$. Put $`r=H/a`$. The next center after $`1/H`$ is at most $`2/H`$ and cannot have winner $`H`$ since $`L<1/2`$. It therefore has the form $`1/w`$ with $`w<H`$. Contact gives $`w/a=r^2/(r+2)`$. Since $`L(a+w)>a/2`$, also $`a\mid w`$ (automatic if $`a=w`$). Thus $`r+2\mid4`$, forcing $`r=2`$. For $`a<v<2a`$ the same gcd inequality would give $`\gcd(a,v)>a/2`$, impossible. This proves the required finite classification.
