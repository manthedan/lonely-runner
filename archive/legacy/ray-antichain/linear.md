# Patterns on the homogeneous one-dimensional grid

[Main results and proof index](README.md)

## 1. A coupling criterion

Use [the linear setting](README.md#3-a-homogeneous-grid). Repeat the [index construction](patterns.md#1-the-index-measure), retaining the cylinder decompositions, the fixed integrality tests and their joint limit. Here we make no injectivity claim for pairs $`(j,r)`$, no use of (1), and no assertion of finiteness of $`Y`$. The conditional cylinder identity is unchanged. Write the limiting index point as $`(s,Y)`$ where $`s`$ lists the bounded variables generating $`\mathcal S`$. Use a compact metrizable product of closed bounded coordinate ranges and $`\{0,1\}^{\mathcal R}`$ as the state space $`X`$. Write the limiting measure as

```math
\mu(ds,dY)=\lambda(ds)\nu_s(dY).
```

Thus for every cylinder $`D`$ its structured limit $`g_D`$ equals $`\nu_s(D)`$ almost everywhere.

Let $`A,B\subset\mathcal R`$ be disjoint finite sets with $`|B|>|A|`$. Consider the closed relation on $`X\times X`$ given by

```math
s=s', \qquad B\subseteq Y,\quad A\subseteq Y',\quad
Y'\subseteq (Y\setminus B)\cup A. \tag{1}
```

Suppose there is a nonzero finite positive measure $`\pi`$ carried by this relation with **both** marginals at most $`\mu`$. We will show that we can simultaneously remove the $`B`$ labels and insert the $`A`$ labels at $`\gg N`$ indices, saving $`\gg N`$ labels in total and preserving almost coverage. In the case $`A=\varnothing`$ this uses only deletions.

Disintegrate $`\pi`$ over the common $`s`$, relative to $`\lambda`$, with fiber measures $`\pi_s`$ of mass at most one. The first and second marginals of $`\pi_s`$ are dominated by $`\nu_s`$ for almost every $`s`$, by using the countable cylinder algebra. Write the first marginal as $`\beta(s,Y)\nu_s(dY)`$ with $`0\le\beta\le1`$ measurable.

For any set $`E\subseteq\mathcal R`$ with $`\nu_s\{Y':Y'\cap E\ne\varnothing\}=1`$, it follows that

```math
\nu_s\{Y:\beta(s,Y)>0,\ ((Y\setminus B)\cup A)\cap E=\varnothing\}=0. \tag{2}
```

Indeed the second marginal gives full mass to patterns meeting $`E`$, and (1) transfers the intersection to the modified first pattern. This holds for **every** such $`E`$ once $`s`$ satisfies the measure domination and support conditions.

Choose $`\eta>0`$ with $`\mu(\beta>\eta)>0`$ and $`\mu(\beta=\eta)=0`$. On this event $`B\subseteq Y`$ and the speeds at ratios in $`A`$ satisfy the integrality tests almost surely. The latter follows by (1) and the domination of the second marginal since those tests depend only on $`s`$.

At finite $`N`$ propose an operation at every $`j`$ with $`B\subseteq Y_N(j)`$, integral $`r v_j`$ for $`r\in A`$, and a test approximating $`\beta>\eta`$. Use continuous functions of finitely many index variables, including pattern bits, approximating $`\beta`$ in $`L^1(d\mu)`$ with thresholds tending to $`\eta`$ that avoid atoms of the approximants. Their threshold tests tend in measure to $`1_{\{\beta>\eta\}}`$. Use the approximants sufficiently slowly along the subsequence. As in [the finite threshold argument](patterns.md#3-a-replacement), the limiting proposal density divided by $`N`$ is $`\mu(\beta>\eta)`$ and the tests pass to the same limit at each fixed-ratio candidate reading. In particular the expected number of readings from any $`b`$ indices for one fixed ratio is at most $`2b/N`$. This transfers the vanishing approximation errors.

## 2. Avoiding conflicting operations

We cannot simply perform all proposals. Set $`F=A\cup B`$, let $`D`$ be a common denominator of $`F`$ and fix an integer $`K>CD\max F`$. Every affected speed has the form $`(g/D)x`$, where $`g=g_N`$ and

```math
x=Drj\in[1,KN],\qquad r\in F.
```

Each integer $`x`$ arises at no more than $`|F|`$ proposals. Let

```math
H_N=\{x\in\mathbb Z:1\le x\le KN,\ (g/D)x\in V\}.
```

Build a graph on the proposals by two rules.

1. Join proposals sharing any affected coordinate $`x`$.
2. For each integer $`1\le u\le KN`$, list the smallest $`|B|+1`$ members of $`H_N`$ divisible by $`u`$, or all if there are fewer. Join every two proposals that would both remove a member of this list.

There are $`O_{C,F,D,K}(N)`$ edges by the bounded number of proposals per coordinate. Hence there is an independent set of $`\gg N`$ vertices, for example by sampling at a small fixed probability and removing a vertex per surviving edge. Perform the operations at these vertices. Rule 1 ensures a net saving of at least $`|B|-|A|`$ per operation.

For fixed time $`t`$, write a hitting column in this grid as $`(x,n)`$ with

```math
x\in H_N,\qquad |(g/D)xt-n|\le1/N,
  \qquad n\in\mathbb Z.
```

On each rational line meeting the grid, the integer pairs with $`x>0`$ are positive integer multiples of some primitive pair $`(u,m)`$ with $`u>0`$. Thus the original hits on the line form an initial segment of the members of $`H_N`$ divisible by $`u`$, since the absolute error grows proportionally to $`x`$.

Suppose the line had hits in this grid and loses them all. It must have had at most $`|B|`$ such hits. Otherwise two distinct accepted operations would be needed to remove the first $`|B|+1`$, contrary to rule 2. The same rule shows that a **single** accepted operation removed all its original hits in this grid.

## 3. Preservation of almost coverage

Use [all the nearby labels and the outside count](patterns.md#2-all-labels-close-to-the-presentation), here with $`d=1`$, horizontal basis $`1/N`$ and no offsets. Include as additional horizontal bits the proposals, their acceptances and the membership in the modified list in each fixed window. We may pass to joint sublimits. All operations occur in one fixed rational window, and the outside list is unchanged.

Write $`\mathcal Z,\mathcal D`$ as in the cited argument. In particular $`\mathcal Z`$ contains the ordinary and structured data in this enlarged observation. On outside avoidance some line has conditional probability one of an original hit. The root readings at ratios $`r_0\in B`$ still have conditional pattern law $`\nu_s`$ given $`\mathcal Z,\mathcal D`$, where $`s`$ is the structured data at the root. Indeed the [conditional cylinder identities](patterns.md#3-a-replacement) are simultaneous and the structured values at the root are readable from $`\mathcal Z`$. The residual cancellation used there holds against every fixed complexity, so it survives adding structured approximations for the new bits. The exceptional $`s`$ for §1 have zero measure at the readings by the $`2b/N`$ bound and approximation. The acceptance bit itself need not be given by $`s`$.

The property of §2 concerning a line losing all its original grid hits passes to this law. In fact every relevant old or new hit of the grid uses horizontal input $`x/D`$ with $`0<x\le KN`$ and integral vertical input $`n`$. These columns lie in a bounded window of the lattice with fixed denominator $`D`$, with null boundaries. Its list is finite on limiting charts. Proportionality is exact on chart positions, and a possible operation at each hit is read by dividing the column by its ratio and testing the horizontal input and acceptance there. In comparing the operations on a line one needs only equality of the root indices, which there is equality of the corresponding root columns. Thus the property involves only the finite readings on each chart, with the usual exhaustion. Hits in any other fixed window outside this grid remain unchanged.

Suppose that a line of conditional hit probability one has no final hit. It has at least one original hit almost surely. All its original hits are removed by one operation at some index $`j`$. At a root reading of that operation, let $`E`$ be the set of eligible positive rational ratios on this line. As in [the replacement proof](patterns.md#3-a-replacement), eligibility is read from the ordinary data, including the scaled error and the integrality of the speed and vertical input. Every fixed eligible multiple occurs in some window. Thus $`\nu_s`$ gives full probability to meeting $`E`$.

Every accepted proposal satisfies $`\beta(s,Y)>\eta`$ in the limiting law. By (2), applied to the conditional reading with the given ordinary data, $`((Y\setminus B)\cup A)\cap E`$ is nonempty almost surely there. This implication is available before selecting the operation and holds simultaneously at the countably many readings. An eligible ratio in $`A`$ supplies a final hit by rule 1. An eligible ratio in $`Y\setminus B`$ supplies an old hit that this operation did not remove, also impossible. This proves preservation in every joint sublimit, hence almost coverage of the modified lists.

## 4. A common exceptional set

For completeness, if a closed relation $`R\subseteq X\times X`$ admits no nonzero measure with the two marginal bounds of §1, there is a $`\mu`$-null Borel set $`L`$ such that

```math
R\subseteq (L\times X)\cup(X\times L).
```

Partition $`X`$ into finitely many Borel cells of diameter at most $`1/m`$. Make two copies of the partition and join left and right cells whose product meets $`R`$. Give each cell capacity equal to its measure. The maximum mass of an edge weighting respecting the vertex capacities equals the minimum weight of a vertex cover. This is finite max-flow min-cut with source arcs to left vertices, sink arcs from right vertices, and internal arcs of capacity larger than $`\mu(X)`$.

The maxima tend to zero. Otherwise place each positive edge weight at a corresponding point of $`R`$ in the product of the cells, then take a weak sublimit of positive total mass. Uniform continuity for each continuous marginal test gives both marginal bounds in the limit, a contradiction. Take a subsequence with summable cover weights and let $`L`$ be the limsup of the unions of the covering cells from the two copies. It is null and contains at least one endpoint of every pair in $`R`$.

Under minimality by deletion, apply this observation to (1) with $`A=\varnothing`$ and singleton $`B`$. Under minimality in size use all finite disjoint $`A,B`$ with $`|B|>|A|`$. Sections 1–3 exclude nonzero measures in the respective cases. Take the union of the countably many exceptional sets. Outside it a proper inclusion is impossible in the first case. In the second, if $`|Y\setminus Y'|>|Y'\setminus Y|`$, the latter difference is finite. Set $`A=Y'\setminus Y`$ and take $`|A|+1`$ elements of the former difference for $`B`$. This would give a forbidden pair. Swapping the order proves equality.
