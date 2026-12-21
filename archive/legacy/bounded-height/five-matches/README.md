# A sharp jump in residue weights at four fifths

**AI-assisted computational preprint for independent review, 16 December 2026.** We solve the top part of the weight problem on every cyclic group of order a power of five. The extra information that makes the proof work is a count of matches in one row. Each match forces two simultaneous vacancies in the next row. Keeping those vacancies lets us charge one rounding error against another.

## 1. Result and sharpness

Take $`G=\mathbb Z/5^e`$, $`e\ge1`$, with the [feasibility test](../README.md#a-finite-question). For each $`k`$ minimize, over all $`E\subseteq G`$ of size $`k`$, the maximum feasible mass on $`5G`$. Write $`x=k/|G|`$.

**Theorem.** For $`x>18/25`$ the answer is

```math
\begin{cases}
  3/11 & 18/25<x\le 4/5,\\
  1/3 & 4/5<x\le1.
\end{cases}
```

The guaranteed values are attained by laws constant separately on $`5G`$ and on the units. The upper bounds apply even to the larger class of laws in the finite test.

We use the [path criterion](../order25/README.md#1-the-finite-test). In a row with inputs $`A,B`$ keep the pairs $`a\in A`$, $`b\in B`$ with $`a+b\in E`$ and at least one unit. Let $`U,D`$ be the projections to $`2a,b-a`$, enlarging $`U`$ to $`2A`$ in pure bins. A child has inputs in the complements of $`U,D`$ in that order on a left step and in reverse order on a right step. For feasibility it is necessary and sufficient that every finite path stopping at bin 12 or 13 have

```math
\sum_{\text{rows}}\big(w(A)+w(B)-1\big)\le w(D_{\mathrm{last}}). \tag{1}
```

For any feasible law write $`z=w(5G)`$. By invariance under doubling the four other first classes have equal mass $`v=(1-z)/4`$. For every $`E`$, bin 6 with $`(G,5G)`$ admits bin 12 with $`(5G,5G)`$. Indeed the ordinary projections at bin 6 consist only of units. The terminal difference set is empty, so $`3z-1\le0`$.

For the other upper bound, allow all sums in first classes $`0,1,2,3`$ only. Use whole first classes in the following path. A word lists the included classes.

| Bin | First input | Second input |
| --- | --- | --- |
| 1 | 02 | 01234 |
| 2 | 23 | 0 |
| 4 | 023 | 04 |
| 8 | 023 | 04 |
| 10 | 04 | 0 |
| 6 | 01234 | 01234 |
| 12 | empty | empty |

The sum in (1) is $`4z-6v`$ and the right side is zero. Thus $`z\le3/11`$. Deleting sums preserves the path, so this example works down to any smaller size. Both paths are checked in [check.py](check.py).

The [count theorem](../five-counts/) gives the matching lower bound $`3/11`$ above $`18/25`$. It also gives $`1/3`$ above $`4/5`$ unless a nonzero first class has less than one fifth of its points in $`E`$. We prove $`1/3`$ in that remaining case. In particular, all rounding arguments below are for a single fixed $`E`$.

## 2. Setting up the counts

Multiply by a unit so the exceptional class is 4. Every class is represented since $`x>4/5`$. Necessarily $`e\ge2`$. Write $`|G|=25M`$ and measure sizes in units of $`M`$. Then class 4 contains less than one unit of $`E`$, and the other four classes together miss less than one unit. Fix $`q\in E`$ in class 4 throughout the proof.

For a set $`A`$ write $`A_i`$ for its part in first class $`i`$, $`X_i=|A_i|/M`$, and use $`B_i,Y_i`$ for $`B`$. Class subscripts are taken modulo five. Write

```math
W(X)=2X_0+\sum_{i=1}^4X_i.
```

We seek (1) for $`w(A)=W(X)/30`$.

Use one initial uniform variable $`t\in(0,1)`$ and replace it by $`1-t`$ at each step. At the current row round all inputs and outputs with $`R_t(c)=\lfloor c+t\rfloor`$. Write $`a_i=R_t(X_i)`$, $`b_i=R_t(Y_i)`$, and $`u_i,d_i`$ for the corresponding rounded sizes of $`U_i,D_i`$. Outside a null set,

```math
R_t(c)+R_{1-t}(5-c)=5,\qquad \int_0^1R_t(c)\,dt=c.
```

In particular $`a',b'`$ are bounded by $`5-u,5-d`$ coordinatewise, in reverse order for a right step.

We use the following initial lower bounds on $`u,d`$. For each pair $`i,j`$ other than $`0,0`$ contribute to $`u_{2i},d_{j-i}`$ and take maxima.

* For $`i+j\ne4`$ take the separate minima of the numbers of first coordinates and differences from sets of sizes $`a_i,b_j`$ in $`\mathbb F_5`$, omitting pairs of sum zero. This is the [transfer lemma](../five-counts/README.md#2-two-rounding-rules) with parameter $`1-t`$ on both sides and stationary omission bound one. The choice of forbidden sum is immaterial by translation. If $`a_i+b_j\ge8`$, the entire actual difference class is present. Indeed $`X_i+Y_j>6`$ so each fixed difference has more than one unit of representations, with distinct sums since doubling is injective. Fewer than one unit are forbidden.
* For $`i+j=4`$ use $`(a_i+b_j-6)_+`$ on both projections. We give a direct proof below.
* On a pure step take $`u_{2i}=a_i`$.

## 3. Matching and rounding errors

For each $`i`$ count matches and joint vacancies at the fixed sum $`q`$ in units of $`M`$,

```math
I_i=|A_i\cap(q-B_{4-i})|/M,\qquad J_i=5-X_i-Y_{4-i}+I_i.
```

All matches are primitive. They inject into both projections. They also inject into the joint vacancies at $`q`$ in the child, by $`a\mapsto (2a,q-2a)`$ or its reverse. Define

```math
r_i=R_t(I_i),\qquad j_i=R_{1-t}(J_i),\qquad
m_i=a_i+b_{4-i}-5,\qquad v_i=\min(u_{2i},d_{4-2i}).
```

The child uses the opposite parameter, so

```math
r_i\le v_i,\qquad r_i\le j'_{\sigma(i)},\qquad
\sigma(i)=
\begin{cases}
  2i & \text{left},\\
  4-2i & \text{right}.
\end{cases} \tag{2}
```

The error $`\epsilon_i=m_i-r_i+j_i`$ belongs to $`\{-1,0,1\}`$ and integrates to zero. Indeed $`X_i+Y_{4-i}=I_i+(5-J_i)`$, and both sides are sums of two quantities rounded with the same offset $`t`$, since $`5-j_i=R_t(5-J_i)`$. Taking two floors on each side of an equality of sums changes the difference by at most one. In particular $`v_i\ge r_i\ge m_i-1`$, as used in Section 2.

Here is the feature used to cancel errors. Suppose at some $`t`$ we have $`\epsilon_i=1`$, $`j_i=0`$. For **every** $`t_0`$ with $`\epsilon_i(t_0)=-1`$ we have

1. $`t_0<t`$ and $`r_i,j_i`$ agree at the two offsets,
2. both matched input counts at $`t_0`$ are smaller by one, and every other input count is smaller by zero or one,
3. $`v_i(t_0)\le v_i(t)`$ and both matched input sets are genuinely nonempty.

Indeed at any later offset $`j_i`$ stays zero, $`r_i`$ increases by at most one and $`m_i`$ cannot decrease. At an earlier offset the only way to drop two in $`\epsilon_i`$ is to lose one in each of the matched inputs and change neither $`r_i`$ nor $`j_i`$. Monotonicity of the rounded projections gives the assertion about $`v_i`$. Also $`m_i(t)=r_i(t)+1\ge1`$ forces both rounded inputs positive at $`t`$.

## 4. The certificate

Group bins $`0`$ through $`13`$ into five successive groups

```math
\{0,1,2,3\},\quad \{4,5\},\quad \{6,7\},\quad
\{8,9,10,11\},\quad \{12,13\}.
```

The following list contains every step. Use the group numbers starting at zero and the indicated purity even if only one bin in the group allows that step.

| Step | From | To | Direction | Pure |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | left | yes |
| 1 | 0 | 1 | left | yes |
| 2 | 0 | 2 | left | yes |
| 3 | 1 | 3 | left | no |
| 4 | 2 | 4 | left | no |
| 5 | 2 | 4 | right | no |
| 6 | 3 | 2 | right | no |
| 7 | 3 | 3 | right | no |
| 8 | 3 | 1 | right | yes |
| 9 | 4 | 0 | right | yes |

Write $`Z=(a,b)`$ and use the encoding

```math
\operatorname{code}(Z)=\sum_{i=0}^4 6^i(7776a_i+b_i).
```

Text files instead list the five digits of $`a`$ and then those of $`b`$, separated by a slash and each starting at class zero.

**Prices.** The file [prices.xz](prices.xz) decompresses to five consecutive tables $`S_g`$ in group order. Each has $`6^{10}`$ unsigned bytes indexed from zero by the code. For the price $`s`$ at an actual row take the minimum of $`S_g(Z)`$ and all applicable limits below.

* A line `g Z i w` in [flags.txt](flags.txt) gives limit $`4w`$ at exactly that group and input if $`j_i=0`$ and both $`A_i,B_{4-i}`$ are nonempty. These flags all have $`m_i=-1`$.
* In group 4 at any input at least `05455/50000` coordinatewise, use limit 40 if $`B_2`$ is nonempty.

**Corrections.** A line `step Z i K c` of [charges.txt](charges.txt) gives an offer of $`c`$ at that step and input for index $`i`$ with ceiling $`K`$. Also generate a debit of the same amount and ceiling at every input obtained by decreasing both matched digits $`a_i,b_{4-i}`$ by one and every other digit by zero or one, retaining only valid words. Keep the step and $`i`$ fixed.

For the current step and $`Z,i`$ define $`T_i(v)`$ and $`G_i(v)`$ to be the maximum offer and maximum debit, respectively, with ceiling at least $`v`$, using zero when absent. These functions are nonincreasing. Define the signed correction

```math
c_i=
\begin{cases}
  T_i(v_i) & \epsilon_i=1,\ j_i=0,\\
  -G_i(v_i) & \epsilon_i=-1,\ j_i=0,\ A_i,B_{4-i}\text{ both nonempty},\\
  0 & \text{otherwise}.
\end{cases}
```

Then $`\int_0^1 c_i\,dt\le0`$. If a positive offer is used at any offset, Section 3 shows that **every** offset with error $`-1`$ qualifies for a debit at least that large. The sets with errors $`1,-1`$ have equal measure. This proves the inequality, including the case of no positive offers. No independence between rows or between indices is required.

**Integer claim.** At each step $`g\to h`$ the data give

```math
s+4L\le s'+\sum_i c_i,\qquad L=W(a)+W(b)-30. \tag{3}
```

The prices are nonnegative, and

```math
S_0(a,0)\le4(30-W(a)). \tag{4}
```

The factor four allows prices in quarters of the units of $`L`$.

To deduce (1), at the last row use step 9 once more with child $`(D^c,\varnothing)`$. Its price is at most $`4W(d)`$ by (4). Sum (3) along the extended path, starting with the nonnegative initial price. Integrating each row over the original parameter gives (1) by the nonpositive means of the corrections and the unbiased rounding of counts. This proves the theorem subject to the integer claim.

## 5. Verification of the integer claim

Run the following in this directory. The driver uses Python's standard library and a C++ compiler. Allow about 1 GB of RAM and 310 MB of temporary disk space.

```sh
python3 -IB check.py
```

We describe the exhaustive reduction in [verify.cpp](verify.cpp). Search for the prices used linear programming. Replay is entirely integral and needs no optimizer.

**Initial test.** The checker verifies (4), nonnegativity and coordinatewise nonincrease of every $`S_g`$. For each child cap $`Y`$ precompute a lower bound on every actual price there or below. Start with $`S_h(Y)`$ and take the minimum with every conditional limit whose input can lie at or below $`Y`$, ignoring the occupancy and vacancy conditions. This minimum is computed by propagation along each coordinate.

Enumerate every $`Z`$ and every step. Use the initial lower bounds of Section 2 to obtain a child cap $`Y`$ by complementary counts and orientation. Each projection lower bound $`k`$ uses a field with the bottom $`k`$ bits set among five, so bitwise union computes maxima. If the step and $`Z`$ have no offers or debits and $`S_g(Z)+4L`$ is at most the precomputed lower bound at $`Y`$, (3) holds.

**Remaining tests.** Recompute the initial projection bounds $`\bar u,\bar d`$ by plain coordinate operations, checking agreement with the first cap. Write $`\bar v_i=\min(\bar u_{2i},\bar d_{4-2i})`$. Enumerate two disjoint masks covering the possibilities below.

* $`N`$ consists of the indices with a strictly negative correction. Then $`r_i=m_i+1`$, $`j_i=0`$, and both matched inputs are present. Hence $`-1\le m_i<5`$ and $`G_i(\max(\bar v_i,m_i+1))>0`$.
* $`P`$ consists of all indices with $`v_i=m_i-1`$. Then $`\bar v_i<m_i`$. Necessarily $`r_i=m_i-1`$, $`j_i=0`$, $`\epsilon_i=1`$.

Every subset satisfying these necessary conditions is checked. Raise both projection bounds at each matched output to at least

```math
m_i+\mathbf1_{i\in N}-\mathbf1_{i\in P}.
```

This is valid by (2) and the definition of $`P`$. Each of the two output index maps is a permutation. Recompute the child cap $`Y`$. Upper bound the source price by $`S_g(Z)`$ reduced by all applicable limits already certified by $`N`$. In particular $`2\in N`$ implies $`B_2`$ nonempty. Add $`4L`$ to this upper bound, then add $`G_i(\max(\bar v_i,m_i+1))`$ for $`i\in N`$ and subtract $`T_i(m_i-1)`$ for $`i\in P`$. The result, called the demand, bounds the left side of (3) less the corrections.

It suffices to bound the demand by each possible component of $`s'`$ separately. We first check it against $`S_h(Y)`$. For the group 4 limit check 40 whenever the cap permits it, except if a left step has the whole actual difference class 2 present by Section 2. In that case $`B'_2`$ is empty.

For an individual child flag at input $`Z'\le Y`$, write $`l`$ for its index and $`i=\sigma^{-1}(l)`$. Ignore it if the appropriate matched input is forced empty by a full difference class, namely $`4-l`$ on the left and $`l`$ on the right. Otherwise $`j'_l=0`$ would force $`r_i=0`$ by (2), so $`m_i\le1`$ and if $`i\in N`$ then $`m_i=-1`$. If $`m_i=1`$ we must have $`j_i=0`$ and $`\epsilon_i=1`$. Also

```math
v_i\le 5-\max(a'_l,b'_{4-l}).
```

Consequently, when $`i\notin P`$ we may deduct the additional guaranteed offer at that upper bound on $`v_i`$ in this last case. Compare the resulting demand to the flag limit. These deductions are local to each comparison and an offer already deducted for $`P`$ is never used twice.

The full check visits $`604\,661\,760`$ input and step pairs. Of these $`6\,263`$ need the second test, for a total of $`14\,688`$ mask assignments. This proves (3) and (4).

## 6. What this buys across ranks

Use $`E_k`$ of size $`k`$ at each rank, without nesting. Let $`r`$ be the fraction of ranks with $`E_k\subseteq5G`$. The [averaging proof](../five-counts/README.md#6-averaging-across-ranks) starts with average parameter $`(1-r)/5`$. The guaranteed gain from the laws above and the earlier $`4/15`$ estimate is now at least

```math
\frac1{25}\left(\frac4{15}-\frac15\right)
  +\frac2{25}\left(\frac3{11}-\frac15\right)
  +\frac15\left(\frac13-\frac15\right)
  =\frac{29}{825}.
```

Thus the two requirements in the finite question hold for $`r\le29/165`$, with tail constant $`2\delta/3`$. At the extreme $`r=1/5`$ the shortfall in this estimate is $`4/825`$. Extending the $`4/15`$ guarantee from $`x>17/25`$ to $`x>167/275`$ would close that gap. Neither of the two higher plateaus can be raised uniformly, by Section 1.

OpenAI Codex and collaborating AI agents developed the arguments and checks under human direction. The [repository license](../../../../LICENSE) covers the code and excludes the written mathematics.
