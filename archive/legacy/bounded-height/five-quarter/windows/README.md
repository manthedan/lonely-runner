# Seven-point windows with one missing unit class

Let $`G=\mathbb Z/5^j`$ for $`j\ge1`$ and $`E\subseteq G`$. We use the fourteen-bin finite path test. Write $`C_i`$ for the part of $`C\subseteq G`$ with residue $`i`$ modulo five, called the first digit. Use $`|C_i|`$ for its measure relative to this class. Set

```math
M(C)=\sum_{i=0}^4 w_i|C_i|,\qquad (w_0,w_1,w_2,w_3,w_4)=(4,3,3,3,3).
```

The probability law $`M/16`$ gives mass $`1/4`$ to the multiples of five. Each row has a bin $`b\in\{0,\dots,13\}`$, inputs $`A,B\subseteq G`$ and score $`L=M(A)+M(B)-16`$. Take all pairs $`a\in A`$, $`b'\in B`$ with $`a+b'\in E`$ and at least one coordinate a unit. Let $`U`$ be the set of their doubles $`2a`$ and $`D`$ the set of their differences $`b'-a`$. In a pure row, meaning $`b<4`$ or $`b\ge11`$, replace $`U`$ by $`2A`$.

* On a left step, $`b<7`$, the next bin is $`2b`$ or $`2b+1`$, and the next inputs are subsets of $`U^c,D^c`$, in order.
* On a right step, $`b\ge7`$, the next bin is $`26-2b`$ or $`27-2b`$, and the next inputs are subsets of $`D^c,U^c`$.

A path can start anywhere and can stop at 12 or 13. Feasibility means that every finite path stopping there has total score at most $`M(D)`$ for its last row.

**Window lemma.** Suppose $`E`$ contains $`q+hS`$ with $`q\equiv h\equiv u\pmod5`$, for one of the following two choices.

| $`u`$ | $`S`$ | Past length $`p`$ |
|---|---|---|
| 1 | $`\{-4,-3,-1,0,1,2,4\}`$ | 3 |
| 2 | $`\{-3,-2,-1,0,2,3,4\}`$ | 1 |

Then $`M/16`$ is feasible. Multiplication of all labels by a unit preserves the test.

## 1. Window transfer

Bin $`b`$ has symbol

```math
\mathbf1_{b\ge7}+2\mathbf1_{b<4\ \mathrm{or}\ b\ge11}.
```

Take the contexts of $`p+2`$ consecutive symbols along a bin path. A context describes the row at index $`p`$, starting at zero. From each path with $`p+3`$ bins take an arc between its two consecutive contexts. Include also an arc from the first context to a stopping symbol $`*`$ whenever bin number $`p+1`$ is 12 or 13. Thus the target context of an arc describes the row we are about to score, or records that it is the last row. Every finite path lifts to this graph by extending its bins before and after the path, possible since every bin has a predecessor and a successor.

At a row, sample $`x`$ uniformly in class $`ru`$ for each $`r\in\mathbb F_5`$. The two words on $`I=\{-2,-1,0,1,2\}`$ are

```math
a_i=\mathbf1_A(x+ih),\qquad b_i=\mathbf1_B(q-x-ih).
```

Whenever $`i-j\in S`$, $`a_i=b_j=1`$ and $`(r+i,1-r-j)\ne(0,0)`$ modulo five, mark double slot $`i`$ and difference slot $`i+j`$. These marks certify $`2x+2ih\in U`$ and $`q-2x-(i+j)h\in D`$. In a pure row also mark all doubles with $`a_i=1`$.

For a context $`t`$, write $`\sigma=1`$ on a left step, $`-1`$ on a right step. For each $`\delta\in\{-1,0,1\}`$ use the child center $`2x-\delta h`$ on the left or $`q-2x-\delta h`$ on the right. On the left a parent double slot $`i`$ corresponds to a child first slot $`2\sigma i+\delta`$, and a difference slot $`j`$ to a second slot $`\sigma j+\delta`$. On the right interchange the two child words. Retain the slots with targets in $`I`$.

