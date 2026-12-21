# Products with a grid role and separated partners

[Main results and proof index](README.md)

Use the convention on lists, intervals, winners and scores of [Transfer §1](../centered-rank-two/transfer.md#1-statement). Thus the three lists have $`O(N)`$ distinct positive labels apiece, bounded by $`N^{4/3+o(1)}`$, with at least one list sparse. Every role can be raw or can use winner masks in any fixed containing list. The masks are kept when passing to sublists. At label v in role i the interval $`I_{i,v}`$ for $`N(vt-m)`$ lies in $`[-K,K]`$. Write $`\omega_{i,v}`$ for the winning fraction at v, or one at a raw role. Scores are in $`[0,1]`$, require three hits at distinct centers, and at any time upon fixing any two labels the sum over completions is at most a fixed constant.

## 1. Exterior estimate

Each role is either ordinary with a fixed grid exclusion, or a grid role partitioned into $`N^{o(1)}`$ pieces, each on some $`a[1,N^{1+o(1)}]`$. At least one grid role occurs. For each tuple of grid pieces one may retain a Cartesian product by choosing any sublist at each ordinary position, depending on the tuple. A whole product may also be omitted. Require the following for some fixed $`\rho>0`$.

* On every retained product all grid steps are pairwise separated at height $`N^\rho`$, meaning $`\max(a,b)/(a,b)\ge N^\rho`$.
* For each grid step a and each ordinary role, the union of all its sublists retained along with that grid piece satisfies [Growing (1)](growing.md#1-statement).

Suppose only scores supported on retained products are used, with

```math
\frac{\max(v_i,v_j)}{(v_i,v_j)}>N^{1+\lambda}
  \quad\text{for all }i\ne j \tag{1}
```

at each positive score for some fixed $`\lambda>0`$.

**Proposition.** The expected sum of these scores is at most

```math
\frac1{N^3}\sum_{\mathbf v\text{ in retained products}}
\prod_i |I_{i,v_i}|\omega_{i,v_i} +o(1). \tag{2}
```

The sum on the right imposes no additional pair restrictions. The error concerns the entire sum.

## 2. Pair conditions and weights

Use [Filter §§2–3](../filtered-winners/filter-transfer.md#2-the-cap-and-the-weights) with $`P=N^{1/3+o(1)}`$, $`P\ge N^{1/3}`$ and all labels at most $`NP`$. Take $`L=P^{1/\sqrt{\log\log P}}`$ and $`Z=P^{o(1)}`$ large enough to dominate $`L^A`$ times the number of all pieces, for every fixed A. Take a smaller common grid exclusion exponent $`0<\kappa<\min(.001,\rho/100,\lambda/100)`$ among ordinary roles. Fixed $`O(N)`$ size bounds and label intervals reduce to the bounds by N and fixed intervals by splitting and outer meshes as in Transfer §1, using disjointness to sum the increases in the products of means.

Use dyadic bands $`(NB_i/2,NB_i]`$ descending from $`NP`$ to include every positive integer. In each role let $`\mu_{i,e}`$ count multiples of e divided by N, and $`\mu_{i,s,B_i,e}`$ the same count on its assigned grid piece s and band, with just the band restriction for an ordinary role. Use only original labels in these counts, independently of sublist restrictions on retained products. At any pair $`i,j`$, write $`e_{ij}=(v_i,v_j)`$. Impose

```math
\mu_{i,s,B_i,e_{ij}}\ge1/Z
```

at each position of the pair. This costs $`o(1)`$ by the fixed cap and the distinct-center bound.

Indeed, for each s and band the relative number of failing pairs is at most $`Z^{-1}\sum_e\mu_{j,e}\ll L/Z`$. Also impose on the original data

```math
\max(B_i,B_j)/e_{ij}>N^\lambda
```

as allowed by (1). These requirements, the bands and the choice of retained products define admissibility. Each $`e_{ij}`$ has $`O(LZ)`$ possible values by divisor counting. Put $`g=(v_1,v_2,v_3)`$, determined by the pair gcds, $`h_i^0=B_i/g`$ and $`H_0=\max_i h_i^0`$. We have

```math
h_i^0\ge 1/Z,\qquad h_i^0\ge N^{\kappa/2}
\text{ at ordinary positions},\qquad
h_{(2)}^0>N^\lambda
```

where $`(2)`$ refers to the second largest. The first two bounds follow since at least $`N/Z`$ labels in the relevant band are multiples of g, using also the grid exclusion in the second. An ordinary label at most N may be omitted at $`o(1)`$ total cost by that exclusion. The last bound uses the pair of the two smaller heights.

Use Filter's weights $`\Omega,\mathcal U`$ with prime windows in all three positions. The positive deficits in $`\Omega`$ on the original scores have arbitrarily small total expectation by Filter §2, since the displacement parameter $`R=\max(v_i,v_j)/(N e_{ij})`$ is at least $`N^\lambda`$ on those scores. The same moment calculation with integer displacements up to $`2KR`$ applies as in [Transfer §2](../centered-rank-two/transfer.md#2-pair-omissions-and-cutoffs). Omit every prime with at least $`N\pi^{-1/2}`$ multiples in **any** full role. The disjoint prime windows can have their upper exponents taken successively as small as desired and their reciprocal masses arbitrarily large fixed constants, by further shrinking the lower endpoints.

The scores with $`\mathcal U=0`$ have negligible total expectation as the exponent $`\tau`$ of Filter (4) decreases to zero after the large-N limit. Indeed failure gives a sequence with $`\tau\to0`$ and positive total expectation. Use the primitive equation of height $`h\le 2K H_0^\tau=N^{o(1)}`$ supplied by that cutoff. The determinant argument, removal of bounded h by sparsity and rescaling $`N_*=\lfloor N/(1+K)\rfloor`$ of [Transfer §5](../centered-rank-two/transfer.md#5-short-coefficients) apply. They use only the maximum reduced entry for each pair, as in (1). In particular the primitive relation is unique up to sign and the opposite-divisor bounds hold after fixed rescaling. Use [the small central theorem](../rescaled-triples/README.md#1-statement) for $`\log h\le(\log N_*)^{1/2000}`$, and [Growing](growing.md) for the remaining range. The ordinary and translate exclusions persist with smaller fixed exponents. All restrictions here concern the full family of scores, so the growing argument does not need uniform estimates across separate pieces. This is the desired contradiction.

Thus choose $`\tau>0`$ sufficiently small and below $`\kappa/10^4`$ before fixing the prime windows. It remains to compare the uncapped product on all admissible triples with weights $`\Omega\mathcal U`$ to (2).

## 3. Modified labels and exact pair gcds

Use [Filter §3](../filtered-winners/filter-transfer.md#3-winner-expansions-and-exact-changes-of-the-filter) at each winning position, with $`a_i=1`$ at every raw one. On fixing the subpower winner divisors $`a_i`$, use $`v'_i=v_i/a_i`$ and fix all the new pair gcds $`e'_{ij}=(v'_i,v'_j)`$ as well. They divide $`e_{ij}`$ and have only subpower many choices. This fixes the new common gcd $`g'`$ too. Enforce all six pair gcds by independent complementary bit tests.

For a gcd d require both labels divisible by d, then at each prime use opposite uniform bits in the two roles. Multiply the weight by twice its assigned bit if the prime divides the corresponding quotient by d. Use independent choices for all primes and pairs. Every realized support with nonzero product has the prescribed pair gcds, the expected product is the correct indicator, and each realized weight is of subpower size. In particular all resulting supports on $`w_i=v'_i/g'`$ are primitive.

Use the filter (7)–(8) of Filter exactly, with $`h_i=B_i/(a_i g')`$, $`H=\max_i h_i`$ and $`H/H_0=N^{o(1)}`$. The powers relevant to the arithmetic comparison are

```math
\begin{aligned}
  & N^{\lambda-o(1)}\le h_{(2)}\le H\le P,\qquad
    h_i\ge N^{-o(1)},\\
  &\frac{\max(h_i,h_j)}{(w_i,w_j)}
    =\frac{\max(B_i/a_i,B_j/a_j)}{e'_{ij}}
    \ge N^{\lambda-o(1)}.
\end{aligned}\tag{3}
```

Every ordinary role retains its exclusion by multiplication back and has $`h_i\ge1`$. At a grid role write a for the original step. At least $`N/Z`$ original labels in its assigned piece and band are multiples of g, so

```math
B_i/a=N^{o(1)},\qquad g/(a,g)=N^{o(1)}
```

by the grid length and distinctness. Hence the modified labels belong to the grid of step

```math
a'=a/(a,a_i g'),\qquad  g'a'/a
\text{ of reduced height } N^{o(1)},
```

with length at most $`N^{1+o(1)}`$ and $`h_i/a'=N^{o(1)}`$. The latter ratio assertion follows since $`g'\mid g`$ and $`a_i=N^{o(1)}`$.

Grid separation persists at height $`N^{\rho-o(1)}`$ since the common factor $`g'`$ cancels. Also a translate of step $`a'`$ and length $`N^{1+\rho/2}`$ in an ordinary role j returns to a translate of step $`a_jg'a'`$ on multiplication back. Its ratio to a has subpower reduced height. Splitting the indices by the reduced denominator residue puts the original ordinary labels into $`N^{o(1)}`$ translates of step a and length at most $`N^{1+\rho}`$, each containing at most $`N^{1-\rho}`$ of them by hypothesis.

## 4. Integral comparison

With the preceding data use [Filter (9)–(11)](../filtered-winners/filter-transfer.md#4-the-filtered-tensor-estimate), placing any additional product restrictions on the individual lists at the fixed tuple. The terms with no center or one center save a fixed power of H by [the trilinear estimate](trilinear.md#1-setup). Use for example its parameter $`\rho'=\min(.001,\rho/10)`$. Apply its hierarchy to the upper exponents of the three prime windows, first for the ordinary positions and then for successive grid positions. Because of (3) each dyadic prime band has an effective exponent to base H between fixed positive bounds, and the upper bounds can be made as small as required. The lower bounds secure each saving before the next prime choice. The heights give $`H^{3-o(1)}\le N\le H^{100/\kappa}`$.

Use [Filter §7](../filtered-winners/filter-transfer.md#7-two-or-three-centers) on the other terms, with a common strip exponent chosen sufficiently small after the prime windows. Its exceptional pairs are absent by (3), taking the parameter $`\varrho=\kappa/20`$ there. All prime multiple estimates hold on the modified lists by injection back to the original labels, and the bit restrictions give exact primitivity on each realized support. The lower bound on the smallest height need only be $`H^{-o(1)}`$ here.

Indeed the common-arc restoration uses $`T_*=\min_i Q_iH/h_i\le Q_1\lesssim H`$ on ordering by height, with the two smallest offset scales comparable. Its large denominator threshold remains $`H^{1.03}`$, and the other real strip bounds are unchanged. The Poisson lengths and the majorant for the filter tail use only (3), the support comparisons of [Central (1)](../prime-window/central.md) and the prime sizes, with the same positive margins. The real strips lost by removing coordinate zero have size $`O(1/H)`$ or $`O(1/h_{(2)})`$, both fixed power savings. This proves Filter (9) for the modified labels.

Finally sum the tensor estimates and apply [Filter §8](../filtered-winners/filter-transfer.md#8-returning-to-the-winners). Every band, piece, pair gcd, common gcd, divisor and tensor choice costs in total at most a subpower, so all power errors are summable. The geometric kernel approximation costs $`O(L^{-1000})`$ times an absolute majorant of total size $`O(L^{12})+o(1)`$ calculated **after** adding the products. Indeed after averaging bits, for fixed original labels and winner divisors all pair gcds and assigned pieces are unique, and the retained Cartesian products are disjoint. The proof with absolute coefficients in that section therefore applies directly. For the signed principal term first sum the winning-mask expansions, since admissibility and the retained products concern only original data. Then drop admissibility and use smooth outer interval approximations with integrals tending to the original lengths. This gives (2) after taking the tolerance in §2 to zero.

## 5. The version with a progression

If one of the full roles is contained in a bounded-rank progression of volume $`O(N)`$, we may replace the second hypothesis of §1 by the following weaker condition. When at least one ordinary role occurs, require the translate exclusion only on a single designated pair consisting of one grid and one ordinary role. This designation is fixed among the roles. We keep pairwise separation between grid steps.

Use [the weaker trilinear estimate](trilinear.md#7-a-weaker-separation-hypothesis) at §4. The remaining change concerns $`\mathcal U=0`$ in §2. After the small central theorem it suffices to consider $`\log h\ge(\log N_*)^{1/2000}`$. The triples with ratio of largest to smallest label exceeding $`N_*^{\lambda/4}`$ have negligible score. Indeed if a positive mass occurred there, apply [Freeze preparation](../freeze/preparation.md) to those triples with the rescaled weights. Its first two sections use only the opposite-divisor bounds, the elementary gcd properties from primitivity and polynomial height. They supply an occupied band of coefficient scale $`H=N_*^{o(1)}`$ with largest and smallest labels within a factor $`H^4`$, impossible. On the remaining triples (1) implies that **both** reduced entries of every pair exceed $`N_*^{1+\lambda/2}`$. Apply [Slope-path, Theorem 1](../slope-path/README.md#1-statements) with the progression at its third position, giving a contradiction. This proves the variant.
