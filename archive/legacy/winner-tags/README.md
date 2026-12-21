# Additive tags on simultaneous returns

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Assign each speed a vector of arbitrary dimension over a fixed finite field. Suppose no one vector occurs on a positive proportion of the speeds. With probability tending to one there is no additive relation $`x+y=z`$ among the vectors of three simultaneous hits at different rational centers. The same conclusion holds for abelian groups of bounded exponent. There is no upper or lower height assumption on the speeds.

## 1. Result

For $`N\to\infty`$ let $`V_N`$ be a set of $`O(N)`$ distinct positive integers. At uniform $`t\bmod1`$ take every return

```math
(v,n),\qquad v\in V_N,\quad n\in\mathbb Z,
  \quad |vt-n|\le R/N,
```

where $`R>0`$ is fixed. The center of this hit is $`n/v`$ using one common lift of time. Different centers are automatically distinct modulo one for large $`N`$.

Let $`A_N`$ be finite abelian groups killed by a fixed positive integer $`M`$. For each of three roles $`i`$ take any sublist $`V_{N,i}\subset V_N`$ and tags $`a_i(v)\in A_N`$ on it. Assume

```math
\max_{x\in A_N}|\{v\in V_{N,i}:a_i(v)=x\}|=o(N) \quad (1\le i\le3). \tag{1}
```

Equivalently, there are $`o(N^2)`$ ordered equal-tag pairs in each role. A triangle is an ordered triple of returns at three different centers with $`v_i\in V_{N,i}`$ and

```math
a_1(v_1)+a_2(v_2)=a_3(v_3). \tag{2}
```

**Theorem 1.** The probability of any triangle tends to zero. In particular this holds after electing the least speed at each rational center in this or any larger list.

For a finite field of fixed characteristic one may take its entire additive vector space, even with both the field degree and the vector dimension varying. One can use any prescribed nonzero scalar in each position by absorbing it into that role's tags. The conclusion also applies to any bounded number of these equations, or to finitely many specified shifts on the right. [Examples](examples.md) exclude the congruence pattern of a proposed construction with separate grids and give counterexamples for groups of growing exponent. The theorem is a restriction on labeled returns. The single-grid question and the Lonely Runner conjecture remain open.

## 2. Reductions

It suffices to prove the case of a single assignment $`a(v)`$ on all three roles for vector spaces over one fixed prime field $`\mathbb F_\ell`$, counting only elected hits. We give the reductions here.

**Size and roles.** We can take $`|V_N|\le N`$ by replacing the parameter by $`C N`$ and the fixed radius by $`C R`$ for a suitable positive integer $`C`$. At large $`N`$ each label has at most one hit. To reduce to a single assignment, independently color the labels with three colors of equal probability, retaining a label of color $`i`$ only when it belongs to role $`i`$. Give it tag $`a_i(v)`$. Each tag occurs on $`o(N)`$ labels by (1). If a triangle is possible, select one before coloring. The probability that its colors agree with its roles is $`1/27`$. Thus a counterexample gives deterministic colored sublists violating the single-assignment conclusion for raw hits.

**Raw hits.** The expected number is at most $`2R`$. If an event of triangles for one assignment had probability bounded below, we could require at most $`B`$ hits for fixed large $`B`$, retaining a positive lower bound. At each such time select one triangle and independently sample the list of speeds at rate $`1/2`$. Every smaller competitor at any one of the three chosen centers is itself a hit, since the phase error at that center scales with speed. None of those smaller competitors can be one of the other chosen labels since a label hits at most once. With probability at least $`2^{-B}`$ we retain the three labels and omit every other active speed. The selected triangle then wins in the sampled list. Averaging supplies deterministic lists with a positive probability of elected triangles.

**Groups.** After proving the raw result with three roles over every fixed prime field, use induction on $`M`$ for the raw result with three roles in general. The case $`M=1`$ follows by (1) and first moments. For $`M>1`$ choose a prime $`\ell\mid M`$ and project to $`A_N/\ell A_N`$, a vector space over $`\mathbb F_\ell`$. In each role order the quotient fibers by decreasing size. On a subsequence take limits of their sizes divided by $`N`$ at every fixed index, padding by zeros. The limiting sizes are summable. Take $`J_N\to\infty`$ slowly enough that the total normalized size through $`J_N`$ converges to the sum of the limiting sizes in every role.

Triangles using only indices above $`J_N`$ have probability tending to zero by the prime-field result on the quotient, since every such fiber has size at most $`N/J_N`$. Among the remaining triangles, the probability of using any index between $`J+1`$ and $`J_N`$ tends to zero as $`J\to\infty`$ after the upper limit in $`N`$, by the first moment. For a fixed index through $`J`$ in one role, if a second role uses an index above $`J_N`$ then at each third label the quotient equation allows just one quotient value for that second role. There are at most $`N^2/J_N`$ such pairs. Their total probability is $`O_R(1/J_N)`$ by the [distinct-center estimate](../ratio-root/unequal.md#2-pair-and-variance-bounds) of $`4R^2/N^2`$ per pair.

It remains to consider fixed triples of fibers through $`J`$ whose quotient values satisfy (2). Choose lifts of the first two values and take their sum for the third. Subtract the lifts from the tags in the corresponding roles. These new assignments still obey (1) and satisfy (2) on exactly the same triples of these lists. They lie in $`\ell A_N`$, killed by $`M/\ell`$. Apply induction on these finitely many choices, then let $`J\to\infty`$. This argument works after further extraction from every subsequence.

## 3. Proof for the prime field

Use the single assignment, with $`|V_N|\le N`$. At every rational center elect the smallest speed before testing for hits. Call the ordered elected triples with $`a(v_1)+a(v_2)=a(v_3)`$ triangles, still requiring distinct centers.

* [Pairs of bounded height](slow.md) shows that if all three pair heights are $`O(N)`$, the probability of a triangle tends to zero.
* [Divisibility and lifting](lift.md) excludes a bounded common factor of the displacements. This deals also with triangles combining small and large pair heights.
* [Sampling in broad windows](sample.md) proves the quadratic scaling of the expected limiting triangle count and contradicts a positive coefficient by the additive sampling theorem of [Panel Fourier](../panel-fourier/fourier.md#1-a-sampling-theorem).

## 4. Checks

Run [the exact checker](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The tests count 2,094 ordered-by-speed triples for the signed displacement identity and the thinning comparison, including 696 with earlier competitors and 42,496 successful sublists. They check 89 linear maps, 7,022 collisions of distinct list positions and 8,921 additive identities. Numerator sampling covers 1,015 gcd tests, 1,687 windows and 686 conditional divisibility tests. The lifts have 144,425 branches, including 72,553 passing the coprimality test, and 369 inverse counts. The growing-exponent example checks 2,862 label pairs, 162 pairs of opposite parity and 100 explicit winning triples. These finite tests are separate from the asymptotic proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
