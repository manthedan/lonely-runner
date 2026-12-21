# Excluding progressions chosen after dilation

[Statements and proof index](README.md)

Use $`B`$ and $`K`$ as in [the local theorem](local.md), with $`y`$ uniform nonzero. Fix $`C>0`$. We prove the following upper bound for the largest intersection of a random short slice with **any** progression in the field of length at most $`CN`$, using integer representatives in that slice.

**Lemma.** Put $`Q=\lfloor hK\rfloor`$ and $`U=yB\cap[1,Q]`$. Then

```math
\mathbb E_y\ \sup_{P}
|U\cap P|/h=o(1), \tag{8a}
```

in either of these two settings.

* $`h\ge N^\epsilon`$ for a fixed $`\epsilon>0`$ and $`P=\{b j:1\le j\le CN\}`$.
* $`h/\sqrt N\to\infty`$ and $`P=\{a+b j:1\le j\le CN\}`$.

Here $`h\le N`$ and $`a,b`$ are arbitrary field elements. We omit $`b=0`$ since it costs at most one. All bounds apply equally to $`h`$ depending on $`N`$ and satisfying the indicated condition along every subsequence.

## 1. The two alternatives

Suppose $`|U\cap P|\ge\eta h`$ for fixed $`\eta>0`$. For each member $`u`$ in the intersection take its corresponding pair $`(j,u)`$ in the box $`[1,CN]\times[1,Q]`$. This gives points of a translate of a determinant-$`p`$ lattice, with

```math
u\equiv a+bj\pmod p.
```

If the points have affine rank two, the pair sums of these points are in a doubled box and have affine rank two in another translate of the same lattice. There are at most $`O_C(NQ/p)=O_C(h)`$ such sums.
Indeed triangulate their hull, using all the points. Each nondegenerate triangle has area at least half the determinant and the number of triangles is at least the number of points minus two. Consequently

```math
|U\cap P|^4\le E_+(U)\, |(U\cap P)+(U\cap P)|\ll_C h E_+(U).
```

This case has probability $`o(1)`$ by [local sparsity](local.md). For $`a=0`$ the same proof applies with the origin added first if this gives rank two. Thus it suffices to handle points on a line, which we may assume goes through the origin in the first setting.

We use the following observation repeatedly. For any fixed $`C_1`$ a given nonzero field ratio has $`O_{C_1}(1)`$ representations $`i/j`$ with $`i,j`$ nonzero coprime signed integers of maximum absolute value at most $`C_1 N`$. Indeed all points lie on its determinant-$`p`$ lattice in that square. If they span the plane then apply the same triangulation bound with the origin added. On a line there are at most two primitive points.

## 2. Pairs

The expected number of distinct pairs $`u,v\in U`$ with integer ratio of reduced height at most $`C_1N`$ is

```math
\ll_{C_1} h N^{o(1)}. \tag{9}
```

Write $`u/v=i/j`$ in lowest terms, $`i,j>0`$, and $`t=\max(i,j)`$. For each pair of labels with that field ratio, there are at most $`Q/t`$ eligible values of $`y`$. Thus the expectation is at most

```math
\frac{Q}{p-1}
\sum_{i,j} r_B(i/j)/t
  \ll_{C_1} \frac Qp\sqrt{E_\times(B)\log N},
```

by Cauchy–Schwarz, bounded multiplicity for the primitive ratios and summing $`1/t^2`$ in the square.
 Here $`r_B(x)=|B\cap x B|`$. Points on a line through the origin have every pair counted in (9), since their ratios equal the ratios of the $`j`$ coordinates. This finishes the first setting, using also the uniform integrability of $`|U|/h`$ from the local theorem.

For the translated assertion, we will also need a bound on the expected number of distinct pairs in $`U`$ with $`\gcd(u,v)>L`$. For fixed $`L\ge1`$ this number is

```math
O(h^2/L)+o(h^2). \tag{10}
```

