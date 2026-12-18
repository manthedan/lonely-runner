# Replacing the progression parts

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#2-simplifying-an-almost-cover). The key issue is to retain at least one label on any rational line that has a hit with conditional probability one. Several labels on that line may together have this property.

## 1. Lines that must hit

Pass to a joint limit as in [Theorem 1](README.md#1-observations). In each factor use colors that include the full selection indicator $`f_N(j,k)`$, set to zero outside the allowed window and on all nonpositive speeds. Include the extra horizontal tests specified below in the same extraction. Write $`\mathcal Z`$ for the resulting structured and ordinary data. Also observe the raw count on $`W`$ with interval $`[-1,1]`$.

In any factor there are almost surely only finitely many nonzero integral columns giving candidate hits. Indeed their physical positions are bounded, including the scaled vertical coordinate, and each limiting lattice is discrete. The index box is readable from the horizontal position, since $`B`$ with columns multiplied by the $`L_l`$ and its inverse have bounded norms and can be taken convergent. The layer is unchanged. We may impose box and vertical bounds by closed windows since boundary hits have probability zero by [the ordinary point intensities](../progressions/incidence.md#1-conditional-counts). Pure vertical nonzero vectors escape. These descriptions of candidates pass to the limit by local charts and compact exhaustion. In particular the original almost-cover assumption gives coverage with probability one in the limiting law.

Group the candidates on each rational line. Conditional on $`\mathcal Z`$ and the outside count, the line events of a selected hit are independent by Theorem 1. On outside avoidance the product of the conditional line miss probabilities is zero. Since there are only finitely many lines, at least one of them must have conditional hit probability one. This applies also when some parts will be left unchanged. Such a part still supplies a hit almost surely whenever it contains such a line.

## 2. Grouping the indices

Within a part take each layer separately when testing the structure of a function, but group proportional indices across layers as follows. We can discard every index with any $`j_l=0`$ at a total cost of $`o(N)`$ since all $`L_l`$ grow. Ignore zero-probability boundary cases in the limit. We use symmetric boxes and extend the binary selection by zero, keeping track of any disallowed layers.

First consider $`d\ge2`$ or $`k\ne0`$. Write the combined vector $`(j,k)`$ uniquely as $`m u`$ for a signed nonzero integer $`m`$ and a primitive integral $`u=(j_0,k_0)`$ with $`(j_0)_1>0`$. Put

```math
I(u)=\{m\in\mathbb Z\setminus\{0\}:m u\text{ belongs to the box}\}.
```

This set is finite and symmetric. For fixed $`D`$ consider only roots $`u`$ with $`I(u)\subseteq[-D,D]`$. The unconsidered indices have limiting upper density $`O_C(1/D)`$, with constants allowed to depend on the dimensions and box regularity. Indeed if $`k_0\ne0`$ then $`|m|\le C`$. Otherwise $`d\ge2`$, and the number of possible roots with $`\max\{|l|:l\in I(u)\}\ge m`$ is $`O_C(N/m^d)`$ for $`m\ge1`$, by counting the nonzero horizontal coordinates.
 Sum this bound for $`m>D`$ and add $`D`$ times the bound at $`D+1`$, allowing both signs.

We spell out three approximation facts for this grouping. They concern $`L^2`$ with mass $`1/N`$ per horizontal index.

* On any fixed layer the condition that $`u`$ is primitive is structured. For nonzero $`k_0`$ it uses only congruences at primes dividing all its entries. When $`k_0=0`$, test primitivity up to a fixed prime cutoff. The error in density tends to zero by summing $`O_C(p^{-d})`$ over the remaining primes, again excluding zero horizontal coordinates.
* For each fixed $`D`$, any specified $`I(u)\subseteq[-D,D]`$ is tested by box restrictions, using also $`D+1`$ to exclude longer strings. Positivity of the speed at a fixed multiple uses a half-space. These tests are structured as well. For the half-space partition the scaled index box into cubes of side $`\delta`$. Cubes meeting its boundary have total volume $`O_C(\delta)`$ uniformly in the hyperplane, by using a largest component of its normal. At fixed mesh the same estimate holds in the upper limit for normalized counting. A constant test poses no difficulty.
* Structures at roots pull back to each fixed multiple by imposing the original divisibility congruences and making a fixed rational linear substitution in each nilmanifold test. This is permitted by [the horizontal approximation rules](../colored-factors/one.md#1-splitting-a-horizontal-test). Errors in index counts under this injective correspondence do not increase.

In particular, for fixed $`D`$ these groupings are also readable at candidate positions in the limiting ordinary law, with arbitrarily small error. One checks all possible signed divisors with absolute value at most $`D`$ and the primitivity, box and sign tests. For primitivity use a finite prime cutoff first. Indeed a set of $`o(N)`$ labels produces a hit with probability $`o(1)`$, by the elementary first moment. The same estimate with small fixed errors justifies the cutoff approximations.

## 3. Conditional patterns

Fix $`I=I(u)`$ and a root layer $`k_0`$. Use each pattern

```math
f_{N,\omega}(u)
  =1_{\{(f_N(m u))_{m\in I}=\omega\}},
  \qquad \omega\in\{0,1\}^{I}.
```

Define these horizontal functions on the whole root box, even at points not passing the grouping tests. Use [the horizontal decomposition](../colored-factors/one.md#1-splitting-a-horizontal-test)

```math
f_{N,\omega}=g_{N,\omega}+r_{N,\omega},
  \qquad 0\le g_{N,\omega}\le1,
```

with the $`g`$ structured and the $`r`$ asymptotically orthogonal to every sequence of bounded complexity there. Include the approximations to all these $`g`$ in $`\mathcal Z`$, using a diagonal extraction. All the fixed choices just made form a countable family.

There are two uses of $`g`$.

1. In the limiting **index measure**, obtained by sampling the root box with mass $`1/N`$ per index, the limits $`g_\omega`$ are conditional pattern probabilities given the structured data at that index. For this claim it suffices to retain all the $`g`$ and the grouping and admissibility tests. Against finite products of these bounded tests the residual has vanishing integral, by approximation in $`L^2`$ and closure under finite products. Pass to joint limits by compactness of their ranges, include the actual patterns, and use density of continuous functions. Thus the $`g_\omega`$ are nonnegative and sum to one almost everywhere. A pattern with $`g_\omega>0`$ obeys the deterministic zeros on disallowed layers and nonpositive speeds.
2. At a **candidate** with original horizontal and layer vector $`mu`$, use the rational column obtained by dividing the extended column by $`m`$. Its horizontal and layer inputs are integral. There the same functions $`g_\omega`$ give the conditional pattern probabilities given $`\mathcal Z`$ and the outside count. Indeed the residual of each pattern has conditional mean zero at that rational column by [the residual formulation](../colored-factors/merge.md#5-conclusion) followed by [Theorem 1](README.md#1-observations). This holds simultaneously at all fixed rational columns in compact charts and hence for the ordinary-measurable choices just described. Nonzero integral multiples give the same original root inputs at this reading. The condition that a given extended multiple actually belongs to the lattice is available in the ordinary data.

Here and below the evaluations of $`g_\omega`$ use the corresponding horizontal approximations before passage to the limit. There is no ambiguity from choosing versions on null sets. For a set of $`b`$ roots, the chance of any candidate with its horizontal vector $`m u`$ from those roots is at most $`2b/N`$ for each $`m`$, simply by summing the individual probabilities. This provides absolute continuity with respect to the limiting index measure for bounded sets of multipliers. The same bound controls first moments of approximation errors. The candidate and index uses can therefore share any tests obtained as $`L^1`$ limits of bounded continuous functions of the structured data.

## 4. Choosing the new lists

At a root choose the first $`\omega`$ in increasing order of the number of ones, with ties broken in a fixed order, for which $`g_\omega>0`$. If the index measure of the root class is zero, omit the class. By the first use in §3 this choice costs in aggregate no more than the original count of selected indices. Indeed the number of ones is at most its conditional average under the probabilities $`g_\omega`$. Integrate over the class in the index measure and sum. By the second use, on every line with conditional hit probability one the choice supplies a hit. To verify this statement, all its candidate horizontal vectors are multiples of the same root. The ordinary data specify which positions of $`I`$ are candidates on that line. Every pattern with positive conditional probability must have a one at some such position. The choice therefore works simultaneously even if the same horizontal root occurs on several lines.

Here are explicit limiting details for these choices. For each fixed root class replace $`g_\omega>0`$ by $`g_{N,\omega}>\xi`$ with $`\xi>0`$ at a continuity point of all limiting coordinate distributions. Use the empty pattern if the list fails, and suppress any disallowed choices. These selections are structured since continuous approximations to the threshold at such a point have arbitrarily small limiting $`L^2`$ error. One can use polynomial approximation on $`[0,1]`$ and products of the original bounded-complexity approximants. The resulting finite selections converge to the corresponding choices at threshold $`\xi`$ under the index measure and the candidate readings. Let $`\xi`$ decrease through continuity points to zero. The limiting choices stabilize almost surely because the pattern set is finite. Diagonalize slowly on $`N`$ to implement the strict positive test, with the same joint limiting evaluations. The resulting selections are still structured. Indeed the squared distance to the selection at any fixed continuity threshold tends to the limiting disagreement probability with that threshold, which can be made arbitrarily small.

For each fixed cutoff $`D`$ the pullbacks in §2 give structured selections in the original index boxes. The total density outside the first $`D`$ cutoff is $`O_C(1/D)`$, for the new selections as well as the old. Use the choices for all classes, increasing the implemented cutoff sufficiently slowly. The result remains structured by approximation with fixed cutoffs. Its limiting size in each part divided by $`N`$ is no larger than the original limiting size there. If necessary remove $`o(N)`$ selected indices in a part to respect the exact size bound. This does not affect structure or the limiting coverage. The union with $`W`$ uses at most the sum of the sizes, whether or not a replacement shares some labels with another part.

For each fixed $`D`$ the probability of a candidate from outside the cutoff has upper limit $`O_C(1/D)`$ by the same count. Hence in the limit almost surely all candidates have roots in some finite cutoff. The preceding argument on each line and §1 show that the replacements still give an almost cover. In a part with nonzero pairwise nonproportional allowed layers, each root has at most one eligible position. At that position the minimal choice has a one only if it was already present with conditional probability one. By the index calculation the number of new ones on previously unselected indices is $`o(N)`$. Delete these as well. This proves the sublist conclusion. Applying it to one part at a time proves the assertion on selections from which a positive fraction cannot be removed.

## 5. A fixed tolerance on a homogeneous linear grid

Suppose a part being replaced includes $`d=1,\ k=0`$. Here $`|j|\le C N`$. For a fixed integer $`T`$ disregard the event of a candidate with $`\gcd(j,n)>T`$, where $`n`$ is its original vertical integer. This event depends on ordinary data up to approximations of arbitrarily small probability. Indeed for $`m\mid j`$ the chance of a candidate with $`m\mid n`$ is $`2/(Nm)`$ by integrating over a period divisible by $`m`$, or just using that its speed is a multiple of $`m`$. Thus the sum of these costs over $`m>T`$ and all candidate indices is bounded by

```math
4 C\sum_{m>T}m^{-2}=O_C(1/T).
```

Truncating the same sum farther out justifies measurability in the limiting law. Off the disregarded event, all indices on a line are signed multiples by integers of size at most $`T`$ of the horizontal index of its primitive generator.

Use roots $`u>0`$ with no prime divisor at most $`T`$. Write $`j=m u`$ uniquely where $`m`$ is signed with all prime factors at most $`T`$. Now $`I(u)`$ comprises these signed multipliers in the box. All candidate indices on any one line have the same root off the disregarded event. Root tests use fixed congruences. The upper density of indices in families with some $`|m|>D`$ is at most

```math
2 C\sum_{\substack{a\ge1\\p\mid a\ \Rightarrow\ p\le T}}
\min(1/D,1/a),
```

since $`u\le CN/D`$ there. This tends to zero for fixed $`T`$, by the convergent product over the finitely many primes up to $`T`$. The exact multiplier set for $`|m|\le D`$ with no larger multiplier is checked by the same box tests, using the next permitted multiplier above $`D`$.

Apply §§3–4 on these families. The only loss in coverage is the probability of the disregarded events. Choose $`T`$ sufficiently large for the desired $`\epsilon`$, summing over the fixed number of factors. This proves the fixed-tolerance statement. The argument does not give complexity bounds independent of $`T`$ on these linear grids.

For the alternative assertion preserving almost coverage, take $`T`$ sufficiently large that the following extra indices cost at most $`\epsilon N`$ in total, summing over the homogeneous linear layers being replaced. In each include every $`j`$ with positive speed and $`1\le |j|\le C N/T`$. This is a structured interval test. A candidate in the disregarded event, after orienting its sign for positive speed, has $`m=\gcd(j,n)>T`$. It gives a hit at $`(j/m,n/m)`$ in the extra list, since $`|j|\le C N`$ and the scaled vertical coordinate is divided by $`m`$. This also holds in the limiting law. One can first treat finitely many $`m`$, for which it follows at fixed ordinary levels, then exhaust using the summable bound above. Hence every disregarded event is covered, and the previous argument already gives almost coverage on the complement. This proves the alternative with the original radius $`1/N`$.
