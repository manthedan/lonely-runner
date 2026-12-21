# THM_DIGIT_SHADOW

[THM_DIGIT_SHADOW](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_DIGIT_SHADOW].** Let $`p`$ be an odd prime and

```math
D=(p+1)/(2p^2)>1/(2p-1),\qquad R=1/(2p).
```

For integral nonzero rows $`v_i`$ on a torus, none zero modulo $`p^2`$, with shifts $`c_i\in p^{-2}\mathbb Z`$, let $`n`$ be their number and $`d`$ their rational rank. Suppose $`n-d\le2p-3`$. If **no rational line contains $`p`$ rows** then some point of denominator a power of $`p`$ simultaneously gives $`\|v_i x+c_i\|\ge D`$.

For nonempty lists put $`B=\max v_p(M)`$ over the nonzero order-$`d`$ minors $`M`$ of the original array. The denominator can be taken dividing $`p^{B+2d+2}`$. Below $`D`$, the continuous clearance of any exceptional list is exactly that of a single parallel class.

**Step 2 [1].** Permit two kinds of requirements in a recursive instance. Active ones have radius $`D`$ and shifts in $`p^{-2}\mathbb Z`$. A shadow has radius $`R`$ and an arbitrary shift. Require every row nonzero modulo $`p^2`$, every shadow nonzero modulo $`p`$, and the same rational rank excess and line cap as in Step 1. When any rows are dropped the excess cannot increase. At each stage remove redundant variables by unimodular integral column operations putting a basis for the primitive integral kernel last. These operations preserve the ideal of maximal minors, all row contents and all rational proportionalities.

**Step 3 [2, THM_WITT_RANK].** Call rows nonzero modulo $`p`$ light, all others heavy. Stop when the light rank modulo $`p`$ is $`d`$, the heavy count is at most $`p-1`$, and light multiplicities per projective direction modulo $`p`$ are at most $`p-1`$. In this case apply [Witt Rank](THM_WITT_RANK.md) Steps 1–8 on the grid of denominator $`p^2`$. Indeed the joint rank is $`d`$, and if there are any heavies their excess is at most $`p-2`$. For a heavy shift $`c_i`$ use the unique forbidden high output modulo $`p`$ whose centered representative, after multiplying by $`p`$ and adding $`p^2 c_i`$, lies in $`[-(p-1)/2,(p-1)/2]`$ modulo $`p^2`$. Round each shadow shift to a nearest multiple of $`1/p^2`$. The loss of $`1/(2p^2)`$ leaves $`R`$.

**Step 4 [2–3].** Otherwise there is a coordinate choice with at most $`p-1`$ outsiders, meaning rows whose last entry is nonzero modulo $`p`$. If the light rank is deficient take that coordinate along a common kernel vector. Otherwise, if at least $`p`$ rows are heavy, take it annihilating $`d-1`$ independent light rows. If at least $`p`$ light rows have the same direction, include that direction among the $`d-1`$ annihilated independent ones. This last case requires $`d\ge2`$ by the rational line cap. At least $`p+d-2`$ rows are then annihilated. Each choice uses a vector normalized to have one entry one, so lifts to a unimodular column operation.

**Step 5 [4].** In the compressed problem replace each non-outsider $`v=(b,a)`$ by $`(b,a/p)`$ with unchanged shift and kind. Drop every outsider shadow. An outsider active row instead leaves its shadow

```math
(p b,a),\qquad p c-1/2.
```

These operations are a common invertible rational transformation followed by individual nonzero scalings. They preserve rational proportionality. Row contents cannot gain factors of $`p`$.

**Step 6 [5].** Given a compressed solution $`(X,z)`$, try $`(X,(z+j)/p)`$ for $`j\bmod p`$. Non-outsiders keep their phases. An outsider shadow forbids at most one digit, since its open bad arc has length $`2R=1/p`$. For an outsider active row the $`p`$ phases have constant multiple by $`p`$ equal to $`p b X+a z+p c`$ modulo one. Two of the phases could be strictly closer than $`D`$ to zero only if this multiple were strictly closer than $`pD-1/2=R`$ to $`1/2`$ modulo one. Its shadow excludes precisely this. Thus at most $`p-1`$ digits are lost in all.

