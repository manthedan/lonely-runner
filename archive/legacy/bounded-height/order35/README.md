# Simultaneous residue weights at five and seven

This is a finite, computer-assisted proof for [the covering test](../README.md). The two primes can interact arbitrarily in the missing sets.

**Theorem.** Write $`G=\mathbb F_5\times\mathbb F_7`$. For each $`k=1,\ldots,35`$ take any $`k`$-element subset $`E_k`$ of $`G`$. There are feasible laws $`w_k`$ at $`E_k`$, constant on the four classes specified by vanishing of the two coordinates, such that

```math
\sum_{k=1}^{35}w_k(r)=1\quad(r\in G),\qquad
w_k(G^\times)\ge12/25.
```

The proof works with a menu of laws. Most come from a line with one fixed coordinate. Two additional laws for large missing sets give simultaneous extra weight to multiples of both primes. We give the construction of those laws first. Then we check the uniform-average requirement by separation in three dimensions. This avoids enumerating families of 35 sets.

## 1. Two laws for large missing sets

Use the four classes in the order

1. units,
2. multiples of five only,
3. multiples of seven only,
4. zero.

The sizes are $`24,6,4,1`$. The following are weights **per element** in these classes.

| Hypothesis | Weights before normalization | Total |
| --- | --- | --- |
| $`\vert E\vert\ge33`$ | $`(5,9,12,22)`$ | 244 |
| $`E=G`$ | $`(10,19,23,44)`$ | 490 |

Both laws are feasible in their indicated ranges. Here are the full finite reductions for [dense.cpp](dense.cpp) and [project.hpp](project.hpp).

In the first line it suffices by monotonicity to remove two elements. Write $`f_i`$ for the number removed in row $`i`$ modulo five. Up to a common dilation the five possible words $`f_0\cdots f_4`$ are

```math
20000,\quad 02000,\quad 11000,\quad 01100,\quad 01001.
```

The last two words encode the ratios in the two possible unordered orbits of distinct nonzero rows. In the second line the word is $`00000`$.

### Projection onto five rows

For every subset $`X\subseteq G`$, its row $`X_i\subseteq\mathbb F_7`$ has signature

```math
t(X_i)=2|X_i\setminus\{0\}|+\mathbf1_{0\in X_i}.
```

There are 14 signatures per row. For $`0\le f\le2`$ and two signatures, enumerate all subsets $`R,S,F`$ of $`\mathbb F_7`$ with the given signatures on $`R,S`$ and $`|F|=f`$. Compute

```math
J=\{s-r:r\in R,\ s\in S,\ (r,s)\ne(0,0),\ r+s\notin F\}.
```

Store separately the minimum nonzero count and minimum zero flag of $`J`$.

Apply this rule to $`A_i,B_j`$ for each $`(i,j)\ne(0,0)`$, taking $`f=f_{i+j}`$. Each output is a lower bound in row $`j-i`$ of the true difference set $`D`$. Take the coordinatewise maximum for each output row. Call the result $`\widehat D`$. Indeed the two excluded zero pairs in this calculation are precisely the tests for a common divisor of five or seven. Separate minima need not occur together. This only weakens the lower bound.

### State summary

For a set $`X`$ record

* the total $`s`$ of its elements that are units,
* the signature $`t(X_0)`$ in row zero,
* the set $`J_X`$ of indices $`i=1,2,3,4`$ for which $`0\in X_i`$.

For the two-omission test replace $`J_X`$ by its cardinality. These data determine the mass of $`X`$. Order the summaries by coordinatewise inclusion or comparison of counts, with the count and flag in each signature ordered separately. Complementation reverses this order. In the full-set test also identify pairs of summaries under simultaneous multiplication of both index sets by a common unit modulo five. There are 70 orbits of pairs of four-bit masks, as checked by enumeration. The numbers of states per bin are respectively

```math
25\cdot350^2=3\,062\,500,\qquad
70\cdot350^2=8\,575\,000,\qquad 350=25\cdot14.
```

For each pair of summaries enumerate all row signatures of its two inputs. Keep all minimal summaries of $`\widehat D`$ in the indicated order. Thus for any actual inputs at least one retained summary is bounded by the actual $`D`$, in the same orientation as the inputs. The full-set case uses one representative for both input masks and rotates the output with them.

Here is how to check the reductions in the enumeration. For each ordered pair of mask types, `Space::enumerate` loops over the four nonzero row signatures of each input, then over both signatures at row zero. The four nonzero rows of the first set may be reduced by multiplication by a unit preserving $`f`$ in the count-only case. The second set still ranges freely and the output counts are invariant. For equal mask types, interchanging the two sets just negates the differences, which accounts for the triangular loop. The projection uses a byte per row with six unary bits for a count and one bit for the flag. Bitwise intersection takes minima and union takes maxima. Except in row zero the resulting flags give a mask or its cardinality. At each fixed choice of these data and row-zero signature, store the minimum possible total of unit counts in the other four rows. Taking cumulative minima and discarding dominated points gives precisely the lower frontier needed here.

