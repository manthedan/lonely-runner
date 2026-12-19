# Rectangles when the side moduli are shorter than the list

## 1. Inverse theorem

Fix $`\delta>0`$. Let $`N,D\to\infty`$, with $`D=N^{o(1)}`$,

```math
N^\delta\le H\le N^{1-\delta},\qquad
V=N/H,\qquad P=H/D,\qquad
\max_{a\in[1,N^{10}]\cap\mathbb Z}\tau(a)\le D^{o(1)}.
```

Write $`\lesssim,\gtrsim,\asymp_*`$ for estimates allowing $`D^{o(1)}`$ losses only. When switching to ordinary subpowers of $`N`$ we will say so explicitly.

Let $`b,c\asymp_* H`$ be coprime positive integers. Let $`Z`$ be a set of $`\lesssim N`$ positive integers with

```math
z\lesssim NH,\qquad (z,bc)\lesssim1.
```

Form any set $`W`$ of products

```math
w=f p z,\qquad f\lesssim D,\qquad p\lesssim P,\qquad
(w,bc)\lesssim1, \tag{1}
```

where $`f,p`$ are positive integers. The letters $`p,q`$ used in this chapter need not denote primes.

**Theorem.** Suppose

```math
\#\{(t,x,y)\in\mathbb Z^3:t,t+b x,t+c y,t+b x+c y\in W\}
\gtrsim N^3 H. \tag{2}
```

Then some positive integer $`g`$ satisfies

```math
|Z\cap g[1,N^{1+o(1)}]|\ge N^{1-o(1)}.
```

Only integer indices are used in progressions throughout.

