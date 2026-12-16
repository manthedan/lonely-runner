# Residue weights modulo 25

This is a computational proof of one finite case of the [weighted covering question](../README.md). It includes the second digit of every residue. The sets at different ranks need not be related.

**Theorem.** Let $`G=\mathbb Z/25`$. For each $`1\le k\le25`$ choose any $`E_k\subseteq G`$ of size $`k`$. There are feasible laws $`w_k`$ at $`E_k`$, invariant under multiplication by every unit, with

```math
\sum_{k=1}^{25}w_k(x)=1\quad(x\in G),\qquad
w_k(G^\times)\ge 2/3\quad(1\le k\le25).
```

In particular the positive tail condition at this modulus has lower bound $`2\delta/3`$, since every unit qualifies and at least $`25\delta`$ ranks exceed $`(1-\delta)25`$.

The proof uses integer computations on sets of counts. Two refinements keep track of which counts can occur simultaneously. One uses carries between digits. The other uses a pair of consecutive steps.

## 1. The finite test

For a fixed nonempty $`E\subseteq G`$ and sets $`A,B\subseteq G`$, use the pairs

```math
a\in A,\qquad b\in B,\qquad a+b\in E,\qquad (a,b)\notin 5G\times5G.
```

Write $`D`$ for the set of differences $`b-a`$ and $`U`$ for the set of doubles $`2a`$. At a bin $`i<4`$ or $`i\ge11`$, called pure, enlarge $`U`$ to $`2A`$. Here and below $`i`$ ranges from 0 to 13. A step to $`(j,A',B')`$ is allowed by the following rules.

|Bin|Next bin|Contains $`A'`$|Contains $`B'`$|
|---|---|---|---|
|$`i<7`$|$`2i`$ or $`2i+1`$|$`U^c`$|$`D^c`$|
|$`i\ge7`$|$`26-2i`$ or $`27-2i`$|$`D^c`$|$`U^c`$|

Call the two directions left and right respectively. For a law $`w`$ put $`L=w(A)+w(B)-1`$. Feasibility requires a nonnegative table $`P_i(A,B)\ge L`$ such that

```math
P_i(A,B)\le w(D)\quad(i\ge12),\qquad
P_i(A,B)\le P_j(A',B')-L(A',B')
```

for every permitted step, including steps from bins 12 and 13.

The cost of a finite path ending at a bin $`i\ge12`$ is the sum of $`L`$ over all its rows, less $`w(D)`$ at the final row. Feasibility is equivalent to all such costs being nonpositive. Necessity follows by summing the inequalities. For sufficiency let $`Q^*`$ at an actual state be the supremum of costs of finite paths starting there and ending at a terminal bin. Every state reaches such a bin, since empty child sets always work and the bin graph gives a route to 12 or 13. Splitting off the first term gives $`Q^*\le\min(0,L)`$ if all costs are nonpositive. Concatenation and stopping give

```math
Q^*(s)\ge L(s)+Q^*(s')\quad(s\to s'),\qquad
Q^*(s)\ge L(s)-w(D_s)\quad(i\ge12).
```

Thus $`P=L-Q^*`$ works. This argument allows a computation to bound paths two steps at a time.

## 2. The choice of weights

Write $`w_\lambda`$ for the law with total mass $`\lambda`$ on $`5G`$, constant separately on $`5G`$ and on the units. Give the five multiples weight $`z`$ each and the twenty units weight $`v`$ each, then divide by $`W=5z+20v`$. This gives $`\lambda=z/(z+4v)`$.

If $`E`$ contains a multiple $`q`$ of five, $`w_0`$ works. If $`E`$ contains a unit $`q`$, $`w_{1/5}`$ works. In either case take

```math
P_i(A,B)=w(A\cap(q-B)).
```

The reflection $`a\mapsto q-a`$ and doubling preserve the chosen law. On its support the matched pairs are primitive. This proves $`P\ge L`$ and the terminal inequality, using $`a\mapsto q-2a`$ for the latter. For a step, each matched pair maps to $`(2a,q-2a)`$ or its reverse, disjoint in the two coordinates from the child sets. These pairs have sum $`q`$, so their mass is at most $`w((A')^c\cap(q-(B')^c))=P_j(A',B')-L(A',B')`$.

The computation below establishes the following additional choices for every $`E`$ of the indicated sizes.

|Size|Point weights $`(z,v)`$|Mass $`\lambda`$ on multiples|
|---|---|---|
|16|$`(4,3)`$|$`1/4`$|
|17|$`(16,11)`$|$`4/15`$|
|18 through 20|$`(3,2)`$|$`3/11`$|
|21 through 25|$`(2,1)`$|$`1/3`$|

