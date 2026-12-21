# The exact number of cubes just above the maximum

[Main results and proof index](README.md)

**Theorem.** Let $`G`$ be a finite abelian group of order $`n`$ satisfying one of the conditions in the table. Let $`P(A)`$ count ordered triples $`x,y,z`$ in $`G`$ with all seven nonempty subsums in $`A`$. The maximum size of a cube-free set is $`m`$ by the [containment theorems](README.md). For some absolute $`\epsilon>0`$ and every integer $`0\le k\le\epsilon n`$, the minimum of $`P(A)`$ over $`|A|=m+k`$ is as follows. Write $`G[2]=\{x:2x=0\}`$.

| Hypothesis | $`m`$ | $`h`$ | Minimum |
| --- | --- | --- | --- |
| Cyclic Sylow 2-subgroup, $`8\mid n`$, $`3\nmid n`$ | $`5n/8`$ | $`n/8`$ | $`6h^2k+24hk^2+2k^3`$ |
| Cyclic Sylow 2-subgroup, $`3\mid n`$ | $`2n/3`$ | $`n/3`$ | $`8h^2k+6hk^2`$ |
| Noncyclic Sylow 2-subgroup | $`3n/4`$ | $`n/4`$ | $`42h^2k+\lambda k^3`$ |

In the third row $`\lambda=0`$ for $`|G[2]|>4`$. For $`|G[2]|=4`$ we have $`\lambda=4-|(2G)[2]|`$. In the first row **every minimizer** consists of all the odd and four modulo eight elements, together with any $`k`$ elements in just one of the two classes two or six modulo eight. We describe all other minimizers in §3. The interval constant $`\epsilon`$ from removal is not explicit.

The small-excess restriction matters. In $`\mathbb Z/8`$, the set $`\{1,2,3,5,6,7\}`$ has size six and only 16 ordered cubes. Modulo four the only successful triples are $`(1,1,1)`$ and $`(3,3,3)`$, with eight lifts each. The first formula extrapolated to $`n=8,k=1`$ would predict 32.

## 1. Keeping all of an extremal set

We argue along arbitrary sequences with $`k\ge1`$ and $`k/n\to0`$. This suffices by contradiction. For $`k=0`$ the result was proved in the main paper.

