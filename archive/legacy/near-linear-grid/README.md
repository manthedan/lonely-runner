# A grid of near-linear length in Lonely Runner almost covers

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Take at most $`N`$ distinct positive integer speeds with reduced maximum at most $`N^{4/3+o(1)}`$. Suppose the probability that some runner is within $`1/N`$ of the starting point tends to one at uniform time. We prove that some set of the form $`g[1,N^{1+o(1)}]`$ contains $`N^{1-o(1)}`$ speeds.

This strengthens [the centered rank-two conclusion](../centered-rank-two/README.md). Starting from two centered progressions of rank two, simultaneous large Fourier values at the relevant scale force their generators to be related by a rational matrix with controlled coefficients. The proof uses this compatibility both along paths of equations and for triples in different progressions. On compatible parts it uses [a separate estimate in rational planes](../rational-planes/README.md).

## 1. Statement

Let $`V`$ be a nonempty set of at most $`N`$ distinct positive integers. Write

```math
M(V)=\max V/\gcd V,\quad
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}(\|vt\|>1/N
\text{ for every }v\in V)
```

for the reduced maximum and avoidance probability, with uniform time and distance to the nearest integer. Write $`g[1,L]`$ for the positive multiples of $`g`$ through $`gL`$.

**Theorem.** For every fixed $`\kappa>0`$ there are $`\xi,c>0`$ and $`N_0`$ such that

```math
N\ge N_0,\quad M(V)\le N^{4/3+\xi},\quad p_N(V)<c
  \quad\Longrightarrow\quad
|V\cap g[1,N^{1+\kappa}]|\ge N^{1-\kappa}
  \quad\text{for some positive integer }g.
```

Thus along sequences of reduced height at most $`N^{4/3+o(1)}`$ with $`p_N(V)\to0`$, some grid of length $`N^{1+o(1)}`$ contains $`N^{1-o(1)}`$ speeds. The argument does not require an additive energy hypothesis. It permits the proportion in the grid to tend to zero. The allowed excess $`\xi`$ above exponent $`4/3`$ can depend on $`\kappa`$. The Lonely Runner Conjecture remains open.

**Third moment.** In the same asymptotic setting let $`X(t)`$ count all the speeds with $`\|vt\|\le1/N`$, including simultaneous hits at the same center. Then

```math
\mathbb E X^3=N^{1+o(1)}.
```

