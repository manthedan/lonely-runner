# Coupled rounding at powers of five with a missing unit class

**AI-assisted computational preprint for independent review, 17 December 2026.** We use the [finite path criterion](../five-counts/README.md#1-paths-and-weights) on a cyclic group of order a power of five. The new bound concerns the case in which the allowed sums miss a nonzero residue class modulo five. Two complementary rounding parameters give counts on eleven levels. Near equality on a sum and difference grid couples the remaining rounding errors on different parts of the parameter interval.

**Theorem.** Let $`G=\mathbb Z/5^e`$ with $`e\ge1`$. Suppose $`E\subseteq G`$ misses a nonzero residue class modulo five and $`|E|/|G|>16/25`$. The probability law giving mass $`7/27`$ to $`5G`$ and $`20/27`$ to its complement, uniform within each part, is feasible.

The proof includes finite integer calculations. Section 7 gives an independent replay procedure and the details of the search reductions.

## 1. Paths and counts

Write $`|G|=25M`$ with $`M`$ a power of five. We may suppose $`25\mid M`$. Indeed preimages under reduction from any larger power preserve path scores, since the input and output sets lift to their full preimages. For a specified lifted difference or double, a lift of the first coordinate and the relation specifying the output give the needed pair. Throughout, the size of a set in one first class (a residue class modulo five) is measured in units of $`M`$. A first class thus has size five. Its unit of size has price $`w_0=7`$ for class zero and $`w_i=5`$ for every nonzero class $`i`$. The total price is 135.

At a row with inputs $`A,B\subseteq G`$ form all pairs $`(a,b)\in A\times B`$ such that $`a+b\in E`$ and at least one input is a unit. Use the two sets $`U,D`$ of outputs $`2a,b-a`$, respectively. On a pure step enlarge $`U`$ to $`2A`$. The next inputs are subsets of the complements of $`U,D`$ in that order for a left step and in reverse order for a right step. The following group graph includes every admissible path. As usual, a right or left edge in the table may be taken whenever its source group is reached.

| Group | Bins | Next groups | Direction | Pure |
|---|---|---|---|---|
| 0 | 0–3 | 0, 1, 2 | left | yes |
| 1 | 4, 5 | 3 | left | no |
| 2 | 6, 7 | 4 | either | no |
| 3 | 8–11 | 2, 3 | right | no |
| 3 | 8–11 | 1 | right | yes |
| 4 | 12, 13 | 0 | right | yes |

A path can start anywhere and can stop only in group 4. We need that the sum, over its rows, of the prices of the two inputs less 135 is at most the last difference price.

For $`0<s<1/2`$ round every single-class size $`X`$ to the paired count

```math
a=a^++a^-,\qquad a^+=\lfloor X+1-s\rfloor,\qquad
a^-=\lfloor X+s\rfloor.
```

We can ignore a null set of ties throughout. The two components are recovered as $`\lceil a/2\rceil,\lfloor a/2\rfloor`$. The complementary count is $`10-a`$ and its components are $`5-a^-,5-a^+`$. The integral of $`a`$ over the half interval is $`X`$.

We write $`A_i,B_i`$ also for the paired counts when discussing this discrete graph. The row gain is

```math
L=\sum_i w_i(A_i+B_i-10).
```

The score of a path is the sum of its gains less the last paired difference price. Its integral is the score sought in the unrounded criterion.

## 2. Omission words and coverage

Write $`t_i=f_i+\phi_i`$ for the omitted size in class $`i`$, with $`f_i`$ integral and $`0\le\phi_i<1`$. We have $`\sum t_i<9`$. Exactly one first class is empty of allowed sums and it is nonzero. As in the [count transfer](../five-counts/README.md#2-two-rounding-rules), let $`\kappa(s)`$ be the greatest number at most $`s`$ admitting a base-five expansion using only the digits $`0,2,4`$. Write

```math
P_i=f_i+\mathbf1_{\phi_i\ge\kappa(s)},\qquad
Q_i=f_i+\mathbf1_{\phi_i\ge\kappa(1-s)}.
```

Here $`P,Q`$ name the words for the larger and smaller component, respectively. An upper bound on either word is allowed. Words are printed in order of first classes $`0,\ldots,4`$. Multiplication by a common unit is harmless.

The transfer uses the following elementary observation about endpoints. If $`m=\lfloor Ms\rfloor`$ and $`k`$ is the largest integer at most $`m`$ with only even base-five digits, then $`M\kappa(s)\le k+1`$ by truncating an allowed expansion. Thus $`\phi_i<\kappa(s)`$ implies that the integer $`M\phi_i`$ is at most $`k`$, including the case when $`\kappa(s)`$ is the left endpoint of a gap.

Let $`a`$ be the number of digits with $`P_i>f_i=Q_i`$ and $`b`$ the number with $`Q_i>f_i`$. Then

```math
2\sum_i f_i + b+\min(\lfloor a/2\rfloor,b)<18. \tag{1}
```

Indeed each of the latter $`b`$ digits has $`\phi_i\ge1/2`$. Two digits of the former kind and one of the latter together have fractional parts summing to at least one, since $`2\kappa(s)+\kappa(1-s)\ge1`$. To see this last inequality, reflect the allowed digit set about $`1/2`$. Each complementary gap has right endpoint at most twice its left endpoint, as follows immediately from the first omitted digit.

Enumerating (1), including all three upgrade statuses on the four represented classes, gives 7,380 possibilities before rotations. The checker verifies that each is covered by the following list.

* For a stationary upper bound on both words use
  $`00325,00523,00532,11145,11253,11451,11522,31125,31152,31251,41115`$.
  We also reuse $`11235,11352,21135,21153,21351`$ from the [count theorem](../five-counts/README.md), whose point-weight ratio $`16/11`$ is stronger than $`7/5`$.
  Reduction toward the uniform law may be done **at the rounded level** here. Indeed every word on this list has an omitted-size bound zero, one or two in some unit class. For a primitive first pair in that sum class both local count minima are at least $`(a+b-5)_+`$ by matching a single allowed sum on the five-point grid. This gives the uniform path bound by following matched counts as in the next paragraph.
* For alternating upper bounds $`P/Q`$ use $`11325/00215,11523/00512,11532/00521,12225/01115,21252/10151,21522/10511,21225/10115`$.
* Use paired upper bounds $`11154/00053`$ or $`d54/d53`$ for $`d=001,010,100`$ (concatenating the displayed digits).
* The remaining actual pairs are $`d54/00054`$ with the same three choices of $`d`$, and $`00054/00054`$.

For the first two bullets the ordinary count verifier applies to both starting phases for this fixed $`s`$. In the five reused stationary calculations the uniform bound on the rounded graph follows by taking the potential $`R=\sum_i(a_i+b_{e-i}-5)_+`$, where $`e`$ is an allowed unit sum digit on the coarse grid. Each matched pair of classes forces both projection counts to be at least the respective positive part. Thus for the next row $`R'-L'`$ is at least $`R`$ with unit prices, since $`R'-L'=\sum_i(5-a'_i-b'_{e-i})_+`$ and the two forbidden positions again sum to $`e`$. Also the last difference price bounds $`R`$ from above. Summing gives the assertion. Both starting phases together bound the paired score by zero.

The third bullet is tested directly by the paired method below. In the fourth bullet $`t_4<4`$ and $`t_4\ge3+\kappa(1-s)\ge3.5`$. In the three cases with a nonzero $`d`$, some class other than 3 or 4 has omitted size at least $`\kappa(s)`$, hence

```math
t_4<4-\kappa(s).
```

This permits a stronger paired test. The remaining case $`00054/00054`$ needs compensation between offsets.

## 3. Local projections

The [count transfer](../five-counts/README.md#2-two-rounding-rules) gives two minima $`u(F,a,b),d(F,a,b)`$ by taking all subsets of $`\mathbb Z/5`$ of sizes $`a,b`$ as inputs and all sets of $`F`$ omitted sums. They minimize the number of contributing first coordinates and the number of differences, separately. For every first-class pair except $`(0,0)`$ use both the alternating and opposite transfers. For the former take both input counts in the same component. For the latter take opposite components. The double bound uses the omission word for the second input component and is a bound in the first component. The difference bound uses the word for the first component and is a bound in the second. Our two words dominate the opposite-rule words as $`\kappa(s)\le s`$. Wherever the first omission digit bound exceeds the second by one, the actual omitted mass is strictly less than the first. Use the [strict difference improvement](../five-counts/README.md#a-refinement-for-strict-bounds) on this larger digit.

A bound $`v`$ for the larger or smaller component yields a paired bound $`2v-1`$ or $`2v`$, respectively. In each output class take maxima of all the bounds. On pure steps the doubles are exact.

### A cover on successive rows

The rest of this section and Section 4 concern the sum digit four. In a parent pair of classes $`i,4-i`$ write $`B`$ for the second input in class $`4-i`$ and $`U`$ for the double hits in class $`2i`$. Thus $`U`$ is a subset of twice the first input there, also when the step is pure. In the child let $`X`$ be the input avoiding the differences, in class $`4-2i`$, and $`Y`$ the input avoiding the doubles, in class $`2i`$. Hence $`U,Y`$ are disjoint. Write $`H`$ for the omitted sums in class four. For $`e\in X,z\in U\sqcup Y`$ at least one of

```math
z+e\in H,\qquad z+2e\in 2B^c,\qquad z-e\in D'
\tag{2}
```

holds, where the complement is relative to the first class and $`D'`$ is the set of child differences from the indicated inputs, signed for this display. Indeed for $`z\in U`$ the element $`z/2`$ of the parent cannot pair with $`z/2+e`$. For $`z\in Y`$ use the child. The child first input is $`X`$ for a right step and $`Y`$ for a left step. To test a double bound, remove those child first coordinates which contribute hits. The remaining grid uses only the first two families of lines.

Within first classes the coordinates have modulus $`5M`$. Carries translate the intercepts. Suppose the grid in (2) has side lengths $`l,r`$ in ordinary cardinalities and the three families have at most $`H_0,W_0,D_0`$ lines. Then

```math
[T^j]\,(1+T)^{H_0}(1+2T)^{W_0}(1-T)^{D_0}=0\pmod5
  \quad (j<l,\ H_0+W_0+D_0-j<r). \tag{3}
```

This is the [monic reduction](../five-counts/README.md#a-polynomial-inequality). With a primitive $`(5M)`$th root $`\zeta`$, use grid coordinates $`\zeta^e,\zeta^z`$. A line of the middle family gives a factor $`X^2Y-\zeta^v`$ with initial homogeneous part $`2X+Y`$ after reduction modulo $`\zeta-1`$ and translation to $`(1,1)`$. The other two factors give $`X+Y,Y-X`$. The product vanishes on the grid, so its initial homogeneous part belongs to $`(X^l,Y^r)`$ by division by the two monic coordinate polynomials before reduction. Extra linear factors preserve this membership.

### A scalar consequence

Use the parent rounding parameter $`\alpha`$, meaning the count is $`\lfloor X+1-\alpha\rfloor`$ for size $`X`$. Put $`m=\lfloor M\alpha\rfloor`$, $`h=M-1-m`$. Denote the parent counts of $`B,U`$ by $`p,g`$ and the child counts of $`X,Y`$ at $`1-\alpha`$ by $`x,y`$. Assume $`p,x,y>0`$. We have $`y+g\le5`$.

Take $`F=3`$ on the parent smaller component when using a $`Q`$ ending in 3. Otherwise take $`F=4`$. In either case $`H_0=FM+m`$ is sufficient. For $`F=4`$ we also have $`|H|<4M`$ in ordinary cardinalities. Set

```math
c=x+y+p+g-F-7.
```

The child difference count is at least $`\min(5,c)`$. The double count is at least $`\min(x,c)`$ when $`X`$ is first and $`\min(y,c-\mathbf1_{F=3})`$ when $`Y`$ is first.

For differences, assume $`1\le c\le5`$, decreasing $`x`$ to reach $`c=5`$ if necessary. This leaves a positive lower bound on $`x`$, by $`y+g,p\le5`$. Failure gives the line counts

```math
H_0=FM+m,\quad W_0=(5-p)M+h,\quad D_0=(c-1)M+h.
```

The grid sides exceed $`(x-1)M+h`$ and $`(y+g-1)M`$, by opposite rounding and the disjoint union. In (3) write the polynomial as $`P(T^M)R(T)`$ by Frobenius, with

```math
P=(1+T)^F(1+2T)^{5-p}(1-T)^{c-1},\qquad
R=(1+T)^m(1+2T)^h(1-T)^h.
```

Here $`\deg P=x+y+g-3`$ and $`\deg R=M-1+h`$. At least one coefficient of $`P`$ at $`x-1,x-2`$ is nonzero. Negative indices give zero. This finite test is in [digits.py](digits.py). The coefficient of $`R`$ at $`h`$ is nonzero. For digit $`j`$ of $`h`$, the corresponding coefficient at $`j`$ of $`(1+T)^{4-j}(1+2T)^j(1-T)^j`$ has values $`1,4,2,1,1`$ for $`j=0,\ldots,4`$. The digit polynomial has degree $`4+j`$, precluding any carry from the same residue. Stripping digits proves the assertion.

Take the coefficient at $`(x-1)M+h`$ if $`P`$ has nonzero coefficient at $`x-1`$. Otherwise use $`(x-1)M+h-1`$, where the coefficient at $`x-2`$ multiplies the leading term of $`R`$. Both choices contradict (3).

For doubles write $`u`$ for the child double count and suppose it is below the claimed bound. Omit the difference factor. With $`H_0,W_0`$ as before the residual polynomial has degree $`M-1`$ and the coarse polynomial is $`(1+T)^F(1+2T)^{5-p}`$. For $`0\le j\le4`$ its coefficients at $`j,j-1`$ do not both vanish, also checked in [digits.py](digits.py). Hence at least one of the full coefficients at $`jM,jM-1`$ is nonzero.

* With $`X`$ first the reduced sides exceed $`(x-u-1)M`$ and $`(y+g-1)M`$. Use $`j=x-u-1`$ and $`u\le c-1`$.
* With $`Y`$ first and $`F=3`$, the sides exceed $`(x-1)M+h`$ and $`(y+g-u-2)M+m+1`$. Use $`j=x-1`$ and $`u\le c-2`$.

In both cases (3) is contradicted. With $`Y`$ first and $`F=4`$ keep the latter side bounds and reduce $`H_0`$ to $`4M-1`$. The coarse polynomial now uses exponent three on $`1+T`$, and the residual is $`(1+T)^{M-1}(1+2T)^h`$. Its coefficient at $`h`$ is one in $`\mathbb F_5`$, by the expansion of $`1/(1+T)`$ up to that degree. Its degree is $`M-1+h`$. As for differences take the coefficient at $`(x-1)M+h`$ or the preceding one. Since $`u\le c-1`$ both alternatives again contradict (3).

For the larger child component apply this bound to the smaller parent component, and conversely. Lower bounds on $`g`$ may be used throughout.

## 4. A digit calculation for the paired counts

When $`t_4<4`$ we use (3) a second way. Set $`m=\lfloor Ms\rfloor`$ and

```math
R(k)=\left\lfloor\frac{k-1}2\right\rfloor M+
\begin{cases}m&k\text{ odd},\\ M-1-m&k\text{ even}.\end{cases}
```

A set has paired count at least $`k`$ precisely when its cardinality exceeds $`R(k)`$.

In the notation of (2), denote paired counts by $`x,y,p,g`$. For the calculation require all four to be positive. Use the capacities

```math
l_0=R(x),\qquad r_0=R(y)+R(g)+1,\qquad W_0=5M-1-R(p).
```

Thus the grid sides are strictly larger than their capacities. We may use a lower bound on $`g`$. In a single-row test just use $`l_0=R(x),r_0=R(y),W_0=0`$ on the two present inputs with $`X`$ first. We take $`H_0=4M-1`$. When $`t_4<4-\kappa(s)`$ we can take $`H_0=4M-1-\lfloor M\kappa(s)\rfloor`$ by integrality.

To prove a lower bound $`d`$, for differences use $`D_0=R(d)`$ and keep the capacities. For doubles use $`D_0=0`$ and reduce the capacity of the side containing the first child input by $`R(d)`$. This tests failure of the proposed bound, since at most $`R(d)`$ elements were removed. We need some nonvanishing coefficient satisfying

```math
l_0-j-\delta_1\ge0,\qquad
r_0-H_0-W_0+j-\delta_2\ge0,
```

where $`\delta_1=R(d)`$ for doubles with $`X`$ first and zero otherwise, and $`\delta_2=R(d)-\delta_1`$.

The following finite procedure in [digits.py](digits.py) checks these conditions simultaneously for all powers $`M`$. Use the digits of $`m`$ from low to high. The low digits of $`R(k)`$ are those of $`m`$ or their complements to four according to the parity of $`k`$. For $`H_0=4M-1`$ all low digits are four. For the other choice of $`H_0`$, the digits of $`\lfloor M\kappa(s)\rfloor`$ copy those of $`m`$ through the first odd digit from the high end, inclusive, and then are zero. Indeed the previous even digit followed by infinite fours gives this endpoint. If no odd digit occurs copy all digits. Reading in reverse, the verifier starts in either of two states. State zero outputs zeros and can change to state one by copying an odd digit. State one only copies even digits. Require final state one. Complement these outputs to four to get the digits of $`H_0`$. In either calculation track the carry in $`(M-1)/2-m`$ and require no final borrow.

For each such input digit sequence we propagate a collection of triples $`(P,r,s')`$, starting with $`(1,0,1)`$ for successive rows or $`(1,0,0)`$ for a single row. The polynomial $`P`$ is over $`\mathbb F_5`$, and the other entries are carries for the two inequalities. At one digit, multiply $`P`$ by the factors in (3) with exponents equal to the current digits of $`H_0,W_0,D_0`$. For each choice $`u`$ of the current digit of $`j`$ retain the polynomial whose coefficients are those of the product at indices $`u+5v`$, placed at $`v`$. This is exact by Frobenius. The new degree is at most two since $`2+3\cdot4=14`$. Update each carry by adding to it the signed sum of digits for its inequality and dividing by five with rounding down. The extra one in $`r_0`$ is already in the starting carry.

At each carry pair, keep a basis for the vectors there modulo the span of vectors at componentwise larger carry pairs, processing the latter pairs first. This preserves the existence test. Every future coefficient at fixed remaining digits is a linear functional of $`P`$ and a larger carry only relaxes the inequalities. Thus a nonzero value on a discarded vector forces a nonzero value on some retained vector with sufficient carries. Conversely a nonzero value on a basis combination has the same implication for the original collection.

All these states are finite since the carries are bounded. Close under all digit transitions. For the first choice of $`H_0`$, append the two highest low digits separately to distinguish

```math
0<s<1/5,\quad 1/5<s<8/25,\quad
8/25<s<2/5,\quad 2/5<s<1/2.
```

This uses $`25\mid M`$. For the other choice we can simply take all reachable final states.

Finally multiply by the factors using the remaining exponents, with three on $`1+T`$, and check the inequalities with the remaining capacities and the two carries. For fixed parities, fixed $`d,p`$ and fixed top part of $`R(x)`$, this gives a minimum required sum of top parts for the second capacity. The verifier takes the worst such minimum over final states in the specified range. These calculations give the extra projection tables used alongside Section 3.

## 5. Compensation across offsets

Consider a fixed set $`E`$ for which some offset needs the last exceptional case $`P=Q=00054`$ in Section 2. Choose the indicated rotation. Then $`3.5\le t_4<4`$ and $`t_0+t_1+t_2<1/2`$, so this rotation is unique. Throughout the lower interval $`0<s<1/5`$ we may use $`11154/00054`$. This interval will pay for all losses in the upper interval $`8/25<t<1/2`$ where $`00054/00054`$ is needed. Between $`1/5`$ and $`8/25`$ the exceptional pair itself gives an unmodified bound. At all other offsets use any applicable case with zero modification.

### Three masses

Let $`X,Y`$ now denote the masses in a parent pair of classes $`i,4-i`$, and $`Z`$ the mass in the child class $`4-2i`$ avoiding the differences. Take integers $`a,b,c`$ from one through five summing to ten. Call this triple admissible if

```math
[T^{a-1}]\,(1+T)^3(1-T)^{5-c}\ne0\pmod5.
```

The only exclusions are $`(3,3,4)`$ and $`(4,4,2)`$. We claim that every admissible triple satisfies

```math
(a-X)_+ + (b-Y)_+ + (c-Z)_+ \ge 1. \tag{4}
```

Otherwise write the three deficits as $`\alpha,\beta,\gamma`$. A grid of sides $`(a-\alpha)M,(b-\beta)M`$ is covered by at most $`4M-1`$ sum lines and $`(5-c+\gamma)M`$ difference lines. After padding, use (3) at

```math
j=(a-1)M+r,\qquad r=(1-\alpha)M-1.
```

Its complementary exponent is $`(b-1+\gamma+\alpha)M<(b-\beta)M`$. But $`\gamma M\le r<M`$ and the polynomial factors as

```math
(1+T^M)^3(1-T^M)^{5-c}(1+T)^{M-1}(1-T)^{\gamma M}.
```

The last two factors have degree $`M-1+\gamma M<M+r`$. Their coefficient at $`r`$ is $`(-1)^r2^{\gamma M}`$ modulo five by the geometric series for $`(1+T)^{M-1}`$, so admissibility contradicts (3).

Suppose $`0<s<t<1/2`$, $`2s\le t`$ and $`s+2t\le1`$. An **upper event** for an admissible triple means that the counts at $`t`$ are $`(2a,2b,2c)`$ with at most one coordinate decreased by one. The counts at $`s`$ are then $`(2a,2b,2c)`$ with at least two coordinates decreased by one. When all three upper counts are even, all three decrease.

Indeed the two counts of any mass differ by at most one. An odd upper count stays the same at the lower offset. For an even upper count $`2a`$, the deficit is less than $`t`$, and if the lower count does not decrease then the deficit is less than $`s`$. In the all-even case (4) therefore forces all three decreases. With one odd upper count $`2a-1`$ the corresponding deficit is less than $`1-t`$. An increase at another coordinate would give deficit zero there, leaving less than $`t`$ at the third coordinate and contradicting (4). If neither even count decreased, the total deficit would be less than $`1-t+2s\le1`$.

### Integration

In the upper calculation subtract one per marked position for $`8/25<t<2/5`$ and six per marked position for $`2/5<t<1/2`$. In the lower calculation add four per position in a chosen set of lower marks. Section 6 ensures that the upper marked positions can be chosen as lower marks at

```math
s=
\begin{cases}
  3/20+(t-8/25)/4,&8/25<t<2/5,\\
  3(1/2-t)/2,&2/5<t<1/2.
\end{cases}
```

The two images are disjoint subsets of $`(0,1/5)`$ and the earlier offset inequalities hold. The absolute slopes are $`1/4`$ and $`6/4`$. Thus the integrated surcharge from these lower marks equals the integrated subtraction. We may choose no marks on the remainder of the lower interval. This proves the desired inequality for each fixed path, once Section 7 verifies that every modified score is nonpositive.

## 6. The marked positions

Mark a position only on a step from group 1 to group 3. To mark it, choose a run ending with that step, of the form

```math
3^r,\ 1,\ 3,\qquad r\ge0.
```

The final row can be used again as the first row of a later run. There is only one charge per position, even with several possible starting points. These rules are implemented in [markers.hpp](markers.hpp) and [paired.cpp](paired.cpp).

### Upper marks

Use paired counts at $`t`$. Along the run through group 1 keep a selected digit $`i`$ in $`\{0,1,2,4\}`$, with counts $`a=A_i,b=B_{4-i}`$. Each step from group 3 replaces $`i`$ by $`j=4-2i\bmod 5`$. Require $`i=1`$ in the last such group 3 and $`i=2`$ in group 1.

* In group 3 require $`a>0`$, every other first count at most one and every other second count at least nine.
* In group 1 require $`a\ge6,b\le5`$, every other first count at most one and every other second count at least seven.
* In the final group 3 require $`B_0\ge8`$.
* On the first row, including the case $`r=0`$, require every other second count at least nine, and require

```math
a\ge7,\qquad 1\le b\le8,\qquad 9\le a+b<19,\qquad
\lceil a/2\rceil\ne\lceil b/2\rceil.
```

  At most one of $`a,b`$ may be odd. In the next row require $`z\ge19-a-b`$ where $`z=A_j`$ after a right step or $`B_0`$ after a left step.

The first row gives an upper event in Section 5 with integers

```math
u=\lceil a/2\rceil,\quad v=\lceil b/2\rceil,\quad c=10-u-v.
```

Indeed $`1\le c\le5`$ and the triple is admissible. The two parent deficits have sum less than one, so (4) gives $`z\le2c`$. The lower bound on $`z`$ proves the assertion.

For $`r\ge2`$ there is one further condition. Start $`K=w_i a`$ at the first row and add

```math
w_i a+w_{4-i}(b-10)
```

at every subsequent row through group 1. Keep every partial value positive and require the final value at least 31.

In all the group 3 rows before group 1, every double of the selected first input is hit. Choose a second class yielding a primitive pair in a sum class among zero, one and two. Such a class exists and is different from $`4-i`$. The second input there has mass greater than four whereas the omitted mass in that sum class is less than one. Thus the next selected pair satisfies $`a_{\mathrm{old}}+b_{\mathrm{new}}\le10`$. Since $`w_{4-j}=w_i`$, every partial $`K`$ is bounded above by the current $`w_i a\le70`$.

In the upper calculation retain the greatest arriving value of $`K`$, allowing also an offer conditional on the next first count threshold for a fresh start. A fresh start using a different digit precludes continuation of the old run by the bound on other first counts. For $`r=1`$ a value of 91 offered to group 1 implements the exemption from the $`K`$ test since the final increment is at least $`-20`$. The calculation marks every position for which at least one run qualifies.

### Lower marks

Choose any subset of upper marks transported by Section 5. At the lower offset $`s`$ charge four at the **start** of a witnessing run for each of these positions. The lower calculation allows every such choice, as follows.

The upper bound one on other first counts and the lower bounds seven or nine on other second counts remain valid. The group 1 tests relax to $`A_2\ge5,B_2\le6`$, and the final test relaxes to $`B_0\ge7`$. Write $`a,b`$ now for the two selected lower counts at a start. By the upper event,

```math
a\ge7,\quad 1\le b\le8,\quad u=\lceil a/2\rceil\ne v=\lceil b/2\rceil,
  \quad c=10-u-v\in[1,5].
```

At least one of $`a,b`$ is odd. The next lower count in the position avoiding the difference lies in

```math
[2c-1,\ 2c-1+\mathbf1_{a,b\text{ both odd}}].
```

For $`r=0`$ these conditions suffice. For $`r>0`$ the verifier checks that the initial cap can reach the lower endpoint and clips it to the upper endpoint. It may leave the lower endpoint unenforced after this check, which only admits extra witnesses.

For $`r>0`$ track a proposed upper run. A lower count $`a`$ permits the upper count $`a`$ for even $`a`$ and any of $`a-1,a,a+1`$ for odd $`a`$. Thus there are at most nine choices for an upper pair. At each keep the largest possible partial $`K`$ as above, including the exemption for $`r=1`$. Impose the first-row conditions on the proposed upper pair and the bound on the following upper count. On each continuation require a positive upper first count and the upper inequality $`a_{\mathrm{old}}+b_{\mathrm{new}}\le10`$. In group 1 impose the upper endpoint conditions on the selected pair.

For each edge of a run write $`x,y,z`$ for the proposed upper counts in the three positions of (4) and $`a,b,d`$ for the lower counts. Use the following necessary conditions.

* The upper difference test from the single row must leave room for $`z`$, using the weaker of the two upper ranges.
* When $`u,v,w`$ obtained by taking the ceilings of $`x/2,y/2,z/2`$ form an admissible triple and $`x+y+z\ge19`$, require

```math
a\le2u,\quad b\le2v,\quad d\le2w,\qquad
a+b+d\le37-x-y-z.
```

  This follows from Section 5, including the all-even case.

At the edge out of group 1 test the final partial value, with an upper proposal $`z\ge8`$. Retain the greatest lower count $`d\ge7`$ possible under these conditions and the existing cap, and use the whole interval from seven through that maximum. No accepted lower branch can stop with a prepaid run still in progress. Thus the calculation allows every required marked set.

## 7. Finite verification

Run the following in this directory with Python 3.10 or newer and a C++20 compiler supporting 128-bit integers. Keep assertions enabled. No solver, external tables or numerical tolerances are required.

```sh
python3 -IB check.py
```

The options following `--only` are `cover`, `ordinary`, `high`, `low` and `plain`. Each choice runs the coverage calculation, with the other calculations separated as follows.

* The ordinary tests invoke [count5.cpp](../five-counts/count5.cpp) on the eleven stationary and seven alternating jobs in Section 2. The five cited stationary tests are already covered by the earlier proof.
* The high tests use $`00054/00054`$ on the three intervals above $`1/5`$, with rates $`0,-1,-6`$. The low test uses $`11154/00054`$ below $`1/5`$ with rate four.
* The plain tests use the four pairs ending in $`54/53`$ and the three pairs with the improved $`4-\kappa(s)`$ omission bound from Section 2. The latter use the extra successive-row calculation only. All seven use zero rate.

For comparison, the eleven paired runs tested 3,924,784,953 rows and queued 10,729,762 obligations in total.

For the paired calculations [check.py](check.py) builds the projection tables afresh. [paired.cpp](paired.cpp) uses the following reduction of the path bound to finite inequalities.

### Base tables

A cap is a componentwise upper bound on two input vectors. In [single.hpp](single.hpp) use two six-level graphs with alternating components. For high use omission bound $`00054`$ on both, for low use $`11154/00054`$, and for plain use $`11154`$ on both. All these choices dominate the required omissions. Use the alternating-component minima from Section 3 without any additional tests.

For each group, phase and six-level cap $`x`$, construct a nonpositive integer table $`C_g(x)`$ nondecreasing in every coordinate, suppressing the phase in the notation. The single-component row gain $`L_1`$ subtracts 135. For each edge $`g\to g'`$ with corresponding cap $`y`$ obtained by complementing the hits and interchanging sides on a right step, impose

```math
C_g(x)\ge\min(0,L_1(x)+C_{g'}(y)),
```

with the opposite phase at the child. Initialize at the greater of $`-135`$ and the terminal score in every group, checking that these initial values are nonpositive. Repeatedly close upwards in every coordinate and raise by each displayed update until a pass makes no changes. Record each state with some **unclipped** right side strictly positive at that last pass.

The base bound $`B_g(x)`$ on a paired cap is the sum of the two $`C`$ values on its two components. This is nonpositive and nondecreasing. We verify that it bounds the score for paths starting afresh, with the specified modifications. For a row at which neither component was recorded, and which cannot start a lower surcharge, this follows directly from the base bound on shorter paths. In fact the two component caps for the child are bounded by the ordinary ones, exchanging phases under complementation, and any upper marks from the preceding row can only lower the score. The terminal argument follows directly from initialization.

For the remaining rows test every recorded component with its at most $`2^{10}`$ possible partners. Also test every possible source of a lower surcharge, by enumerating the selected pair and the other counts in $`\{0,1\}`$ or $`\{9,10\}`$ as appropriate.

### Additional inequalities

An obligation $`(g,C,n)`$ requires that every suffix starting under a paired cap $`C`$ has score at most $`-n`$. Its context records the direction and any useful pairs $`(p,g_0)`$ of parent second counts and parent double bounds as in Sections 3 and 4, with $`g_0`$ denoting the double bound here. On a right edge the child first digit $`i`$ uses parent double class $`j=4-i`$, and on a left edge it uses $`j=i`$. In each case the parent second class is $`4-3j`$ modulo five. Retain the pair only if it can improve a projection somewhere below the current cap. Also retain any incoming marker state from Section 6.

The same base bound applies in every context. Indeed upper marks from a prefix can only give extra subtractions. A lower mark prepaid in a prefix restricts the subsequent suffix until the end of the run and gives no further surcharge on that run. At a given path length we first establish the base bound afresh, then use this observation to verify obligations of the same length.

To test a row $`x`$ at target $`-n`$, start with $`n+L(x)`$, adding any surcharge charged at this row or subtracting any upper mark finalized here. At a terminal check that the result is at most the last difference price. For each continuation compute the next cap and context by Sections 3, 4 and 6 and use that result as the new required $`n'`$. In the initial tests at $`x`$ use $`n=-B_g(x)`$. A new obligation can be dropped if $`n'\le0`$ or if the base bound at its cap is already sufficient.

For a remaining obligation recursively enumerate the rows $`x\le C`$ by decreasing the ten paired counts. Prune whenever

```math
n+B_g(x)\le0\qquad\text{or}\qquad n+L(x)+\max(0,\mathrm{rate})\le0.
```

Both inequalities persist under further decreases. The latter suffices since the remaining suffix has nonpositive score by the base bound.

### Restriction of the first row

Within the same context and a common category of caps described below, the obligation $`(g,C,n)`$ follows from $`(g,D,m)`$ if

```math
m\ge n+\sum_i w_i(C_i-D_i)_+. \tag{5}
```

The sum is over both input vectors. Restrict the first row to its componentwise minimum with $`D`$. The reduction of gain is at most the sum in (5). This is an actual restriction of sets. After pulling the entire path back to a sufficiently large power of five we may remove points to attain each prescribed smaller count. Every paired count has a nonempty open interval of masses giving it. All later rows are unchanged, the allowed sums are pulled back, and incoming projection conditions remain valid under restriction. Outgoing exclusions and any terminal difference price can only decrease.

The following categories ensure that the restricted row need not introduce extra upper marks or lose any chosen lower charges. The category is calculated **on the cap**. Restricting the actual inputs under it has these consequences.

* No distinction is needed at rate zero or outside groups 1 and 3.
* For the upper tests, separate the first caps into $`[0,1],[2,6],7,8,9,10`$ in each coordinate. Record whether there are zero, one or several second caps below nine, including the index and value of the unique one. In group 1 record also whether the second cap in class two exceeds five. Thus other first counts cannot newly meet the bound one. If a fresh start becomes possible on the restricted row, its selected counts are unchanged or already satisfy the start conditions. In detail, only one second cap can be below nine in that case. A selected second count at most eight cannot be obtained by restricting with a cap at least nine, and a unique cap below nine is fixed. A selected first count at least seven is fixed. The group 1 endpoint cannot newly qualify, and lowering a selected count cannot increase a carried value or satisfy a new minimum threshold. Hence the upper score can lose subtractions under restriction but cannot acquire any.

* For the lower test, again record whether zero, one or several second caps are below nine. With none, record all first cap ceilings after division by two. With a unique such cap, record its index and the ceilings after division by two of it and the matched first cap. With several, a new prepayment is impossible. For any eligible start in the original row these rules preserve the two selected ceilings. Either selected count can only stay fixed or decrease from even to the preceding odd count. The allowed upper proposals can thus only expand. The inequalities for a lower start persist, and the allowed upper endpoint of the following count can only increase. The test from (4) is weakened when a lower count decreases. Other first counts can decrease freely and the other second counts still reach nine.
* In addition at the lower rate, record for group 1 the comparisons of the first cap in class two with five and all other second caps with seven, using weak lower bounds. On an unfinished prepaid run keep the two selected caps at the current role exactly. This preserves the entire list of proposed upper pairs there, and preserves the group 1 endpoint conditions. When a final threshold is pending in group 3 record the comparison of the second cap in class zero with that threshold. Thus every chosen lower run still has its witness under restriction.

The verifier checks (5) against earlier retained obligations using a tree on the ten counts. Each subtree stores a maximum of $`m`$ and a maximum of $`m`$ plus the weighted sum of the remaining cap coordinates, to reject searches which cannot succeed. Identical caps and contexts need only the largest target. All other pruning uses the bounds above.

Since the queue closes and all terminal comparisons pass, simultaneous induction on path length proves all the bounds. More explicitly, at each length the fresh base bound needs only obligations of shorter lengths. The retained obligations then use the fresh bound at that length and shorter obligations. The others follow by (5). This completes the finite verification and hence the proof.

## 8. Uniform averaging

The theorem gives the mass $`7/27`$ at **every** rank $`x=|E|/|G|>16/25`$. For sets meeting every nonzero class use the [progression bounds](../five-progressions/). If class zero is absent, the proportion of the units present exceeds $`4/5`$ and $`3/11`$ works. If all five classes are present, use $`4/15`$. Both masses can be reduced to $`7/27`$ by interpolation with the uniform law.

For a family indexed by $`k=1,\ldots,|G|`$, with $`|E_k|=k`$, let $`r`$ be the fraction of ranks with $`E_k\subseteq5G`$. The baseline law at the other ranks is uniform and at these exceptional ranks it is uniform on the units, as in the [count argument](../five-counts/README.md#6-averaging-across-ranks). Its average parameter is $`(1-r)/5`$. Use $`7/27`$ for $`16/25<x\le17/25`$ and the [previous choice](../five-matches/README.md#6-what-this-buys-across-ranks) above that. The gain in the average parameter is at least

```math
\frac1{25}\left(\frac7{27}-\frac15\right)
  +\frac{29}{825}=\frac{1393}{37125}.
```

This uses the integral of an increasing step function as a lower bound on its right-endpoint sum. If $`r\le1393/7425`$, interpolation gives the uniform law on average. The tail constant remains $`2\delta/3`$. At the largest possible fraction $`r=1/5`$ this argument still falls short of the required average by $`92/37125`$.

OpenAI Codex and collaborating AI agents developed the proof and checks under human direction. The [repository license](../../LICENSE) covers the code and excludes the written mathematics. The proof has no formal verification.
