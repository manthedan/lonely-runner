# Local equations lift simultaneously

[Main results and proof index](README.md)

We shorten the twelve-label weighted comparison of [four omissions](../four-omissions/README.md) to eleven labels. The reason is a local polynomial calculation. One can use all positions in a long block simultaneously, while each polynomial test still uses a bounded list of its own labels only.

## 1. A common algebraic solution

Let $`Y_0`$ be a rational point in $`d`$ free variables $`Y`$, and let $`u_i`$ be finitely many further rational values. Suppose $`F_i(Y,U_i)`$ is a homogeneous rational polynomial of positive degree in $`U_i`$, with

```math
F_i(Y_0,u_i)=0,\qquad \partial_{U_i}F_i(Y_0,u_i)\ne0.
```

Consider homogeneous equations

```math
P(Y,(U_i)_{i\in I})=0
```

on various subsets $`I`$, holding at these actual values. There is a dichotomy.

1. There is a nonzero homogeneous equation at $`Y_0`$ formed from one $`F_i`$, or from one $`P`$ and the $`F_i`$ at its arguments.
2. All the equations and all the $`F_i`$ hold simultaneously above **every** algebraically independent complex tuple $`Y`$ over $`\mathbb Q`$.

Only the following local tests are meant in the first alternative. Their number, degrees and coefficient heights for each input are bounded in terms of that input alone. In particular bounded degrees, bounded $`|I|`$ and polynomial heights in $`N`$ give a bounded list of bounded degrees and polynomial height per input, independently of the total number of positions.

First test the leading coefficient of each $`F_i`$ in its extra variable. If none vanish, use a separate test for each $`P`$. Form

```math
\mathcal H(Y,Z)=\prod_{(a_i)_{i\in I}}
\big(Z-P(Y,(a_i)_{i\in I})\big)
```

over all independent choices of roots of the $`F_i`$ in a splitting field over $`\mathbb Q(Y)`$, counting multiplicity. Clear the denominators which are products of the tested leading coefficients up to rational scalars. This uses only bounded-degree polynomial operations for bounded inputs, by elementary symmetry or successive resultants. Assigning $`Z`$ weight $`\deg P`$ gives a homogeneous polynomial, since scaling all free arguments scales all roots by the same factor. Test at $`Y_0`$ the coefficient of the least power of $`Z`$ having nonzero polynomial coefficient.

Suppose none of these tests give an equation at $`Y_0`$. In the common formal power series ring over $`\mathbb Q`$ at $`Y_0`$ lift every $`u_i`$ to a root $`U_i(Y)`$ of $`F_i`$. Each next homogeneous component is determined linearly with coefficient $`\partial_{U_i}F_i(Y_0,u_i)\ne0`$. The field of fractions contains $`\mathbb Q(Y)`$ and these algebraic roots. At the selected series let $`b=P(Y,(U_i(Y)))`$, so $`\mathcal H(Y,b)=0`$. If $`b\ne0`$, divide by the power of $`b`$ indexed by the least exponent just tested. Evaluation at $`Y_0`$ then makes that tested coefficient zero because $`b(Y_0)=0`$. This is a contradiction. Thus $`b=0`$ identically, for every test at once. Embedding the field of these algebraic functions into $`\mathbb C`$ over any prescribed independent tuple gives the second alternative.

## 2. The shortened local test

At $`d=4,5,6`$ use $`p=d+2`$, $`k=d+3`$, $`m=d+4`$. Use the earlier projective class modulo $`P`$ and combined exponent $`x_*=\mu+[P]`$ as in [four branches](../four-branches/local.md). Take

```math
f_6=\frac{1843278661}{619634649},\qquad
f_7=\frac{2481544970831731}{879752233213599},\qquad
f_8=\frac{27183}{10000},\qquad
f_p\alpha<x_*<3\alpha.
```

On a long fixed block apply the same initial and local tests as there, using only lists on at most $`m`$ labels. Thin by finite Ramsey for bounded support patterns and the other finite colors. We get one of the following outcomes.

* The preliminary short support on $`p`$ labels is consecutive of size at most $`p-1`$ or has size at most $`d`$.
* There is an active equation on at most $`d`$ positions on every $`k`$ labels.
* On every $`m`$ labels there is an active equation on at most $`d`$ positions. Also on every $`d+1`$ of each $`k`$ there is an active equation of full support.

The latter two cases arise for a full preliminary support or a nonconsecutive one of size $`p-1`$, so the preliminary short vector uses both ends.