Indeed gcds greater than $`h`$ cost $`o(h^2)`$ by (9). For each $`L<d\le h`$ count all pairs of multiples of $`d`$. By the interval variance estimate from [Broad tests §3](broad.md#3-dilation-moments), their expected number is at most

```math
O(h^2/d^2)+(h/d)N^{o(1)}
```

since there are $`\lfloor Q/d\rfloor\gg\sqrt p`$ available multiples. Summing proves (10).

## 3. Triples on an affine line

Let $`u_1,u_2,u_3`$ be distinct members of $`U`$ whose three points lie on such a line, with $`\gcd(u_1,u_2)\le L`$. We bound the number of all triples with these properties, taking the union over the progressions.

Use labels $`v_1,v_2,v_3\in B`$ with $`u_\ell\equiv y v_\ell`$. The ratio of the two integer differences $`u_2-u_1,u_3-u_1`$ equals that of the corresponding index differences. Thus

```math
u_2-u_1=g i,\qquad u_3-u_1=g j,
  \qquad
  \frac{i}{j}\equiv\frac{v_2-v_1}{v_3-v_1}\pmod p,
```

where $`i,j`$ are coprime and nonzero with $`t=\max(|i|,|j|)\le CN`$, $`1\le g\le Q/t`$. Fix this label triple and one such primitive choice. We have

```math
u_1\equiv g i v_1/(v_2-v_1)\pmod p,\qquad
1\le u_1\le Q.
```

The number of possible $`(g,u_1)`$ is

```math
O(Q^2/(pt)+L).
```

Indeed these points lie in a lattice of determinant $`p`$. If they span the plane, triangulate with the origin added. Otherwise $`\gcd(g,u_1)\le\gcd(u_1,u_2)\le L`$ allows at most $`L`$ positive multiples on the line. Each $`(g,u_1)`$ determines $`y`$.

There are $`O_C(N^3)`$ label triples with primitive choices counted by §1. The sum of $`1/t`$ over these tuples is $`O_C(N^{5/2})`$. Indeed for $`t>\sqrt N`$ use the total bound. For each $`i,j`$ with $`t\le\sqrt N`$ at most $`O(N^2)`$ possibilities occur since $`v_1,v_2`$ determine $`v_3`$. Hence the total expected number of triples is

```math
O_C\left(\frac{Q^2N^{5/2}}{p^2}+\frac{L N^3}p\right)
  =O_C(h^2\sqrt N+L N)=o_L(h^3).
```

By (10), except with probability $`O_\eta(1/L)+o(1)`$, there are fewer than $`\eta^2 h^2/4`$ pairs of gcd larger than $`L`$. Thus an intersection of size at least $`\eta h`$ on an affine line forces $`\gg_\eta h^3`$ counted triples, and has negligible probability by first taking $`N`$ and then $`L`$ large. This proves the lemma by uniform integrability.

## 4. Applied to the broad tests

Let $`T=\lfloor N^\sigma\rfloor`$ for fixed $`0<\sigma<1`$ and take $`e`$ uniform in $`(T/2,T]`$. One can select **after seeing $`y`$** any field progression $`P_y`$ of length at most $`CN`$. For

```math
W=yB\cap P_y\cap[1,TK]
```

we have

```math
\mathbb E_y\Pr_e(W\cap e[1,K]\ne\varnothing)=o(1) \tag{11}
```

if $`\sigma>1/2`$, and for all $`\sigma>0`$ if the progressions begin at their step. In (11), $`e`$ is independent of $`y`$.

In fact $`\Pr(n\in W)\le |B|/(p-1)\ll1/K`$ pointwise. Choose $`0<\beta<\sigma-1/2`$ in the translated case, or $`0<\beta<\sigma`$ in the centered case. For each $`d\le N^\beta`$ put $`h=T/d`$. The slice $`W_d`$ of (7) in [Visible witnesses](witnesses.md) lies in

```math
((y/d)B)\cap(P_y/d)\cap[1,hK].
```

By (8a) its expected size is $`o(h)`$ uniformly. This contradicts (7) on any subsequence where (11) fails.
