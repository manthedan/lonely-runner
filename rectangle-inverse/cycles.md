# From shared multipliers to a progression by four-cycles

[Statement and proof index](README.md)

## 1. Claim

Use the trimmed graph $`X,Y`$ from [the main proof](README.md#2-from-rectangles-to-two-sets), with $`\gtrsim N^2`$ edges represented by

```math
t+b x+c y=f p z,\qquad f\lesssim D,\quad p\lesssim P=N/D.
```

The two vertex sets have size $`\lesssim N`$, their elements have magnitude $`\lesssim N^2`$, and the multiplicities of $`X\bmod c`$ and $`Y\bmod b`$ are $`\lesssim1`$. We keep the gcd hypotheses of the [statement](README.md#1-statement).

**Lemma.** One vertex set has $`N^{1-o(1)}`$ elements in one translated integer progression of length $`N^{1+o(1)}`$.

## 2. Many paired representations

First keep $`\gtrsim N^2`$ edges with fixed values

```math
h_c=\gcd(t+b x,c),\qquad h_b=\gcd(t+c y,b).
```

Both are $`\lesssim1`$ by the product gcd bound. Put $`C=c/h_c`$, $`B=b/h_b`$ and use unit residues

```math
u_x=(t+b x)/h_c\bmod C,\qquad
v_y=(t+c y)/h_b\bmod B
```

on the participating vertices. Each residue occurs $`\lesssim1`$ times. The initial minimum degree is needed only in [the last step of the main proof](README.md#3-removing-the-translation), which uses the graph before this restriction.

Pair two edges whose chosen representations have the same $`f z`$. There are $`\lesssim ND`$ possible values of $`f z`$, so Cauchy gives $`\gtrsim N^3/D=N^2P`$ ordered pairs. For each $`fz`$ and each multiplier the number of edges is $`\lesssim1`$, since the product determines $`x\bmod c`$ and then $`y`$ given $`x`$.

We can restrict the two multipliers to have gcd at most a sufficiently large $`K=D^{o(1)}`$ and both to be at least $`P/K`$, retaining $`\gtrsim N^2P`$ pairs. Indeed the smaller multipliers cost $`\lesssim N D P^2/K`$, and for the common divisor sum $`\lesssim N D P^2/d^2`$ over $`d>K`$.

Divide by this gcd and call the resulting multipliers $`p,q`$ in order. Thus $`p,q\asymp_* P`$ and $`\gcd(p,q)=1`$. We have

```math
q(t+b x+c y)=p(t+b x'+c y').
```

Consequently $`q u_x=p u_{x'}\bmod C`$ and $`q v_y=p v_{y'}\bmod B`$. In particular both multipliers are units modulo $`BC`$, by coprimality. We may forget the original representations. For fixed $`p,q`$ use

```math
A_j=\#\{(x,x'):q(t+b x)-p(t+b x')=c j\},
  \qquad
B_j=\#\{(y,y'):p y'-q y=j\}.
```

In these counts restrict to the participating vertices. In $`B_j`$ we also require $`q v_y=p v_{y'}\bmod B`$. This holds for every contributing pair of edges. The counts satisfy $`\sum_j A_j,\sum_j B_j\lesssim N`$ by the residue multiplicity bounds.

Summed also over the allowed $`p,q`$, the sum of $`A_jB_j`$ is at least $`N^2P D^{-o(1)}`$. Therefore on at least one side the analogous sum of squares is $`\gtrsim N^2P`$. Diagonal terms cost $`\lesssim N P^2`$, negligible since $`P/N=1/D`$.

Suppose this is the $`X`$ side. On the other side use $`Y,v_y,B`$ throughout in place of $`X,u_x,C`$. Distinct pairs counted in the same $`A_j`$ give $`x_1\ne x_2`$ and $`x'_1\ne x'_2`$, with

```math
q(x_1-x_2)=p(x'_1-x'_2),\qquad
q u_{x_i}=p u_{x'_i}\pmod C\quad(i=1,2).
\tag{5}
```

The same relations on the other side follow from the definition of $`B_j`$ there. We thus have $`\gtrsim N^2P`$ choices satisfying (5) on the chosen side.

## 3. Popular types of edges

Use ordered pairs $`(x,x')`$ of **different** vertices on the chosen side. For each positive $`p\asymp_* P`$ in the range above, coprime to $`C`$ and dividing $`x-x'`$, define the type of the pair at scale $`p`$ by

```math
(w,r,s)=\left(\frac{x-x'}p,\ \frac{u_x}p,\ \frac{u_{x'}}p\right),
```

where only the last two divisions are modulo $`C`$. Each pair supplies $`\lesssim1`$ scales by the divisor bound. A fixed type occurs at most $`\lesssim P`$ times, because a scale specifies both residues and hence $`\lesssim1`$ pairs.

Write $`R(T)`$ for the number of occurrences of type $`T`$. Equation (5) gives one occurrence on $`(x_1,x_2)`$ at scale $`p`$ and another on $`(x'_1,x'_2)`$ at scale $`q`$, with the same type. Two such occurrences recover all the data in (5), whence

```math
\sum_T R(T)^2\gtrsim N^2 P,\qquad
\sum_T R(T)\lesssim N^2.
```

Keep types with $`R(T)\ge P/L`$ for a sufficiently large $`L=D^{o(1)}`$. Smaller types contribute at most $`(P/L)\sum_T R(T)`$, so the retained types still have $`\gtrsim N^2`$ occurrences. There are $`\lesssim N^2/P=ND`$ retained types.

To a type associate the unit $`\lambda=s/r\bmod C`$. Delete every ratio with more than $`D^3`$ retained types. At most $`\lesssim N/D^2`$ ratios are deleted, and any one ratio specifies $`u_{x'}`$ given $`x`$. It therefore removes at most $`\lesssim N`$ occurrences, including the choices of scale. This loss is negligible.

The selections so far respect reversal, which sends $`(w,r,s)`$ to $`(-w,s,r)`$ and inverts the ratio. On each remaining unordered pair choose one scale, using its two orientations. This gives a simple graph with $`\gtrsim N^2`$ edges, since the number of scales per pair is $`\lesssim1`$.

## 4. Counting and measuring four-cycles

We now allow ordinary losses $`N^{o(1)}`$. The graph has $`N^{4-o(1)}`$ ordered simple four-cycles. Indeed, summing squared codegrees counts closed walks of length four, and two uses of Cauchy–Schwarz give this bound before removing the $`O(|X|^3)`$ walks with a repeated vertex.

Write a cycle as $`x_1,x_2,x_3,x_4,x_5=x_1`$ with oriented types $`(w_i,r_i,s_i)`$ and scales $`p_i`$ from $`x_i`$ to $`x_{i+1}`$. Since the product of the four ratios is one, the first three types specify the last ratio. There are at most $`D^3`$ choices of the last type. Thus at most $`N^{3+o(1)}`$ ordered type tuples occur. Discard tuples supporting fewer than $`N^{1-o(1)}`$ cycles, choosing the threshold as half the total number of cycles divided by the number of tuples. At least half the cycles remain.

For each retained tuple the vectors $`p=(p_1,p_2,p_3,p_4)`$ satisfy

```math
\sum_{i=1}^4 w_i p_i=0,\qquad
s_i p_i=r_{i+1}p_{i+1}\pmod C
  \quad(i\bmod 4).
\tag{6}
```

Each vector specifies all four vertex residues. There are at most $`N^{o(1)}`$ realizations per vector. Hence we have $`N^{1-o(1)}`$ or more distinct positive integral vectors with coordinates at most $`N^{1+o(1)}`$.

Let $`U`$ be their rational span, of dimension $`1\le k\le3`$ by the first equation of (6) and $`w_i\ne0`$. Use the primitive integer vector $`\pi`$ of its Plücker coordinates. This is the list of maximal minors of any integer basis matrix with columns spanning $`U`$, divided by their common gcd. It is independent of this choice up to sign, since a change of basis multiplies all minors by the same determinant.

Adjoin the origin. For every nondegenerate $`k`$-simplex on these points, the matrix of its edge vectors at one vertex has all maximal minors divisible by $`C^{k-1}`$. Indeed its columns still satisfy the congruences in (6), which express every coordinate modulo $`C`$ as a fixed multiple of any given coordinate, since all $`r_i,s_i`$ are units. In each minor subtract suitable multiples of its first row from the others. Its list of minors is therefore a nonzero integer multiple of $`C^{k-1}\pi`$, by primitivity. The simplex has $`k`$-volume at least $`C^{k-1}\|\pi\|_2/k!`$.

Triangulate the convex hull using all the points, as in [the lattice count](../affine-amplifier/amplifier.md#3-many-representatives-force-a-small-plane). There are at least the number of points divided by $`k+1`$ full-dimensional simplices. The hull has volume at most $`N^{k+o(1)}`$ by its diameter. Since $`C=N^{1+o(1)}`$, we obtain

```math
\|\pi\|_2\le N^{o(1)}.
```

In particular there are only $`N^{o(1)}`$ possible spans. The list of minors up to scaling determines the span, for example by solving for the dependent rows using a nonzero minor.

## 5. Fixing three vertices

Choose $`x_1,x_2,x_3`$ with $`N^{1-o(1)}`$ different completions $`x_4`$ among the retained cycles. Keep a single span $`U`$ with $`N^{1-o(1)}`$ completions. The first two edge types are fixed.

If projection of $`U`$ onto coordinates three and four has rank two, the linear identity in (6) determines $`w_3,w_4`$ uniquely from $`U,w_1,w_2`$. Indeed subtract two possible identities on $`U`$. Then

```math
x_4=x_3-w_3 p_3
```

places the completions in a translated progression of length $`N^{1+o(1)}`$.

Otherwise projection has rank one, since both coordinates are positive on our vectors. The ratio $`p_3/p_4=a/d`$ in lowest terms has $`a,d\le N^{o(1)}`$. To see this, take a nonzero maximal minor involving row three and replace that row by row four. The ratio of the two minors in absolute value is $`a/d`$, and we may use their primitive coordinates. Write $`p_3=a h,\ p_4=d h`$. Now

```math
h\mid w_3 p_3+w_4 p_4=x_3-x_1\ne0,\qquad
h\ge N^{1-o(1)}.
```

There are $`N^{o(1)}`$ possible divisors by (1). Keep a single $`h`$ retaining $`N^{1-o(1)}`$ completions. They satisfy $`x_4\equiv x_3\bmod h`$ and $`|x_4|\le N^{2+o(1)}`$. This gives a progression of the required length in the second case too and proves the lemma.
