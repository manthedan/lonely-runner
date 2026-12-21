# A matching bound along right steps at powers of five

**AI-assisted computational preprint for independent review, 17 December 2026.** In the [finite question for bounded-height Lonely Runner](../README.md#a-finite-question), a suitable weight on the multiples of five improves the average over ranks. The proof below uses the [paired rounding method](../five-paired/). One new point is that wherever all doubles are forced on a run of right steps, the cheapest unused capacity in that run pays for a matching inequality through its endpoint. This permits a cut on the actual path before any rounding.

**Theorem.** Let $`G=\mathbb Z/5^d`$ with $`d\ge1`$, and let $`E\subseteq G`$ miss a nonzero class modulo five. If $`|E|/|G|>33/50`$, the law giving mass $`4/15`$ to $`5G`$ and $`11/15`$ to its complement, uniform on each of these sets, is feasible.

We include an integer verifier. The argument uses the local counting lemmas of [five-counts](../five-counts/) and [five-paired](../five-paired/). The conclusion concerns a single prime power.

## 1. Paths and the three exceptional cases

Write $`|G|=25M`$ with $`M`$ a power of five. We may take $`M\ge25`$ by passing to full preimages, as in the [path formulation](../five-paired/README.md#1-paths-and-counts). A **digit** means a residue modulo five. We measure sets in each digit in units of $`M`$, so a whole digit has mass five. Use prices

```math
w_0=16,\qquad w_i=11\quad(i\ne0).
```

These prices have total 300. At a row with inputs $`A,B\subseteq G`$ let $`A_i,B_i`$ denote their masses in digit $`i`$. Its gain is

```math
L=\sum_i w_i(A_i+B_i-5).
```

Use every pair $`a\in A,b\in B`$ with $`a+b\in E`$ and at least one unit. Let $`U,D`$ be the sets of resulting doubles $`2a`$ and differences $`b-a`$. On a pure step use $`U=2A`$. On a left step the next inputs are subsets of $`U^c,D^c`$, respectively. On a right step they are subsets of $`D^c,U^c`$, respectively. We use the five groups from the path formulation.

| Group | Next groups | Direction | Pure |
|---|---|---|---|
| 0 | 0, 1, 2 | left | yes |
| 1 | 3 | left | no |
| 2 | 4 | either | no |
| 3 | 2, 3 | right | no |
| 3 | 1 | right | yes |
| 4 | 0 | right | yes |

A finite path starts in any group and ends in group 4. Its score is the sum of the gains less the price of the final $`D`$. It suffices to prove every such score nonpositive.

At an offset $`0<s<1/2`$ take the paired count of a mass $`X`$ to be

```math
[X]_s=\lfloor X+1-s\rfloor+\lfloor X+s\rfloor.
```

Ignore finitely many ties. The counts lie between zero and ten and integrate to $`X`$ over the half interval. In a paired score replace each mass by its count and the constant five by ten. We call the summands in $`[X]_s`$ its plus and minus components, equal to the ceiling and floor of half the count. The complement has count $`10-[X]_s`$.

Let $`t_i=f_i+\phi_i`$ be the omitted mass in digit $`i`$, with $`f_i`$ integral and $`0\le\phi_i<1`$. We have $`\sum t_i<17/2`$ and exactly one nonzero digit has omission five. Write $`\kappa(s)`$ for the largest number at most $`s`$ with an expansion using only even base-five digits. The plus and minus omission bounds are

```math
P_i=f_i+\mathbf 1_{\phi_i\ge\kappa(s)},\qquad
Q_i=f_i+\mathbf 1_{\phi_i\ge\kappa(1-s)}.
```

If $`a`$ digits have $`P_i>Q_i`$ and $`b`$ have $`Q_i>f_i`$, then

```math
2\sum f_i+b+\min(\lfloor a/2\rfloor,b)<17.
```

Indeed $`\kappa(1-s)\ge1/2`$ and $`2\kappa(s)+\kappa(1-s)\ge1`$ by the [omission argument](../five-paired/README.md#2-omission-words-and-coverage).

For every possible integer word and pattern of increments, [check.py](check.py) first seeks one of the following componentwise upper bounds, up to multiplication of all digits by a common unit.

* For stationary bounds on both components use $`10522,01522,31251,31125,31152,11253,41115`$, or $`11235,11352,21135,21153,21351`$ from the [earlier count verification](../five-counts/check.py).
* For alternating bounds $`P/Q`$ use $`21225/10115`$, $`21522/10511`$, $`12225/01115`$, $`11325/00215`$, $`11523/00512`$, $`11532/00521`$, $`21252/10151`$. When the first digit bound is larger than the second we have strict inequality for the actual omission there, since the floor is at most the second. Use the [strict difference bound](../five-counts/README.md#a-refinement-for-strict-bounds) in that case.

These checks bound the paired score by zero, using both starting phases in the alternating case. Among 5,540 patterns just 96 remain. In every such case the actual floor word is one of the three $`Q`$ words in the following table, up to rotation.

| Sparse digit $`e`$ | $`P`$ | $`Q`$ | Last selected digit $`i`$ | Marker in group 3 | Demand $`d_e`$ |
|---|---|---|---|---|---|
| 2 | 11451 | 00350 | 1 | KKAAK KAAKA | 90 |
| 3 | 11145 | 00035 | 2 | KAKKA KAAAK | 94 |
| 4 | 11154 | 00053 | 2 | KKKK* KAAA* | 42 |

Here A means zero, K means ten and a star permits any count. A marker gives the two paired input vectors in digit order. A **near marker** allows 0 or 1 in place of A, and 9 or 10 in place of K.

If the floor word has one of these forms, use the corresponding special argument for the entire path at **all** offsets. The digit $`e`$ has omission in $`[3,7/2)`$ and each digit other than $`e`$ and the missing digit has omission less than $`1/2`$. Call these three digits dense. The displayed $`P,Q`$ are valid upper bounds throughout.

## 2. A block of right steps

Use actual masses in this section. Consider rows $`r=s,\ldots,t`$ with right steps between them, followed by a left step out of row $`t`$. Suppose each internal right step forces all doubles of its first input. In each row select digits $`i_r,j_r`$ of the first and second inputs with

```math
j_r=e-i_r,\qquad i_{r+1}=e-2i_r \quad(s\le r<t).
```

All digit arithmetic is modulo five. The last selected first digit $`i_t`$ is as in the table. This determines the whole sequence because doubling is invertible. The selected second digit on row $`t+1`$ is $`\ell=e-2i_t`$ by the left step.

Fix one $`q\in E`$ in digit $`e`$. Let $`I_r`$ be the mass of selected elements $`a`$ in the first input for which $`q-a`$ belongs to the second. They form eligible pairs since $`e`$ is nonzero. The two excluded sets in the following row contain their images under $`a\mapsto2a`$ and $`a\mapsto q-2a`$. These maps are bijections between the relevant digits and the two images match under $`q`$ again. Hence the intersection of the complements in the next selected pair, under matching by $`q`$, has mass at least $`I_r`$. Subtracting this intersection mass from the corresponding $`I_{r+1}`$ gives the next selected gain in unit prices. Summing yields

```math
\sum_{r=s}^t (A_{r,i_r}+B_{r,j_r}-5)
  \le I_t \le 5-B_{t+1,\ell}. \tag{1}
```

For an internal step put $`v_{r,k}=5-A_{r,k}-B_{r+1,2k}`$. Each $`v_{r,k}`$ is nonnegative since all doubles are forced. As $`w_{2k}=w_k`$, the exact total gain is

```math
\sum_{r=s}^t L_r =
  \sum_k w_k(B_{s,k}-5)+\sum_k w_k A_{t,k}
  -\sum_{r=s}^{t-1}\sum_k w_k v_{r,k}.
```

Retain $`11v_{r,i_r}`$ from each step and use (1). Since $`j_{r+1}=2i_r`$ and $`w_{i_t}=11`$, the result is

```math
\sum_{r=s}^t L_r \le
  \sum_k w_k(B_{s,k}-5)+11(5-B_{s,j_s})
  +\sum_{k\ne i_t} w_k A_{t,k}+11(5-B_{t+1,\ell}). \tag{2}
```

The first sum will be kept as the gain of a replacement row.

When $`e=3`$ and there is one more left step, continue the matching through row $`t+1`$. Its selected pair of digits is $`(4,4)`$ and the next selected second digit is zero. Writing $`a,b`$ for the first and second mass vectors of row $`t+1`$, we may replace $`11(5-B_{t+1,\ell})`$ in (2) by

```math
11(5-b_4-a_4)+11(5-B_{t+2,0}). \tag{3}
```

Indeed (1) holds with $`t+1`$ in place of $`t`$ and this is its consequence for the first $`t-s+1`$ terms.

## 3. Selecting the block on the actual path

A marked run requires the following conditions at one common offset $`u`$ in $`(0,1/5)`$. Every mention of a count in this list means a paired count at that offset.

* For $`e=2,3`$ the block in Section 2 is any nonempty suffix of the group sequence $`3^r,2,4,0`$, where $`r\ge0`$ and $`3^r`$ denotes $`r`$ copies of group 3. If group 2 occurs it steps right. Immediately after this block require group 1 followed by the group 3 marker.
* For $`e=4`$ take a nonempty suffix of $`3^r,1`$ followed directly by the group 3 marker.
* At every group 2 and 3 of the block require the following cover. For every digit $`a`$ there is a digit $`b`$ with $`(a,b)\ne(0,0)`$, $`a+b`$ dense and second count in digit $`b`$ at least two.
* The first row of the block has second count at least nine in digit $`j_s`$. The last row of the block has first count at least seven in digit $`i_t`$ and all other first counts zero.
* When $`e=2`$ the intervening group 1 row must have counts KKAKK KAAAA. When $`e=3`$ it must have KAKK* KAAA*.

The cover forces all doubles on the indicated rows. A second count of at least two gives actual mass greater than $`1-u`$, exceeding the entire omission in the specified dense digit. Thus every selected first element has a partner. Group 4 is pure already, so (2) applies.

Let $`m`$ be the marker row. The total actual gain of rows $`s,\ldots,m-1`$ is at most

```math
\sum_k w_k(B_{s,k}-5)+d_e/2. \tag{4}
```

Here the division by two reflects the length of the integration interval. To see (4), recall that a zero count has actual mass less than $`u`$, a count of ten has deficit from five less than $`u`$, and a count of at least nine has deficit less than $`1-u`$.

**Case 2.** Add the intervening gain $`L_{t+1}`$ to (2). Write $`a,b`$ for the actual mass vectors there. The pure left step gives $`A_{t,k}\le5-a_{2k}`$ for every $`k`$. Apply this at $`k\ne1`$. The amount over the replacement gain is bounded by

```math
11(1-u)+5b_0+11(a_2+b_1+b_2+b_3+b_4)
  <36+44u<45.
```

**Case 3.** Add $`L_{t+1}`$ using (3). Apply purity at $`k\ne2,3`$, and use $`A_{t,3}<u`$ separately. The bound over the replacement gain is

```math
11(1-u)+16 b_0+11(b_1+b_2+b_3+a_1+A_{t,3})-55+11(5-B_{m,0})
  <36+55u<47.
```

**Case 4.** The marker follows the block directly. Its second digit zero has mass greater than $`5-u`$. The sum in (2) over the remaining first digits is less than $`49u`$, so the cost above the replacement gain is less than $`11(1-u)+49u+11u<21`$.

## 4. Cutting at the first marker

We verify two assertions for each fixed offset and all actual paths with no completed marked run at **that offset**. At offsets above $`1/5`$ there are no runs by definition.

1. The paired score is at most zero.
2. If the path begins in group 3 at a near marker, the paired score is at most $`-d_e`$.

Assume these two assertions. In an actual path select the earliest marker at which a run is possible at **any** generic offset $`u`$ below $`1/5`$. Choose a witness and its block. Replace the tail from row $`s`$ by a row in the same group with empty first input and unchanged second input, followed by any legal continuation to group 4 with empty first input and full second input throughout. This is an actual path. We have restricted a first input, and from then on the excluded sets are empty. The new tail contributes exactly the replacement gain in (4). No new marker is possible in the new tail, and by the earliest choice there is no completed run in the prefix at any offset.

Now apply the same procedure to the original suffix from row $`m`$, with the stronger initial demand $`d_e`$. At every offset the first row of this suffix is a near marker because any count varies by at most one. It cannot be the start of a later selected block. Indeed it lies in group 3 and fails the cover at every offset. In cases 2 and 4 digit zero lacks a dense partner of count at least two. In case 3 digit four lacks such a partner. Hence the subsequent replacement preserves this initial near marker.

Repeat until no marked run is possible. On every replacement path or final suffix, the two assertions give the corresponding bound after integration. The first bound is zero and each subsequent bound is $`-d_e/2`$. At a cut, (4) pays for the removed gain using the replacement gain and this next allowance of $`d_e/2`$. Summing proves the required actual path bound. In particular, choices of blocks do not vary during integration.

## 5. Projection inequalities

The remaining task is to verify the two assertions of Section 4. We use [the paired projection estimates](../five-paired/README.md#3-local-projections) with the sparse digit $`e`$ in place of four. For each first pair of digits except $`(0,0)`$ take both alternating and opposite bounds with the tabulated $`P,Q`$, including the strict difference improvement on a larger omission bound. Bounds $`z`$ in the plus or minus components give respectively $`2z-1`$ or $`2z`$ in paired counts. Take maxima at each output.

For successive rows in the sparse class apply the [scalar two-row bounds](../five-paired/README.md#a-scalar-consequence) with $`F=3`$ for the smaller parent component and $`F=4`$ for the larger one. To see the digit correspondence, a current pair $`i,e-i`$ has one of its inputs avoiding the preceding doubles. Let this input have digit $`j`$, so $`j=i`$ after a left step and $`j=e-i`$ after a right step. The parent first digit in the two-row bound is $`3j`$, since $`2^{-1}=3`$ modulo five. The bound uses the parent second count in digit $`e-3j`$ and the double-hit lower bound in digit $`j`$.

We strengthen the estimates using [the paired digit calculation](../five-paired/README.md#4-a-digit-calculation-for-the-paired-counts). We describe all changes. A single row in any represented digit may use the calculation. Successive rows use it in digit $`e`$. In either case the omitted sum lines have the integer upper bound

```math
H_0=fM+(M-1)/2,
```

where $`f=3`$ on the sparse digit and $`f=0`$ on dense digits. This follows from the strict bound $`t_i<f+1/2`$. Consequently all low base-five digits of $`H_0`$ are two, and the top exponent on the factor $`1+T`$ is $`f`$. No digits of $`\kappa`$ are used in this part.

For precision, put $`m=\lfloor Ms\rfloor`$ and set

```math
R(k)=\lfloor(k-1)/2\rfloor M+
\begin{cases}m&k\text{ odd},\\ M-1-m&k\text{ even}.\end{cases}
```

A count at least $`k`$ means cardinality greater than $`R(k)`$. For a single row with positive paired input counts $`x,y`$ use capacities $`l=R(x),r=R(y)`$ and $`W_0=0`$. For successive rows, take $`x,y`$ in the order avoiding differences and doubles, and $`p,g`$ the parent second and double counts just specified. Require all four counts positive. Use

```math
l=R(x),\qquad r=R(y)+R(g)+1,\qquad W_0=5M-1-R(p).
```

In both tests, to prove a difference bound $`d`$ put $`D_0=R(d)`$ and $`s_1=s_2=0`$. For a double bound $`d`$ use $`D_0=0`$ and subtract $`R(d)`$ from the capacity of the current first input by putting it in the corresponding $`s_i`$, with the other $`s_i=0`$. By the paired projection lemma it suffices to show

```math
[T^j]\,(1+T)^{H_0}(1+2T)^{W_0}(1-T)^{D_0}\ne0\pmod5
```

for some $`j`$ with $`j+s_1\le l`$ and $`H_0+W_0+D_0-j+s_2\le r`$.

[projections.py](projections.py) checks the coefficient condition by the same base-five recurrence. It imports polynomial multiplication, basis reduction and the ordinary local minima from [digits.py](../five-paired/digits.py). Process the low digits of $`m`$ from least significant upwards. For each possible next digit of $`j`$, multiply the carried polynomial by the three local factors, then extract coefficients of exponents in that residue class and divide the indices after removing the residue by five. This works by Frobenius. Also propagate the carries for the two inequalities and the borrow in $`(M-1)/2-m`$. Start with constant polynomial 1 and include the extra one in $`r`$ in the second carry. At a pair of carries keep a basis modulo the span at strictly dominating carry pairs. This preserves the existence of a nonzero final coefficient, since for fixed subsequent digits it is a linear functional and increasing either carry relaxes its inequality.

After closing the finite set of reachable states, take one more digit of $`m`$, requiring no final borrow. The last digit zero corresponds to $`s<1/5`$. Last digits one or two cover the upper interval. The top exponents now use $`f`$ and the corresponding integer parts in $`W_0,D_0`$. Test the two inequalities on every possible ending state, retaining the strongest bound in each interval. This proves exactly the common bounds used for each interval, at every power.

## 6. Verification of the path estimates

Run the following in this directory with Python 3.10 or later and a C++20 compiler supporting 128-bit integers, with assertions enabled.

    python3 -IB check.py

Use `--only cover` to check the word enumeration, `--only ordinary` for the stationary and alternating jobs, or `--only 2`, `--only 3`, `--only 4` for the corresponding sparse digits. Every option checks the omission cover. In the ordinary jobs we use the existing count checker with five groups, prices $`16,11`$, stationary mode and alternating mode with strict improvement. The five previously verified stationary words need no rerun. No stored solver output is needed.

### Two base tables

The [single-component calculation](single.hpp) uses the [count verifier](../five-counts/count5.cpp) for the local minima and encoding. We construct two tables, one for each component rule. Each has two phases, zero and one, representing the plus and minus counts on the first input.

* In the alternating table, the second input uses the same phase, and the two projection minima use that phase's word. On either step the child has opposite phase.
* In the opposite table, the second input uses the opposite phase. The double minimum uses the second input word and the difference minimum uses the first input word. The child has opposite phase on a left step and unchanged phase on a right step.

These phase conventions follow by complementation, which swaps plus and minus, and the exchange on a right step. For each table use just the ordinary five-point minima from the corresponding words, and the full doubles on pure steps. The stronger bounds from Section 5 are used later.

For a cap $`x`$ on the ten component counts in one phase, group $`g`$ and phase $`t`$, construct a nonpositive table $`C_{g,t}(x)`$ nondecreasing in $`x`$. Let $`L_1(x)`$ be the single-component gain subtracting 300. Initialize in every group by the greater of $`-300`$ and $`L_1(x)`$ less the component difference price, checking this is nonpositive. Close upwards in all ten coordinates and repeat the updates

```math
C_{g,t}(x)\ge\min(0,L_1(x)+C_{g',t'}(y))
```

for all steps to the child state with complementary cap $`y`$, until no changes remain. Record every row for which some last-pass update would be positive before clipping.

Each table gives a paired value by summing its two phases, with the second components exchanged between phases for the opposite table. Write $`B_g`$ for the smaller paired value. It is nonpositive and nondecreasing on paired caps. To prove this bound on the score of a path starting afresh, proceed by induction on length. If a minimizing table has neither component recorded, the claim already follows from the shorter bounds. Indeed the stronger projection estimates give child components bounded by the two ordinary caps, and the child bound is at most the sum in the chosen table. Terminal rows are covered by initialization. Otherwise use the following explicit verification.

### Additional inequalities

[ring.cpp](ring.cpp) enumerates each recorded component together with all possible partners, testing the row whenever its table minimizes the paired value. This suffices since the two components of a paired count differ by at most one, with the larger one prescribed. In addition, it enumerates every near marker at the initial row, using the demand $`d_e`$ whenever the base bound does not already suffice.

An obligation is a group, a paired cap $`C`$, a context and a demand $`n`$. Its assertion is that every permitted path from a row under $`C`$, in that context, has score at most $`-n`$. The context stores two kinds of information.

* Store the incoming direction and any parent pair $`p,g`$ of Section 5 that could improve a projection somewhere below the cap. The record is indexed by the child's first digit $`i`$, so that the paired second digit is $`e-i`$. A zero pair is never useful.
* For the lower interval store the state of [runs.hpp](runs.hpp). Up to five bits give the possible selected digits on the current row. A run can start afresh wherever the selected second count reaches nine. The test propagates the selected digits by $`i\mapsto e-2i`$ through groups 3, 2 and 4, checking the cover in groups 3 and 2 and retaining only the right step from group 2. Working backwards from group 0 gives required digit 3 in group 4 and digit 2 or 0 in group 2 for $`e=2,3`$ respectively. A completed block at group 0 sets a separate bit to test the intervening row. Another bit requires a check for the marker in group 3. Whenever this last test succeeds, omit the branch since it contains a completed marked run. The upper interval needs no bits.

For a row $`x`$ with demand $`n`$, test $`r=n+L(x)`$ using its paired gain. At a terminal require $`r`$ at most the paired difference price. For a continuation form the next cap and context by the projection and run rules and use $`r`$ as the child's demand. Omit a new obligation if $`r\le0`$ or the base bound is already sufficient at the child cap. The base bound on fresh paths holds in any context. Dropping the parent constraints and starting the run state afresh only enlarges the class of permitted suffixes.

For the remaining obligations enumerate rows downwards from the cap. Prune whenever $`n+B_g(x)\le0`$ or $`n+L(x)\le0`$, which persist under further decreases. In the second case every remaining suffix has nonpositive score and the terminal price is nonnegative.

### Compression and induction

Within one context and group a demand $`n`$ at $`C`$ follows from a demand $`m`$ at $`F`$ if

```math
m\ge n+\sum_k w_k(C_k-F_k)_+,
```

where the sum includes both input vectors, with the following qualification. In the lower interval in groups 0, 1 and 3 require both caps to have zeros at exactly the same coordinates.

To justify this, use the [restriction argument](../five-paired/README.md#restriction-of-the-first-row). Restrict an actual first row to its componentwise minimum with $`F`$, pulling back to a larger power if necessary to realize all the smaller counts. At the fixed generic offset every count has a nonempty interval of masses, so this is possible by deleting points. The same parent and later rows remain compatible, while the terminal difference price cannot increase. Restriction reduces the first gain by at most the sum in the display. It cannot create a new marked run. Every positive threshold is a lower bound, and no zero test can newly succeed by the qualification on caps. Groups 2 and 4 have no zero tests.

For fixed context and this category, a tree on the ten cap coordinates tests the displayed comparison against earlier retained obligations. Identical caps need only the largest demand. The proof is by simultaneous induction on path length. At a given length the fresh base bound and near-marker demands use only shorter obligations. Then the retained obligations can use that fresh bound at the same length and the shorter obligations. The compression argument yields the others. Once the queue closes and the terminal comparisons pass, both assertions in Section 4 follow. This proves the theorem.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. There is no formal verification here. The [repository license](../../../../LICENSE) covers the code and excludes the written mathematics.
