# An explicit height for stability above twice the runner count

**AI-assisted computational preprint for independent review, 17 December 2026.** [Bounded-height index](../README.md)

## 1. Stability and ordinary clearance

Let $`N`$ count the runners including the stationary observer. For a set $`V`$ of distinct positive integer speeds, write

```math
D_N(V)=\big|\{t\in\mathbb R/\mathbb Z:\ \|tv\|>1/N\ \text{for every }v\in V\}\big|,
  \qquad P_g(N)=g\{1,\ldots,N-1\}.
```

Here we use normalized length on the circle and distance to the nearest integer. Call a sequence with $`D_N(V_N)\to0`$ an **almost cover**.

**Theorem 1.** Set

```math
\boxed{C=2+10^{-10}}.
```

Suppose $`|V_N|\le N`$ and at most $`o(N)`$ speeds exceed $`CN`$ as $`N\to\infty`$. Every almost cover in this range satisfies

```math
\min_{g=1,2}|V_N\triangle P_g(N)|=o(N).
```

The exceptional speeds are unrestricted. We make no assumption on the residue digits of the speeds.

**Ordinary clearance.** There are absolute constants $`\eta>0`$ and $`N_0`$ such that the following holds for $`N\ge N_0`$ and $`|V|=N-1`$. Suppose at most $`\eta N`$ speeds lie outside

```math
\{h+gk: k\in\mathbb Z,\ 0\le k\le CN\}
```

for some integers $`h\ge0,\ g\ge1`$. Then there is a time $`t`$ with $`\|vt\|\ge1/N`$ for every $`v\in V`$. In particular the ordinary Lonely Runner bound holds for lists of height at most $`(2+10^{-10})N`$ for all sufficiently large $`N`$. Only the height coefficient is explicit.

