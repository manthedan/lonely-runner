# How many lifts must a sum have?

**AI-assisted preprint for independent review, 17 December 2026.** Work in a cyclic group of prime-power order and forget its last base-$`p`$ digit. Suppose one particular output of a sumset has exactly $`k`$ possible last digits. We bound the total number of inputs visible before the last digit, and classify all cases of equality. This gives a sharp obstruction to lifting a partial addition table without errors. The proof does not require computation.

## 1. The result

Let $`p`$ be prime, $`N=p^j`$ with $`j\ge1`$, and let

```math
G=\mathbb Z/(pN),\qquad \pi:G\longrightarrow \mathbb Z/N
```

be reduction. Take any number $`r\ge1`$ of nonempty sets $`A_i\subseteq G`$. Write

```math
a_i=|\pi(A_i)|,\qquad s=\sum_i(a_i-1),\qquad T=A_1+\cdots+A_r.
```

For $`x\in\mathbb Z/N`$ the number of lifts is $`h_T(x)=|T\cap\pi^{-1}(x)|`$. Multiple representations of the same sum contribute only once.

**Theorem 1.** If $`h_T(x)=k`$ for some $`x`$ and $`1\le k<p`$, then

```math
s\le(k+1)N-2. \tag{1}
```

At equality every $`A_i`$ projects injectively. Remove singletons, translating the output accordingly. The possibilities are exactly the following.

* The sets are arithmetic progressions in $`G`$ of the given lengths with a common difference prime to $`p`$. Their sum is a progression of length $`(k+1)N-1`$, and $`x`$ is the unique residue with $`k`$ lifts.
* When $`k=1`$ and just two sets remain, one can take an arbitrary set $`A`$ projecting bijectively onto $`\mathbb Z/N`$ and its translate-reflection $`g-A`$, with $`\pi(g)=x`$.

As a consequence, for prescribed projected sizes $`a_i`$, the minimum possible size of a nonempty fiber is

```math
\min\bigl(p,\max(1,\lfloor(s+1)/N\rfloor)\bigr).
```

Indeed (1) gives the lower bound and consecutive intervals realize it. An output with zero lifts is excluded from the theorem. Large families inside a proper subgroup can miss entire residue classes.

A **section** on a subset of $`\mathbb Z/N`$ chooses one lift of each element. Here is the case that motivated this work.

**Corollary 2.** Suppose sections $`a,b,c`$ on $`A,B,C\subseteq\mathbb Z/N`$ satisfy

```math
a(u)+b(v)=c(u+v)\qquad (u\in A,\ v\in B,\ u+v\in C).
```

Then $`|A|+|B|+|C|\le2N+1`$. At equality with all three sizes at least two, the lifted sets $`a(A),b(B),-c(C)`$ are progressions of common unit difference, and their sum has just the lift $`0`$ at residue $`0`$. For example take integer representatives on $`[0,a_0-1]`$, $`[0,N-a_0]`$ and $`[0,N-1]`$, respectively, with $`1\le a_0\le N`$.

Indeed when the total size is at least $`2N+1`$, $`A+B`$ is full, so the three lifted sets with this sign convention meet the hypothesis of Theorem 1. The inequality also has a short direct proof below.