Use a nonnegative increasing function $`g_{t,r,\delta}`$ of subsets of these slots. Evaluate it on the marked subset and sum over $`\delta`$ to get $`F_t`$. At the child use the same functions on the subset of slots showing zeros in the child words to get $`G_t`$. Each marked slot forces the corresponding zero. The map from parent to child center is bijective for each shift, with the phase changing to $`2r-\delta`$ or $`1-2r-\delta`$ accordingly. In particular each child phase has a unique corresponding parent phase at each shift. With $`\langle\cdot\rangle`$ denoting the sum over five phases of the conditional means, the transfer is

```math
\langle F_t\rangle_{\mathrm{parent}}\le\langle G_t\rangle_{\mathrm{child}}.
```

At the terminal arc, take $`F_*`$ to be the sum of nonnegative prices $`d_{r,j}`$ over the marked differences $`j`$, with total $`w_i`$ on each first digit $`i=(1-2r-j)u`$. Then $`\langle F_*\rangle\le M(D)`$ because each difference is sampled uniformly in its class.

For each arc $`(o,t)`$ require a signed function $`R`$ of a phase and a pair of four-letter words such that

```math
w_{ru}(a_0-1)+ w_{(1-r)u} b_0+G_o
  +R(r,\mathrm{prefix})-R(r+1,\mathrm{suffix})\le F_t
```

for all phases and input words. The first four and last four positions of each word give the prefix and suffix pairs. The $`R`$ terms cancel in the mean by shifting $`x`$ by $`h`$. The first two terms have mean $`L`$. Summing along the lifted path and applying the transfer gives the desired inequality, since the initial $`G_o`$ is nonnegative.

The integer certificates [one.gz](one.gz) and [two.gz](two.gz) include the tables of weights, a redundant zero bias for each arc, the functions $`g,R`$ and the terminal prices. Run

```sh
python3 -IB check.py
```

The [checker](check.py) computes the contexts, visible slots and word inequalities independently. It verifies all prices and functional inequalities using integer arithmetic. The first case has 88 contexts, 192 arcs and 983,040 word inequalities. The second case has 22 contexts, 48 arcs and 245,760 word inequalities.

## 2. The strict density test

**Proposition.** Suppose $`E\subseteq\mathbb Z/5^j`$, $`j\ge1`$, misses digit four and $`|E|/5^j>3/5`$. Put $`N=5^{j-1}`$. Write $`H_i`$ for the number missing in digit $`i`$ and $`f_i=\lfloor5H_i/N\rfloor`$ for $`i=0,1,2,3`$. If $`f_0 f_1 f_2 f_3`$ is one of

```math
0030,\quad0111,\quad0031,\quad0040,\quad0121,\quad0130,\quad1030,\quad1111,
```

then one of the two configurations in the window lemma occurs. In particular the law with mass $`1/4`$ on the multiples of five is feasible.

The strict inequality gives $`\sum_{i=0}^3H_i<N`$. We can take $`j\ge2`$, since for $`j=1`$ all four available classes are full.

### Two polynomial obstructions

For either choice of $`(u,S)`$ in the lemma, write $`q=u+5x`$, $`h=u+5y`$ with $`x,y\in\mathbb Z/N`$. The absence of that window would imply that for every $`x,y`$ there is some $`s\in S`$ with

```math
x+s y\in B_s,
```

where $`B_s`$ is a translate of the missing set in digit $`i=u(1+s)\bmod5`$, in coordinates within that class. Thus $`|B_s|=H_i`$. Offset zero occurs once in class $`u`$, and the two offsets in every other allowed class have the same residue modulo five. The residues in class order $`0,1,2,3`$ are