Increasing $`E`$ preserves feasibility, since the projections only grow. For fixed $`E`$ the set of feasible laws is convex, by taking the same convex combination of their tables. In particular it suffices to test the least size in each range, and a larger feasible $`\lambda`$ can be reduced to the target by mixing with the uniform law.

At ranks 1 through 5 use $`w_0`$ whenever $`E_k`$ contains a multiple, and use the uniform law otherwise. Let $`h`$ be the number of uses of $`w_0`$. Ranks 6 through 15 can all use the uniform law. The remaining ten ranks provide total excess

```math
(1/4-1/5)+(4/15-1/5)+3(3/11-1/5)+5(1/3-1/5)
  =661/660
```

over the uniform mass on multiples. Mix the tabulated laws at those ranks with the uniform law, giving each tabulated law coefficient $`132h/661`$. This adds exactly $`h/5`$. The sum of the masses on multiples is now five. Both classes have constant point weights, so the sum of all laws is one at each residue. All laws give at least two thirds of their mass to the units.

## 3. Counting the first digits

For $`S\subseteq G`$ let $`S_r`$ be the elements of $`S`$ reducing to $`r`$ modulo five. Use $`F=E^c`$ and write $`f_r,a_r,b_r`$ for the cardinalities of $`F_r,A_r,B_r`$ respectively. A profile consists of the ten counts in $`a,b`$, each from zero to five. Write $`c`$ for the profile of a row. We now measure all costs in integer units, multiplying by $`W`$. Thus $`L(c)`$ is the weight of $`a`$ plus the weight of $`b`$ less $`W`$.

For each triple of cardinalities $`f,a,b`$ from zero to five, enumerate all triples of subsets $`F_0,A_0,B_0`$ of $`\mathbb F_5`$ with those cardinalities. In this local enumeration use every pair $`(x,y)\in A_0\times B_0`$ with $`x+y\notin F_0`$. Record the least possible number $`u(f,a,b)`$ of distinct first coordinates and the least possible number $`d(f,a,b)`$ of distinct differences. These minima are taken separately.

For each $`(r,s)\ne(0,0)`$ in $`\mathbb F_5^2`$, put $`t=s-r`$ and $`z_0=2r`$. Then

```math
\#U_{z_0}\ge u(f_{r+s},a_r,b_s),\qquad
\#D_t\ge d(f_{r+s},a_r,b_s).
```

Indeed the carries in the two digits translate the forbidden set and the differences in the local calculation. Doubling is injective. Take the maximum of the recorded bounds at each output digit, starting at zero. Write $`\bar u,\bar d`$ for the resulting vectors. In pure steps replace $`\bar u_{2r}`$ by $`a_r`$. The coordinatewise complements in five, ordered by the direction, bound the two child count vectors from above. We call this upper profile the child cap.

A word such as `00054` denotes five counts in the order $`0,1,2,3,4`$. The [job list](jobs.txt) specifies $`z,v`$, a number of groups, and one or more words for $`f`$. The [coverage check](check.py) enumerates all possible first-digit counts of the omitted set for sizes $`16,17,18,21`$ of $`E`$. For every such $`f`$ it finds a checked word $`g`$ with at least the required tilt and $`f_r\le g_{hr}`$ for a unit $`h`$ modulo five. In fact, multiply $`E`$ by a lift of $`h`$ and then enlarge its omitted set to the prescribed counts $`g`$. A certificate there suffices by monotonicity and by invariance of all the test rules under multiplication by units.

### Grouping the bins

A group is a state of a finite directed graph. Each edge specifies a direction and whether to use the pure rule. Allow stopping at every group. This enlarges the family of paths to be bounded.

* With one group allow an ordinary step in either direction to that group.
* With two groups start in 0. In either group allow a pure left step or an ordinary right step to 0. Also allow an ordinary left step from 0 to 1. Every ordinary left step in the original graph enters a bin at least 8, which can only step right. Thus these rules include every actual path, weakening pure right steps to ordinary right steps.
* With five groups assign the seven consecutive pairs of bins to groups $`0,0,1,2,3,3,4`$ in order. Reading the original graph gives the following edges.

|Group|Steps|
|---|---|
|0|Pure left to 0, 1 or 2|
|1|Ordinary left to 3|
|2|Ordinary left or ordinary right to 4|
|3|Ordinary right to 2 or 3, pure right to 1|
|4|Pure right to 0|

