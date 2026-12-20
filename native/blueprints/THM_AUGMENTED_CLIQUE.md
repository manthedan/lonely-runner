# THM_AUGMENTED_CLIQUE

[THM_AUGMENTED_CLIQUE](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_AUGMENTED_CLIQUE].** Let $`q\ge4`$ and $`V`$ consist of $`q-1`$ distinct positive integers, none equal to 1. Put $`W=V\cup\{1\}`$. In the graph on $`\mathbb Z`$ with positive distances $`W`$, a clique is primitive if its differences have gcd one. Then $`L(V)\ge1/q`$ in any of the following cases.
* A primitive clique of size $`m`$ with $`3m\ge2q+5`$.
* Any clique of size $`q`$.
* Any clique of size $`q-1`$ when $`q\ge8`$.

Consequently a failure of OPEN_W14C_UNIVERSAL_RUNG contradicts the stronger clique conjecture in [Barajas and Serra, Conjecture 2](https://dmtcs.episciences.org/articles/3391/download#page=2). No conjecture is used as input.

**Step 2 [1].** Normalize a clique by translation and division by its difference gcd $`g`$ to a set $`A`$ of size $`m`$ with endpoints $`0,H`$. Its positive differences $`D`$ have size $`r\ge m-1`$, with $`gD\subseteq W`$. We give an elementary proof of the small-difference implication

```math
2r+1<3m-3\quad\Longrightarrow\quad H+m\le2r+1.
```

Assume the premise. Project $`A`$ to $`B`$ of size $`m-1`$ in $`G=\mathbb Z/H\mathbb Z`$. This set contains zero and generates $`G`$. We have $`|A-A|\ge |B-B|+m`$, since zero has the three lifts $`0,\pm H`$ and each nonzero $`b\in B`$ has lifts $`b,b-H`$. Thus $`B-B=G`$ suffices.

**Step 3 [2].** Otherwise among nonempty $`X\subset G`$ with $`X+B\ne G`$ minimize $`\kappa=|X+B|-|X|`$, then minimize $`|X|`$. Translate $`X`$ to contain zero. The negative complement $`Y=-(G\setminus(X+B))`$ has $`Y+B`$ disjoint from $`-X`$ and hence boundary at most $`\kappa`$. Thus $`2|X|+\kappa\le H`$. Also $`\kappa\le|B|-1`$ by testing a singleton. If a translate $`X'`$ meets $`X`$, then

```math
|(X\cup X')+B|\le 2(|X|+\kappa)-|B|<H.
```

The union and intersection are feasible and their boundaries sum to at most $`2\kappa`$ by inclusion-exclusion. Thus the intersection minimizes and $`X=X'`$ by minimal size. This makes $`X`$ a subgroup.

**Step 4 [2–3].** Write $`t=|X|`$, let $`B`$ occupy $`c`$ cosets and put $`\Delta=ct-|B|`$. Then $`\kappa=(c-1)t`$, so testing $`-B`$ gives $`|B-B|\ge(2c-1)t-\Delta`$. Some difference of occupied cosets is unoccupied, since otherwise their images in $`G/X`$ form a generating subgroup and $`X+B=G`$. Two such cosets contain at least $`2t-\Delta`$ elements of $`B`$ together. Choosing one lift per element, their integer differences give at least $`2t-\Delta-1`$ distinct integers by the elementary sumset inequality on the line. They project to at most $`t`$ classes disjoint from $`B`$. Adding this extra lift count to Step 2 gives

```math
2r+1\ge (2c-1)t-\Delta +m+t-\Delta-1=3m-3,
```

a contradiction. This proves Step 2.

**Step 5 [1].** If $`H\ge2`$ and $`\rho=|V\cap[2,H]|`$ satisfies $`H\le4\rho-2(q-1)`$, consider the nonempty interval

```math
[1/(2q),(q-1)/(qH)].
```

It clears all these $`\rho`$ speeds at $`1/q`$. Each $`v>H`$ forbids length strictly below $`2/(qH)`$, since every relevant nearest integer $`j`$ has $`1\le j<v/H`$ and costs at most $`2/(qv)`$. The interval length is at least $`2(q-1-\rho)/(qH)`$. Thus clearance follows, also when there are no outsiders.

**Step 6 [2–5].** If $`g=1`$ and $`3m\ge2q+5`$, then $`2r+1\le2q+1<3m-3`$. Hence

```math
H\le2r+1-m\le4r-2q-2\le4\rho-2(q-1)
```

by $`2r+m\ge3m-2`$ and $`\rho\ge r-1`$. This gives the first case, including $`m=q\ge5`$ and $`m=q-1\ge7`$.

**Step 7 [2].** If $`r=m-1`$, then $`A=[0,m-1]\cap\mathbb Z`$. Indeed $`A`$ contains each positive difference and repeated subtraction of its least positive member forces the progression, with step one by normalization. For $`m=q=4`$, $`g=1`$, this yields $`V=\{2,3,v\}`$ with $`v\ge4`$. The interval $`[1/8,1/4]`$ clears 2 and 3, and its image under multiplication by $`v`$ has length at least $`1/2`$, too large to fit inside any open forbidden arc.

**Step 8 [2,7].** For $`m=q=r=4`$, $`g=1`$, the difference one occurs. If at an end, reflect as needed to write $`A=\{0,1,j,H\}`$. For $`j=2`$, the two differences $`H-1,H-2`$ imply $`H\le4`$. For $`j>2`$, $`j-1`$ uses the sole additional difference outside $`A`$, so $`H-1=j`$, and $`V=\{j-1,j,j+1\}`$. Otherwise $`A=\{0,a,a+1,H\}`$ with $`a\ge2`$ and $`b=H-a-1\ge2`$. Then $`a,a+1,b,b+1`$ share two slots below $`H`$ in $`V`$, so $`a=b`$. In all these cases $`H\le3\min V`$, and $`1/(4\min V)`$ works.

**Step 9 [2–4,7].** Suppose $`g>1`$, so $`r\le q-1`$. If $`m=q`$, then $`r=q-1`$ and $`V=g[1,q-1]`$ by Step 7, cleared at $`1/(gq)`$. For $`m=q-1`$ with $`q\ge8`$ and $`r=q-1`$, Step 2 gives $`H\le q`$. Thus $`V/g`$ omits some $`j`$ from $`[1,q]`$. For $`j>q/2`$ take $`gt=1/j`$. For $`j\le q/2`$ take

```math
gt=(1+1/(2q))/j.
```

Multiples $`v/g=\ell j`$ have $`2\le\ell\le q`$ and clear. Nonmultiples have distance at least $`1/j-1/(2j)\ge1/q`$.

**Step 10 [7,9].** It remains that $`m=q-1`$, $`g>1`$, $`r=q-2`$. Here $`V=g[1,q-2]\cup\{w\}`$. If $`g\nmid w`$, use $`gt=1/q\bmod1`$. As $`t`$ runs through the $`g`$ lifts, $`wt`$ ranges over a coset of order at least two and cannot stay in the open forbidden arc. Otherwise $`w=gb`$ with $`b\ge q-1`$. Take $`gt=1/q`$ unless $`q\mid b`$, in which case take $`gt=1/q+1/(qb)`$.

**Step 11 [1–10].** If the augmented graph has chromatic number at most $`q`$, use that coloring, avoiding unit increment zero. Otherwise its chromatic number is $`q+1`$ by greedy coloring finite intervals and diagonal extraction. In every case of Step 1, take a clearing time $`t`$ and use $`\lfloor qnt\rfloor\bmod q`$ at integer $`n`$. Speed steps are nonzero because $`qvt\bmod q\in[1,q-1]`$, while unit increments use only two consecutive residues. Thus a failure gives a distance set $`W`$ of size $`q`$ with chromatic number $`q+1`$ and no clique of order $`q`$.

**Step 12 [checks].** The replay tests 3,971 small difference sets after normalizing a clique, including 3,934 primitive cases. It checks 190 distinct speed lists against the shared exact clearance routine and verifies the resulting periodic colorings. Additional tests cover 319 missing-speed parameters, 94,985 lifts or multiples, and 2,860 external arc bounds.