```math
\gamma^{(1)}=(4,0,1,2),\qquad
\gamma^{(2)}=(4,2,0,3).
```

We claim that in $`\mathbb F_5[X,Y]`$,

```math
P_u(H)=\prod_{i=0}^3(X+\gamma^{(u)}_iY)^{m^{(u)}_iH_i}
\in(X^N,Y^N),\qquad
m^{(u)}_i=\begin{cases}
  1&i=u,\\
  2&i\ne u.
\end{cases} \tag{1}
```

Indeed let $`\zeta`$ be a primitive $`N`$th root of unity. Using nonnegative representatives of $`s`$ modulo $`N`$, the polynomial

```math
\prod_{s\in S}\prod_{b\in B_s}(XY^s-\zeta^b)
```

vanishes on the grid $`(\zeta^x,\zeta^y)`$. Divide by $`X^N-1`$ and $`Y^N-1`$. The remainder has degree less than $`N`$ in each variable and is zero by interpolation. These divisions use only coefficients in $`\mathbb Z[\zeta]`$. Reduction modulo $`\zeta-1`$ gives coefficients in $`\mathbb F_5`$, since the prime-power cyclotomic polynomial takes the value five at one. Substitute $`1+X,1+Y`$. This sends the two generators to $`X^N,Y^N`$ and the lowest homogeneous term of the product to $`P_u(H)`$. The ideal is homogeneous, proving (1).

### A finite scan for all exponents

For a polynomial $`R`$ define the 25 sections $`R_{ab}`$ by the unique expansion

```math
R(X,Y)=\sum_{a,b=0}^4 X^aY^b R_{ab}(X^5,Y^5).
```

Then $`R\in (X^{5n},Y^{5n})`$ if and only if every $`R_{ab}\in(X^n,Y^n)`$. Distinct sections have disjoint exponent residues. Multiplication by $`T(X^5,Y^5)`$ multiplies each section by $`T(X,Y)`$.

Read the four coordinates of $`H`$ simultaneously in base five, starting with their least significant digits. For each of the two products keep a vector space $`V`$ of homogeneous components over $`\mathbb F_5`$. Initially $`V`$ is spanned by one. After reading $`k`$ digits from each coordinate the test for (1) is equivalent to

```math
R\,P_u(\lfloor H/5^k\rfloor)\in (X^{N/5^k},Y^{N/5^k})
  \quad\text{for every }R\in V. \tag{2}
```

For the next four digits $`d`$, replace $`V`$ by the span of all sections of $`R P_u(d)`$ for the vectors $`R`$ in its basis. This preserves the equivalence by the section identities and Frobenius. If one belongs to the new span we may keep only one, since membership of a polynomial in the ideal implies membership of all its multiples.

A homogeneous basis of degree at most six suffices throughout. Indeed $`P_u(d)`$ has degree at most $`7\cdot4=28`$, so the sections have degrees at most $`\lfloor(6+28)/5\rfloor=6`$. For a homogeneous polynomial, its $`X`$ exponent modulo five determines the $`Y`$ exponent modulo five. After all $`j-1`$ digits, (2) says every basis element belongs to $`(X,Y)`$. This holds exactly when the span has no constant.

Keep also the ordinary carry $`c`$ in the sum of the four inputs. Initially zero, it updates to $`\lfloor(c+\sum d_i)/5\rfloor`$. Thus any transition with $`c+\sum d_i<5`$ can be treated as a last transition for the strict density test, and its digit vector $`d`$ is the word of floors $`f`$. We check that at every such transition with a listed word at least one new space contains one. Thus simultaneous absence of the two windows is impossible.

Compile and run the [integer verifier](carry.cpp) with assertions enabled.

```sh
c++ -std=c++20 -O3 carry.cpp -o carry
./carry
```

It closes the set of reachable triples of two spaces and a carry under all 625 digit vectors. The run gives 48,567 states and 14,890 tests on final transitions.
