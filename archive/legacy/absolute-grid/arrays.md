# Two limits and the decomposition into classes

[Main results and proof index](README.md)

## 1. Conventions

Suppose [the finite proposition](README.md#2-a-finite-triple-estimate) fails for fixed $`C,\varepsilon`$. For each of a sequence of integers $`J\to\infty`$, choose $`0<\kappa_J<.01`$ witnessing failure for arbitrarily small positive $`\xi`$ and arbitrarily large N. This gives a **row** of examples with $`N\to\infty`$ at fixed J and bounds $`N^{4/3+o_N(1)}`$ on labels and scaled coefficients. We can take the same inequality failing throughout, by subsequences. We always allow passage to subarrays, taking subsequences of J and also within rows.

A bound by $`N^{o_N(1)}`$ is subpower in each row separately, uniformly over all indices specified within that row. A **row exponent** is a positive number $`\rho_J`$ fixed within each row, possibly tending to zero as $`J\to\infty`$. Unless explicitly qualified, vanishing errors in this chapter are for

```math
\limsup_{J\to\infty}\limsup_{N\to\infty}
```

applied to their absolute values. For bounded numerical parameters we may take convergent subsequences in this order. We call a size negligible if its ratio to N tends to zero in this sense, using $`N^2`$ for pairs.

We use the following conventions about the limits.

* For any family described by rowwise subpower bounds, the supremum of limiting sizes divided by N over all choices and subarrays is attained. Indeed choose subarrays approaching the supremum and from each select one sufficiently large new row on which the limiting size is within the required tolerance. In that row all relevant bounds hold with rowwise subpowers, so the selected rows with their individual subsequences suffice. A countable iteration can use a final diagonal of rows, preserving each fixed stage by choosing a row large enough at each step, from successively nested subarrays.
* If for every subarray and every rowwise subpower choice an upper limiting proportion is at most b, then at any fixed tolerance $`\delta>0`$ one may use a row exponent in place of the subpower, with bound $`b+\delta`$ eventually in every sufficiently large row. This is used for increasing families of tests. Otherwise in infinitely many rows let the exponent decrease to zero slowly within each offending row, giving a contradictory choice. The same observation applies to several bounds at once.
* To use a sequential estimate on a diagonal of rows, we may choose N arbitrarily large in each row. In particular we may require

```math
(\log\log N)^{-1/2}\le\theta_J\le\kappa_J/2,\qquad R=N^{\theta_J},
```

where $`\theta_J`$ can first be taken smaller than finitely many given row exponents. Every rowwise subpower in use can be required to be $`R^{o(1)}`$ on this diagonal. A countable sequence of tests with fixed parameters can be handled for a slowly growing finite prefix. Every limiting estimate proved on such diagonals, with room to take N arbitrarily large in each row, gives the same upper bound in the successive limits. Indeed if the bound fails, first pass to rows and within-row subsequences with the violation persisting by a fixed positive amount.

## 2. Rational classes and pairs

For a polynomial-height list of $`O(N)`$ distinct positive integers take as **classes** subsets for which, at one positive integer G,

```math
G/(G,v)\le N^{o_N(1)},\qquad
v/G\le N^{1+o_N(1)}. \tag{1}
```

As usual G can depend on both indices. It is polynomially bounded on nonempty classes. Say a list is separated in measure if for every upper threshold $`N^{1+o_N(1)}`$ the pairs in its square of height

```math
H(v,w)=\max(v,w)/(v,w)
```

at most this threshold are negligible. In using these definitions the assertions concern all further subarrays.

As in [Close §3](../poisson-rows/close.md#3-extracting-the-parts-with-short-relations), after subarrays we can write

```math
V=D\sqcup A_1\sqcup A_2\sqcup\cdots
```

with all of the following properties.

1. Each fixed $`A_i`$ is a class at $`G_i`$ of positive limiting proportion. Distinct fixed steps satisfy $`H(G_i,G_j)\ge N^{\rho_J}`$ for some row exponent eventually in every sufficiently large row.
2. For fixed i every class at $`G_i`$ in $`V\setminus A_i`$ is negligible. Between $`A_i`$ and $`V\setminus A_i`$, all pairs of height at most $`N^{1+o_N(1)}`$ are negligible, for every such threshold.
3. D is separated in measure. The total proportion in parts $`A_i`$ beyond K tends to zero as $`K\to\infty`$ after the successive limits.
4. A list separated in measure has negligible pairs at the same thresholds against any other polynomial-height list of $`O(N)`$ labels.

Here are details. The inverse implication in the last bullet of Close §3 holds in the successive limits. If a proportion $`\ge\delta>0`$ of pairs is present on a subarray, apply that implication in each row, using the inverse theorem at exponent one with a common lower bound depending only on $`\delta`$ and the size bound. This gives classes of positive limiting proportion on a further subarray. Conversely all pairs inside a class have height at most $`N^{1+o_N(1)}`$ by writing $`v=G n/d`$, $`n\le N^{1+o_N(1)}`$, $`d\le N^{o_N(1)}`$.

Maximize the limiting class size divided by N successively in each remainder, using §1. After taking a part at $`G_i`$, a further class there must be negligible by maximality. Thus the cross-pair calculation in Close §3 applies to the remainder, using its (4) at arbitrarily small fixed tolerance with a row exponent. Indeed for each w outside the exceptional labels that calculation bounds its partners by $`N^{1-\rho_J+o_N(1)}`$ using polynomial divisor counts. Earlier parts give the same negligible pair conclusion by their respective cross comparisons. This also excludes positive classes at $`G_i`$ in any earlier part, by the within-class bound, and gives the separation of distinct steps by §1. If two steps had rowwise subpower relative height, both parts would satisfy (1) at the earlier step.

The extracted limiting proportions are summable. In the infinite case use a number of parts growing sufficiently slowly with J that their total proportion agrees with the sum of their limiting proportions up to vanishing error. The residual list D is in every fixed remainder eventually, so has no class of positive limiting proportion and is separated in measure. This proves items 1–3. Apply them on the union of the two lists for item 4. In each fixed part the first list has negligible size. The cross pairs to the remainder are negligible, and the pair fraction in the remainder becomes arbitrarily small by item 3. This proves item 4 by passing to a further subarray if it fails.

On the diagonals of §1 any fixed class of W is diffuse at its step in the sense of [the Poisson estimates](poisson.md#1-scales-and-linear-pairs). Indeed use (1) and the finite grid test in the proposition. Every fixed class in any other list is near its step there as well.

## 3. The observed box

Use the given raw box P and selection S of the proposition. Along a subarray either P is separated in measure or P lies on a single actual grid of length $`N^{1+o_N(1)}`$. In either case S is separated in measure, and in the second case its size is negligible.

Indeed if P fails separation, take a class of positive limiting proportion by §2. The fiber argument of [Single-grid, Classes §1](../single-grid/classes.md#1-large-rational-classes) gives the whole-box conclusion. On each axis some fiber has at least $`c_0 L_i`$ selected points for a fixed $`c_0>0`$ depending on C and the lower proportion bound. Two have index difference $`O(1)`$ and two have difference $`\gg L_i`$ once J is large since $`L_i\ge J`$. The same bounds on $`b_i/G`$ and the offset therefore give a common denominator dividing G of rowwise subpower size and the asserted length. Now use the finite grid test on S.

If P is on such a grid at $`G_0`$, we can compare $`G_0`$ with any fixed finite list of steps $`G_i`$ of W. By subarrays identify it with any $`G_i`$ at rowwise subpower relative height, in which case P satisfies (1) at $`G_i`$. Otherwise insist on separation with a row exponent. For this dichotomy, if in infinitely many rows the lower limiting logarithmic exponent of the ratio is zero, keep those rows and pass to a subpower ratio in each. Else take a smaller positive exponent row by row.

Nonnegligible classes at distinct separated steps in this comparison have negligible cross pairs below every near-linear threshold $`N^{1+o_N(1)}`$. To see this directly, a positive fraction satisfying (1) at both steps forces their relative height to be rowwise subpower by the [overlap count](../axis-pairs/README.md#1-statement) applied in each row. Hence in one class all labels satisfying (1) at the other step are negligible. Use the cross-pair calculation of §2, with a row exponent at any prescribed tolerance. This proves the assertion.

## 4. Ordinary and grid positions

Call a list ordinary if it has the original grid exclusion at some row exponent $`\rho_J>0`$, meaning all grids of length $`N^{1+\rho_J}`$ contain fewer than $`N^{1-\rho_J}`$ of its labels. For any fixed $`\delta>0`$ a list can be split after subarrays into a disjoint union of the following, after deleting at most $`\delta N`$ labels in each sufficiently large row for sufficiently large N.

* A list B covered by $`N^{o_N(1)}`$ grids of lengths at most $`N^{1+o_N(1)}`$, with a unique assignment of each label to one grid.
* An ordinary list O.

Maximize the limiting proportion in B, using §1, and apply [the greedy argument](../near-linear-pairs/aggregation.md#2-separating-grid-pieces-from-other-labels) to the complement. A failure for every exponent within infinitely many rows gives rowwise subpower covers of more than $`\delta N`$ additional labels by taking the exponent slowly to zero separately in those rows. This contradicts maximality.

If B is separated in measure, the omission of translate partners from the same reference works as well. For each $`\alpha>0`$ at most $`\alpha N`$ labels of B have assigned steps a with $`H(a,b)\le N^{\rho_J}`$ for any given b, for some row exponent uniformly in b. Otherwise use §1 to contradict separation. The cited spacing argument with exponent $`\rho_J/20`$ thus omits at most $`\alpha N|U|+o_N(N^2)`$ pairs with an arbitrary partner U. For each assigned step a the remaining partners have translate exclusion at that exponent. This means every translate of $`a[-N^{1+\rho_J/20},N^{1+\rho_J/20}]`$ has fewer than $`N^{1-\rho_J/20}`$ such partners. All uses of the subpower number of steps and the spacing bound occur in individual rows.

For any selected $`S\subseteq P`$ separated in measure, the B portion is negligible. Indeed if its upper limiting size divided by N were positive, use [the common differences in the long directions](../near-linear-pairs/aggregation.md#4-observed-labels-and-the-ordinary-positions) within each row of a violating subarray. Classify the sides by their limiting logarithmic exponents within the row. There is at least one positive exponent, and all short sides together cost $`N^{o_N(1)}`$. The same fiber argument for the heavy pieces and their common difference set therefore places a positive fraction on grids with mutually rowwise subpower step ratios. Their pairs contradict separation in measure. In particular the selection S of §3 becomes ordinary on deleting at most $`2\delta N`$ labels.

## 5. Ordinary labels aligned with one step

Fix finitely many steps $`G_i`$ separated at a row exponent. Apply [Single-grid, Classes §§2–3](../single-grid/classes.md#2-ordinary-labels-and-translated-pieces) to an ordinary list O. All the conclusions there hold in the present limits, with subpowers taken separately in each row and with row exponents in the finite-tolerance bounds. We specify the assertions used below.

After deleting at most $`\delta N`$ labels we have $`O=T_0\sqcup\bigsqcup_i T_i`$ on the remaining list, where for $`i>0`$, $`T_i`$ lies in a union of $`N^{o_N(1)}`$ translates of $`G_i[-N^{1+o_N(1)},N^{1+o_N(1)}]`$. We call this alignment at $`G_i`$. The complementary list in O has translate exclusion at $`G_i`$ with some row exponent. As in §4 use maximal aligned mass and the greedy argument in the residue, allowing deletion $`\delta N`$ divided by the number of steps at each step. Translates from other steps already have the exclusion for a sufficiently small row exponent by the spacing bound.

For each i we may use $`T_i`$ itself or the union of the aligned pieces of a fixed finite number of ordinary lists. Take parts of positive limiting proportion at $`G=G_i`$ on the planes

```math
C_u(B)=\{v\in\mathbb Z:\ v=(p u+rG)/d,\quad
1\le d\le B,\quad |p|\le B,\quad |r|\le NB,\quad
d,p,r\in\mathbb Z\},
```

with $`B=N^{o_N(1)}`$. Each part is maximal in the current remainder. Use an actual label u of the remainder as its first step. All labels of the part are represented with $`p\ne0`$.

Indeed the labels with $`p=0`$ are negligible by ordinary grid exclusion even within a row. Changing center to any of the other labels of the plane preserves rowwise subpower bounds by substitution. Use §1 successively. For each fixed truncation after l parts, call them $`W_j`$ at $`u_j`$, with successive remainders $`R_j`$ and maximal further proportions $`\beta_j`$, for $`j\le l`$. Then for every $`\alpha>0`$ there is a row exponent $`\sigma_J>0`$ with

```math
\begin{aligned}
  |R_j\cap C_{u_j}(N^{\sigma_J})|&\le\alpha N \qquad(j\le l),\\
  \sup_u|R_l\cap C_u(N^{\sigma_J})|&\le(\beta_l+\alpha)N
\end{aligned} \tag{3}
```

eventually in sufficiently large rows, and $`\beta_l\to0`$ as l increases or reaches the final part. This is maximality followed by §1. For a given $`u_j`$, any ordinary part outside this alignment meets its rowwise subpower plane in a negligible set by translate exclusion.

With $`g=(u_j,G)`$, $`A=u_j/g`$, $`B'=G/g`$ and side lengths $`I=N^{o_N(1)}`$, $`J_2=N^{1+o_N(1)}`$ enlarged to contain the row representations, we obtain the [planar data](../rational-planes/README.md#1-planar-data) with

```math
H=\max(AI,B'J_2)/N\ge N^{\rho_J}
```

for some row exponent. Indeed the lower bound follows exactly as in [Single-grid, Classes §3](../single-grid/classes.md#3-the-planes-over-a-given-step) with ordinary grid exclusion in each row. The opposite polynomial bound follows from the polynomial heights of $`u_j,G`$. The first coordinate is nonzero on the extracted part. A class at G is on the long axis, with individual rowwise subpower denominators.
