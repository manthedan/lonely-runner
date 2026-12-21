# A centered progression of rank at most two in Lonely Runner almost covers

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Take at most $`N`$ distinct positive integer speeds with reduced maximum at most $`N^{4/3+o(1)}`$. Suppose the probability that some runner is within $`1/N`$ of the starting point tends to one at uniform time. We prove that a symmetric generalized arithmetic progression centered at zero, of rank at most two and volume $`N^{1+o(1)}`$, contains $`N^{1-o(1)}`$ speeds.

The proof combines [filtered triples](../filtered-winners/README.md) and [three edges through a progression](../slope-path/README.md) with the [conditional argument for return pairs](../return-pairs/README.md). To pass between them we estimate triples with two hits from a sparse list and one hit from a full progression window. The window itself may contain many labels on a short grid. Taking a selection together with its complement in the window gives exact identities for mixed moments in the limiting laws.

## 1. Statement

Let $`V`$ be a nonempty list of at most $`N`$ distinct positive integers. Write $`M(V)=\max V/\gcd V`$ for the reduced maximum, use $`\|x\|`$ for distance to the nearest integer, and put

```math
p_N(V)=\Pr_t(\|vt\|>1/N \text{ for every }v\in V)
```

for uniform time modulo one.

**Theorem.** For every $`\kappa>0`$ there exist $`\xi,c>0`$ and $`N_0`$ such that, if

```math
N\ge N_0,\qquad M(V)\le N^{4/3+\xi},\qquad p_N(V)<c,
```

then at least $`N^{1-\kappa}`$ labels of $`V`$ lie in a centered symmetric integer progression of rank at most two and volume $`\le N^{1+\kappa}`$. That is, for some integers $`u_1,u_2`$ and nonnegative integers $`L_1,L_2`$ with $`(2L_1+1)(2L_2+1)\le N^{1+\kappa}`$, the progression

```math
\{u_1 j_1+u_2 j_2: |j_i|\le L_i\}
```

has this intersection with $`V`$. Properness is not required.