### Checking a table

For each group $`g`$ use an integer array $`B_g(c)`$ indexed by the $`6^{10}=60\,466\,176`$ profiles. The arrays are required to be nonpositive and nondecreasing in every count, and to satisfy

```math
B_g(c)\ge L(c)-w(\bar d),\qquad
B_g(c)\ge L(c)+B_j(c')
```

for each outgoing edge to $`j`$ with child cap $`c'`$. Here $`w`$ on a count vector means the integer weight with point weights $`z,v`$. The two refinements in Sections 4 and 5 modify the tests on specified profiles. By induction on path length, $`B_g(c)`$ bounds from above the cost of every actual path represented by this group and profile. Monotonicity is what permits testing the cap in place of all smaller child profiles.

The [integer checker](check.cpp) starts each entry at the stopping bound, raised to at least $`-W`$. It applies the nondecreasing majorant by successive maxima along the ten count coordinates, then raises entries to meet the edge tests, rejecting positive values. The final pass needs no increases during the edge tests. The majorant at the beginning of that pass already guarantees monotonicity. A run that fails to reach this check within the iteration limit is rejected. The proof needs the inequalities at this final pass, independently of how many earlier updates were required.

## 4. Testing simultaneous difference counts

For a row marked `D` in [the extra tests](extra.txt) the checker rules out simultaneous attainment of the five lower bounds $`\bar d_t`$. The test uses the full addition modulo 25. Identify each first digit with its representative from 0 to 4. A variable for a first digit is a subset of the five possible second digits, stored as a five-bit mask. Use twenty variables, five each for $`A,B,F`$ and a proposed cover of the differences. Their cardinalities are $`a_r,b_s,f_k,\bar d_t`$ respectively.

For $`r,s`$ not both zero take $`k=r+s`$ and $`t=s-r`$ modulo five. If $`i,j`$ occur in the second-digit variables of $`A_r,B_s`$, require at least one of the following.

* $`i+j+\mathbf 1_{r+s\ge5}`$ modulo five occurs in the variable of $`F_k`$.
* $`j-i-\mathbf 1_{s<r}`$ modulo five occurs in the difference cover at $`t`$.

These are necessary conditions for the proposed cover. The [finite search](simultaneous.hpp) stores each variable's choices as a 32-bit set of masks. It removes a choice unsupported by any assignment of the other three variables in one of its constraints. When no more deletions are possible it branches over every remaining choice of a smallest unsettled variable. This is exhaustive because every complete solution survives deletions and occurs in one branch.

There is a symmetry reduction. Multiply both input sets by $`1+5h`$, then add $`5u`$ to the first and $`5v'`$ to the second. Apply the induced transformations to the omitted set and the difference cover. This preserves first digits and shifts the second digits in the omitted classes 0 and 1 and in any fixed difference class $`t`$ by

```math
u+v',\qquad h+u+v',\qquad th+v'-u.
```

These three shifts can be prescribed independently modulo five. We can therefore choose a representative up to translation in each of these three variables.

The search returns no assignment at each marked row. Thus at least one count must increase by one. Raise the lower bound on the weight of the difference projection by $`v`$, the smaller point weight. In the edge test consider **every** possible coordinate of the increase whose lower bound is below five. At least one of those choices gives a valid cap for the actual child.

## 5. Keeping information for two steps

A row marked `L` uses a bound involving the parent and child together. Write $`X`$ for the child coordinate disjoint from the parent differences, $`Y`$ for the one disjoint from the parent doubles. Let $`x_t=\#X_t`$ and $`y_{z_0}=\#Y_{z_0}`$. For the same $`r,s,t,z_0`$ as in Section 3, suppose $`x_t,y_{z_0}>0`$ and $`f_{r+s}<5`$. The pair of digits $`(t,z_0)`$ is primitive since the linear transformation is invertible modulo five.

**Forbidden sums.** Fix any $`e\in X_t`$. Among $`h\in A_r`$ with $`2h\in U_{z_0}`$, at least $`(\bar u_{z_0}+b_s-5)_+`$ have $`h+e\in B_s`$. Indeed these two conditions define subsets of a five-element class of sizes at least $`\bar u_{z_0}`$ and $`b_s`$. Since $`e`$ avoids the parent differences, each $`2h+e`$ is forbidden. These forbidden sums are distinct and disjoint from $`e+Y_{z_0}`$. Thus for each $`e`$ at least

```math
H_1=y_{z_0}-f_{r+s}+(\bar u_{z_0}+b_s-5)_+
```