### The doubled set

In a pure bin the doubled set is $`2A`$. Otherwise, for each of the four classes of $`A`$, count the elements of $`B`$ whose zero coordinates are disjoint from those of the class. If that count is zero the lower bound is empty. If it exceeds two, all elements of the class in $`A`$ contribute, since at most two sums have been removed. For counts one and two, fixing any one partner loses at most two elements of $`A`$ in this class. In the full-set test a single partner always suffices without loss. In that test multiply retained index sets by two. This gives a lower summary of $`U`$ independent of the choice for $`\widehat D`$.

### Potential verification

The two bins $`2g,2g+1`$ use one table, $`0\le g\le6`$. For each of the fourteen bins, the two possible target bins are one whole group. Take maximal child summaries by complementing the lower summaries of $`U,D`$, in the required order. Every actual child has a summary below one such maximal child.

Write $`L=w(A)+w(B)-1`$. All arithmetic in this check is scaled by the total integer weight. From the zero table take the update

```math
P_{\mathrm{new}}(s)=\max\left(0,L(s)+
  \max\big(\{0\}\cup\{P(r):r\to s\}\big)\right)
```

where all smaller child summaries are included. The code first takes incoming maxima at the maximal children, then takes maxima over supersets. For masks in the full case this last operation uses representatives of simultaneous rotation orbits. At a representative, adding a bit and recanonicalizing gives a representative of each such extension. Processing larger mask sizes first includes all chains of extensions.

After reaching a fixed point the checker verifies $`P\ge0`$, $`P-L\ge0`$, the terminal upper bounds for every retained difference summary, monotonicity of $`P-L`$ downwards, and every edge inequality at maximal children. These checks suffice regardless of how the candidate tables were obtained. This proves both asserted laws.

## 2. Laws from lines

Write $`p,q`$ for five and seven in either order. Regard $`G`$ as $`\mathbb F_p\times\mathbb F_q`$. Suppose $`S\times\{e\}\subseteq E`$ with $`e\ne0`$. Choose the second coordinate of the speed uniformly. On its zero class give zero in the first coordinate conditional mass $`a`$. On each nonzero class give it conditional mass $`b`$. Spread the rest uniformly on nonzero first coordinates.

For a state with sets $`A,B`$ and for each $`r\in\mathbb F_q`$, restrict $`A`$ to second coordinate $`re`$ and $`B`$ to $`(1-r)e`$. These two coordinates cannot both vanish. The first-coordinate test is the one for $`S`$ with just the all-zero pair excluded by primitivity. Use these conditional measures for $`L`$, and use the measure at $`(1-2r)e`$ for the terminal difference. The new tag is $`2r`$ in a left step and $`1-2r`$ in a right step. In particular both maps permute the tags. Also the true doubled and difference slices contain the projected outputs of the restricted test. Averaging a feasible family of potentials over $`r`$ thus gives all the desired inequalities on $`G`$.

[The line data](laws.txt) list pairs $`(a,b)`$ for each nonempty $`S`$ up to multiplication by a unit. No optimality is needed. The [line checker](lines.cpp) uses the same incoming-maxima construction as above, on $`14q\,2^{2p}`$ states. It checks the terminal and maximal-child inequalities, and downward monotonicity of $`P-L`$ under deleting one element. [The input builder](compile_inputs.py) checks orbit coverage and that $`b\le1/3`$.

If $`e=0`$, use only the listed pairs with $`a=b`$. Averaging their tag tables for the same two first-coordinate input sets gives a feasible first-coordinate table at $`S`$. Now choose the second coordinate uniformly **nonzero** and pair the two slices at $`r,-r`$. Their successor tags are $`2r`$ or $`-2r`$ and their difference tag is $`-2r`$. These permute the nonzero classes, so this also gives a feasible law.

Finally for any single $`c\in E`$ take the uniform law on residues restricted to be units at each prime dividing $`c`$. Its potential is $`w(A\cap(c-B))`$. Indeed reflection in $`c`$ preserves this law, all matched pairs are primitive, and their images under the steps are distinct matched pairs forbidden in both child sets. The terminal difference map $`r\mapsto c-2r`$ also preserves the law.

All laws just constructed give the units at least $`12/25`$ mass, as do the two laws in Section 1.

## 3. Uniform averaging

