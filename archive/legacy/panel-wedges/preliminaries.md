# Marked extensions and elementary bounds

[Main theorem](README.md) · [Selecting the multipliers](multipliers.md)

In the proof $`s`$ is a fixed positive integer with $`\tau_s>0`$ and we suppose

```math
\tau_R\le C R^{3-\delta},\qquad 0<\delta<1
```

for all positive integer radii. Write $`\epsilon=\delta/20`$. We can and do assume the large-pair condition

```math
\#\{(x,y)\in V_N^2:\max(x,y)/\gcd(x,y)\le JN\}=o_J(N^2)
  \qquad(J>0\text{ fixed}).
```

Indeed use [the pruning argument](../panel-completion/README.md#1-the-theorem). The probability at each fixed radius of seeing any deleted winner tends to zero. On its complement the recorded counts and ranks are unchanged since a discarded hit would be covered at its center by a surviving winner of smaller speed. So all the original limiting laws on the integer radii persist.

## 1. Records

We work first at any fixed finite collection of radii and primes and may use time uniform on a long integer period divisible by all the fixed integers needed. Write $`X_R`$ also for finite elected counts. For each center in the window record its **representatives**, the raw speed-numerator pairs $`(v,n)`$ giving that center with $`|N(vt-n)|\le R`$. Their expected total count is at most $`2R`$. Thus it is tight, even if many representatives at one center are possible. Always use real lifts near $`t`$ and count integer translates consistently. At each fixed radius, for large enough $`N`$, each speed hits at most once.

Use joint limiting laws. Record all comparisons needed on each finite list of hits. In particular we can record the ranks on all subsets of ordinary centers, using their elected representatives, the comparisons of valuations of all representatives, normalized units and fixed numerator residues. We also record the membership of representatives in prescribed finite lists of valuation levels, even when those levels vary with $`N`$. We may include any other fixed countable family of bounded marks on finite tuples of observations by further diagonal extraction, including truth values of deterministic tests. Only the count and rank law on the integer radii is fixed in advance. We never require convergence of the finite fourth moments.

All representatives of one center give identical divisor events in the limit. For a sampled $`D`$ dividing a representative's speed, if any other representative has speed not divisible by $`D`$, some prime of $`D`$ divides the first numerator. The expected number of such first hits is $`o(1)`$ uniformly in $`D`$ by raw counting. This proves the assertion by integrating over $`D`$ and using tightness. It also shows that when a center is retained by a draw, normally its entire representative list is visible.

To use circuit tests at finite size, take $`d(S)>(a^3+a^4)/2`$ at four distinct centers, with the representative chosen in the test. This converges to the circuit indicator by [the rank theorem](../divisibility-panels/rank.md#2-the-rank-and-its-moments) and the absence of triangles. Similarly test any required ranks by rounding the marks to the nearest allowed values. At bounded count cutoffs, with probability tending to one these tests give a triangle-free simple matroid, every rank-$`j`$ closure has size at most $`[j]_{1/a}`$ as in the rank theorem, and all representative choices agree. Any fixed-radius subwindow taken at the same time, with a subset of representatives, inherits the ranks. The same is true when testing a finite list of available representatives at a common affine image of the centers, if the labels in the tests are unchanged.

## 2. An independent extension with congruence conditions

Fix a positive squarefree integer $`m`$. For each $`p\mid m`$ take a deterministic nonnegative threshold $`e_p`$, which may depend on $`N`$, and a digit $`j_p\bmod p`$. Consider the condition on a raw occurrence

```math
p^{e_p}\mid v,\qquad n+j_p v/p^{e_p}\equiv0\pmod p\qquad (p\mid m). \tag{1}
```

Take a tuple of distinct base centers at radius $`R`$, of a prescribed rank $`b`$. Allow a bounded nonnegative weight $`F`$ read from the base centers and their representative lists. Specifically, it can use the labels and their comparisons, fixed numerator residues, comparisons of center equalities, and ranks. In the limiting law, the expected weighted sum over base tuples of the number of new centers independent over the tuple, with at least one representative satisfying (1), is at most

```math
\frac{2R}{(1-a)m}\, \mathbb E\sum F. \tag{2}
```

In particular the thresholds and digits may be read from the base tuple when they range over finitely many deterministic choices. Just partition the test by the choices. Here the weight $`F`$ includes the rank requirement. Expectations can also be obtained by bounding finite sums with output caps and then increasing the caps.

Here is the proof. Sample $`D`$ and test on tuples retained by $`D`$. In the limiting law, given the observations, the probability of retaining the whole tuple and missing an independent extension is $`a^b(1-a)`$. This follows first for finite subsets by subtraction of intersection probabilities and then in the limit by §1. Use representative lists in the inside test restricted to speeds divisible by $`D`$. This retains the complete lists on retained centers with probability tending to one. The inside record is invariant under shifts of time by $`Lh/D`$, where $`L`$ is a fixed multiple of $`m`$ and of all tested residue moduli, since these shifts preserve errors, ordering of labels, center equalities and residues on that record.

For the outside count use all labels not divisible by $`D`$ that pass the speed conditions of (1), re-electing among them. Put $`Q=\prod_{p\mid m}p^{e_p}`$ and choose $`b_0`$ by

```math
b_0\equiv j_p Q/p^{e_p}\pmod p
  \qquad(p\mid m).
```

Count distinct centers after mapping to the test time

```math
(t+b_0/Q)/m
```

at radius $`R/m`$. This counts exactly the required outside centers. Indeed the numerator there must be $`(n+b_0 v/Q)/m`$, and the change of centers is injective. Shifts of $`t`$ by $`Lh/D`$ project this new count onto the average over the subgroup of order $`D`$, since $`D`$ is eventually coprime to $`L`$. By [the projection theorem](../projection-cuts/README.md#1-the-projection-theorem) this average differs in $`L^2`$ by $`o(1)`$ from a mean at most $`2R/m`$. All its relative denominators use a prime of $`D`$.

For precision truncate the sum of inside weights at a fixed bound. Its product with the outside count is bounded in expectation by $`2R/m`$ times its mean plus $`o(1)`$. The truncated inside weight converges in law, by the same finite retention test, on recording its bounded tuple predicates in §1. For the lower bound restrict the original record to bounded elected and raw counts and use only missed independent extensions. Increase the inside truncation first so that it never cuts on these restricted records. On removing all bounds by monotone convergence, the right side is at most $`(2R/m)a^b\mathbb E\sum F`$ and the left side bounds the desired sum times $`a^b(1-a)`$. This proves (2). There is no need for the transformed count to have a limiting joint rank law with the original record.

## 3. Pair and triple displacements

For two raw representatives at different centers put

```math
D_{ij}=(v_i n_j-v_j n_i)/\gcd(v_i,v_j).
```

This is nonzero. The letter $`D`$ without subscripts continues to denote a sampled divisor. We use two estimates.

* For raw ordered pairs, the expected number with $`h\mid D_{12}`$ is at most $`4R^2/h`$. At fixed speeds the displacements in time are multiples of $`1/\operatorname{lcm}(v_1,v_2)`$ with multiplicity $`\gcd(v_1,v_2)`$. Retain multiples of $`h`$ of the spacing, omit zero and use the decreasing overlap length on each side, as in [the pair calculation](../ratio-root/unequal.md#2-pair-and-variance-bounds).
* On any fixed finite set of primes, in the large-pair limit the count measure of the residues of $`D_{12}`$ on all raw pairs is bounded above by $`4R^2`$ times the Haar integer law. Indeed in each fixed modulus and residue the same spacing sum is bounded by the integral with its density plus an error $`O(R/(N H_{12}))`$, where $`H_{12}=\max(v_1,v_2)/\gcd(v_1,v_2)`$. Restrict first to $`H_{12}>JN`$ and handle the remaining pairs by the first bound at $`h=1`$. Send $`J`$ to infinity.

Take a finite list of deterministic levels at a prime $`p`$. The limiting expected number of ordered triples of different elected centers at radius $`s`$ with a particular minimum level among the three in this list and with all three displacements divisible by $`p`$, **summed over the list**, is $`O_{s,a}(1/p^2)`$. To see this, arrange that the first label attains the minimum $`e`$. Its pair with the second label has the displacement divisibility at cost $`O_s(1/p)`$ in expectation. This first occurrence specifies a unique digit $`j`$ with $`n_1+jv_1/p^e\equiv0\bmod p`$. The third occurrence must satisfy (1) at this threshold and digit, by its displacement with the first. Use (2) and the absence of triangles. A finite number of orderings suffices. Only one threshold and digit were used per base pair.
