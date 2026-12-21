# A fixed linear grid in Lonely Runner almost covers

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

## 1. Statement

Let V be a nonempty set of at most N distinct positive integer speeds. Put

```math
M(V)=\frac{\max V}{\gcd V},\qquad p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
(\|vt\|>1/N\ \text{for every }v\in V),
```

using uniform t and distance to the nearest integer. Write $`g[1,L]=\{gj:1\le j\le L,\ j\in\mathbb N\}`$ for a positive integer g.

**Theorem.** There are absolute constants $`C>1`$, $`c,\xi>0`$ and $`N_0`$ such that

```math
N\ge N_0,\quad M(V)\le N^{4/3+\xi},\quad p_N(V)<c
  \quad\Longrightarrow\quad |V\cap g[1,CN]|\ge cN
  \quad\text{for some }g.
```

The same conclusion holds with the additional requirement that every counted label wins at least a fixed positive fraction of its centers in the original election, after decreasing c. Here a rational center $`n/v`$ modulo one goes to the least label having that center. Indeed, using c of the first assertion and assuming $`p_N(V)<c/2`$, remove labels that win a fraction below $`c/8`$. Every lost hit was covered by an original winning interval at that center. The loss in probability is at most $`c/4`$, so one can apply the first assertion to the remaining set, which has no larger reduced maximum. In particular the grid can carry positive total original winning length counted with multiplicity.

The length bound strengthens [the single near-linear grid theorem](../single-grid/README.md). For the number X of all raw hits at radius $`1/N`$, including repeated centers, the theorem also gives

```math
\mathbb E X^r\ \ge\ (2c^r/C)N^{r-2}
```

for every real $`r>0`$ under the displayed hypotheses. Indeed all speeds in the grid hit when $`\|gt\|\le 1/(CN^2)`$. The theorem concerns almost covers and leaves the Lonely Runner Conjecture open.

## 2. Bounds under a pair hypothesis

The main step is to replace the exclusions on grids of near-linear length in the earlier sparse moment argument by

```math
\#\{(v,w)\in W^2:\ H(v,w)\le JN\}=o_J(N^2)
  \quad\text{for each fixed }J>0,\qquad
H(v,w)=\frac{\max(v,w)}{(v,w)}. \tag{1}
```