In particular along sequences with $`M(V)\le N^{4/3+o(1)}`$ and $`p_N(V)\to0`$, one may obtain intersection size $`N^{1-o(1)}`$ at volume $`N^{1+o(1)}`$. The allowed excess $`\xi`$ above exponent $`4/3`$ can depend on $`\kappa`$. We have no positive lower bound independent of $`N`$ on the density in this progression, and this argument alone does not establish a [linear grid of near-linear length](../grid-inverse/README.md#the-equivalence). The Lonely Runner Conjecture also remains open.

The proof has three parts.

* [Transfer](transfer.md) proves upper bounds for triples with at least one sparse role, including an observed progression role without the exclusion when there are two sparse inputs. It uses [smooth cubic bounds](smooth.md), [mixed residual estimates](residual.md), [smooth windows and filled slices](windows.md), and the separate [filtered estimate](../filtered-winners/filter-transfer.md), [local bound](../filtered-winners/filter-local.md), [growing-height bound](../filtered-winners/freeze-short.md) and [slope theorem](../slope-path/README.md) with their dependencies.
* [Conditioning](conditioning.md) changes the hypotheses of the ordinary, marked and two-column conditional moment proofs. In particular a selection in a fixed lattice window can be complemented to give the required **equality** in the mixed identity for two sparse winners and one selected structural hit.
* The rest of this proof verifies that the [return-pair contradiction](../return-pairs/README.md#3-the-covering-argument) applies with those inputs. We also use the elementary integer inequality in [the two-color calculation](../filtered-winners/turnover.md#4-the-integer-inequality).

## 2. Reduction and observations

It suffices to consider $`0<\kappa<.01`$ by monotonicity. Suppose the assertion fails for some such $`\kappa`$. Take $`\xi=c=1/j`$, $`N\ge j`$ increasing, divide the labels by their common gcd and pass to a sequence

```math
V\subset[1,N^{4/3+o(1)}],\qquad p_N(V)\longrightarrow0 \tag{1}
```

with the **progression exclusion**, meaning no progression of the indicated size contains $`N^{1-\kappa}`$ labels. The division preserves $`p_N`$ by invariance of uniform measure under multiplication. A centered progression for the divided list scales back with the same volume.

Keep a [minimal almost-covering prefix](../coupled-mass/shift.md#1-choosing-a-prefix) in increasing speed order, retaining the original $`N`$. No further subsequence admits deletion of a final segment of positive limiting proportion preserving almost coverage. Both (1) and the exclusion persist. Outside $`o(N^2)`$ label pairs, both reduced entries exceed $`N^{1+\kappa/2}`$ by the divisor argument of [Conditioning §1](conditioning.md#1-inputs-to-the-prime-argument), applied to $`V`$ itself. This last argument uses only the exclusion and the speed bound. In particular the pair hypothesis of the [averaging lemma](../scale-mass/README.md#4-averaging-inside-a-set-with-few-boundary-points) holds. Also no fixed linear grid $`g[CN]`$ contains a positive limiting fraction of the labels.

Take the [progression decomposition](../progressions/README.md#1-separating-the-speeds) of the prefix, still denoted by $`V`$, as $`V=W\sqcup S`$ with $`E_+(W)=o(N^3)`$ and countably many structural parts in $`S`$, exhausting its size to within arbitrarily small limiting proportions. Use the [classes and mergers](../rank-cutoff/README.md#2-reduction-and-progression-classes) of these parts, after extraction as necessary. A finite approximation always means a fixed finite collection of parts. One may drop layers of zero limiting proportion. In fact no fixed layer in horizontal dimension one can have positive proportion, since all its labels are in a translate of a progression of length $`O(N)`$ and hence in a centered rank-two progression of volume $`O(N)`$. For a zero layer in horizontal dimension two the same exclusion follows directly in a reduced basis. We need only the absence of a dimension-one zero layer.

The speed bound of Conditioning holds on **all** fixed windows of each fixed merger after retaining the offset subgroup generated by its positive-density layers, as in [the slab argument](../line-probabilities/limit.md#1-mergers-and-candidate-lines). In detail, the row $`a`$ of a presentation $`v=aBj+h^Tk`$ has norm $`O(N^{4/3+o(1)})`$. Otherwise normalize by its norm and extract a limit. On any fixed contributing layer all the selected labels would lie horizontally in a shrinking slab of a bounded box, contradicting positive density by the shrinking mesh. Each contributing $`h^Tk`$ is bounded at the same scale, and fixed generators use fixed integral combinations. Bounded changes of horizontal coordinates and fixed changes of offset generators preserve the bound. The argument works also inside the successive finite presentations for the dilation test.

At each rational center elect the least speed in $`W`$, and separately in each structural class elect its own least speed. Use $`X`$ for the sparse winning count, $`T`$ for the sum of structural winning counts in these classes, at radius $`1/N`$. Work in joint limits and write $`m,t`$ for the two means. They are limits of the finite means. Indeed the sparse count and any one class have bounded second moments by the distinct-center pair estimate. The omitted structural mass at a finite approximation costs at most twice its omitted proportion in expected count, since adding labels can only enlarge a winning interval and any gain requires a hit by an added label. Thus

```math
X+T\ge1\quad\text{almost surely},\qquad m+t\le2.
```

## 3. The single-time laws

First

```math
m\ge1. \tag{2}
```

Use the [dilation proof of the unit mean](../dilation-mean/mean.md). Its high-pair assumption enters in §2 only through conditional first and second sparse moments on fixed dilates and their union, with original or common elections. Those are (4) of [Conditioning §2](conditioning.md#2-changing-the-sparse-hypotheses) by the fixed-dilate observation there. Section 3 of that proof uses the horizontal absence test on the structural parts, with the window bound checked in §2 above. The required linear grid sparsity is automatic here. The argument that the limiting density of $`S`$ is less than one uses the progression theorem, whose grid hypothesis holds as well. Thus the contradiction for $`m<1`$ is unchanged.

By (1) of Conditioning at $`q=1`$ we have $`\mathbb E(X)_3\le m^3`$, and writing $`\Delta=2-m-t\ge0`$ gives

```math
\mathbb E(X)_3\le(2-t)^3-6(m-1)\Delta \tag{3}
```

since the right side minus $`m^3`$ is $`\Delta[3+3(m-1)^2+3m\Delta+\Delta^2]`$.

We get the full [line probability law](../line-probabilities/README.md#2-the-law). Use [Conditioning §4](conditioning.md#4-selected-line-winners) at every finite approximation. The [exhaustion and sorting proof](../line-probabilities/limit.md) then applies verbatim, with the window and layer conditions of §2. In particular we can take a decreasing sequence $`Z=(p_i)`$ such that, conditionally on $`Z`$, $`T`$ is the sum of indicators with probabilities $`p_i`$ independent on any three different lines, and conditioning further on any two indicators leaves the first moment of $`X`$ equal to $`m`$.
We also have $`\mathbb E[(X)_2\mid Z]=m^2`$, the weighted product identities of the law, and $`\mathbb E[(X)_2 T]=m^2 t`$. This last identity is unconditional. No conditional second moment given an arbitrary horizontal mark is used.

## 4. The shifted laws

For a deterministic displacement $`h\in[0,2/N]`$ suppose the limiting total departure mean is $`s\in(0,1)`$, where at finite size the total is

```math
\sum_{v\in V}\alpha_v\min(vh,2/N),
```

with $`\alpha_v`$ the fraction of centers won in that label's own list. Tightness of $`Nvh`$ for the empirical measures with mass $`1/N`$ per label follows from [the slow-prefix argument](../coupled-mass/shift.md#2-two-shifts). Indeed the globally winning mass of a fast tail beyond a growing gap is bounded by the displayed total since global winners win in their own lists. The averaging lemma applies by §2. As the limiting total is below one, such a positive-density fast tail contradicts minimality of the prefix.

Let $`A,B,C`$ count sparse intervals covering both times, only the first, only the second. Write $`D,E,F`$ for the analogous structural counts. Intervals here always refer to the same elected center at the two times. Suppose the separate departure means have limits $`b,u`$ so that $`b+u=s`$. Then the six means are

```math
m-b,b,b,t-u,u,u.
```

Every product of falling factorials in the six counts of total degree at most two has expectation equal to the corresponding product of powers of the means. The same holds in degree three if both lists occur.

To see this, first fix a cutoff $`Nvh\le R`$ and a finite approximation. The three tests at a label are disjoint intervals in a fixed enlarged error window. Use [Conditioning §§2–4](conditioning.md) for the factors from $`W`$, using the elected versions with one or two selected structural factors and subtracting the diagonal of an ordinary product when needed. Within a structural class a factorial pair of winners uses two independent columns. Thus the [marked pair intensity](../pair-incidence/positions.md#2-the-two-numerators) with the [winner test](../three-marks/moments.md#4-elections) gives the structural factorial pairs directly in the limiting law, with product intensity also across classes. This applies to arbitrary bounded label intervals in the larger window. Indeed at a winning candidate a smaller competing speed at the same center is in the bounding window, and winner exclusions on one line are tested by the same finite multiple approximations before exhaustion. Fixed endpoint meshes give the interval tests.

Pass from these limiting laws to the full counts by [the separate-election argument](../rank-cutoff/counts.md#2-moment-proof). More explicitly, exhaust by cutoffs and finite parts with summable omitted proportions, electing afresh. A change requires a hit of an omitted label at some endpoint. The approximants agree eventually almost surely with the full counts in the limiting law and have convergent means. Each sum of three categories is at most twice its full counterpart by endpoint domination. Its square and the mixed cubics have integrable majorants in this common law, by Fatou using the fixed-stage identities and then the same endpoint domination. This proves the claimed products. The same bounded-window proof and exhaustion work for disjoint interval tests involving finitely many intermediate displacements no larger in magnitude than $`h`$.

We need a lower bound on $`t`$. Take $`s=8/25`$, choosing $`h`$ by continuity since the total departure at $`2/N`$ is the whole mean. In the limiting six-count law every pure sparse factorial product of degree three in $`A,B`$ has expectation at most the product of the corresponding powers of the means. Indeed the category tests at the original time are disjoint label intervals in $`[-1,1]`$, using the original sparse election. Keep $`A+B\le k`$ and use the first case of Transfer. The pointwise pair caps are at most $`k`$. Pass to the limiting law for fixed $`k`$, then increase $`k`$ by monotone convergence. The same holds for $`A,C`$ using the second time.

Now apply the **uncapped** integer inequality of [the two-color calculation §4](../filtered-winners/turnover.md#4-the-integer-inequality), writing $`P`$ for its falling factorial polynomial. Both totals are positive by almost coverage. All cubic terms have negative coefficients and contain at least one sparse letter. Thus the mixed identities and pure sparse upper bounds give

```math
\begin{aligned}
  2P^{\mathrm{ord}}(m-b,b,t-u,u)
  &\le \mathbb E[P(A,B,D,E)+P(A,C,D,F)]\\
  &\le 600\,\mathbb E[(B+E)(C+F)]=600s^2.
\end{aligned}
```

Here $`P^{\mathrm{ord}}`$ replaces falling factorials by powers. The [parameter check there](../filtered-winners/turnover.md#5-the-remaining-parameters) rules this out for $`1\le m+t\le2`$, $`0\le t\le4/7`$ and $`0\le u\le\min(t,s)`$. We have proved

```math
t>4/7>5/9. \tag{4}
```

This use of the polynomial does not require uniformity in the caps of Transfer.

## 5. The return-pair contradiction

Apply the [displacement rule](../return-pairs/global.md#1-choosing-one-displacement) to these separate elections, giving $`b+u=1/5-b`$ with $`0\le b\le1/10`$. Section 4 applies since the limiting total is in $`(0,1)`$. We detail the remaining interfaces with the return-pair proof.

* The [mesh bound](../return-pairs/mesh.md) uses the pair products for disjoint interval tests from §4 on each fixed partition, together with almost coverage.
* At any fixed finite structural approximation the displacements in scaled errors are bounded affine forms of the horizontal and layer positions on all the contributing layers, as in [the opposite-shift proof](../return-pairs/barrier.md#3-opposite-shifts-and-a-local-estimate). This follows from the slab argument of §2 using tightness of $`Nvh`$ instead of the speed bound. Work along a subsequence where the coefficients on those layers converge. All intermediate displacements on either side use the same affine forms times a bounded scalar with a limit. The relevant structural decisions therefore use just the enlarged observation and marks on their lines.
* The [last sparse departure argument](../return-pairs/last.md) uses a conditional sparse first moment given two lines and second factorial and mixed sparse pairs before those lines. These are (4) and (5) of Conditioning on a fixed velocity cutoff. Endpoint domination and tightness remove the cutoff. The same choice of sign works throughout each fixed partition since it is read from the original error and the terminal displacement of one line.
* In [the second covered endpoint argument](../return-pairs/end.md#2-the-two-products) both additional products are supplied by Conditioning §4 and the structural pair formula of §4 above. The two sparse positions in the first use disjoint tests, as do the two structural positions in the second. Finite unions of disjoint intervals are allowed by expansion. In both the preceding arguments one uses fixed partitions first, then the same exhaustion by structural parts and velocity cutoffs as in the cited proofs. Cutoffs on sparse labels there preserve masks, so domination of the cut products by the full ones holds in addition to the Fatou and endpoint arguments.
* The [independent triple and angular costs](../return-pairs/price.md#3-limiting-angular-and-independent-costs) require only the finite structural presentations and the upper bound $`2-m`$ on total raw structural mean. That bound follows from $`|V|\le N`$ and $`m\le\lim 2|W|/N`$ after extraction. Their [projective estimates](../projective-tail/README.md) impose no pair-height hypothesis.

Consequently (2)–(4) together with the line, shifted and mesh laws above give all the assumptions of [the price calculation](../return-pairs/price.md). In particular with $`d=\mathbb E\sum_i p_i^2`$ we have $`0\le d\le t`$ and the parameters lie in [its full certified domain](../return-pairs/global.md#1-choosing-one-displacement). The [checked certificate](../return-pairs/README.md#4-exact-checks) gives the same strict contradiction to (3). This proves the theorem.

## 6. Finite checks

The [checker](check.py) uses only the standard library of Python 3.10 or later. Run with assertions enabled.

```sh
python3 -IB check.py
```

It checks integral division of centered progressions in 29,484 examples, covering 281,784 bounded lattice points. The arithmetic tests use 31,127 complementary bit assignments and 685,637 tests of the two gcd conditions on the third label. The change of variables for a numerator divisibility condition is checked on 22,780 exact time cells, with 631,039 triples before discarding coincidences. A final linear identity checks the incompatibility of the projected estimates in [the smooth calculation §3](smooth.md#3-the-other-conductors).

These finite checks concern identities and examples. The proof also uses the [two-color integer inequality](../filtered-winners/turnover.md#4-the-integer-inequality) and the [return-pair certificate](../return-pairs/README.md#4-exact-checks), with the separate verification procedures given there.
