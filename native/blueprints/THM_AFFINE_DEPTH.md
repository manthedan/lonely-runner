# THM_AFFINE_DEPTH

[THM_AFFINE_DEPTH](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_PAIR_DEPTH].** For odd prime $`p`$ put

```math
L=\lceil\sqrt p\rceil,\qquad D=(p+1)/(2p^2),\qquad R=1/(2p).
```

Let $`m`$ nonzero integral rows $`v_i`$ in any dimension have rank $`r`$ modulo $`p`$ with

```math
m-r\le2p-24L.
```

Assume at most $`p-1`$ in each **rational** direction. Allow arbitrary real shifts $`c_i`$ and arbitrary row contents. Write $`\nu`$ for the minimum $`p`$-valuation of the entries, and let $`s`$ be the maximum $`\nu`$ of a row or a nonzero pair wedge, with zero for the empty list. Then there exists $`X`$ of denominator dividing $`p^{s+4}`$ with

```math
\|v_i X+c_i\|\ge D
```

for all $`i`$. Here $`D>1/(2p-1)`$. The depth uses only individual rows and pairs, independently of the dimension.

**Step 2 [uses THM_DIGIT_SHADOW].** Use the active and shadow constraints of [Digit Shadow](THM_DIGIT_SHADOW.md) Steps 2,5–6, allowing arbitrary shifts throughout. Active constraints have radius $`D`$, and shadows have radius $`R`$ and light row (nonzero modulo $`p`$). Initially every row is active. Let $`k`$ count the rows divisible by $`p`$, all active, and let $`t`$ be maximum projective multiplicity of the light rows, zero if none. Use $`r,m`$ for the current mod-$`p`$ rank and size, counting both kinds.

If the list is empty we are done. If all rows are rationally parallel then there are at most $`p-1`$. For maximum row valuation $`J`$ a uniform point of denominator dividing $`p^{J+2}`$ fails each test with probability at most $`2D`$, since each image mesh is an integral refinement of $`1/p^2`$ and the bad intervals are open. Thus there is a witness.

**Step 3 [uses 2, THM_AFFINE_RANK].** Suppose $`k+t\le p-8L`$. Again take a uniform point of denominator dividing $`p^{J+2}`$. For valuation $`\ge2`$ require its constraint now. For valuation one require instead

```math
\|p(v_i X+c_i)-1/2\|\ge R.
```

The failure probability here is at most $`1/p`$, since $`J\ge1`$ when such a test is present. These $`k`$ requirements hold together at some point by the same union bound.

Now add $`Y/p^2`$. All higher valuation tests stay solved. Each valuation-one constraint forbids at most one residue of $`(v_i/p)Y`$ modulo $`p`$. Indeed two forbidden phase values among a translate of the $`1/p`$ mesh would force the displayed distance strictly below $`pD-1/2=R`$. The light constraints forbid at most $`p+1`$ consecutive residues, so apply [Affine Rank](THM_AFFINE_RANK.md) Steps 6–10. The joint rank with these heavy tests is at least $`r`$ and their count at most $`k`$. This proves feasibility within the same depth. We can also stop if $`k=0`$ and $`t\le p-1`$ by its Step 1.

**Step 4 [uses 2–3].** Otherwise use a projective direction achieving $`t`$ as first axis of the mod-$`p`$ row space, abbreviating a row $`(b,v)`$ with first coordinate $`b`$ and remaining row $`v`$. This uses unimodular column operations by scaling a representative to have an entry one. Retain the $`k+t`$ rows with $`p\mid v`$. When $`t=0`$ take an empty first block and retain every row. Replace each retained row by $`(b,v/p)`$ with unchanged shift and kind.

Call all other rows outsiders. Drop outsider shadows and convert each outsider active to a shadow

```math
(p b,v),\qquad p c_i-1/2.
```

This is one invertible rational change followed by individual scalings, preserving all parallelisms on surviving rows. All shadows are still light. Before dropping outsider shadows (temporarily give them the same row transformation) the rank is at least $`r`$. Indeed the projected outsider parts span rank $`r-1`$ when $`t>0`$, with the first coordinate supplied by a retained light. If $`t=0`$ the comparison is automatic. Dropping rows cannot increase size minus rank. Thus all starting hypotheses persist.

**Step 5 [uses 4, THM_WITT_RANK].** From a solution $`(X_1,Z)`$ to the new problem take

```math
(X_1,(Z+y)/p)
```

for a vector $`y`$ modulo $`p`$. The retained rows are unchanged in phase. Every outsider excludes at most one value of $`v y`$ modulo $`p`$ by Step 3's mesh test and its shadow, or immediately by the radius $`R`$ for an outsider already a shadow. The outside list is empty when $`t=0`$. Otherwise the number of these tests minus their rank is at most

```math
m-k-t-(r-1)<p-16L+1,
```

so [Witt Rank](THM_WITT_RANK.md) Step 2 solves them. The lift costs at most one digit.

**Step 6 [uses 2–5].** Write $`a_i=1`$ for active and zero for shadow rows. In rational rank at least two take the potential

```math
V=\max_{v_i\wedge v_j\ne0}
\big(\nu(v_i\wedge v_j)+a_i+a_j\big).
```

Unimodular operations preserve it. In Step 4 every nonzero wedge drops in valuation by at least one under the common column scaling, before individual scalings, since at most one column is kept fixed. Each factor $`p`$ on a surviving outsider is paid for by dropping its weight from one to zero. Thus $`V`$ decreases strictly, initially bounded by $`s+2`$. At $`V=0`$ all rows are shadows and any mod-$`p`$ coincidences of directions come from rational proportionality. Thus Step 3 stops the recursion.

After $`j`$ steps the terminal maximum row valuation satisfies $`J\le s+2-j`$. Indeed in rational rank at least two $`J\le V`$ by taking any nonparallel partner. If the last step leads to rank one, shadows have valuation zero and each remaining active row had a nonparallel partner before that step, so its earlier valuation was at most the previous potential minus one. Retained valuations cannot increase. The initially parallel case is immediate. Therefore $`j+J+2\le s+4`$ and Steps 2–5 prove the claim.

**Step 7 [slope of the depth bound, uses 1].** For any prime $`p`$ with $`p\ge24L+2`$ and integer $`s\ge0`$, take zero shifts and rows

```math
(1,p^s j)\ (0\le j<p),\qquad (0,p^s),\qquad (0,1),
```

omitting the last when $`s=0`$. These meet Step 1 with that $`s`$, including the rational cap. On the grid $`p^{s+1}`$ the vertical test forces $`p^s X_2`$ to have order $`p`$. The first group then has minimum distance at most $`1/(2p)<D`$. At depth $`s+2`$ use

```math
X_1=D,\qquad X_2=((p^s-1)/2+D)/p^s.
```

The first group has representatives $`(j+1)D\in[D,1-D]`$, and both vertical tests clear. Thus coefficient one on $`s`$ cannot be lowered even for rows generating the full lattice. The additive constant need not be sharp.

**Step 8 [checks].** The replay checks the precise double obstruction at 8,184 mesh offsets, then verifies 36 translated systems with 84 reverse lifts, 24 dropped shadows and 18 initially all-divisible systems. It checks the Step 7 witnesses at nine prime and valuation pairs.
