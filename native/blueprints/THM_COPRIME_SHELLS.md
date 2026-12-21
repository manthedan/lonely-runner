# Coprime clearance by dyadic intervals

[THM_COPRIME_SHELLS](../claims.jsonl) · AI-assisted proof for independent review.

For all sufficiently large $`n`$, every set of $`n`$ distinct pairwise coprime positive integer speeds has

```math
\Pr_t\left(\min_{v\in V}\|vt\|>(1+\eta)/n\right)\ge n^{-B}
```

for absolute constants $`\eta>0`$ and $`B<\infty`$. Here $`t`$ is uniform modulo one, $`\|x\|`$ is distance to the nearest integer, and $`L(V)=\max_t\min_{v\in V}\|vt\|`$. [Exact checks](../oracle.py) cover interval clipping, the dyadic average and the small-modulus choice. [Prime fibers](THM_PRIME_FIBERS.md) gives a second proof with a weaker divisibility hypothesis.

**Step 1 [polynomial-height, Theorem 1].** Write $`n=|V|`$ for a set of distinct pairwise coprime positive integer speeds. There are absolute $`c>0`$ and integer $`C\ge1`$ such that for all large $`n`$, if $`p_n(V)=\Pr(\min_{v\in V}\|vt\|>1/n)<c`$, more than $`51n/100`$ speeds are at most $`A=n^C`$. Indeed use [Theorem 1](../../archive/legacy/polynomial-height/README.md#results) with $`N=n`$ and any one fixed tolerance, say $`1/2`$. The extracted list has gcd one.

**Step 2 [elementary].** $`L_h=\operatorname{lcm}(1,\ldots,h)\ge2^{h-1}`$. Every $`h\binom{h-1}j`$ divides $`L_h`$. At each prime power $`d`$ the factorial valuation summand is $`\lfloor h/d\rfloor-\lfloor j/d\rfloor-\lfloor(h-1-j)/d\rfloor\in\{0,1\}`$, zero for $`d>h`$. Summing the $`h`$ inequalities $`h\binom{h-1}j\le L_h`$ gives $`h2^{h-1}\le hL_h`$.

## A. Strict clearance for all sufficiently large coprime lists

**Step 3 [1,2].** Assume $`L(V)\le1/n`$. Then $`p_n(V)=0`$. The time $`1/2`$ forces a unique even speed $`e`$. For $`2d<n`$, time $`1/(2d)`$ gives $`2d\mid e`$, since every nonzero residue has clearance at least $`1/(2d)`$. Thus $`e\ge2L_{\lfloor(n-1)/2\rfloor}\ge2^{800}A`$ for all sufficiently large $`n`$.

**Step 4 [3].** Pick $`j`$ uniformly from $`0,\ldots,799`$, then $`t=1/2+x`$ with $`x`$ uniform on $`[0,a_j]`$, $`a_j=2^{-j}/(8A)`$. Every speed at most $`A`$ is odd and safe. Each remaining $`v`$ is safe if $`T_j=v a_j<1/4`$ since $`e a_{799}\ge1/4`$. On all other scales its conditional hit probability at radius $`1/n`$ is at most $`(2/n)(1+1/T_j)`$ by splitting a phase interval of length $`T_j`$ into unit periods and at most one partial period. The sum of $`1/T_j`$ over those scales is at most $`8`$ by geometric growth. Union over fewer than $`49n/100`$ speeds costs at most $`(98/100)(1+8/800)<1`$, a contradiction. Thus $`L(V)>1/n`$.

## B. Polynomial measure at a radius strictly above $`1/n`$

**Step 5 [1].** Set $`\eta=\min(c/4,1/200)`$ and $`r=(1+\eta)/n`$. If $`p_n(V)\ge c`$, increasing the radius costs at most $`2\eta`$ in measure, so $`\Pr(\min_{v\in V}\|vt\|>r)\ge c/2`$. Otherwise take the core in Step 1.

**Step 6 [2,5].** Choose $`q\ge2`$ with $`q=O_C(\log n)`$ such that every multiple of $`q`$ in $`V`$ is at least $`2^{400q}A`$. If there is no even speed or $`e\ge2^{800}A`$, take $`q=2`$. Otherwise take $`q=2d`$ for some $`d\le 2+\lceil\log_2(2^{800}A)\rceil`$ with $`2d\nmid e`$. Such a $`d`$ exists by Step 2. No speed is then divisible by $`q`$.

**Step 7 [6, OBJ_COPRIME_SHELLS].** Now $`r<1/(2q)`$ for large $`n`$. Pick $`j`$ uniformly from $`0,\ldots,J-1`$, $`J=400q`$, then $`t=1/q+x`$ with $`x`$ uniform on $`[0,a_j]`$, $`a_j=2^{-j}/(4qA)`$. Every $`v\le A`$ stays at distance at least $`3/(4q)`$ from the integers. If $`T_j=v a_j<1/(2q)`$ then $`q\nmid v`$ by Step 6, so this $`v`$ is safe as well. On other scales a hit costs at most $`2r(1+1/T_j)`$, with $`\sum_{T_j\ge1/(2q)}1/T_j\le4q`$. The total hit probability is below

```math
2(49/100)(201/200)(1+4q/J)<199/200.
```


**Step 8 [5,7].** In the second case sampling density is at most $`1/a_{J-1}`$, giving Lebesgue probability at least $`a_{J-1}/200`$. Since $`J=O_C(\log n)`$, this and the first case give for some absolute $`B<\infty`$ and all sufficiently large $`n`$

```math
\Pr_t(\min_{v\in V}\|vt\|>(1+\eta)/n)\ge n^{-B}.
```

The constants rely on the polynomial-height theorem. No effective cutoff for small lists is asserted.