**Step 7 [4–6].** Give active rows weight two and shadows weight one. Define the potential to be the maximum over all rational row bases of the sum of their weights plus the $`p`$-valuation of the gcd of their maximal minors. For an empty basis use zero. Initially this is at most $`B+2d`$. In Step 5 temporarily keep deleted shadows, transforming them like outsider active rows but assigning weight zero. On every old basis the weight loss is the number of outsiders in it and the valuation gain is that number minus one, by the determinant after Step 2. Every surviving new basis extends to one of these temporary bases. Its potential contribution is no greater than that of the extension by nonnegative weights and Laplace expansion of the determinant along its rows. Therefore the potential drops by at least one. Step 3 plus one factor $`p`$ for every lift proves the grid bound.

**Step 8 [1, volume lemma].** If a rational parallel class has $`h\ge p`$ rows, fix a point maximizing the clearance on that class, then vary in the identity component of its kernel. Every subset of remaining rows of restricted rank $`s\ge1`$ has size at most $`s+2p-2-h\le(p-1)s`$. Since $`2D(p-1)<1`$, the [volume lemma](../../archive/legacy/torus-lines/volume.md#appendix-a-a-lower-bound-on-the-measure-of-avoidance) clears those rows strictly beyond $`D`$. This proves the exceptional assertion, also for arbitrary shifts and contents. In the homogeneous case, if all rows of the class are nonzero modulo $`p`$, the class itself clears at $`1/p`$.

**Step 9 [precision obstruction].** For any $`s\ge2`$ take a positive even $`h`$ prime to $`p`$, for example $`2\operatorname{lcm}(1,\ldots,p-1)`$. For $`1\le j\le 2p-2`$ put $`h_j=1`$ except $`h_p=h`$. Take the rows

```math
(j,h_j p^s),\quad 1\le j\le 2p-2,\qquad (0,1).
```

They generate $`\mathbb Z^2`$, are pairwise nonparallel and satisfy Step 1 with $`B=s+1`$. At denominator dividing $`p^s`$ the first group has phases $`j x_1`$. The $`2p-1`$ points $`j x_1`$ including $`j=0`$ have a gap at most $`1/(2p-1)`$, strictly less since that denominator is impossible here. A difference of indices gives the offending row. At denominator $`p^{s+1}`$, take $`x=(0,(p^s+1)/p^{s+1})`$ for clearance at least $`1/p`$. In particular the coefficient of $`B`$ in the exponent of Step 1 cannot decrease.

**Step 10 [9, pairwise coprime speeds].** Choose an integer $`A>h p^s`$, congruent to one modulo $`p^{s+1}`$, divisible by $`2h`$ and all primes at most $`2ph`$ except $`p`$. Use $`n=2p-2`$ speeds

```math
u_j=A j+h_j p^s,\quad 1\le j\le 2p-2.
```

They increase strictly. Only $`u_p`$ is even, it is divisible by $`h`$, and it alone is divisible by $`p`$, just once. A common prime on two labels other than $`p`$ divides their index difference by eliminating $`A`$. For a pair involving $`u_p`$ that prime divides $`p-hj`$. Thus it divides $`A`$, impossible on a speed of index different from $`p`$.

**Step 11 [9–10].** Again every denominator dividing $`p^s`$ fails **ordinary LRC** at $`1/(n+1)`$, by Step 9 with $`x_1=A t`$. At $`1/p^{s+1}`$ the phases for $`j\ne p`$ are $`1/p+j/p^{s+1}`$, between $`1/p`$ and $`1/2`$; the other phase is $`h/p+1/p^s`$ modulo one and gives distance at least $`(p-1)/p^2\ge D`$. Yet the list has continuous clearance at least $`1/2-1/(2h)`$: choose $`t=b/A`$ with $`p^s b\equiv A/2+A/(2h)\bmod A`$. This is an obstruction to bounded digit depth alone.

**Step 12 [checks].** The [oracle](../oracle.py) constructs 288 shifted plane witnesses using 1,296 compressions, with 720 shadows formed and later discharged. It checks 96 pairwise-coprime examples and 7,370 failures through the preceding digit depth.
