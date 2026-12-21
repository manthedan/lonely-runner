# Exact mixed moments from the centered comparison

[Theorems](README.md) · [Three bands](bands.md) · [Covering](cover.md)

## 1. A full layer and a selection

Let $`A_1,A_2`$ be sparse lists, each in a single band of the form (3) of [Three bands](bands.md#1-the-raw-estimate), permitting positive rational $`u_i`$. Let $`F`$ be a full bounded horizontal box on one fixed layer of a [progression presentation](../mixed-subcover/setup.md#1-lists-and-presentations) of horizontal dimension at least two. Take all the speeds in $`F`$ positive, distinct and in a third band for the same $`M`$. Use the ordinary presentation hypotheses there with polynomial bounds on fixed enlargements, and a box with null boundary. The three lists have $`O(N)`$ labels each. The box has $`O(N)`$ possible pair sums of its labels, since the horizontal indices lie in a bounded-rank box of volume $`O(N)`$.

Use raw counts in bounded scaled error intervals $`I,J,L`$. Write $`Y_{I,J}`$ for the count of ordered pairs from $`A_1,A_2`$ at different centers, and $`T_L`$ for the count on any selection $`A_3\subset F`$. Take their joint limiting law and pass to subsequences on which $`\mu_i=\lim |A_i|/N`$ exist. We show in this law

```math
\mathbb E[Y_{I,J}T_L]=c |I|\,|J|\,|L|,
  \qquad c=\mu_1\mu_2\mu_3. \tag{6}
```

No convergence of uncapped mixed third moments from the finite lists is claimed.

First use centered intervals. In each of the three lists the probability of any repeated center in a fixed enclosing window tends to zero by [Three bands §2](bands.md#2-repeated-centers). Also between either sparse list and $`F`$ the probability of a common center tends to zero. Only exact ratios as in (4) of that chapter need attention. There are $`o(N)`$ such pairs, since a positive proportion would give a positive-density subset of a sparse list with only $`O(N)`$ possible pair sums. Each costs at most $`O(1/N)`$.

At finite size restrict to at most $`R`$ hits in each position. For a fixed cutoff this gives a bounded product. On the event just described of probability tending to one it counts only triples at distinct centers. Use unit scores subject to the cutoffs, bounding the exceptional probability times $`R^3`$ separately. Thus (2) of [Three bands](bands.md#1-the-raw-estimate) gives the upper bound in (6) in the limiting law, after increasing $`R`$ by monotone convergence.

Apply this bound to both the selection and its complement. For the full box we have equality by [the conditional pair law](../slope-colors/README.md#1-statement). Indeed $`Y_{I,J}`$ can use separate least-speed elections within $`A_1,A_2`$ without changing its limiting law or the limiting single means, by the repeated-center bounds. If needed partition the sparse lists into finitely many parts of size at most $`N`$ for the pair law. The full raw count in $`F`$ is an ordinary observation in the limit by [the full-box argument](../step-separation/moments.md#2-two-sparse-hits-and-a-structural-selection). Its mean passes by the single-band second moment bound. Thus the conditional mean of the pair count is $`\mu_1\mu_2 |I||J|`$ given data including the full count. Additivity now forces equality for the selection in (6).

## 2. Recovering arbitrary intervals

We give the details since centered comparisons alone need not identify a general measure. The extra ingredients are translation of time and reversal of all signs.

Take a simultaneous limiting law for rational endpoint intervals, with all counts treated as discrete variables. One can add any fixed intervals already under consideration. Such a law exists by tightness of the counts on bounded windows and the corresponding bounds by their products. There is no endpoint ambiguity since an interval of length $`\epsilon`$ contains a hit in any position with probability $`O(\epsilon)`$. The expectations on the left of (6) give a nonnegative finitely additive function on rational boxes, by first partitioning the counts in the limiting law. These expectations are finite by the centered case.

For intervals in the positive half-line add the expectations over the eight choices of coordinate reflections. The sum is $`8c |I|\,|J|\,|L|`$ by expanding each symmetric shell as a difference of two centered intervals and applying §1. Thus each box in a single orthant has expectation bounded by $`8c`$ times its volume. Splitting boxes meeting coordinate planes gives the same bound everywhere. This defines integration against a bounded density $`f`$ on $`\mathbb R^3`$, for example by continuous extension from rational step functions to $`L^1`$. Put $`h=f-c`$. Then almost everywhere,

```math
\sum_{\epsilon_i=\pm1}h(\epsilon_1 x,\epsilon_2 y,\epsilon_3 z)=0,
  \qquad h(-x,-y,-z)=h(x,y,z). \tag{7}
```

The latter identity follows from the symmetry $`t\mapsto-t`$, negating the numerators too. For any fixed rational $`\sigma`$, a time change by $`\sigma/(NM)`$ translates the three error coordinates by $`\sigma(u_1,u_2,u_3)+O(1/N)`$ uniformly on all the labels. The pair decision compares the same two centers, using a real time lift. The probability of a discrepancy from using the limiting translation is $`O(1/N)`$ from the interval boundaries. The translated and untranslated count vectors therefore have identical limiting laws for the corresponding boxes. Thus $`h`$ is invariant under these rational translations, almost everywhere for each choice.

Rescale the coordinates by $`u_1,u_2,u_3`$ so the translation direction becomes $`(1,1,1)`$. Convolve this bounded function with smooth approximate identities even in each coordinate. The resulting continuous functions $`H`$ satisfy (7) everywhere and are invariant under all real translations in the indicated direction, by continuity. Write

```math
H(x,y,z)=g(x-z,y-z).
```

On $`z=0`$ the two symmetries in (7) give $`g(-s,t)=-g(s,t)=g(s,-t)`$. The same reasoning on $`x=0`$ gives $`H(0,y,z)=-H(0,-y,z)`$, hence $`g(s,t)=-g(s,2s-t)`$. Together these imply invariance under $`t\mapsto t+2s`$, and likewise under $`s\mapsto s+2t`$. Also $`g`$ vanishes on both axes and on $`s=\pm t`$, since $`g(s,s)=H(0,0,-s)=0`$ by (7).

For any pair of rational numbers, subtract from the larger coordinate in absolute value a nearest even multiple of the other one when the latter is nonzero. The new absolute value is at most that of the other coordinate. Equality or a zero coordinate gives a known zero. Otherwise the maximum absolute value strictly decreases, with both entries still multiples of the same fixed reciprocal integer. Iteration reaches a zero without changing $`g`$. Thus $`g`$ vanishes on rational pairs and by continuity everywhere. Taking the approximate identities to the limit proves $`f=c`$ almost everywhere, as required. All intervals follow by endpoint approximation, or by adjoining them and using inner and outer rational boxes.

## 3. Numerator tests and elections

For any fixed positive integers $`b_i`$ in the three positions allow the extra tests $`b_i\mid n_i`$ with $`b_i\mid v_i`$ on the labels in the corresponding selection. These conditions may be imposed after taking sublists. Put $`D=\operatorname{lcm}(b_1,b_2,b_3)`$. At time $`t=D s`$ the transformed speeds, numerators and intervals are

```math
(D/b_i)v_i,\qquad n_i/b_i,\qquad I_i/b_i.
```

Here $`I_i`$ denotes the corresponding one of $`I,J,L`$. The tests in the old time are periodic modulo one, and $`s`$ can be uniform modulo one. The centers all divide by $`D`$, so unequal centers remain unequal. Each list stays in a band around a fixed rational multiple of the same scale. A fixed multiplication preserves sparsity and the full-layer presentation hypotheses by multiplying all its speed coefficients. Thus the entire argument of §§1–2 applies on the transformed lists, using the transformed full layer in the third position even if the divisibility hypothesis held only on the selection. The new single means are exactly the old ones with the numerator tests, since $`b_i\mid v_i`$. This gives the product identity with these extra tests.

By finite partition and summation one can take distinct fixed intervals or numerator tests on finitely many groups of labels. Bounded deterministic label-dependent intervals follow by inner and outer rounding on a fixed mesh and then shrinking it. Indeed both limiting products use the corresponding single means, which differ by $`O(\text{mesh})`$ in each position, and the limiting counts are sandwiched in a joint extraction. Bounded deterministic horizontal weights in the third position follow first for nonnegative step functions and then by uniform approximation and linearity.

Consequently (6) holds with the three single means in place of the raw factors for finite unions of bands with the following elections. In each sparse position one may elect the least speed giving each center. In the third position use a selection on finitely many full layers as above, with separate elections per specified class. Further restrictions can keep those masks. For the proof expand the finitely many masks in (5) of [Three bands](bands.md#3-winning-masks), grouping by layer and band, and keep the distinct-center decision between the first two positions. On bounded windows this expansion is exact off an event of vanishing probability. All the resulting random sums are taken in a joint limiting law, and each product term is integrable there by the proved formula. The single means transform by the same expansions since the raw counts on the finitely many bands have bounded second moments. Multiplying the three expansions gives exactly the claimed formula. All identities here are unconditional.