elements of $`Y_{z_0}`$ work with $`e`$ at the child. This bounds the child's difference count for this pair of digits from below. If the first child coordinate is $`Y`$, the same bound holds for the child's doubled count there. If the first coordinate is $`X`$ and $`H_1>0`$, all $`x_t`$ elements contribute.

**Permitted sums.** Fix one $`q\in E_{r+s}`$. At least $`(a_r+b_s-5)_+`$ parent pairs of these classes have sum $`q`$. They map to distinct pairs $`(b-a,2a)`$ on the five-element matching of sum $`q`$ between the classes $`t,z_0`$. The child avoids both endpoints of every such pair. In the remaining matching, at least

```math
H_2=x_t+y_{z_0}-5+(a_r+b_s-5)_+
```

pairs have both endpoints in the child. Their doubles are distinct and so are their differences, in either order. This gives another lower bound on both projected counts.

Take maxima with the basic child bounds. For an ordinary left step the child is ordered $`(Y,X)`$, so these bounds apply to the difference digit $`t-z_0`$ and doubled digit $`2z_0`$. On a right step they apply to $`z_0-t`$ and $`2t`$. The same ordering holds for pure steps, with the pure rule used for the parent's doubled projection.

The [two-step calculation](look.hpp) retains the stopping bound at the parent. For each possible edge and each child profile $`c'`$ below its cap, it tests stopping at the child and continuing to each grandchild. With the improved lower bound $`\bar d'`$ at the child and corresponding grandchild cap $`c''`$, the required inequalities are

```math
\begin{aligned}
  B_g(c)&\ge L(c)+L(c')-w(\bar d'),\\
  B_g(c)&\ge L(c)+L(c')+B_h(c'').
\end{aligned}
```

Here $`h`$ ranges over the next allowed groups, with the pure rule applied whenever prescribed. These tests replace the ordinary one-step continuation at this parent. They suffice by the same induction on path length, splitting off two rows whenever the path continues beyond the child. The checker may skip any continuation whose upper bound is already covered by a stopping test. In particular the cost after the parent is at most $`L(c')`$ because all the arrays are nonpositive.

The extra tests occur for just three omission words. The file gives representatives under multiplication by units preserving the word. After this expansion the counts are as follows.

|Omission word|Rows checked for simultaneous differences|Rows checked over two steps|
|---|---:|---:|
|`00054`|0|128|
|`12222`|75|1,366|
|`21222`|2|0|

The row list is a choice of where to apply valid bounds. No conclusion depends on finding all rows where either refinement could help.

## 6. Replay

Run the following command in this directory with Python 3.9 or later and a C++17 compiler available as `c++`. The code uses GCC or Clang bit-counting intrinsics and the Python standard library.

```sh
python3 -IB check.py
```

The optional argument `--workers 3` runs up to three independent jobs at a time. The script checks the rank coverage, compiles in a temporary directory and replays all 186 tables. Each successful line gives the omission word, the two point weights, the number of groups, the index of the final pass starting at zero and CPU seconds. The last line should be `Mod 25 passed.` The computation does not require a GPU, a solver library or a precomputed potential.

## 7. How much room is there?

The following necessary bounds use the unrestricted weight classes allowed by invariance under multiplication by 2 and 3. In particular they allow the weight at zero to differ from the weight at each of $`5,10,15,20`$. Write $`m=w(5G)`$. The units all have equal weight since 2 generates the units modulo 25. In the table, a string of digits denotes the entire preimage in $`G`$ of that set of first digits. Choose $`E`$ inside the indicated preimage. Each path lists its successive triples $`(i,A,B)`$ and has empty terminal difference projection.

|First digits containing $`E`$|Path|Necessary inequality|
|---|---|---|
|$`0`$|$`(12,01234,0)`$|$`m\le0`$|
|$`012`$|$`(7,01234,04),(12,0,03)`$|$`2m\le 2(1-m)/4`$|
|$`0123`$|$`(1,0,01234),(2,23,04),(5,023,04),(10,023,04),(6,04,0),(12,\emptyset,01234)`$|$`4m\le 6(1-m)/4`$|
|$`01234`$|$`(6,01234,0),(12,0,0)`$|$`2m\le4(1-m)/4`$|

These inequalities follow by summing the row costs as in Section 1. For the four successive ranges of sizes $`1`$ through $`5`$, $`6`$ through $`15`$, $`16`$ through $`20`$, and $`21`$ through $`25`$, this permits a family with individual upper bounds $`0,1/5,3/11,1/3`$. The bounds sum to $`5+1/33`$ against a required total of five.
