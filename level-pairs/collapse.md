# A rank-two representation from frequent short relations

[Main results and proof index](README.md)

This chapter gives an arithmetic reduction for the remaining triples of [the one-selection argument](application.md#3-removing-the-zero-levels). We require a positive gap between the pair exponent and the [fourth-stage modular exponent](../fourth-stage/modular.md#1-the-new-modulus-exponent). Write $`b_*=2.709974204\ldots`$ for the latter exponent. The earlier [branch exponent](../branches/README.md#1-a-bound-for-weighted-triples) suffices.

## 1. Statement

Let $`x`$ be a positive integer, $`Y`$ a set of $`O(N)`$ positive integers, and

```math
u_j=h+\sum_{i=1}^d P_i j_i,\qquad
j\in\mathbb Z^d,\quad |j_i|\le C L_i,\quad
L_i\to\infty,\quad \prod_i L_i\asymp N. \tag{1}
```

Here $`d,C`$ are fixed. All integer parameters are polynomially bounded. Suppose the $`u_j`$ are distinct. We allow use of any subset $`U`$ of positive values in (1). Consider any family of pairs $`(y,u)\in Y\times U`$ satisfying, uniformly with some fixed $`\mu>b_*`$,

```math
\begin{gathered}
y,u\le x N^{o(1)},\quad G=\gcd(x,y,u),\quad
x/G\ge N^{\mu-o(1)},\\
\gcd(x,y),\gcd(x,u)\le G N^{o(1)},\\
a x+b y+c u=0,\qquad 0<|a|,|b|,|c|\le N^{1+o(1)}
\end{gathered} \tag{2}
```

with primitive integer coefficients for each pair. We call these pairs edges.

**Proposition.** After deleting $`o(N^2)`$ edges, every remaining $`y`$ belongs to a pair of labels $`x,y`$ with the following property. There is a lattice

```math
\mathbb Z^2\subseteq\Lambda\subseteq\mathbb Q^2,\qquad
[\Lambda:\mathbb Z^2]=N^{1+o(1)},
```

and there are $`b_0,b_1,\ldots,b_d\in\Lambda`$ with

```math
h=(x,y)\cdot b_0,\qquad P_i=(x,y)\cdot b_i,\qquad
\|b_0\|+\sum_i L_i\|b_i\|\le N^{o(1)}. \tag{3}
```

All bounds can be made uniform over the surviving edges. In particular (3) holds on the whole presentation independently of which $`u`$ were used on the surviving edges at $`y`$.

The assertion holds uniformly in $`x`$ under the uniform hypotheses. It can therefore be applied with $`O(N)`$ possible choices of $`x`$, removing $`o(N^3)`$ triples in total. In the application take $`x`$ to be the larger of the two sparse labels. On the surviving dyadic and gcd classes there $`u\le xN^{o(1)}`$ and $`x/G\ge H(x,y)\ge N^{\mu-o(1)}`$, with all pair gcds at most $`G N^{o(1)}`$. Thus (2) covers any family there with shortest relation of height $`N^{1+o(1)}`$ or smaller.

A vector of $`\Lambda`$ mapping to zero under $`(x,y)`$ has length at least $`N^{\mu-1-o(1)}`$ unless zero. Indeed multiplying by $`[\Lambda:\mathbb Z^2]`$ gives an integral relation on $`x,y`$. Thus all relations of height at most $`N^{1+\epsilon}`$, for $`\epsilon<\mu-2`$, on any fixed number of the displayed rows of $`x,y,u_j`$ are vector identities, taking $`(1,0),(0,1)`$ for $`x,y`$.

To pass from a shrinking horizontal basis of determinant $`1/N`$ to (1), make an integral change of basis as follows. Use a shortest nonzero vector of length $`l`$ as the first basis element. Project away this vector, reduce recursively in the projected lattice and lift each basis element with component of size at most $`l/2`$ on the first axis. The projected nonzero lengths are at least $`\sqrt3\,l/2`$, by reducing a lift and using minimality. Thus each lifted length is at most $`2/\sqrt3`$ times its projected length. The projected basis can be taken to shrink since the original shrinking generators project to shrinking generators. By induction the new columns, of lengths $`l_i`$, shrink and their length product is at most a dimension-dependent multiple of the covolume. Choose the signs to preserve orientation. Consequently the basis matrix $`B`$ has $`\|Bj\|\asymp_d\max_i l_i|j_i|`$ by the cofactor formula applied to the matrix of unit columns. Taking $`L_i=1/l_i`$ now works. Every fixed window is covered by such an index box, itself lying in another fixed window where distinctness still holds. This change affects no decisions about physical speeds or arbitrary selections.

## 2. Two lists in a common modular box

We use notation $`[T]=\lim\log_N T`$, taking subsequences where necessary. Suppose $`M`$ is an integer modulus, $`[M]>b_*\sigma`$, $`0\le\sigma\le1`$. On each of two lists take $`O(N)`$ units with residue multiplicities at most $`N^{1-\sigma+o(1)}`$. Suppose $`N^{2-o(1)}`$ pairs between the lists have ratios lifting to rational units of height at most $`N^{\sigma+o(1)}`$.

We claim there is a common modular box

```math
\{g a/b\bmod M: 0<|a|\le A,\ 1\le b\le B,\
\gcd(ab,M)=1\},
  \qquad AB\le N^{\sigma+o(1)},
```

with $`g`$ a unit, containing both ends of $`N^{2-o(1)}`$ of these pairs. We require $`[M]>2\sigma`$ as follows from the strict hypothesis.

Take a subgraph with $`N^{2-o(1)}`$ edges and minimum degree $`N^{1-o(1)}`$, by deleting vertices of degree less than a quarter of the initial edge count divided by the total initial number of vertices. By [the two-list box argument](../modular-lifts/boxes.md#1-two-lists) with the [fourth-stage improvement](../fourth-stage/modular.md#4-consequences), one of the sides has $`N^{1-o(1)}`$ labels in a box of the stated size. Indeed with ratio exponents both $`\sigma`$ and both multiplicity exponents $`1-\sigma`$, the required strict threshold is exactly $`b_*\sigma`$.

Here is the enlargement argument including multiplicities. Write $`H=N^{\sigma+o(1)}`$ for the ratio bound. At least $`N^{2-o(1)}`$ edges issue from the box, of which we retain $`N^{2-o(1)}`$ with the other endpoint having $`N^{1-o(1)}`$ neighbors in it. Each such endpoint has at least $`N^{\sigma-o(1)}`$ distinct residues among these neighbors. For an endpoint $`w`$ outside the box, each neighbor gives a reduced lift $`p/q`$ of $`w/g`$ with $`R=\max(|p|/A,q/B)\le H`$, $`q>0`$. Each lift can account for at most $`H N^{o(1)}/R`$ residues by [the gcd sum for rational boxes](../modular-boxes/lifts.md#5-enlarging-a-box). There are $`O(1+ABT^2/M)`$ lifts with $`R\le T`$ by determinant spacing. Indeed split at $`|p|/A=q/B`$, use the interval $`[-A/B,A/B]`$ and spacing $`M/(BT)^2`$ on the first part, and reciprocals on the second part. If there are at least two lifts then $`2ABT^2\ge M`$. Excluding one least-$`R`$ lift, the dyadic sum thus costs

```math
N^{o(1)}H^2AB/M=o(N^{\sigma-\epsilon_0})
```

for some fixed $`\epsilon_0>0`$. This forces the least lift to have $`R\le N^{o(1)}`$, uniformly on the retained endpoints. Enlarge both dimensions by subpower factors. This proves the claim, also for $`\sigma=0`$.

## 3. A box with many additive coincidences

Suppose $`[M]>2\sigma`$, $`AB\le N^{\sigma+o(1)}`$, and the preceding modular box contains a set $`\mathcal S`$ of $`N^{\sigma+o(1)}`$ distinct residues satisfying

```math
|\mathcal S+\mathcal S|\le N^{\sigma+o(1)}.
```

Then $`B=N^{o(1)}`$.

Remove the unit scale $`g`$. Choose one reduced representative for each residue. Let $`[A]=\alpha,[B]=\zeta`$, so $`\alpha+\zeta=\sigma`$ by counting. For $`N^{2\sigma-o(1)}`$ ordered pairs the two denominators have exponent $`\zeta`$ and their gcd has exponent zero. Indeed, for a fixed $`\epsilon>0`$, there are $`O(AB N^{-\epsilon})`$ choices with denominator below $`B/N^\epsilon`$ and $`O(A^2 B^2 N^{-\epsilon})`$ pairs with gcd above $`N^\epsilon`$ by summing over possible common divisors. Then let $`\epsilon`$ go slowly to zero. The reduced sum $`p/q`$ has $`|p|\le 2AB`$, $`q\le B^2`$ and $`q=N^{2\zeta+o(1)}`$. The last assertion follows since the part of the product of the two denominators lost in reduction divides the square of their gcd, by checking each prime valuation.

For each residue sum there are $`O(1+AB^3/M)`$ possible reduced fractions by the same spacing argument. For each reduced sum the product of the original denominators is a multiple of $`q`$, with $`N^{o(1)}`$ choices, each with $`N^{o(1)}`$ factorizations. For fixed denominators, successive solutions of the linear equation in the numerators are spaced by one of the denominators divided by the gcd in the corresponding coordinate. There are therefore at most $`N^{o(1)}(1+A/B)`$ possibilities. Since some residue sum occurs $`N^{\sigma-o(1)}`$ times on the selected pairs, it follows that

```math
\sigma\le \max(0,\alpha-\zeta)+\max(0,\alpha+3\zeta-[M]).
```

If $`\zeta>0`$ the right side is strictly smaller. Indeed when the second maximum is positive and $`\alpha\ge\zeta`$, their sum is $`2\sigma-[M]<0`$, impossible. When it is positive and $`\alpha<\zeta`$, use $`2\zeta<[M]`$. If the second maximum vanishes the contradiction is immediate. This proves the claim.

## 4. Representing many edges

Work on any subsequence with $`N^{2-o(1)}`$ edges. Call sides of (1) long if $`[L_i]>0`$ and short otherwise, fixing all these exponents on a further subsequence. We show that on a further subsequence $`N^{2-o(1)}`$ edges each admit the following representation, allowed to depend on the edge. Write

```math
h'=h+\sum_{\text{short }i} j_i P_i
```

on its layer. Relative to $`x,y`$ there is a lattice $`\Lambda`$ containing $`\mathbb Z^2`$ of index $`N^{1+o(1)}`$, with rows for $`h'`$ and every long $`P_i`$ satisfying (3) for this restricted presentation.

First fix all short indices, retaining $`N^{2-o(1)}`$ edges. Their number of choices is $`N^{o(1)}`$. Also fix

```math
G,\quad r=\gcd(x/G,y/G),\quad s=\gcd(x/G,u/G).
```

All three divide $`x`$, hence there are only $`N^{o(1)}`$ choices. We have $`\gcd(r,s)=1`$ and $`r,s=N^{o(1)}`$. Write

```math
X=x/(Grs),\qquad Y'=y/(Gr),\qquad U'=u/(Gs).
```

Both $`Y',U'`$ are units modulo $`X`$. The relation in (2) forces $`s\mid b`$, $`r\mid c`$. Set

```math
D=\gcd(b/s,c/r),\qquad b'=b/(sD),\qquad c'=c/(rD).
```

Then $`D\mid X`$ since $`\gcd(a,D)=1`$ and

```math
aX+D(b'Y'+c'U')=0.
```

Fix $`D`$ while retaining $`N^{2-o(1)}`$ edges. Put $`\theta=[D]\in[0,1]`$, $`\sigma=1-\theta`$ and $`M=X/D`$. The congruence at $`M`$ gives a rational unit lift of $`U'/Y'`$ of height at most $`N^{\sigma+o(1)}`$, since $`b',c'`$ are coprime and $`Y',U'`$ are units. Both residue multiplicities are at most $`N^{\theta+o(1)}`$ by (2), and

```math
[M]\ge\mu-\theta>b_*(1-\theta).
```

Use §2 and retain $`N^{2-o(1)}`$ edges with both endpoints in one box.

The set $`\mathcal S`$ of distinct $`U'`$ residues on these edges has size $`N^{\sigma+o(1)}`$ by the multiplicity bound and box size. We may ensure that each such residue occurs for $`N^{\theta+o(1)}`$ different $`u`$, by removing residues with fewer copies and retaining $`N^{2-o(1)}`$ edges. More precisely if the current edge count is $`E`$ and there are $`m`$ residues, discard those with fewer than $`E/(2m|Y|)`$ copies.

The physical sumset of participating $`u`$ has size $`O(N)`$ by (1). Each different residue sum in $`\mathcal S+\mathcal S`$ accounts for at least $`N^{\theta-o(1)}`$ physical sums. Use one representation, fix one summand and vary the other among its copies. Different residue sums cannot give the same physical sum. Thus §3 applies, giving denominator bound $`N^{o(1)}`$. Fix one common denominator on each side, retaining $`N^{2-o(1)}`$ edges. Multiplying the unit scale by the inverse of their product lets us use integer numerators bounded by $`N^{\sigma+o(1)}`$ on both sides.

It follows that, with one common integer $`g`$ prime to $`M`$, the original speeds $`v=y,u`$ satisfy

```math
v=G(g t_v+M k_v),\qquad
0<|t_v|\le N^{\sigma+o(1)},\qquad k_v\in\mathbb Z. \tag{4}
```

Indeed multiply the corresponding numerators by $`r`$ or $`s`$ respectively. Each $`v`$ has a unique $`t_v`$ within these bounds, since $`[M]>\sigma`$.

Retain $`N^{2-o(1)}`$ edges with $`|t_y|=N^{\sigma+o(1)}`$. This follows by the same multiplicity bound and the number of smaller integers, using a slowly decreasing exponent margin. For a fixed long position $`i`$, some line in that direction contains at least $`L_i N^{-o(1)}`$ participating indices. On this line take two indices at a positive gap $`d_i\le N^{o(1)}`$, and another pair at a gap $`e_i\ge L_i N^{-o(1)}`$. Taking differences in (4) gives

```math
d_i P_i=G(g r_i+M s_i),\quad
e_i P_i=G(g r'_i+M s'_i),
  \qquad |r_i|,|r'_i|\le N^{\sigma+o(1)}.
```

As $`[M]\ge\mu-\theta>1+\sigma`$, the congruence $`e_i r_i=d_i r'_i\bmod M`$ is an equality. Consequently

```math
|r_i|\le N^{\sigma+o(1)}/L_i,\qquad
|P_i|/x\le N^{o(1)}/L_i,
```

where the second bound uses (2) at the far pair. Let $`D_0=\prod_{\text{long }i}d_i=N^{o(1)}`$. Write $`(t_v,k_v)`$ for the rational coordinates of $`v=P_i`$ obtained using the small gap. Also represent $`h'`$ by subtracting the long step combination from one participating $`u`$. All these rows lie in $`D_0^{-1}\mathbb Z^2`$. The row of $`h'`$ satisfies $`|t_{h'}|\le N^{\sigma+o(1)}`$ and $`|h'|/x\le N^{o(1)}`$.

The row for $`x`$ is $`(0,rsD)`$. It and the row for $`y`$ have determinant of absolute value $`rsD|t_y|=N^{1+o(1)}`$. Express all rows in that basis. Thus the coordinates of a speed $`v`$ become

```math
\left(v/x-(t_v/t_y)y/x,\quad t_v/t_y\right).
```

The image of $`D_0^{-1}\mathbb Z^2`$ contains $`\mathbb Z^2`$ with index $`D_0^2rsD|t_y|=N^{1+o(1)}`$, and the bounds just established give (3) for $`h'`$ and the long steps. This proves the restricted representation assertion.

## 5. One lattice for the whole presentation

Work along subsequences with the side exponents fixed. First, apart from $`o(N^2)`$ edges, the restricted representations of §4 are available with uniform subpower factors. Indeed, for any fixed exponent margin $`\epsilon>0`$, failure for $`\gg N^2`$ edges would let us apply §4 to that subfamily, giving a contradiction. Then let the margin decrease sufficiently slowly.

Set $`T=\min(\log N,\sqrt{\min_i L_i})\to\infty`$. Now omit the $`y`$ of degree below $`N/T`$ on this edge set, costing $`o(N^2)`$ edges. At any remaining $`y`$, choose one restricted representation per incident layer of short indices. The long steps have the **same** coordinates in every representation. Indeed, their difference would have norm $`N^{o(1)}`$ and denominator at most the product of the two lattice indices, $`N^{2+o(1)}`$. Clearing it would yield a relation of height $`N^{2+o(1)}`$ on $`x,y`$, impossible since $`H(x,y)\ge N^{\mu-o(1)}`$.

Let $`\Gamma`$ be the lattice generated by $`\mathbb Z^2`$ and the common long rows. In any of the representations

```math
[\Gamma:\mathbb Z^2]\ge N^{1-o(1)}.
```

Indeed the integer combinations of the long rows in the index box give $`N^{1-o(1)}`$ distinct rows by (1), each of norm $`N^{o(1)}`$. Each coset of $`\mathbb Z^2`$ contains at most $`N^{o(1)}`$ such points. Therefore every restricted lattice contains $`\Gamma`$ with index at most $`N^{o(1)}`$.

The short-index tuples at this $`y`$ affinely span the short-coordinate space. Otherwise a nontrivial affine equation would determine one of the short indices from the others, giving only $`O(N/\min_i L_i)=o(N/T)`$ labels. Choose a fixed number of affinely independent tuples forming an affine basis. Their restricted lattices are all contained in $`q^{-1}\Gamma`$ with $`q=N^{o(1)}`$ by taking the product of their indices over $`\Gamma`$.

Use the rows for $`h'`$ on these layers to solve for the rows of $`h`$ and the short $`P_i`$. The matrix has fixed size and entries $`N^{o(1)}`$, so its nonzero integral determinant has absolute value $`q'=N^{o(1)}`$ and its inverse has entries $`N^{o(1)}`$. We obtain rows of norm $`N^{o(1)}`$ in $`(q q')^{-1}\Gamma`$. This suffices for (3) since all short side lengths are $`N^{o(1)}`$. The same proof with one layer applies if there are no short sides. Taking $`\Lambda=(q q')^{-1}\Gamma`$ proves the proposition on each such subsequence and hence in general by the fixed-margin argument of this section.