The classical carries question asks for the frequency of errors on the entire addition table. See [Alon](https://web.math.princeton.edu/~nalon/PDFS/carry1.pdf) and [Monopoli](https://air.unimi.it/handle/2434/342841). Here one may prescribe different input and output sets and require exact agreement wherever all three are present. The question came from looking for progressions on different residue classes in the [Lonely Runner residue problem](../bounded-height/).

## 2. The two-set inequality

For two sections with images $`A,B\subseteq G`$ and sizes $`a,b`$, we have

```math
\sum_z\min(2,h_{A+B}(z))\ \ge\ a+b-1. \tag{2}
```

Use $`R_{2N}=\mathbf F_p[t]/(t^{2N})`$ and $`X=1+t`$. Map an element $`u`$ of $`G`$ to $`X^u`$, well-defined since $`X^{pN}=1`$. Modulo $`t^N`$ we have $`X^N=1`$ and $`1,X,\ldots,X^{N-1}`$ form a basis. Thus the span of the $`A`$ monomials has $`a`$ distinct possible initial orders in $`[0,N-1]`$ by elimination. The same holds for $`B`$. Products realize the sumset of these two sets of orders without truncation, giving dimension at least $`a+b-1`$ by ordinary integer addition. But over each residue $`z`$ the vectors are

```math
X^{z+iN}=X^z(1+i t^N),
```

so they contribute at most two dimensions and at most one when there is a single lift. This proves (2).

For Corollary 2, the left side of (2) is at most $`2N-|C|`$. We next prove the inverse assertion for three sets. The reader interested only in the numerical bounds can skip to Section 5.

## 3. A coordinate subspace in the group algebra

We need a recognition lemma for powers in a subspace spanned by monomials. The order of an element is the smallest power of $`t`$ present. Set $`R_N=K[t]/(t^N)`$ with $`K`$ an algebraic closure of $`\mathbf F_p`$, $`X=1+t`$. An element is a unit if its constant coefficient is nonzero.

**Lemma 3.** Suppose $`B\subseteq\mathbb Z/N`$, $`2\le b=|B|\le N-2`$, and

```math
\langle X^u:u\in B\rangle
  =v\langle 1,w,\ldots,w^{b-1}\rangle, \tag{3}
```

with $`v`$ a unit and $`w`$ of order one. Then $`B`$ is an arithmetic progression of unit difference $`d`$ and $`w`$ is an invertible fractional linear function of $`X^d`$.

We allow a change $`w\mapsto (aw+b')/(cw+d')`$ with invertible coefficient matrix and unit denominator. Multiplying the new powers by $`(cw+d')^{b-1}`$ gives the same span as the old ones, by the inverse change. We may adjust $`v`$ accordingly.

First reduce to $`b\le N/2`$. Pair elements by the coefficient of $`X^0`$ in their product. This is nondegenerate on the basis of $`X`$ powers. Choose $`u`$ so that pairing against $`u`$ extracts the coefficient of $`w^{N-1}`$ in the basis of powers of $`w`$. This $`u`$ is a unit, since $`u w^{N-1}\ne0`$. Taking orthogonal complements in (3) gives the same identity with $`B`$ replaced by $`-(B^c)`$, $`v`$ by $`u/v`$, and $`b`$ by $`N-b`$. The product of the relevant powers has degree at most $`N-2`$ in $`w`$, and dimensions give equality. Complements and negatives preserve progressions with a specified unit step, allowing reversal.

### Diagonalizing a derivative

The derivation $`D=X\,d/dX`$ is well-defined since $`p\mid N`$. It acts diagonally with eigenvalues in $`\mathbf F_p`$ on the $`X`$ basis, so $`D^p=D`$ and (3) is invariant under $`D`$. Write $`H=Dv/v`$ and $`F=Dw`$. In the $`w`$ basis, $`H`$ has degree at most $`b-1`$ and $`F`$ degree at most $`b`$, by applying $`D`$ to $`v,vw`$. Moreover

```math
H w^i+iF w^{i-1}\in\langle1,\ldots,w^{b-1}\rangle
  \qquad (0\le i<b),
```

with the second term zero at $`i=0`$. For $`2\le l\le b-1`$ take $`i=b-l,b+1-l`$ and compare coefficients of $`w^{i+l}`$. They vanish since $`i+l=b`$ or $`b+1<N`$. Subtraction gives $`F_{l+1}=H_l=0`$. Hence $`F`$ is quadratic or lower, with nonzero constant coefficient since $`w`$ has order one.

This polynomial cannot be constant, and cannot be a quadratic with a double root $`r`$. In the two cases $`w`$ or $`(w-r)^{-1}`$ would have nonzero constant derivative, contradicting $`D^p=D`$. A linear polynomial is reduced to an eigenvector by subtracting its root. For a quadratic with two distinct roots take the ratio of $`w`$ minus these roots. This yields in both cases a unit $`Y`$ with

```math
DY=\lambda Y,\qquad \lambda\in\mathbf F_p^\times.
```

The eigenvalue is nonzero by the explicit change and belongs to $`\mathbf F_p`$ by diagonality. Also $`Y-Y(0)`$ has order one, where evaluation means $`t=0`$. Write (3) now with unit multiplier $`U`$ and powers of $`Y`$. The function $`DU/U`$ preserves the power span by multiplication, since the individual powers are eigenvectors. It must be constant. Otherwise after subtracting its constant term it has order $`l`$ with $`1\le l<b`$, and multiplying by $`(Y-Y(0))^{b-l}`$ gives order $`b`$, impossible in this span. Hence $`U`$ too is an eigenvector.

### Descending one digit

Induct on the exponent of $`p`$ in $`N`$. Write $`N=pM`$. The basis $`UY^i`$ breaks into classes by $`i\bmod p`$, since distinct classes have different eigenvalues. Each such class spans exactly the coordinate subspace for its eigenvalue on the left of (3). In particular a class with just one index gives a scalar times one $`X`$ monomial. If $`b\le p`$, this applies to $`i=0,1`$, so $`Y`$ is a scalar times a monomial. This includes the prime base case. If $`p<b\le2p-2`$, the same argument applies to the consecutive indices $`p-2,p-1`$.

Suppose $`b\ge2p-1`$. Then $`M\ge4`$ since $`b\le N/2`$, and each nonempty class has size at most $`\lceil M/2\rceil\le M-2`$. The class at $`i=0\bmod p`$ has at least two elements. All monomials of $`Y`$ have exponents in the same nonzero class modulo $`p`$, say $`\lambda`$. The exponents of $`U`$ also lie in one class, say $`\mu`$. Put $`S=X^p`$. Dividing the $`i=0\bmod p`$ identity by $`X^\mu`$ gives (3) in $`K[S]/(S^M-1)`$ with multiplier $`X^{-\mu}U`$ and powers of $`Y^p`$. We may subtract its constant value at $`S=1`$ from $`Y^p`$ to obtain order one in $`S-1=t^p`$. By induction $`Y^p`$ is a fractional linear function of $`Z=S^d`$ for a unit $`d`$ modulo $`M`$.

But $`Y^p`$ has exponents in $`S`$ congruent to $`\lambda`$ modulo $`p`$, since $`p\mid M`$ in this case. Thus $`S\,d/dS`$ acts on it by $`\lambda`$. For a fractional linear expression $`(aZ+b')/(cZ+d')`$ this forces $`ac=b'd'=0`$ by clearing denominators and comparing constant and quadratic terms, since $`1,Z,Z^2`$ are independent. Hence $`Y^p`$ is a scalar times $`S^{\pm d}`$.

In every nonempty index class $`i\bmod p`$ the vectors are now a starting vector $`UY^i`$, $`0\le i<p`$, times successive powers of this monomial. Each exponent in the starting vector produces a progression of distinct exponents of length equal to the class size, filling exactly the available coordinate set. The start is unique since the step generates a cycle of length $`M`$ and the length is less than $`M`$. Thus $`U,UY`$ are scalar monomials and so is $`Y`$.

In all cases its step is a unit since its eigenvalue is nonzero. Equation (3) now gives the asserted progression in the reduced case (the starting vector is monomial by the same uniqueness argument). Undoing the possible complement and the fractional linear change proves the lemma.

## 4. Three sections at equality

Take three sections with images $`A,B,C\subseteq G`$, sizes $`a,b,c\ge2`$, and $`a+b+c=2N+1`$. Assume that over residue zero their sum has just the lift zero, after translation. Each pair realizes equality in (2). If $`a=N`$, every sum of $`B+C`$ is determined by its residue. For now we work uniformly including this possibility.

### Detecting the step

Use the spans of the monomials in $`R_{2N}`$ from Section 2 with scalars extended to $`K`$. For each pair the product span has dimension exactly the sum of their sizes minus one. Thus the two initial-order sets have a sumset of this minimum size and are arithmetic progressions of common difference, as for ordinary integer sets. Indeed, in the rectangular array of sums in increasing order, each monotone lattice path from the first corner to the last must give the same sequence of values. Interchanging adjacent steps equates any two gaps.

All initial-order sets start at zero. At least one of $`a,b,c`$ exceeds $`N/2`$. Its set of orders contains one since some two labels differ modulo $`p`$, so all three have step one.

Choose elements $`f,g`$ of the $`A`$ span with orders $`a-2,a-1`$. The subspace $`fV+gV`$, where $`V`$ is the $`B`$ span, has dimension at most $`b+1`$. Indeed it lies in the part of the product span of order at least $`a-2`$, and that span has initial orders $`0,\ldots,a+b-2`$. Factor $`f=t^{a-2}u`$ with $`u`$ a unit. Dividing by $`f`$ gives

```math
\dim(V+wV)\le b+1\quad\text{in } R_{2N-a+2},
  \qquad w=(g/t^{a-2})/u.
```

Here $`w`$ has order one. The dimension is exactly $`b+1`$, since orders zero through $`b`$ occur and $`b<2N-a+2`$. The whole subspace of positive order in $`V+wV`$ is $`wV`$. Starting with a vector of order $`b-1`$ in $`V`$, take successive preimages in $`V`$ under multiplication by $`w`$ until reaching a unit. Thus $`V=v\langle1,w,\ldots,w^{b-1}\rangle`$. Reduction to $`R_N`$ preserves the dimension and the formula.

The same $`w`$ works for the $`C`$ span. Lemma 3 shows that $`\pi(B)`$ and $`\pi(C)`$ are progressions of common unit difference. To see the compatibility when both sizes are in $`[2,N-2]`$, if $`X^{d'}`$ is fractional linear in $`X^d`$, differentiation as in Section 3 forces $`d'=\pm d\bmod N`$ by comparison of three independent coefficients. Sizes $`N-1,N`$ allow every unit step. Applying this in the three orders gives a common unit step for all three projections, since a progression of length from $`2`$ to $`N-2`$ determines its unit step up to sign. Indeed, after normalization to an interval of size $`b`$, a shift $`j`$ loses $`\min(j,N-j,b,N-b)`$ points for $`0\le j<N`$.

### Aligning the lifts

Scale to make the projected step one, and use indices $`0,\ldots,a-1`$ in $`A`$ and likewise in $`B,C`$, absorbing the three starts into a target $`T_0\in[0,N-1]`$. The sums of lifts are constant on the index triples whose sum is $`T_0\bmod N`$.

Join the successive differences in the three lifted lists by the following rule. The difference at $`i`$ in $`A`$ and that at $`j`$ in $`B`$ agree whenever $`T_0-i-j-1\bmod N`$ belongs to $`[0,c-1]`$, by comparing the two choices of increasing one index. Use all three pairs of lists.

If one projection is full, this equates all differences of the other two lists. Their progression sum has length $`N`$ since their sizes sum to $`N+1`$. The full list is a translate-reflection of that sum, hence is a progression too.

Otherwise assume $`a\le N-2`$ by permuting if possible. Any two consecutive differences in $`A`$ have a common neighbour among the $`B`$ differences since

```math
(b-1)+(c-1)-N=N-a-1\ge1.
```

Every $`B`$ difference has a neighbour in $`A`$ since $`(a-1)+c-N=N-b\ge1`$, and similarly for $`C`$. Thus all differences agree. The only outstanding case is $`a=b=c=N-1`$, forcing $`N=4`$ and $`p=2`$. An edge between $`i,j\in\{0,1\}`$ is missing exactly when $`i+j=T_0\bmod4`$. For $`T_0\ne1`$ the graph is connected. For $`T_0=1`$ the first differences all equal $`d`$ and the second differences all equal $`e`$. Comparing triples $`(1,0,0),(1,2,2)`$ requires $`2(d+e)=0\bmod8`$, impossible since $`d,e\equiv1\bmod4`$.

This proves the classification for three sections. Conversely a sum progression of length $`2N-1`$ and unit step has exactly one residue with a unique lift.

## 5. Arbitrarily many summands

Choose a representation of a lift over $`x`$. Translate each set by the negative of its summand, so each now contains zero and the output of interest is zero. For any subfamily $`I`$ put

```math
T_I=\sum_{i\in I}A_i,\qquad s_I=\sum_{i\in I}(a_i-1).
```

Every $`T_I`$ has trivial stabilizer, since otherwise the full sumset would have a period containing the kernel of $`\pi`$, forcing $`h_T(0)=p`$. [Kneser's theorem](https://arxiv.org/abs/1303.3539) therefore gives

```math
|T_I|\ge 1+\sum_{i\in I}(|A_i|-1)\ge1+s_I. \tag{4}
```

We prove (1) by induction on $`N`$ for fixed $`p`$, simultaneously for all $`k`$. For $`N=1`$ the bound is immediate. A useful observation for the induction is that

```math
\pi(T_I)\ne\mathbb Z/N\quad\Longrightarrow\quad
s_I\le N+(k-1)M-2,\qquad
a_i\le N-M\quad(i\in I), \tag{5}
```

where $`M\le N/p`$ is the order of the stabilizer $`H`$ of $`\pi(T_I)`$. In the quotient of size $`q=N/M`$ the projected summands meet $`b_i`$ classes and have proper aperiodic sum, so $`\sum_{i\in I}(b_i-1)\le q-2`$. Restrict each of them to the class at zero, using $`A_i\cap\pi^{-1}(H)`$ upstairs. These sets contain zero, and their sum has between one and $`k`$ lifts at zero. Division by $`q`$ identifies this projection with reduction from order $`pM`$ to order $`M`$. Apply induction there, then restore at most $`M(b_i-1)`$ labels per set. This gives

```math
s_I\le (k+1)M-2+(q-2)M=N+(k-1)M-2.
```

No $`b_i`$ can exceed $`q-1`$, proving (5).

### One lift

It suffices to consider $`s\ge2N-2`$. By (5) every subfamily of weight $`s_I\ge N-1`$ projects onto all residues. If a subfamily has full projection, the sum of the complementary subfamily is a section. Otherwise two lifts there could be paired with the same summand from the first subfamily at the opposite label to give two lifts at zero. In particular each individual $`A_i`$ must be a section since $`s-(a_i-1)\ge N-1`$.

Remove singletons. With two sets we must have two full sections and the result follows by pairing opposite labels. With at least three sets, choose an interior index $`j`$ such that both prefix and suffix including $`j`$ have weight at least $`N-1`$. Indeed take the first index at which the prefix reaches the threshold, moving from the first to the second index if necessary. The last index cannot be needed since each weight is at most $`N-1`$.

The sums on the two sides excluding $`j`$ are now sections $`U,V`$. By (4),

```math
|U|+|A_j|+|V|\ge s+3.
```

Apply the three-set bound to $`U,A_j,V`$, giving $`s\le2N-2`$. At equality these three sections are progressions with common unit step by Section 4.

Splitting $`U`$ and $`V`$ back into their summands preserves this conclusion. To see it for $`U`$, divide by the step. Its interval has length $`|U|\le N`$. Translate each summand to contain zero, and take the interval of integer representatives for the translated $`U`$ containing zero. Each summand then lies in this interval. At every partial addition two points in the interval have sum represented by a third there. If the interval is $`[-a,b]`$ with $`a+b\le N-1`$, the absolute difference of the integer sum and its representative is at most $`2(a+b)<pN`$. Thus addition takes place in the integers. The span of the sum interval is the sum of the spans of the summands. Since equality holds in (4), each summand is an interval. This finishes the proof for $`k=1`$.

### Two or more lifts

If $`k=p-1`$, (1) follows directly from (4) since $`T\ne G`$. Otherwise assume $`2\le k\le p-2`$, in particular $`p\ge5`$, and $`s\ge(k+1)N-2`$. We can partition the summands into two groups whose sums $`U,V`$ both project onto all residues.

Here are details of the partition. Drop zero weights temporarily, and assign the positive weights $`a_i-1`$ in decreasing order to whichever side currently has smaller total, placing the third on the side of the second in case of a tie. There are at least four positive weights. Write $`u\ge v`$ for the final totals. If $`v\ge2s/5`$, both sides project fully by (5), since

```math
2((k+1)N-2)/5>N+(k-1)N/p-2.
```

Otherwise $`u>3s/5`$. The last weight assigned to this side was at least $`u-v>u/3`$, so this side has at most two members. One is impossible because $`N-1<s/3`$. If it contains the first weight, its second came at index at least four, giving $`u<s/3+s/4<3s/5`$. Thus the lighter side contains the largest weight $`w`$. If this side had proper projection, (5) would give

```math
s\le v+2w\le N+(k-1)M-2+2(N-M-1)
  =3N+(k-3)M-4 < (k+1)N-2.
```

The heavier side already has full projection by (5). Restore zero weights arbitrarily.

Above every residue $`z`$ the fibers of $`U,V`$ at $`z,-z`$ are nonempty and add into the same set of $`k`$ points. By Cauchy–Davenport in the kernel, their sizes sum to at most $`k+1`$. Therefore

```math
s+2\le |U|+|V|\le(k+1)N, \tag{6}
```

proving (1).

## 6. Equality with at least two lifts

We give the remaining inverse argument for $`k\ge2`$, so $`p`$ is odd. In case $`k=p-1`$ equality implies equality in (4) for the entire family. Otherwise it implies equality there for both groups in (6). Thus every set is a section and every pair within one group, or within the whole family for $`k=p-1`$, has sumset size exactly the sum of its sizes minus one. This follows by grouping that pair first in the repeated application of Kneser's theorem.

For two such sections with at least two elements each, [Kemperman's structure theorem in Lev's formulation, Theorem C](https://arxiv.org/pdf/math/0508179#page=6), implies that they are progressions with the same step. Indeed the sum is aperiodic and neither set contains a coset of any nonzero subgroup, so clause (ii) forces both exceptional subsets to be the entire sets. The pair must be elementary. In elementary cases III and IV the sets lie in translates of a subgroup of order $`m>1`$, and their sizes sum to at least $`m`$. Each section meets such a translate in at most $`m/p`$ elements, impossible. This leaves the progression case.

The step of each such progression is unique up to sign. Its differences generate a subgroup of order $`m`$, its length is at most $`m/p\le m-2`$ when the length is at least two, and the interval overlap argument of Section 4 applies in that subgroup. All steps in one group therefore agree up to sign. Their common step generates $`G`$ if the group's sum projects fully. For $`k=p-1`$ the full sum has $`pN-1`$ elements and this proves the result. In (6) neither group can have only one nonsingleton, for then the other has weight at least $`kN-1`$, whereas the larger total in the partition with weights assigned to the lighter side is at most

```math
(s+N-1)/2=((k+2)N-3)/2 < kN-1
```

for $`k\ge2`$. Thus both $`U,V`$ are progressions of unit steps $`d,e`$.

It remains to relate these two steps. Let $`|U|=aN+r`$ with $`0\le r<N`$. Number its fibers by $`i=0,\ldots,N-1`$, using the label of its $`i`$th point starting with index zero. The sizes are $`a+1`$ on the first $`r`$ indices and $`a`$ on the rest. The opposite fibers in $`V`$, numbered $`j`$ by the same convention, have complementary sizes adding to $`k+1`$ by (6). For $`r>0`$ this pairs the first $`r`$ indices of $`U`$ with the last $`r`$ indices of $`V`$ and the remaining intervals with one another. For $`r=0`$ use the full index intervals.

Choose such a corresponding pair of intervals of length at least two. On them the two fiber shapes are fixed up to translation by $`di,ej`$, respectively. Every paired sum of fibers is exactly the same proper set of $`k`$ points by Cauchy–Davenport and equality. This set has no nontrivial period in the kernel. Hence $`di+ej`$ is constant in $`G`$ on the paired indices. As $`i`$ increases by one, $`j`$ has constant difference modulo $`pN`$ and therefore in the integers, since $`|j'-j|<N`$. A bijection of integer intervals of equal length with constant difference has step $`1`$ or $`-1`$. It follows that $`d=\pm e`$, proving the classification.

The converse follows by counting along a progression. This completes Theorem 1.

## 7. Independent finite checks

The [addition-table check](check.py) solves for the last digits by linear equations over $`\mathbf F_p`$. It runs over the prime powers $`2\le N\le9`$, with three projected sizes at least two and total $`2N+1`$ or $`2N+2`$. We order the sizes and take the first two bases up to independent translation, absorbing the translations into the third. In each case it checks that there is a solution exactly at the aligned intervals at equality. There the solution dimension is three, accounted for by choosing the first two starting digits and the common step digit. Among 14,066 tested triples, 68 admit a lift.

The [sumset check](families.cpp) allows arbitrarily many sections, with ambient orders $`8,9,16,25`$ and optionally $`27`$. Every state is a sumset up to translation. A periodic sumset stays periodic and can never have a nonempty fiber of size less than $`p`$. Otherwise adding another nonsingleton strictly increases size. Thus it suffices to record the best score $`s`$ at each state in order of increasing size. The program retains flags for all ways of attaining that score, checking the bound at the smallest nonempty fiber and testing the common step condition at equality, with the two-set exception. It reaches 63,670 states at order 25 and 794,318 at order 27, excluding singletons.

Run in this directory. The larger test uses about 0.75 GB.

```sh
python3 -IB check.py
c++ -std=c++20 -O3 families.cpp -o ./check-families
./check-families
c++ -std=c++20 -O3 -DINCLUDE_ORDER_27 families.cpp -o ./check-families-27
./check-families-27
```

OpenAI Codex and collaborating AI agents developed the argument under human direction. The project’s [license](../../../LICENSE) applies to the code and excludes the mathematical text. The finite checks illustrate the result. There is no formal verification of the general proof.