For each rank $`k`$ and each actual $`E_k`$ use the convex hull of all the laws supplied for it above. Feasibility is preserved by convex combinations. For every price function $`f`$ we will show that the sum over $`k`$ of the maximum expected price in each hull is at least 35 times the uniform mean. Separation of a point from a compact convex set, applied to the sum of these hulls, then gives the conclusion.

Center the uniform mean of $`f`$ at zero. Use the expectations

```math
0,\quad -x,\quad -y,\quad -z
```

under uniform sampling and under sampling conditioned to be a unit at five, at seven and at both. This describes every price relevant to our laws. Indeed in order of the four classes the means are

```math
-z,\qquad 4z-5y,\qquad 6z-7x,\qquad 28x+30y-24z.
```

Write $`H_5=-x,H_7=-y,H_{35}=-z`$. In Section 2 the line with $`e\ne0`$ gives price

```math
-(pa-1)H_p + p(b-a)\frac{q-1}{q}(H_q-H_{35}).
```

For $`e=0`$ the price is $`H_q+(pa-1)(H_q-H_{35})`$. These formulas follow by conditioning on the second coordinate. For each line type, specified by $`p`$, the zero status of $`e`$, whether $`0\in S`$ and the number of nonzero elements of $`S`$, take the minimum over possible orbits of $`S`$ of the maximum among the laws offered for that orbit. This is a guaranteed price whenever that type occurs. Also use the respective one-point prices wherever an entry is present in a class.

### Which lines have to occur?

Make a grid with five rows and seven columns. Let $`e`$ count nonzero rows meeting column zero, $`f`$ count nonzero columns meeting row zero, and $`h`$ indicate the origin. Among the six nonzero columns, let $`a,b`$ be the maximum numbers of inner entries in those missing and meeting row zero, respectively. Similarly use $`c,d`$ in the four nonzero rows, according to whether they miss or meet column zero. Use zero for an empty category. An inner entry has both coordinates nonzero.

For $`i\in\{0,4-e\}`$ and $`j\in\{0,e\}`$ the total number of inner entries is at most

```math
ic+jd+(6-f)\min(a,4-i-j)+f\min(b,4-i-j).
```

Count the $`i+j`$ chosen rows first and bound the remaining entries by columns. Let $`K`$ be the minimum of these four bounds. The entire set has size at most $`T=K+e+f+h`$. Each positive maximum supplies a line type, as do $`e,f`$ when positive, using the flag $`h`$. The one-point laws come from positive counts among $`K,f,e,h`$. For an actual set, $`K>0`$ holds precisely when an inner entry exists.

The input builder enumerates all these integer parameters and drops any pattern whose list of offers contains that of another pattern of at least as large a capacity $`T`$. Inconsistent parameter choices need not be recognized. They can only lower the guaranteed price. At rank $`k`$, take the minimum over remaining patterns of capacity at least $`k`$ of their best offer. Take the maximum with the two further offers from Section 1 at ranks where they apply. This is a lower bound on the best available price for every actual set.

### Checking every price at once

By positive homogeneity we need only the boundary of the cube $`\max(|x|,|y|,|z|)=1`$. [The separation checker](separate.cpp) subdivides each face into squares. On a square it stores lower values at the four corners such that their convex interpolation is a lower bound throughout. It works for **any** convex coefficients representing a point by the four corners, provided the same coefficients are used throughout the expression.

* Linear forms are evaluated with rational arithmetic and rounded down to an integer grid.
* At a minimum use componentwise minima. Their interpolation is below the interpolation of each branch.
* At a maximum choose one branch on the whole square, using the sum of its four lower values to guide the choice.
* At a sum add the four-vectors.

Thus strictly positive entries in the final sum suffice. A square where the test fails is split into four and checked again. The generated problem has 26 different offers and 559 retained patterns. The six faces give 555 accepted squares of depth at most 11. The smallest certified lower value, in units of the sum of the 35 prices on the normalized cube, is

```math
8937016624/20971520000000>0.
```

This finishes the proof.

## Reproduction

Run `bash check.sh` here with Python 3.10 or later and a GNU C++ compiler with OpenMP, C++20 mode and 128-bit integers. The default is four threads for generating the large projections. Override it with `OMP_NUM_THREADS`. The checker reconstructs its tables in memory. It needs no solver, GPU or downloaded certificate. Leave assertions enabled.

The dense checker stores a frontier once per summary pair and uses the seven groups of two consecutive bins. Its largest table has 8,575,000 entries per group. The 35-element test uses 38,767,094 frontier records. The line checks cover 200 listed laws on 38 line types. The table checks use integer weights. The separation grid uses a coordinate denominator of $`2^{21}`$, a further factor $`10^7`$ for price values, and signed 128-bit intermediate numerators.

[The additional price check](audit.py) computes each price directly on the 35 residues and tests all 43,459 nonempty parameter choices against the retained patterns. It is included in the same command.