Use the [preliminary argument](../three-omissions/branches.md#1-a-preliminary-rank-calculation) since $`f_p>\rho_p`$. In the last case we have irreducible active equations on every $`d+1`$ of each $`k`$. Suppose no local test succeeds on any $`m`$ labels, including on smaller lists by padding.

The irreducible equations on $`d+1`$ positions are independent up to scaling of their two completing positions. Compare first two completing pairs with one position in common. The resultant test eliminating one active variable uses at most $`d+4`$ labels. If the equations are nonassociate, this gives a success on the remaining $`d`$ variables with those labels, which is excluded. Every two completing pairs are connected by such changes. Normalize these equations.

Take the [normal procedure](../branches/normals.md#2-good-columns-and-short-vectors) on subsets of size $`k'=7,8,10`$ for $`d=4,5,6`$ respectively, with large even width and cutoff just below $`\alpha/(k'-d)`$. On each such subset every $`d+1`$ equation is available by internal completion. The transformed gradients including these equations have rank exactly $`k'-d`$, by projection onto $`d`$ variables as in [the consistency proof](../three-omissions/branches.md#2-consistency-and-packing). Indeed independence follows from using the same $`d`$ and each extra, while higher rank would already give a success there. On every $`d+2`$ the gradients of the $`d+1`$ equations have rank two by restriction to any containing $`k'`$ and the absence of success. Thus the common matrix and packing argument from the same proof excludes a homogeneous removed block, since $`(k'-d)\delta<\alpha`$ for this cutoff $`\delta`$. No test on $`k'+1`$ is needed. We are left with a long block having all $`k'`$ subsets good, with common leading exponent sets.

Choose $`d`$ free positions and leave at least $`2(k'-d)-1`$ positions in each gap between them, including both outer gaps. Apply Section 1 to the active equations $`F_i`$ on the free positions with each further position, and to the good derivative equations on every $`k'`$ formed from the free positions and $`k'-d`$ further ones. Every $`F_i`$ needed for such a test can be formed within those same $`k'`$ labels by completion, using the consistency just proved. Include all bounded choices of these tests and their active reductions before prime selection. Thus Section 1 gives a simultaneous solution for every independent choice of free arguments.

Use [the weighted specialization](../three-omissions/branches.md#4-one-representative-per-gap). In each gap choose $`k'-d`$ positions of one common sign in that simultaneous solution, passing to a subsequence to fix the choices. There is now **one word with all placements** on $`k'`$ positions. Indeed every placement, including repetitions of gaps, arises on a subset of this common solution, satisfying the corresponding derivative equations. The limiting monomial argument thus bounds $`J/(Dn)`$ by $`M_{k'}+o(1)`$ using

```math
M_7=\frac{92720237}{118681920},\qquad
M_8=\frac{90810695595467}{129884160000000},\qquad
M_{10}=0.9261
```

from [the seven- and eight-position estimate](../dense-shift/slices.md#1-three-bounds) and [the ten-position estimate](../four-omissions/placements.md#2-ten-positions). With the usual weights $`W_{k'}`$ these give

```math
\frac{k'-(2+1/(k'-d))M_{k'}}{W_{k'}-M_{k'}}\le f_p.
```

The normal inequality gives a contradiction as in [four omissions](../four-omissions/local.md#3-the-order-comparison). This proves the local test.

## 3. One fewer label at every step

Put $`C=f_6+f_7+f_8`$, $`L=1+2\alpha-\mu`$, $`t=1-\alpha`$, $`b_0=(5+C)/5`$. We claim that

```math
\mu\ge2.70\quad\Longrightarrow\quad
\mu\le b_0,\qquad t\le\frac{5(b_0-\mu)}{C-7}<3.303(b_0-\mu).
```

As in [four omissions](../four-omissions/README.md#2-proof-of-the-comparison), this is for a family with uniform exponents and weight $`N^{2-o(1)}`$. Equality $`\mu=b_0`$ is already excluded there.

For $`\mu\le f_8\alpha`$ take the [four-prime schedule](../four-branches/recovery.md#2-the-schedule) with the present $`f_8`$, using eleven, ten, nine and eight labels successively. For $`f_8\alpha<\mu\le c_8\alpha`$ with $`c_8=296633/108417`$, omit the first step and use ten labels initially. The first step when present uses the same nine-position test as in that schedule, valid since $`\mu/\alpha>2.672`$. The next three steps use Section 2.

At a step with parameter $`d=7,6,5,4`$ respectively we have $`n=d+4`$ available labels and budget $`d-2`$ residues. Set $`p=d+2`$. A rule costing $`j\ge3`$ must supply at least $`j+5`$ labels, since it may be repeated through the step with budget $`j`$ and then followed by the next rule on $`j+5`$ labels. Any rule costing at most two can be repeated throughout.

First use the preliminary short support cases of the cited schedule. On $`s\le4`$ slots two residues suffice. On $`5\le s\le p-1`$ consecutive slots take the $`p-s`$ exterior positions as fixed fillers. This leaves $`s+2`$ slots, recovered by the rank-three rule at cost $`s-3`$. On $`5\le s\le d`$ nonconsecutive slots slide across the $`p`$-subsets to recover at least $`s+n-p+1=s+3`$ slots for $`s-2`$ residues.

The remaining preliminary supports contain the two ends. Let $`a=p`$ in the first step and $`a=p+1`$ in the others. In the case of no success on $`a`$ labels use the bounded list on the $`n`$ labels, padding the ten-label success in the first step. As before recover $`d`$ positions by padding a support to $`d`$ at cost $`d-2`$, then all remaining positions from the active equations on every $`d+1`$ among each $`a`$. Padding can avoid the missing label.

Finally suppose an $`a`$-label success has support $`5\le s\le d`$. Slide over the $`a`$-subsets for $`s-2`$ residues to obtain a set $`W`$ of size at least $`s+n-a`$. We give the details when $`|W|<s+3`$.

* If $`|W|\ge p`$ then every further position can be recovered at no extra cost. Insert it among $`p-1`$ known positions. For an interior position, if the short vector misses just its slot, change the $`p-1`$ chosen positions by omitting a different side among the nearest available $`p`$ known positions, so that its insertion index changes. An exterior position is always used by the short vector. Thus the gradient rule suffices.
* If $`|W|=p-1`$ and $`W`$ is an interval, adjoining one exterior slot does the same.
* In all other cases $`s<d`$. Indeed for $`s=d`$ the union has at least $`p`$ in the first step, or at least $`p-1`$ in a later one with equality only for a consecutive support. In the first step $`s\ge5`$ gives $`|W|\ge7=p-2`$. Later, since $`s<d\le6`$, we have $`s=5,d=6`$ and $`|W|\ge6=p-2`$. In either case equality at $`p-2`$ requires an interval. Record **one further normalized residue**, taking an adjacent position in the interval case. Now $`s-1\le d-2`$, and the enlarged set allows the preceding rules to recover all $`n`$ positions. Drop this directly recorded position before going to the next step, leaving $`n-1`$ available positions.

In all cases use the [exterior-missing convention](../fourth-stage/recovery.md#2-the-record-and-the-missing-position), so the missing position of the final support can be used throughout, with the extra directly recorded position always avoided. As in the cited schedule all new local tests use only labels already recovered at prior primes, and the record is made without the missing label. Letting the margins tend to zero gives

```math
1\le 11t+2L+C\alpha-3\mu=1+5(b_0-\mu)-(C-7)t
```

when $`\mu\le f_8\alpha`$, proving the claim there.

In the range $`f_8\alpha<\mu\le c_8\alpha`$ the ten-label schedule gives

```math
1\le10t+2L+(f_6+f_7)\alpha-2\mu
  \le 6+f_6+f_7-4\mu+(6-f_6-f_7)(1-\mu/c_8).
```

When $`\mu>c_8\alpha`$ use [the two-omission schedules](../three-omissions/recovery.md#5-larger-ratios-of-exponents), with constants

```math
c_6=\frac{611844975235}{205569990094},\qquad
c_7=\frac{56309911777265}{19901404710906}.
```

Retain the negative coefficient of $`t`$ in the first of the remaining rows, using $`t>1-\mu/c_8`$. This gives respectively the upper bounds

```math
6+c_6+c_7-4\mu+(5-c_6-c_7)(1-\mu/c_8),\quad
6+c_6-3\mu+(4-c_6)(1-\mu/c_6),\quad
9-3\mu.
```

All four expressions decrease in $`\mu`$ and are strictly below one at $`2.70`$, which is impossible.

Combining this result with [the sparse coefficient estimate](../sparse-height/README.md#1-weighted-triples) gives the uniform weighted cutoff $`2.7027`$. Indeed $`\mu\ge 2.7027`$ implies $`t<0.000208`$, and at that upper bound on $`t`$ both sparse scores are strictly below $`2.7027`$.