This argument extends the [linear-scale rectangle inverse](../rectangle-inverse/README.md#1-statement). The new issue is that each class modulo $`bc`$ may typically be occupied $`V`$ times. We allow this multiplicity, then impose an auxiliary prime modulus near $`V`$ on pairs of edges. The four-cycle argument at length $`H`$ must select the **same step** across many residue classes of that prime. Varying the prime then lets us apply an inverse theorem for high energy on short grids.

The count in (2) is always $`\lesssim N^3 H`$. Indeed $`|W|\lesssim NH`$, and either of the two steps fixes at most $`\lesssim N`$ products in one residue class modulo it. For each $`z`$ and each prescribed residue the multiplier $`m=f p\lesssim H`$ is fixed modulo the step divided by its gcd with $`z`$.

## 2. The multiplicity bound

We can retain (2) on a subset having $`\lesssim V`$ elements in each class modulo $`bc`$. We include the details of the change of scales in [the common-side argument](../rectangle-inverse/fibers.md#2-two-rectangles-with-a-common-side).

By the [rectangle Cauchy inequality](../rectangle-inverse/fibers.md#1-a-single-range-of-multiplicities) and dyadic splitting we may keep one class size range $`[d,2d)`$ retaining (2). As in that proof, keep all products in each selected class. Write $`X_t=\{x:t+bx\in W\},Y_t=\{y:t+cy\in W\}`$ for the resulting set.

Suppose $`d\ge V D^\epsilon`$ for a fixed $`\epsilon>0`$ along some subsequence. Count

```math
t\in W,\qquad x_1,x_2\in X_t,\quad x_1\equiv x_2\bmod c,\qquad
y\in Y_t,\qquad w_i=t+b x_i+c y\in W.
```

There are $`\gtrsim N^3 H d`$ choices by Cauchy on the counts of $`x`$ over $`t,y`$ and $`x\bmod c`$, since there are $`\lesssim N/d`$ such classes per $`t`$. The diagonal $`x_1=x_2`$ contributes $`\lesssim N^3 H`$. Each pair $`w_1,w_2`$ has $`\lesssim N^2`$ preimages, since $`w_1-cy,w_1-bx_1\in W`$ restrict each of $`y,x_1`$ to $`\lesssim N`$ choices. These determine $`t,x_2`$.

Fix a representation $`w=m z`$ as in (1) at each product. For given $`z_1,z_2`$ the congruence $`m_1 z_1\equiv m_2 z_2\bmod bc`$ defines a lattice of covolume $`\gtrsim H^2`$. If its points with $`1\le m_i\lesssim H`$ have rank two, there are $`\lesssim1`$ by triangulation with the origin and the area bound. In rank one at most $`L`$ pairs have gcd below $`L`$, by counting multiples of a primitive vector. Thus we can retain $`\gtrsim N^3 H d`$ tuples with

```math
x_1\ne x_2,\qquad g=(m_1,m_2)\gtrsim d/V.
```

Indeed the loss for the threshold $`d/(V K)`$ is $`\lesssim N^4(1+d/(V K))`$, so choose a sufficiently large $`K=D^{o(1)}`$.

Fix $`t`$ with $`\gtrsim N^2d`$ remaining tuples and abbreviate $`X=X_t,Y=Y_t`$. For each $`x_1,x_2`$ the choices of $`g`$ divide $`b(x_1-x_2)`$, hence number $`\lesssim1`$. Each choice restricts $`y`$ by $`g\mid t+b x_1+c y`$.
There are $`\lesssim Nd`$ pairs $`x_1,x_2`$. We can therefore retain $`\gtrsim N^2d`$ tuples where $`\gtrsim N`$ members of $`Y`$ satisfy that divisibility. There are only $`\lesssim1`$ resulting $`g`$ in total. Each supplies $`\gtrsim N^2`$ distinct pairs $`y\ne y'`$ with $`g\mid c(y-y')`$, while each pair supports $`\lesssim1`$ divisors.

Fix such a $`g`$ retaining $`\gtrsim N^2d`$ tuples. Each $`w_1`$ allows at most $`2d`$ choices for $`x_1`$ by its class modulo $`c`$, then fixes $`y`$ and allows at most $`2d`$ choices of $`x_2`$. Thus for $`M=N/d`$ there are $`\gtrsim NM`$ products

```math
g n z,\qquad n\lesssim H/g\lesssim M,\qquad
gnz\bmod b\in S_b,\quad gnz\bmod c\in S_c
```

for sets $`S_b,S_c`$ of size $`\lesssim M`$, using $`t+cY`$ modulo $`b`$ and $`t+bX`$ modulo $`c`$. Each $`n`$ allows $`\lesssim M^2 V`$ choices of $`z`$, since $`(gn,bc)\lesssim1`$ and $`z\lesssim NH`$. It follows that $`M\gtrsim\sqrt H`$.

There are $`\gtrsim N`$ labels $`z`$ giving $`\gtrsim M`$ values of $`n`$. For each such $`z`$ use all pairs of attained residues in $`S_b\times S_c`$, allowing independent multipliers. There are $`\gtrsim M^2`$ pairs for this $`z`$, by $`(gz,bc)\lesssim1`$ and $`M\le H D^{-\epsilon}`$.
Cauchy on the number of labels at each residue pair now gives $`\gtrsim N^2`$ pairs $`z,z'`$ having $`\gtrsim M^2`$ pairs of residues in common. For each, there are $`\gtrsim M`$ solutions of

```math
gnz\equiv gn'z'\bmod b,\quad n,n'\lesssim M,
```

and separately of the congruence modulo $`c`$. Rank two would give only $`\lesssim 1+M^2/H`$ by the lattice area bound, too few. The primitive direction thus has coordinates $`\lesssim1`$. Dividing out one multiplier preserves the congruence up to losing a divisor $`\lesssim1`$ of the modulus, since $`(gn,bc)\lesssim1`$ for an attained product. Consequently for each $`z`$ there are $`\lesssim1`$ possibilities for $`z'`$ modulo $`bc`$, hence $`\lesssim V`$ choices of $`z'`$. This contradicts $`N/V=H\ge N^\delta`$, proving the multiplicity bound.

## 3. Choosing an auxiliary modulus

Choose $`t`$ with $`\gtrsim N^2`$ rectangles in (2) after §2. Write $`X=X_t,Y=Y_t`$, and put an edge between $`x,y`$ when

```math
t+b x+c y=f p z\in W. \tag{3}
```

Choose a single representation (1) at each product. Delete vertices of degree below $`N/K`$ from either side until none remain, for $`K=D^{o(1)}`$ sufficiently large so that the deletions cost at most half the edges. Continue to denote these sets by $`X,Y`$. They have cardinalities $`\lesssim N`$ and elements of magnitude $`\lesssim NH`$. The residues of $`X`$ modulo $`c`$ have multiplicities $`\lesssim V`$, and likewise for $`Y`$ modulo $`b`$. An integer product in (3) thus has $`\lesssim V`$ preimages by edges.

For $`\gtrsim V`$ distinct primes $`L\in[V,2V]`$ not dividing $`bc`$, the following deletions preserve $`\gtrsim N^2`$ edges.

* Restrict $`X`$ to residue classes modulo $`Lc`$ of multiplicity $`\lesssim1`$, and $`Y`$ similarly modulo $`Lb`$.
* Restrict to edges whose chosen multiplier $`p`$ is coprime to $`L`$.

Indeed there are $`\gtrsim V`$ eligible primes by the prime number theorem and $`\log N=D^{o(1)}`$, the latter following also by considering divisors of a power of two. Pairs $`x\ne x'`$ equal modulo $`c`$ number $`\lesssim NV`$, and each difference supports $`\lesssim1`$ choices of $`L`$ dividing it. Thus for a fixed positive proportion of the primes, the total number of equal-residue pairs for the two enlarged moduli is $`\lesssim N`$, by averaging. Taking sufficiently large $`D^{o(1)}`$ multiplicity cutoffs loses so few vertices that the lost edges are negligible. Each original edge has $`L\mid p`$ for at most $`\lesssim1`$ primes, so this deletion also costs a negligible number of edges on a positive proportion of primes. These choices can be made with uniform cutoffs by averaging both exceptional counts together.

Fix one such $`L`$. Keep $`\gtrsim N^2`$ edges with fixed values

```math
h_c=(t+b x,c),\qquad h_b=(t+c y,b),
```

both $`\lesssim1`$ by (1). Use

```math
C=c/h_c,\quad B=b/h_b,\qquad
u_x=(t+b x)/h_c\bmod C,\quad v_y=(t+c y)/h_b\bmod B.
```

They are unit residues. Within each class modulo $`L`$ each $`u_x`$ occurs $`\lesssim1`$ times since it specifies $`x\bmod c`$. The analogous assertion holds for $`v_y`$ even if $`h_b`$ and $`B`$ share factors.

## 4. Pairing and the restricted Cauchy inequality

Pair edges with the same $`f z`$. There are $`\lesssim ND`$ possible values of $`f z`$, yielding $`\gtrsim N^3/D=N^2 P V`$ ordered pairs by Cauchy. We may require the two multipliers to have gcd $`\lesssim1`$ and each to have size $`\asymp_* P`$. Indeed a fixed product allows only $`\lesssim V`$ edges. Thus the smaller multipliers cost $`\lesssim ND V^2 P^2/K`$, and those with gcd above $`K`$ cost the same by summing $`ND V^2 P^2/j^2`$ over $`j>K`$. Take $`K=D^{o(1)}`$ sufficiently large.

Divide by this gcd, writing the reduced multipliers as $`p,q`$ in order. They remain of size $`\asymp_* P`$, both coprime to $`L`$, and give

```math
\begin{aligned}
  q(t+b x+c y)&=p(t+b x'+c y'),\\
  q u_x&=p u_{x'}\bmod C,\qquad
    q v_y=p v_{y'}\bmod B.
\end{aligned}
```

Hence both multipliers are units modulo $`BC`$. For fixed reduced $`p,q`$ count

```math
\begin{aligned}
  A_j &= \#\{(x,x'):q(t+b x)-p(t+b x')=c j,\quad q u_x=p u_{x'}\bmod C\},\\
  B_j &= \#\{(y,y'):p y'-q y=j,\quad q v_y=p v_{y'}\bmod B\},
\end{aligned}
```

using the participating vertices. Summed also over $`p,q`$, the sum of $`A_j B_j`$ is $`\gtrsim N^2 P V`$. No two edge pairs with the chosen representations can give the same vertices in order.

On at least one side the corresponding sum of squares is $`\gtrsim N^2 P V`$. Suppose this is $`X`$ and use $`Y,v_y,B`$ in place of $`X,u_x,C`$ throughout otherwise. In the sum of squares of $`A_j`$, require the two pairs to have $`x_1\equiv x_2\bmod L`$. Cauchy costs at most $`L`$, so the resulting count is $`\gtrsim N^2 P`$. The diagonal contributes $`\lesssim N V P^2`$ since either congruence from the preceding display allows $`\lesssim V`$ partners. This is negligible because $`V P/N=1/D`$.

The surviving pairs satisfy

```math
\begin{aligned}
  q(x_1-x_2)&=p(x'_1-x'_2),\qquad
    q u_{x_i}=p u_{x'_i}\bmod C,\\
  x_1&\ne x_2,\quad x_1\equiv x_2\bmod L,\quad
    x'_1\ne x'_2,\quad x'_1\equiv x'_2\bmod L.
\end{aligned} \tag{4}
```

Here we used $`(p,L)=1`$. Equality of the two indices $`j`$ gives exactly the same difference equation on the other side.

For different vertices $`x,x'`$ with $`x\equiv x'\bmod L`$, and scales $`p\asymp_* P`$ coprime to $`LC`$ and dividing $`x-x'`$, form the type

```math
(w,r,s)=\left(\frac{x-x'}{L p},
  \frac{u_x}p,\frac{u_{x'}}p\right).
```

The last two divisions are modulo $`C`$. Each pair provides at most $`\lesssim1`$ scales by the divisor bound. There are $`\lesssim H`$ vertices per class modulo $`L`$, and within that class the type and scale determine both vertices up to $`\lesssim1`$ choices.
Writing $`R(T)`$ for the number of occurrences of a type gives

```math
\sum_T R(T)\lesssim N H,\qquad
\max_T R(T)\lesssim V P,\qquad
\sum_T R(T)^2\gtrsim N^2 P.
```

The last inequality follows because (4) gives two occurrences of one type, at scales $`p,q`$ on the pairs $`(x_1,x_2),(x'_1,x'_2)`$ respectively. These recover all the data in (4).

Retain only types with $`R(T)\ge V P/K`$ for sufficiently large $`K=D^{o(1)}`$. The discarded square sum is at most $`(V P/K)\sum_T R(T)`$, so the remaining types have $`\gtrsim NH`$ occurrences. They number $`\lesssim NH/(VP)=H D`$. Delete all ratios $`\lambda=s/r\bmod C`$ with more than $`D^3`$ retained types. There are $`\lesssim H/D^2`$ such ratios, each specifying $`u_{x'}`$ given $`x`$ and thus $`\lesssim1`$ choices for $`x'`$ in the class of $`x`$ modulo $`L`$. Their total cost is $`\lesssim NH/D^2`$, including scales. The selections respect reversal, so choose one scale on each remaining unordered pair and use both orientations. This gives a simple graph with $`\gtrsim N H`$ edges, all within the residue classes modulo $`L`$.

## 5. One step across many classes

We now use $`N^{o(1)}`$ losses. Passing to a subsequence, write $`H=N^{\alpha+o(1)}`$ with $`\delta\le\alpha\le1-\delta`$. All conclusions using ordinary subpowers will be uniform in the auxiliary primes by the bounds below, or by further subsequence selection in the event of failure.

The graph has at least $`V H^4 N^{-o(1)}`$ ordered simple four-cycles. In fact if the class modulo $`L`$ has $`e`$ edges and at most $`H N^{o(1)}`$ vertices, Cauchy applied to the degrees and then to the codegrees gives at least $`e^4 H^{-4}N^{-o(1)}`$ closed walks of length four. Summing by convexity gives the claimed lower bound before subtracting $`O(V H^3 N^{o(1)})`$ walks with repetitions.

Orient a cycle $`x_1,x_2,x_3,x_4,x_5=x_1`$ and use the resulting types $`(w_i,r_i,s_i)`$ and scales $`p_i`$. Their four ratios multiply to one. The first three types therefore specify the last ratio and give at most $`D^3`$ choices of the last type. Consequently there are at most $`H^3 N^{o(1)}`$ type tuples. Keep tuples supporting at least $`V H N^{-o(1)}`$ cycles each, retaining half or more by taking the threshold to be half the total count divided by the number of tuples.

For a retained tuple the scale vectors $`p=(p_i)_{i=1}^4`$ satisfy

```math
\sum_{i=1}^4 w_i p_i=0,\qquad
s_i p_i=r_{i+1}p_{i+1}\bmod C\quad(i\bmod4). \tag{5}
```

An individual vector specifies the residues of all the vertices and thus permits $`N^{o(1)}`$ realizations **per class modulo $`L`$**. Hence there are at least $`H N^{-o(1)}`$ different vectors, with coordinates at most $`H N^{o(1)}`$.

As in [the four-cycle argument](../rectangle-inverse/cycles.md#4-counting-and-measuring-four-cycles), their rational span $`U`$ has dimension $`1\le k\le3`$ and primitive Plücker coordinates bounded by $`N^{o(1)}`$. Indeed all $`k`$-minors of edge vectors of a full simplex with these points and zero are divisible by $`C^{k-1}`$, since all rows are multiples modulo $`C`$ of the first chosen row by (5). Thus each simplex has volume at least $`C^{k-1}\|\pi\|_2/k!`$, for $`\pi`$ the list of maximal minors of an integer basis matrix for the span divided by their common gcd. Triangulating with all the given points supplies at least $`H N^{-o(1)}`$ full simplices, inside a body of volume at most $`H^k N^{o(1)}`$. This proves the bound. There are at most $`N^{o(1)}`$ possible spans, since the minors up to scale determine the span.

Now fix the first two types, the first two scales and $`U`$, retaining at least $`V H N^{-o(1)}`$ cycles. There are only $`H^3 N^{o(1)}`$ choices in all, since the two types allow at most $`H^2 N^{o(1)}`$ choices, the first scale at most $`H N^{o(1)}`$, and (5) specifies the second scale modulo $`C=H N^{o(1)}`$. Within a single class modulo $`L`$ these choices determine $`x_1,x_2,x_3`$ up to $`N^{o(1)}`$ possibilities. They also fix the nonzero integer

```math
(x_1-x_3)/L=w_1 p_1+w_2 p_2.
```

If projection of $`U`$ to coordinates three and four has rank two, the first equation of (5), valid on $`U`$, determines $`w_3,w_4`$ uniquely. Subtract any two possible identities to see this. Thus $`x_4=x_3-L w_3 p_3`$ lies on a translated progression of step $`L d_L`$, $`d_L=|w_3|`$, and length $`H N^{o(1)}`$ for fixed $`x_3`$.

Otherwise the projection has rank one. Write $`p_3/p_4=a/d`$ in lowest terms, constant on all our vectors. Then $`a,d\le N^{o(1)}`$, by taking a nonzero maximal minor involving row three and replacing that row by row four. Their ratio is given by the corresponding primitive coordinates. Write $`p_3=a h,\ p_4=d h`$. Now $`h\ge H N^{-o(1)}`$ and $`h\mid(x_1-x_3)/L`$ by (5), so we can fix $`h`$ with only a subpower loss. Then $`x_4\equiv x_3\bmod Lh`$ and $`|x_4|\le NH N^{o(1)}`$, yielding a progression of step $`L d_L`$ with $`d_L=h`$ and length $`H N^{o(1)}`$.

In either case the step is common to **all** classes used, although the translate can vary. There are at most $`H N^{o(1)}`$ retained cycles per class, using the bounds for the number of triples $`x_1,x_2,x_3`$ and the class size. By discarding classes with fewer than $`H N^{-o(1)}`$ cycles at a sufficiently low threshold, we keep at least $`V N^{-o(1)}`$ classes. In each, some triple has $`H N^{-o(1)}`$ distinct completions $`x_4`$. Hence there are at least $`NH N^{-o(1)}`$ ordered pairs of members of $`X`$ with positive difference in

```math
L d_L [1,H N^{o(1)}]. \tag{6}
```

## 6. Varying the prime

Keep at least $`V N^{-o(1)}`$ primes giving (6) on the same side of (3), renaming it $`X`$. All these pairs belong to the original sets retained by degree pruning. A nonzero difference is divisible by at most $`N^{o(1)}`$ of the primes. Thus there are at least $`N^{2-o(1)}`$ different pairs with positive difference in the union of the progressions (6), a set of size at most $`N^{1+o(1)}`$.

Retain at most $`N`$ distinct such differences, each occurring at least $`N^{1-o(1)}`$ times, and still giving $`N^{2-o(1)}`$ pairs. This follows by first discarding the differences of frequency below half the total count divided by the size of the union, then retaining the most frequent $`N`$ if necessary. The retained difference set has additive energy at least $`N^{3-o(1)}`$. Indeed the bipartite graph whose edges are the pairs giving these differences has $`N^{4-o(1)}`$ ordered four-cycles by Cauchy as in §5. The four differences on a cycle have alternating sum zero, and each such quadruple allows at most $`|X|`$ cycles since one vertex specifies the others.

By the [high energy theorem for short grids](../high-steps/dilates.md#2-the-energy-consequence) with $`\rho=1-\alpha`$, at least $`N^{1-o(1)}`$ of the retained differences lie on one grid of length $`N^{1+o(1)}`$. They give at least $`N^{2-o(1)}`$ pairs. Fixing the lower member of a pair proves that at least $`N^{1-o(1)}`$ members of $`X`$ lie on a single translated progression

```math
x=x_0+a i,\qquad 1\le i\le N^{1+o(1)}
```

with a positive integer step $`a`$.

## 7. Returning to the labels

Use the original degree-pruned graph in (3), which gives $`N^{2-o(1)}`$ edges with $`x`$ on that progression. Map these edges to pairs $`(z,y)`$. For fixed $`z,y`$ the multiplier $`m=f p\lesssim H`$ is specified modulo $`b/(b,z)`$ and therefore has $`\lesssim1`$ possibilities, each fixing $`x`$. Thus there are at least $`N^{2-o(1)}`$ different pairs $`(z,y)`$. Keep one representation at each pair.

By Cauchy on degrees there are at least $`N^{2-o(1)}`$ pairs $`z,z'`$ with at least $`N^{1-o(1)}`$ common neighbors $`y`$, since each codegree is at most $`|Y|\lesssim N`$. Each such pair gives at least $`H N^{-o(1)}`$ different triples

```math
m z-m'z'=b a j,\qquad
1\le m,m'\lesssim H,\qquad |j|\le N^{1+o(1)}.
```

Indeed $`j`$ is a difference of progression indices. For fixed $`m,z`$ at most $`\lesssim V`$ neighbors $`y`$ are possible by the multiplicity bound in §3.

If these triples have rank one, the primitive direction has its first two entries bounded by $`N^{o(1)}`$ and its last by $`V N^{o(1)}`$, by counting multiples. Hence for each $`z`$ there are at most $`V N^{o(1)}`$ such partners $`z'`$. These pairs can be discarded since $`V\le N^{1-\delta}`$.

Otherwise the triples span a plane. Its intersection with the indicated box has area at most $`H N^{1+o(1)}`$, by orthogonal projection onto the pair of coordinates omitting the largest component of a normal. Each nondegenerate triangle of integer points there has area at least half the length of the primitive normal, by the integer cross product. Triangulating with the origin gives

```math
\frac{\max(z,z')}{(z,z')}
  \le\frac{\max(z,z',ba)}{(z,z',ba)}
  \le N^{1+o(1)}.
```

Fix $`z`$ with at least $`N^{1-o(1)}`$ such partners and then a common gcd $`g=(z,z')`$ losing only a subpower factor by the divisor bound. This proves the theorem.