If this corollary failed, take $`\eta\to0`$ and $`N_0\to\infty`$ to obtain counterexamples with $`N\to\infty`$ and $`o(N)`$ exceptions. These are almost covers. Adding all positive terms of the indicated progression and deleting the exceptions preserves almost coverage, since a single deletion increases $`D_N`$ by at most $`2/N`$. The [translation lemma](../replacement.md#9-translation-of-the-progression) gives $`g\mid h`$ eventually and $`h/g=o(N)`$. Thus all but $`o(N)`$ original speeds lie in $`g\{1,\ldots,\lfloor CN\rfloor\}`$, by counting the possible excess positions. Discard the $`o(N)`$ others and divide by $`g`$, which preserves the circle measure of strict clearance. Theorem 1 now applies. Restoring scale and exceptions, the original list differs by $`o(N)`$ terms from $`P_g(N)`$ or $`P_{2g}(N)`$. The [replacement theorem](../replacement.md#statement), uniform in the dilation, gives the required time. After decreasing $`\eta`$ and increasing $`N_0`$ if necessary, the same argument on lists without strict clearance gives the matching described in that theorem.

**Theorem 2.** An almost cover of at most $`N`$ speeds with only $`o(N)`$ speeds above $`7N/3`$ has the following separation property. On every subsequence on which the two normalized symmetric differences converge, the limits satisfy

```math
\begin{aligned}
  \lim |V_N\triangle P_1(N)|/N &\in\{0\}\cup(3/20,\infty),\\
  \lim |V_N\triangle P_2(N)|/N &\in\{0\}\cup(1/5,\infty).
\end{aligned}
```

Consequently, at this larger height with $`|V_N|=N-1`$, either bound $`|V_N\triangle P_1(N)|\le3N/20+o(N)`$ or $`|V_N\triangle P_2(N)|\le N/5+o(N)`$ gives ordinary clearance for all sufficiently large $`N`$. Indeed any sequence of failures of clearance is an almost cover. Extracting convergent normalized distances gives distance $`o(N)`$ from a template and the same replacement theorem applies.

## 2. Background and proof

[Dumitru and Nacu, Theorems 1.1–1.2](https://hexagonmath.org/pdf/2612.01658v1#page=2) prove ordinary clearance at a height coefficient strictly above two and stability at height $`2N`$ with $`o(N)`$ exceptions. [Peng, Theorem 1.1](https://arxiv.org/pdf/2612.20846#page=1) also proves ordinary clearance with a positive increment over two, using compositions of reflections. The [translated progression result](../replacement.md#9-translation-of-the-progression) gives a positive increment in the presence of arbitrary translations, dilations and a positive fraction of exceptions. Here we give a numerical coefficient for stability and its clearance consequence. We leave open unrestricted stability at height $`7N/3`$ and the general Lonely Runner Conjecture.

The upper and lower grids of Dumitru and Nacu, the inverse residues in [Alvarez's classification](https://github.com/Gusanidas/lonely-runner-classification), and the [row tests](../rows.md) in this repository supply the starting points. We use the [Fourier compactification](../branching.md) to work with a limiting profile. The proof proceeds in four steps.

1. [Isolate the two templates](isolation.md). An unoccupied speed label can also be used as an inverse residue. This requires positive mass in specific intervals outside the template. Comparing the distribution of the resulting lower bounds with the possible holes gives Theorem 2 and two estimates on smaller regions.
2. [Find a family of nearly complementary reflections](sampling.md). Above the actual cap, the row tests give a nonnegative surplus with small integral. Test it twice along a doubling sequence. With high probability this yields a missing denominator just below two. Reflection in that denominator nearly interchanges speeds with holes.
3. [Prove a spectral gap](spread.md). The selected denominator can depend on the speed profile. Even allowing arbitrary selection among the two candidates, one gets uniform dispersion at all frequencies except those using only real position and parity.
4. [Propagate along real intervals](propagation.md). The gap makes the profile nearly binary on each parity. One reflection center suffices to connect these two classes. The inverse tests force a directional constraint on their order, and the separation estimates then exclude every third profile.

## 3. Limiting inputs

Discard the $`o(N)`$ outliers, changing $`D_N`$ by $`o(1)`$ and the symmetric differences by $`o(N)`$. On any subsequence extract a further subsequence as in [the positive-list construction](../branching.md) and [the limiting row tests](../rows.md#4-the-limiting-tests-with-fractional-densities). A label consists of real position in units of $`N`$ and a compact component in

```math
G=\widehat{\mathbb Z}\times K
  =\prod_p\mathbb Z_p\times K
```

where $`K`$ is dual to a countable discrete rational vector space. Unweighted counting divided by $`N`$ converges locally to Lebesgue times normalized Haar measure. With the speed indicator it converges to the same measure times a profile $`0\le F\le1`$, of integral at most one, supported on real positions between zero and the chosen height coefficient. Inequalities and divisibility of labels refer respectively to the real and profinite components. Primitivity of a pair means no common prime on the profinite components.

We use these facts from the row tests.

* At a pair of labels, take the limiting zero-one marks of membership in the list for finitely many integral linear forms. Conditional on the two labels, the mark at each nonzero form has mean $`F`$ at that form, and marks at up to three pairwise nonproportional forms are independent. The assertions and the row implications hold almost everywhere in the indicated domains.
* The pure tests at height $`7/3`$ give $`F(u)+F(2u)\ge1`$ for $`0<u<1/3`$ or $`7/9<u<1`$. These and the upper row tests apply at either height in this paper because the smaller range is included in the larger.
* At a denominator $`q`$ of size between one and two with primitive inverse residue $`u`$, at least one candidate in the classes $`0,u,-u\bmod q`$ must occur. Use positive candidates within the height and take a bounded number of representatives for $`u`$.

For the last input, at the integer level take $`p u\equiv1\bmod q`$ and use the time $`p/q`$. Without those candidates every speed gives distance at least $`2/q`$, strictly above $`1/N`$ with a fixed relative margin on compact subranges below $`2N`$. Intervals of radius a small constant times $`N^{-2}`$ preserve strict clearance, since the retained speeds are $`O(N)`$. Reduced fractions in this range have spacing at least $`1/(4N^2)`$ and inverse residues have bounded multiplicity. Thus exceptions number $`o(N^2)`$ on each compact subrange. Passing to the limiting marks, trim the finitely many boundary lines and approximate primitivity by finitely many prime tests, as in [the row argument](../rows.md#4-the-limiting-tests-with-fractional-densities).

If every extracted profile is the indicator of $`[0,1]`$ or of the evens through two, Theorem 1 follows. Indeed the corresponding sets of labels have boundary of measure zero. Integrating gives the claimed small symmetric difference along each further subsequence, which suffices by contradiction.

## 4. Finite checks

With standard Python and assertions enabled, run

```sh
python3 -IB check_isolation.py
python3 -IB check_gap.py
```

The [isolation checker](check_isolation.py) bounds the two hole distributions with integer arithmetic. The [gap checker](check_gap.py) verifies the normalizing product, the cases at five, the exact integrals used in the spectral gap, and the final chain of rational inequalities. These computations cover the indicated finite steps. The proofs of the reductions and the limiting arguments are written mathematics without formal verification.