Let $`A`$ be a minimizer. Adding $`k`$ elements to a cube-free set of size $`m`$ creates at most $`7kn^2`$ cubes, by fixing any of the seven forms at a new value. Hence $`P(A)=o(n^3)`$. By [Král’, Serra and Vena, Theorem 1](https://arxiv.org/pdf/1106.4243#page=2) we may delete $`o(n)`$ elements to get a cube-free set. Indeed write the three pair sums and the total as four equations on the seven values. The last four columns give an identity minor, so the fourth determinantal divisor is one. The exponent in the removal theorem is $`7-4=3`$. Take the union of the deletions for all seven roles.

The containment theorems give a quotient $`Q`$ and a subset $`T_0`$ of that quotient such that $`A`$ differs by $`o(n)`$ points from $`T`$, the inverse image of $`T_0`$. In table order these are

```math
\begin{array}{c|c}
  Q&T_0\\\hline
  \mathbb Z/8 &\{1,3,4,5,7\}\\
  \mathbb Z/3 &\{1,2\}\\
  (\mathbb Z/2)^2 & Q\setminus\{0\}.
\end{array}
```

Write $`K`$ for the kernel, of order $`h`$. All $`T`$ here are cube-free of size $`m`$.

Let $`r=|T\setminus A|`$ and $`s=|A\setminus T|=k+r`$. Each individual extra point $`v`$ lies in at least $`h^2-6rh`$ cubes in $`A`$ with exactly one of the seven roles outside $`T`$. Indeed there is a quotient pattern singling out its residue, by the counts in §2. Fix its value to $`v`$. There are $`h^2`$ lifts, of which at most $`rh`$ fail at each other role. Any two different forms among the seven have a two-column minor of determinant one or minus one, so fixing the second value leaves $`h`$ lifts.

If $`r>0`$, remove $`v`$ and restore a missing point of $`T`$. Every cube created contains this point and at least one extra point, so there are at most $`42sn`$ such cubes by the same two-form argument in $`G`$. This is $`o(n^2)`$, less than the loss. Hence $`r=0`$.

## 2. Counting in the quotients

In a quotient triple call a role outside $`T_0`$ a defect. The following counts can be obtained by listing the $`8^3`$, $`3^3`$ and $`4^3`$ triples. The [checker](check.py) gives the full enumeration. Each pattern with one defect contributes $`h^2`$ times the number of extras in its defect class. Each pattern with two defects contributes $`h`$ times the product of the two class counts, including when the two classes agree.

**Order eight.** There are 72 patterns with sole defect zero, and six each with sole defect two or six. If an extra point is in class zero, removing it loses at least $`72h^2`$ cubes. Adding a fresh point of class two creates at most $`6h^2+42kn`$ cubes, since any further defect involves another role occupied by one of the $`k`$ extras. This again contradicts minimality.

Let $`a,b`$ be the numbers of extras in classes two and six. The two-defect counts for $`(2,2),(6,6)`$ and the mixed pair are $`24,24,96`$ respectively, with the mixed pair counted in either order. Among the remaining patterns without a zero, the generator triples $`(2,2,2)`$ and $`(6,6,6)`$ have four defects. Write $`R`$ for the number of their lifts into $`A`$, zero if $`ab=0`$. All other remaining patterns have exactly the three pair sums as defects. These are precisely the patterns in which all three generators are congruent to the same odd residue modulo four.

For every ordered assignment $`u,v,w`$ of extras to $`x+y,x+z,y+z`$ there are exactly two lifts. Solve $`2x=u+v-w`$ in $`G`$ and then recover $`y,z`$. The right side is two modulo four, so there are two solutions and all three generators are odd, as is their total. Thus

```math
P(A)=6h^2k+24h(a^2+b^2)+96hab+2k^3+R
  =6h^2k+24hk^2+48hab+2k^3+R.
```

This gives the first assertion including the classification.

**Order three.** Let $`B=A\setminus T\subseteq K`$. There are eight patterns with one defect and six with two. All others have three defects forming a Schur triple, or have seven defects. More explicitly, with exactly three defects the roles are two singleton generators and their sum, or one generator, the sum of the other two and the total. Choosing $`B`$ sum-free therefore gives the stated lower bound with equality.

**Klein four group.** There are 42 single-defect patterns, none with two. Among the others, 18 have a Schur triple as their three defects, three have the pair sums as their three defects, and one has seven defects. Again taking $`B\subseteq K`$ sum-free eliminates all but the single-defect patterns and those with three pair sums.

The contribution with the three pair sums as defects can be counted by assigning $`u,v,w\in B`$ to those sums. As above, solve $`2x=u+v-w`$. We count just the solutions outside $`K`$. They have all three generators in the same nonzero class modulo $`K`$ and their total in that class as well.

* If $`|G[2]|>4`$, then $`2G`$ is a proper subgroup of $`K`$. Take $`B`$ in a nonzero coset of $`2G`$ inside $`K`$, so $`u+v-w\notin2G`$. Such a $`B`$ is sum-free. To ensure enough room even if $`2G`$ is small, one can take all $`k`$ elements in the inverse image of one under a surjection $`K/2G\to\mathbb Z/2`$.
* If $`|G[2]|=4`$, then $`K=2G`$ and all assignments admit four solutions. At most $`|K[2]|`$ are in $`K`$. Choosing $`B`$ sum-free inside $`2K`$ gives precisely that many in $`K`$ for every assignment, attaining the lower bound.

These choices are available for $`k=o(n)`$. Indeed in the latter case $`|2K|\ge h/4`$. Every nontrivial finite abelian group has a sum-free subset of density at least $`1/4`$. Take the inverse image from any prime quotient of the residues strictly between one third and two thirds of the prime, using $`\{1\}`$ for prime three. This supplies also the choices in the order-three case.

## 3. Remaining equality conditions

In the last two rows $`A`$ must be the full set $`T`$ from some indicated quotient together with $`k`$ elements $`B`$ of the kernel $`K`$. In both rows $`B`$ must be sum-free. If $`u,v,u+v\in B`$, the generators $`u,v,z`$ for every $`z\in T`$ give additional cubes missing from the stated lower bounds. In the order-three case sum-freeness is sufficient.

In the Klein four case, besides sum-freeness the exact conditions are

* $`B\subseteq 2K`$ if $`|G[2]|=4`$,
* $`(B+B-B)\cap\{2x:x\in G\setminus K\}=\varnothing`$ if $`|G[2]|>4`$.

Indeed the count with three pair sums as defects must be minimal for every assignment. When $`K=2G`$ this requires $`u+v-w\in 2K`$ for all $`u,v,w\in B`$, which implies $`B\subseteq 2K`$ by taking $`v=w`$. Otherwise we need no solutions outside $`K`$ for any assignment. These conditions are also sufficient by §2. $`\square`$
