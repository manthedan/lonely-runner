# A determinant for modular slopes

[Main results and proof index](README.md)

The entries in the matrix are reduced fractions lifting modular ratios. Their numerator and denominator bounds may be different.

## 1. Setting and local conclusion

Use limiting exponents $`[t]=\lim\log_N|t|`$ on sequences, including uniform limits within chosen dyadic bands. Work with two sets of distinct units $`y,z`$ modulo $`M`$, indexing rows and columns respectively. Let $`[M]=\mu<\infty`$, and let the row set have size $`N^{u+o(1)}`$. The matrix can have empty entries. At every occupied entry fix

```math
R(y,z)=a/b\equiv z/y\pmod M,\qquad
b>0,\quad (a,b)=1,\quad(ab,M)=1,\qquad [a]=p,\quad[b]=q,\qquad E=p+q.
```

For parameters $`0<r\le u`$, $`e_0\ge0`$ assume

```math
E\le 2r+e_0,\qquad \mu-2e_0>\beta r.
```

Use the [constants from the gradient argument](../branches/main.md#1-weighted-reduction)

```math
c_7=\frac{8528094367435635}{3010511040874706},\qquad
c_8=\frac{1019577625654783815}{372499488388604182},\qquad
\beta=\frac{8+c_7+c_8}{5}=2.7139795787\ldots.
```

Let $`P`$ be an earlier modulus with $`(M,P)=1`$, possibly one. At each common column require all the $`a,b`$ at the indicated row positions to be units at $`P`$. Fix the projective class of these slopes modulo $`P`$, meaning the vector up to multiplication by a common unit. Assume $`[P]<\infty`$ and put $`x=\mu+[P]`$.

An active equation is a nonzero homogeneous polynomial in the slopes with all participating partial derivatives nonzero at the point of vanishing. Equations here have bounded degree and integer coefficients of size $`N^{O(1)}`$.

**Local conclusion.** In each row of the table, there exists a fixed length $`a_*`$ such that on $`a_*`$ ordered row positions there is a bounded list of equations on at most $`d`$ of these positions. At every common column at least one of them is active and vanishes, apart from the exceptions below.

| Condition | $`d`$ |
|---|---:|
| $`\beta r<x-2e_0\le c_8r`$ | 7 |
| $`c_8r<x-2e_0\le c_7r`$ | 6 |
| $`c_7r<x-2e_0`$ | 5 |

The list uses just the fixed matrix, those row labels, $`P`$ and the specified projective class. For each fixed $`z`$ there are at most $`N^{a_*u-\eta}`$ exceptional row tuples for some $`\eta>0`$. The exclusions can be made **before** choosing $`P`$ at its prescribed exponent. Empty classes need no list.

Indeed the signed integers $`h_i=a_i b_i`$ at column $`z`$ have total row count at most $`N^{u+o(1)}`$, and each value occurs at most $`N^{o(1)}`$ times. This follows by the divisor bound, since $`z`$ and $`a_i/b_i`$ determine the row residue $`y_i`$. Thus [the packing estimate](../branches/packing.md) applies with $`\alpha=u`$. All exclusions are of that type.

## 2. Perturbing the fractions

For $`k`$ row positions take the central exponent set at even width $`D`$,

```math
m=kD/2,\qquad
\mathcal E=\{s\in\{0,\ldots,D\}^k:\textstyle\sum s_i=m\},\qquad
n=|\mathcal E|,\qquad w=mn-((D+1)^k-n)/2.
```

We spell out the change to the [derivative determinant](../jet-height/second.md#2-an-integer-perturbation). At each column choose integers $`a_i',b_i'`$ such that

```math
a_i'b_i-a_i b_i'=MP,\qquad |b_i'|\le b_i,\quad |a_i'|\le N^{x-q+o(1)}.
```

Use coprimality to solve for $`b_i'`$ modulo $`b_i`$ and then $`x>E`$. Perturb by independent variables $`t_i`$, writing $`\widetilde a_i=a_i+t_i a_i'`$ and likewise for $`\widetilde b_i`$. Take the coefficient vectors in

```math
\left(\prod_i\widetilde a_i^{s_i}\widetilde b_i^{D-s_i}\right)_{s\in\mathcal E}.
```

The order of a coefficient vector is the total degree of its $`t`$-monomial.

Every determinant of $`n`$ such vectors is divisible by $`(MP)^w`$. Indeed the original slopes have a projective class at $`MP`$ by the Chinese remainder theorem, since at $`M`$ the slopes are $`z/y_i`$. Write representatives of the class as $`\lambda_i \lambda(z)`$, all units. Then $`\widetilde a_i/(\lambda_i\lambda(z))-\widetilde b_i`$ has coefficients divisible by $`MP`$ in the ring of fractions with denominators prime to $`MP`$. Dividing by $`\prod_i\lambda_i^{s_i}`$ in each row and by $`\lambda(z)^m`$ in each column is harmless. The [binomial rank bound](../height-cap/determinant.md#2-orders-in-an-integer-determinant) now gives the claimed divisibility, since each vector indexed by a binomial multi-index $`c`$ uses $`|c|`$ difference factors, also after coefficient extraction.

A vector of order $`j`$ has entries bounded by

```math
N^{kDE/2+(x-E)j+o(1)}
```

because the unperturbed monomials use $`m`$ numerators and $`m`$ denominators, and each perturbation costs a factor at most $`N^{x-E+o(1)}`$. Consequently if $`xw>kDn E/2`$, the order-zero vectors alone give an equation on $`k`$ positions by maximal minors.

For the stronger form apply the [gradient deletion and projection argument](../branches/normals.md#2-good-columns-and-short-vectors) with threshold $`T=N^\delta`$, $`0<\delta<u`$. Here the diagonal transformation is $`\operatorname{diag}(1/b_i^2)`$, since each perturbed slope has derivative $`MP/b_i^2`$. A transformed gradient at a zero of a homogeneous equation annihilates $`h=(a_i b_i)_i`$ by Euler's identity.

To recall the construction, on the current common columns take spaces $`V_j`$ of homogeneous polynomials supported on $`\mathcal E`$ vanishing to order at least $`j`$ at every column, $`1\le j\le m`$. Use integer bases of polynomial height with distinct leading monomials in reverse variable order, taking the lexicographically smallest exponent vector first. Record all their partial derivatives of orders below $`j`$, including order zero, as vanishing equations. Remove all columns at which the transformed span of these gradients contains a nonzero integral vector of sup norm at most $`T`$ and repeat on the rest. This stops after boundedly many rounds by monotonicity of the spaces, with removed columns and a final set of good columns.

For a nonempty good set let $`J=\sum_j\dim V_j`$ there. We get

```math
xw\le kDn E/2+(x-E-\delta)J. \tag{1}
```

Indeed greedy selection of the coefficient vectors gives a basis of order sum $`J`$ since vectors of orders below $`j`$ have annihilator $`V_j`$. At each good column the projected lattice argument in the link gives integral directions spanning the transformed gradient space after projection, with projected lengths $`O_k(N^{-\delta})`$. Using the corresponding differentials preserves divisibility by integrality. Replacing the directions by their projections changes each column only by lower-order vectors as in that argument. This gains $`N^{-\delta j}`$ at order $`j`$ in the real bound, giving (1). All inequalities of exponents are read along subsequences fixing bounded integers as needed.

## 3. The thresholds

In the first row of the table suppose first $`e_0\ge r/4`$. Then

```math
x>\beta r+2e_0>\rho_7(r+e_0/2),\qquad \rho_7=82418/29689.
```

Since $`kDn/w\to\rho_k`$ [as even $`D`$ grows](../height-cap/determinant.md#3-the-exponents-for-six-seven-and-eight-rows), the order-zero argument at $`k=7`$ suffices. Use [active reduction](../jet-height/nested.md#2-preparing-a-list-of-equations) on that equation to get the list.

For the rest of the first row take $`k=8`$ and $`\delta`$ satisfying

```math
x-2r-e_0<\delta<r,
```

possible since $`c_8<11/4`$ and $`e_0<r/4`$. In (1) we may replace $`E`$ by $`2r+e_0`$ since $`J\le mn`$. Thus $`xw\le kDn(r+e_0/2)`$, impossible for sufficiently large even $`D`$ since $`\rho_8=2416/893<\beta<4`$. Every column is removed in this case.

In rows two and three take $`k=8,7`$ respectively and $`D=160`$. Write $`C_k`$ for the integer $`M`$ of [the clipping count](../branches/branches.md#1-threshold) at that $`k`$. In particular

```math
c_k=\frac{kDn-(5/2)C_k}{w-C_k},\qquad
w>C_k,\qquad 2w>kDn/2+C_k.
```

Choose $`0<\delta<r/2`$ sufficiently close to $`r/2`$. Since $`x'=x-2e_0>c_k r`$,

```math
x'w>kDn r+(x'-2r-\delta)C_k,\qquad x'>2r+\delta.
```

If $`J\le C_k`$, replacing $`E`$ by $`2r+e_0`$ in (1) gives

```math
x'w+2e_0 w\le kDn r+(x'-2r-\delta)C_k+e_0(kDn/2+C_k),
```

a contradiction. Thus in either row every nonempty good set satisfies

```math
J>C_k.\tag{2}
```

## 4. Good columns on a long block

Fix the row positions and projective class of the local conclusion. At a common column color each $`k`$-subset of positions by good or removed in its restricted class on those $`k`$ positions. In the good case include the sets $`E_j`$ of leading exponents of the bases there. In the removed case include the support pattern of one short vector from Section 2. By [finite Ramsey](../tangent-rank/sliding.md#3-preparing-the-incidences-and-local-lists) take a sufficiently long homogeneous block of positions. All lengths here are fixed independently of $`N`$.

In a good block only rows two and three of the table can occur. Write $`d=k-2`$. Use $`d+3(d+1)`$ positions with $`d`$ free slots and three extra positions in each gap including the ends. Impose simultaneously all the good-column equations from the $`k`$-subsets consisting of the free positions and two extras. They hold at the actual slopes. By [elementary specialization](../tangent-rank/local.md#3-a-specialization-fact) either there is an equation on the $`d`$ free positions, or every algebraically independent complex tuple on these positions extends to a common solution. In the first case use active reduction and include the results in the list.

In the second case [the bound on orders](../branches/branches.md#4-the-bound-on-orders) gives $`J\le C_k`$, contradicting (2). We recall the argument in this simultaneous setting. Index positions by $`i`$ and set $`A_i=B_0^i`$ with an integer $`B_0>D`$. For $`\epsilon\downarrow0`$ take algebraically independent free values $`\epsilon^{A_i}(1+o(1))`$ and simultaneous solutions extending them. Give each extra value sign zero if its absolute value is at most $`\epsilon^{A_i}`$ and one otherwise. Pass to a subsequence with signs fixed. Choose a sign occurring twice in each gap, giving a word $`\omega`$ of length $`d+1`$.

Insert two extra positions of the chosen signs in slots $`i<l`$ of the resulting $`k`$-subset. Those positions come from gaps $`i,l-1`$, numbering from one. For $`s\in E_j`$, rescale that basis polynomial by substituting $`\epsilon^{A_p}`$ times the new variable at position $`p`$, then remove its leading power of $`\epsilon`$. By the leading order it tends coefficientwise to a nonzero multiple of the monomial indexed by $`s`$. At each extra of sign one invert the new variable and clear by its $`D`$th power. This preserves vanishing order at the current points and makes all coordinates bounded. Pass to a convergent subsequence. The limiting monomial vanishes to order at least $`j`$ and each free coordinate tends to one. Hence

```math
j\le |s_i-D\omega_i|+|s_l-D\omega_{l-1}|.
```

Taking the minimum in $`i,l`$ then summing these bounds on the number of possible $`j`$ for each $`s`$ gives $`J\le C_k`$ by definition of the clipping count.

## 5. Removed columns on a long block

Let $`s`$ be the common support size of the short vectors. Take a long core of positions, leaving at least $`k`$ unused positions in each gap including the ends. Every $`s`$-subset of the core can be extended to a $`k`$-subset of the block with the selected support exactly on this $`s`$-subset. Take one such short vector for each $`s`$-subset, now viewed on the core. Its nonzero entries are at most $`N^\delta`$ in absolute value.

If the span of these vectors has a nonzero vector supported on at most $`d`$ positions, then so does the transformed gradient span of the union of the associated removal systems on the block. The diagonal transformation on each restriction is the restriction of the common diagonal $`\operatorname{diag}(1/b_i^2)`$. The [gradient projection criterion](../branches/normals.md#1-a-criterion-for-a-projected-equation) therefore gives an equation on at most $`d`$ positions. Include its active reductions in the list. As with the good systems, we may include all bounded choices of blocks, supports, systems and rounds in these lists. The short vectors themselves need never be specified for constructing a list.

Otherwise $`s>d`$. Let $`H`$ be the joint kernel on the core of the chosen short vectors. It contains the vector $`h`$. Its dimension $`r'`$ satisfies

```math
d\le r'\le s-1.
```

Indeed any $`d`$ coordinate functionals on $`H`$ are independent by the absence of such a combination. Any $`s-1`$ coordinate functionals span its dual by using the full-support relation after adjoining each further coordinate.

Use a rational basis of $`H`$ with polynomial height of exponent independent of the core length. To see this, express each further coordinate using one selected relation and the first $`s-1`$ coordinates. Each remaining relation now constrains those $`s-1`$ parameters with polynomial height of bounded exponent since each uses only $`s`$ positions. At most $`s-1`$ constraints suffice to define their solution space. Take a basis by minors and substitute back.

This writes $`h_i=v_i b_*`$ in that basis, for rational rows $`v_i`$ of length $`r'`$. Thin by Ramsey for the independence of $`r'`$ rows. On a homogeneous subblock of size at least $`s-1`$ every $`r'`$ must be independent because any $`s-1`$ span. Each $`s`$ positions have an integral dependence of sup norm at most $`N^\delta`$. But

```math
(s-r')\delta\le(k-d)\delta<r\le u.
```

Thus the [packing estimate](../branches/packing.md) excludes sufficiently long such subblocks. The height exponent just proved allows choosing the required length in advance. Apply the exclusion for all possible $`s,r'`$ and every subtuple of the required length $`K`$ in the $`a_*`$ positions. Extending an excluded subtuple costs at most $`N^{(a_*-K)u+o(1)}`$, giving the stated power saving for each column. This completes the local conclusion.