Use the data and conventions of [Descent §1](descent.md#1-three-excesses), including $`E_+(W)=o(N^3)`$, $`|W|=O(N)`$, the speed bound $`N^{4/3+o(1)}`$ and the internal election in W. Then **all three excesses in Descent have upper limit at most zero**. In detail, write $`X_q`$ for the winning count at radius $`1/(qN)`$, $`F_k(x)=(x)_2\min((x-2)_+,k)`$, $`w=2|W|/N`$ and $`m=\mathbb E X_1`$. For each fixed real $`q>0`$ and integer $`k\ge1`$,

```math
\mathbb E F_k(X_q)\le w^3/q^3+o(1). \tag{2}
```

When $`k\ge8`$ and $`|W|\le N`$,

```math
\mathbb E F_k(X_1)\le w^3-6(m-1)_+(w-m)+o(1). \tag{3}
```

For a mixed estimate take two arbitrary sublists $`W_1,W_2\subset W`$ retaining the common election in W. Take $`W_3`$ to be **any** subset of the positive labels in a fixed-dimensional observed box

```math
v(j)=v_0+\sum_{i=1}^d b_i j_i,\qquad |j_i|\le L_i,\qquad
\prod_i L_i\asymp N,\qquad \min_i L_i\to\infty.
```

Use integer labels, coefficients and indices, with $`\max(|v_0|,\max_i |b_i|L_i)\le N^{4/3+o(1)}`$. For every fixed D the only integer relation $`\sum_i b_i j_i+k'v_0=0`$ with $`|j_i|\le D L_i`$, $`|k'|\le D`$ is the zero relation eventually, omitting the offset term and $`k'`$ when $`v_0=0`$.

In each tested position i use arbitrary label intervals $`I_{i,v}`$ in a fixed compact set for $`N(vt-n)`$. Require a winning numerator in the first two positions and use raw hits in the third. Assign measurable scores in $`[0,1]`$ to ordered hit triples at distinct centers, with at most a fixed constant total through each pair of positions at each time and each pair of labels. Then the sum Z of the scores satisfies

```math
\mathbb E Z\le\mu_1\mu_2\mu_3+o(1), \tag{4}
```

where

```math
\mu_i=\frac1N\sum_{v\in W_i}|I_{i,v}|\,\alpha_{i,v}.
```

Here $`\alpha_{i,v}`$ is the fraction of v's numerators winning in W for $`i=1,2`$, and $`\alpha_{3,v}=1`$. These are the three means on the tested sublists before scoring. Equation (4) allows the whole observed box and any complement. No pair assumption involving the observed role is required.

Here is the proof index.

* [Descent](descent.md) reduces the assertions to an inequality at one scale H relative to an integer step. [Lifts](lifts.md) controls varying denominators and [Outer](outer.md) separates faster labels and large denominators. Maximizing a normalized excess forces a contradiction even when the relative scales of sets of increasing mass have no highest class.
* [Classes](classes.md) and [Class moments](class-moments.md) isolate products whose estimates can be deferred to a smaller relative scale. [Parts](parts.md) arranges the remaining labels in grids, translates and planes.
* [Exterior](exterior.md) compares the products outside the planes. It uses [relative exterior estimates](../relative-exterior/README.md) and the [growing equation count](growing.md), with its [regularity estimates](regular.md) and [path argument](records.md).
* [Planes](planes.md) treats the internal products via [plane kernels](plane-kernels.md), [marks](marks.md) and an [axis calculation](axis-window.md). [Restoration](restoration.md) gives the correction term in (3).
* [Aggregation](aggregate.md) proves the local hypothesis of Descent for each of (2)–(4). The proposition there gives the stated bounds.

## 3. Application to almost covers

If the theorem fails, take $`C=j,c=\xi=1/j`$ with $`N\ge j\to\infty`$, then divide V by its common gcd. Time dilation preserves avoidance and every grid scales back with its length unchanged. We have $`\max V\le N^{4/3+o(1)}`$, $`p_N(V)\to0`$ and $`|V\cap g[1,C'N]|=o_{C'}(N)`$ uniformly in g for every fixed $`C'`$. By [Scale mass §2](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) remove labels of total original winning length $`o(1)`$ so that (1) holds on the remaining list. Avoidance still tends to zero by the winning interval argument of §1. Keep N unchanged. We may now use fresh elections.

As in [the covering argument for near-linear grids](../near-linear-grid/README.md#3-the-covering-argument), take a minimal almost-covering prefix and its decomposition into a sparse list W and structural classes. The prefix and every sublist inherit (1) and the fixed linear grid exclusions. Thus [the averaging lemma](../scale-mass/README.md#4-averaging-inside-a-set-with-few-boundary-points) still applies and the one-dimensional zero layer has negligible selected mass. The slab argument there supplies the height bound on all fixed enlarged windows in the structural presentations.

We verify the conditional moment inputs used in that proof.

1. By (2), the factorial pair of sparse winners is uniformly integrable in the limit. Indeed on $`X_q\ge k+2`$ divide (2) by k and send k to infinity after taking the upper limit. The limiting law has third factorial moment $`O(q^{-3})`$ by monotone convergence. These bounds persist for sublists and elections in a containing list by domination by the internal count. Use the [marked pair formula with fixed residues](../poisson-rows/close.md#2-a-pair-estimate-with-fixed-residues) under (1) for the exact limiting factorial pair means, including tests on separate sublists and arbitrary fixed interval scalings.
2. For the narrow-window estimate (3) of [Conditioning §1](../centered-rank-two/conditioning.md#1-inputs-to-the-prime-argument) remove coincidence events by its progression estimate and uniform integrability. Pick one witness and impose a fixed sparse count bound as there. Equation (4) applies on each full layer, since the pointwise scores then have fixed pair caps. In case of an additional containing election the scores remain admissible upon enlarging to the internal masks. This gives the required $`O_R(q^{-3})`$ upper bound independently of truncation and hence also after removing it.
3. These inputs apply to any finite union of fixed positive integral dilates of W. Indeed the energy bound follows from the Fourier triangle inequality and $`H(v,w)\le de H(dv,ew)`$ for fixed positive d and e, giving (1) there. Thus [Conditioning §2](../centered-rank-two/conditioning.md#2-changing-the-sparse-hypotheses) applies, including its coefficient observations, fixed levels and first moment on two columns. The simultaneous lift uses (1), and the centered prime estimates use only the relative orders $`O(q^{-2}),O(q^{-3})`$ as in [the earlier substitution](../near-linear-grid/README.md#2-conditional-moments-under-grid-exclusion).
4. For sharp identities on selected structural labels use (4) on the selection and its complement as in [Conditioning §§3–4](../centered-rank-two/conditioning.md#3-two-sparse-hits-and-a-structural-selection). The full window identity forces equality for both pieces in the limiting law. Here the sparse sublists keep the internal election of W. The fixed test $`b\mid n`$ on the structural numerator uses $`t'=t/b`$, the entire dilated sparse list $`bW`$ with its own internal election, and structural errors divided by b. Indeed the winner tests on sparse numerators are unchanged when all competitors are multiplied by b. Hence the sharp comparison needs only the elections allowed in (4). The same approximations and domination by the full windows give the selected line identities.

Use now [the single-grid covering contradiction](../single-grid/README.md#3-the-covering-contradiction). The separate sparse and structural winner counts X and T in the limiting law satisfy $`X+T\ge1`$ almost surely, with means $`m,t`$ satisfying $`3/2\le m+t\le2`$ by [Scale mass (2)](../scale-mass/README.md). The dilation argument using the above conditional laws gives $`m\ge1`$. On passing to limits in (3) then letting k increase, and writing w also for the limiting raw mean of W, we have

```math
\mathbb E(X)_3\le w^3-6(m-1)(w-m)
  \le (2-t)^3-6(m-1)(2-t-m)
```

by $`m\le w\le 2-t`$ and monotonicity. These are the same inputs on the sparse side as in the cited contradiction. The line law and displacement identities need only the conditional laws just verified and the unchanged structural position laws. Thus [the two-displacement certificates](../coupled-mass/counts.md#1-using-a-certificate) give $`t>5/9`$, contradicting [the return-pair bounds](../centered-rank-two/README.md#5-the-return-pair-contradiction) by the same endpoint and line estimates. This proves the theorem.

## 4. Finite checks

Use Python 3.10 or later with assertions enabled. From this directory run

```sh
python3 -IB check_lifts.py
python3 -IB check_records.py
python3 -IB check_axis.py
python3 -IB check_corrections.py
```

* [Projected marks](check_lifts.py) tests 50,189 single marks, 44,297 joint upper and 22,034 joint lower comparisons, 4,068 pair kernels and 12,203 level congruences. The samples include coprime denominators, prime powers and signed displacements.
* [Paths](check_records.py) tests 9,480 dyadic shift calculations, 83,794 edges with their prime powers and 12,000 endpoint records. These include 1,715 vanishing first coefficients.
* [Axis sections](check_axis.py) compares 4,250 exact box sections and conditional residue laws and tests 91 instances of a disappearing prime factor.
* [Corrections](check_corrections.py) checks 32,584 pointwise bounds, 8,000 group configurations, 128,247 one-plane comparisons and 15,000 examples with the full allowance across several parts.

These are finite checks of the ingredients. The proofs of the asymptotic assertions are in the chapters above. The covering argument also uses the earlier [displacement certificates](../coupled-mass/README.md) and [return-pair certificates](../return-pairs/README.md).