Indeed if the grid has length $`L=N^{1+o(1)}`$, all its speeds hit on $`\|gt\|\le1/(NL)`$. The lower bound follows by integrating over that event. The upper bound and the corresponding sharp exponents for all real moments of order greater than two follow from the [grid equivalence](../grid-inverse/README.md#the-equivalence). The height assumption here is on the reduced maximum of the full list.

There is also a consequence for deletions. At any fixed $`\kappa>0`$ under the same height bound and $`p_N(V)<c/2`$, the conclusion persists after removing fewer than $`cN/4`$ labels. Indeed each removal increases the avoidance probability by at most $`2/N`$ and preserves the height bound. Iterating disjointly, at most $`\lceil N^\kappa\rceil`$ grids of this length can be chosen whose union contains at least $`cN/4`$ labels. Each chosen grid contributes at least $`N^{1-\kappa}`$ new labels.

The main work is [aggregation](aggregation.md), combining new bounds outside compatible planes with the [rational plane estimates](../rational-planes/README.md) inside them. The [exterior bounds](exterior.md) use [a geometric lemma](geometry.md), [the ordinary residual estimate](residual.md), [a shorter equation count](shorter.md), [the growing-height extension](growing.md), and [one center on an auxiliary grid](central-grid.md) followed by [the mixed estimate](mixed-grid.md). We refer to [the centered rank-two theorem](../centered-rank-two/README.md) and its chapters for the observations and the earlier transfer calculations.

## 2. Conditional moments under grid exclusion

Use [Conditioning](../centered-rank-two/conditioning.md) replacing its progression exclusion throughout by the grid exclusion with fixed exponent $`\kappa`$. Keep the same hypotheses on sparse lists, on all fixed enlarged windows in each presentation, and on the selected structural labels. We obtain its conditional moment equations (4)–(7) and the following consequences there for winner tests and structural products. We give the precise changes.

* In place of (1) of Conditioning on $`A_q`$, use [aggregation (1)](aggregation.md#1-statements), with the upper bound $`w^3/q^3`$ where $`w=\lim 2|W|/N`$. This still gives uniform integrability of the factorial pairs: on $`A_q\ge k+2`$ divide the capped expression by k, then let k increase after taking the upper limit. In the limiting law the third factorial moment is at most $`w^3/q^3`$ by monotone convergence.
* The fixed-residue and interval pair formula (2) there already uses only grid exclusion and the polynomial bound. For (3) keep the coincidence cut using uniform integrability and apply aggregation (3) to one witness from a full observed window against a pair of sparse winners as in Conditioning §1. The upper limit is again $`O_R(q^{-3})`$ independent of the fixed truncation of the sparse count.
* These inputs persist for sublists, any fixed finite union of fixed integral dilates, and their applicable containing elections. At a dilation d use the implication $`dv\in b[1,L]\Rightarrow v\in(b/(d,b))[1,L]`$, taking $`\kappa/2`$ for a fixed finite union. The prime arguments of Conditioning §2 use only the order bounds $`O(q^{-3})`$ for the capped or limiting factorial cubics. In particular the $`6/5`$ norm estimate uses the pair and cubic upper bounds of orders $`q^{-2}`$ and $`q^{-3}`$, and the clipping and witness estimates use the same cubic order. All constants may depend on the fixed dilated lists and enlargement factors.

* For the selected structural role in Conditioning §3 use aggregation (3) on the selection and complement. The full count comparison again gives equality in the limiting law. The argument with fixed divisibility on its numerator and the selected line applications of Conditioning §4 are unchanged, since they only need those identities and the conditional moments on the indicated observations. No zero layer of horizontal dimension one has positive selected density under grid exclusion, as its labels lie on a grid of length $`O(N)`$.

## 3. The covering argument

It suffices to prove the theorem for $`0<\kappa<.01`$, by monotonicity. If the theorem fails, choose a sequence of counterexamples with $`\xi,c\downarrow0`$, $`N\to\infty`$, divide by the common gcd, and use invariance of time under integer multiplication. The resulting lists have speeds at most $`N^{4/3+o(1)}`$, $`p_N(V)\to0`$ and grid exclusion with exponent $`\kappa`$, since any grid scales back with unchanged length.

Use [the centered rank-two proof §§2–4](../centered-rank-two/README.md#2-reduction-and-observations) with the conditional inputs of §2. We spell out the substitutions and the different bound on structural mass.

1. Keep a minimal almost-covering prefix and take its progression decomposition and structural classes, writing W for the sparse list. Elect separately in W and in each structural class. Use the same joint limiting laws with sparse and structural counts $`X,T`$ and means $`m,t`$. The high-pair comparison and the absence of positive density on every fixed linear grid follow from grid exclusion. Allow now positive layers in horizontal dimension one and zero layers in dimension two. Only the exclusion of the one-dimensional zero layer was used, which still holds. The same slab argument bounds all speeds on every fixed enlargement. As before

```math
X+T\ge1\ \text{almost surely},\qquad m+t\le2.
```

In fact $`m+t\ge3/2`$ by [scale mass (2)](../scale-mass/README.md), since the full winning count is dominated pointwise by the separate counts.

2. The unit mean $`m\ge1`$ uses the fixed dilations and structural absence argument of the cited §3 with the inputs of §2 here. Write $`w=\lim 2|W|/N`$ along a subsequence. By [aggregation (2)](aggregation.md#1-statements), passing to the limit at fixed cap and then increasing it,

```math
\mathbb E(X)_3\le w^3-6(m-1)(w-m)
  \le (2-t)^3-6(m-1)(2-m-t).
```

The last inequality uses $`m\le w\le2-t`$ and monotonicity in w, since $`3m^2-6(m-1)>0`$. The line probability law and its conditional identities apply as in that proof with §2 here.

3. The six-count law in the first part of the cited §4 applies to each fixed limiting departure mean in $`(0,1)`$. Its proof uses only the high-pair averaging lemma, the moment substitutions of §2 and the structural position laws. Thus the two endpoints have the same law $`(X,T)`$ and positive totals. Every factorial product of degree at most two in the six counts has expectation equal to the corresponding product of powers of the means, and the same holds at degree three when both lists occur. These facts apply at several fixed displacements by joint subsequence extraction. They also apply to the intermediate partitions used in the return-pair argument.

4. We now use [the two-displacement certificates](../coupled-mass/counts.md#1-using-a-certificate) instead of pure sparse third moments of the shifted categories. Their assumptions are exactly $`3/2\le m+t\le2`$, the displayed bound on $`\mathbb E(X)_3`$, and the preceding six-count laws at the two prescribed total departure means with common endpoint law. The displacements exist by continuity as in the cited proof at §4. The certificates exclude $`0\le t\le5/9`$. Hence $`t>5/9`$.

Finally apply [§5 of the centered rank-two proof](../centered-rank-two/README.md#5-the-return-pair-contradiction) without change. The actual hypotheses of the [return-pair contradiction](../return-pairs/README.md#3-the-covering-argument) include $`t\ge5/9`$ and the cubic bound of step 2 above. Its mesh, two-line and mixed tests have just been supplied by §2 and step 3. The structural estimates on independent triples and angular costs use the same upper bound $`2-m`$ on raw structural mass. The checked price inequality contradicts the cubic bound, completing the proof.

## 4. Finite checks

Run the [checker](check.py) with assertions enabled on Python 3.10 or later.

```sh
python3 -IB check.py
```

The geometric checks recover projected lattice indices and coordinate denominators in 103,488 examples. The projected estimates use 18,468 shortened phase identities, 1,920 subgroup counts at determinant zero and 1,146,880 central congruence tests. A final calculation checks the sum of the cubic corrections on 3,612 triples of parts. These are finite tests of the stated identities. The proof also uses the [two-displacement certificates](../coupled-mass/README.md) and the [return-pair certificate](../return-pairs/README.md#4-exact-checks). These have separate verification procedures.
