# Arbitrary selections from a translated progression

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

At the conjectured radius in Lonely Runner, removing an arbitrary selection from one translated arithmetic progression of length $`O(N)`$ leaves a constraint on the other speeds. If the original list almost covers the circle, then either a positive proportion of it lies on a short grid, or the remaining speeds have large additive energy or many pairs of small reduced height. In the small-pair case we also find a grid among the remaining speeds. The result applies at arbitrary heights.

The main input is a conditional moment theorem. We allow an arbitrary color at every index of the progression. The observation keeps these colors at every lattice point. An index bit can, for example, say whether its speed was selected. The moment formulas require only that the shortest scaled relation of the step and offset tend to infinity. We also give a joint version with other factors and an [extension for two growing sides](two-rows.md).

## 1. One translated progression

Take the [arbitrary index color setup](../ray-colors/README.md#1-setup) in horizontal dimension one with one offset. Thus for integer step $`g\ne0`$ and integer offset $`h`$ the points at time $`t`$ are

```math
(j/N,\ N((gj+hk)t+n),\ k),\qquad j,n,k\in\mathbb Z.
```

Give arbitrary deterministic colors to the indices $`(j,k)`$ in a fixed compact metrizable space, independently of $`n`$. The observation $`\mathcal O`$ keeps the lattice with these colors at all columns, allowing rational columns and all congruence levels as in [the observation model](../index-colors/observations.md). The only relation condition needed in this presentation is

```math
Q=\max\left(\frac{|g|}{\gcd(g,h)},
  \frac{|h|}{N\gcd(g,h)}\right)\to\infty. \tag{1}
```

This says precisely that there is no nonzero bounded scaled relation on the indices in this presentation.

Take a list $`W`$ of at most $`N`$ distinct positive integers with

```math
E_+(W)=\#\{(a,b,c,d)\in W^4:a+b=c+d\}=o(N^3).
```

At each rational center retain only the smallest speed supplying it, either in $`W`$ or in a prescribed containing list. Write $`\omega_v`$ for the fraction of centers won by $`v`$. Keep this election fixed when using deterministic intervals $`I_v,J_v\subset[-K,K]`$ at each label, where $`K`$ is fixed and empty intervals are allowed. At uniform time modulo $`N!`$, count winning hits from $`W`$ with $`N(vt-n)\in I_v`$, obtaining $`X`$. Let $`Y`$ count ordered pairs of distinct winning hits with the two interval tests in order. The two single means are

```math
\mu_I=\frac1N\sum_{v\in W}\omega_v|I_v|,\qquad
\mu_J=\frac1N\sum_{v\in W}\omega_v|J_v|.
```

**Theorem.** Under (1), in every joint weak limit with convergent means and the indicated colored observation,

```math
\mathbb E[X\mid\mathcal O]=\lim\mu_I.
```

For $`Y`$ impose the [pair hypotheses](../marked-pairs/README.md#1-the-result), namely polynomially bounded speeds in $`W`$ and in every fixed observation window, and

```math
\#\{(v,w)\in W^2:\max(v,w)/\gcd(v,w)<N^{\beta-\eta_N}\}
  =o(N^2)
```

for some $`\eta_N\downarrow0`$, with the [branch exponent](../branches/README.md#1-a-bound-for-weighted-triples) $`\beta=2.71397957871768\ldots`$. Then

```math
\mathbb E[Y\mid\mathcal O]=\lim\mu_I\mu_J.
```

Neither moment formula requires almost coverage. The formulas determine these conditional moments, leaving the rest of the conditional law open.

## 2. Joint version

We give a version allowing the other types of factor in [the short-relation theorem](../single-kernel/README.md). In a finite family one may prescribe in some factors the horizontal relations allowed there, including its stronger range and the [two-row extension](two-rows.md), and in some other factors the following translated relation. The factor has one step $`g\ne0`$ and one offset $`h`$, with

```math
A=|g|/\gcd(g,h),\qquad
B=\operatorname{sgn}(g)h/\gcd(g,h),\qquad
Q=\max(A,|B|/N)\to\infty,\qquad Q=o(N).
```

Prescribe the one relation $`(B,-A)`$ in this block. In the remaining factors prescribe no relations. Let $`\mathcal H`$ be the direct sum of the prescribed lattices. Write $`c`$ for the combined integral row of steps and offsets. In each horizontal coordinate $`L_j`$ is the reciprocal length of the corresponding reduced basis column, so $`L_j=N`$ for a translated factor. Keep the joint requirement that for some fixed $`\delta>0`$ any relation $`c z=0`$ with $`z`$ integral and $`|z_j|\le\delta N L_j`$ lies in $`\mathcal H`$, using $`L_j=1`$ on offsets. Then both conditional formulas hold with the colored observations of all the factors. As usual one can increase finite systems to obtain the countable statement provided each finite system meets these hypotheses. In the single-factor theorem of §1 one can pass to a further subsequence where either $`Q/N`$ is bounded below, covered by [the critical case](../shorter-colors/README.md), or $`Q=o(N)`$, covered by this joint version.

### Proof

Use Haar phases on the subtorus annihilating $`\mathcal H`$ as an auxiliary law. These are independent across factors, since the prescribed lattices are supported separately. In a translated factor the auxiliary phases are exactly $`(At,Bt)`$ modulo any fixed level for a uniform scalar $`t`$ at that level. They have the ordinary and nilpotent coefficient laws by (1). At higher fixed levels these laws project consistently to lower ones. The two new properties needed for this auxiliary law are proved in the following chapters.

* [Bilinear increments](averages.md) uses quantitative concatenation for box norms, then reverses the bilinear variables when the step parameter is larger than the number of available shifts.
* [The frame formula](frames.md) gives the bounded single-form estimates for nilmanifold approximation and proves cancellation on an isolated affine column.
* [The offset fiber](fiber.md) proves cancellation on an isolated linear column, with all other affine or linear colors arbitrary.

We explain explicitly why this suffices for the [transfer proof](../single-kernel/transfer.md), since our new relations involve offsets. The absence of bounded scaled relations follows in every prescribed block, as does noncomparability across blocks. For a translated block the normalized relation vector in the diagonal scaling used for smoothing has size $`O(Q/N)=o(1)`$. Thus all the quotient frequency separation and density bounds there hold. The replacement of the unweighted law for the needed upper estimates uses only the common modulus of continuity of the frame weights. The perturbations never change the original horizontal indices or layers. The independent estimates for the other factors are unchanged.

The high-divisibility shift step takes place at fixed primes. Translation by the actual divided row preserves the auxiliary subtorus since $`c`$ annihilates every prescribed relation. On a finer fixed ordinary cover the horizontal forms in the common charts are the same rational forms as in [the proof for changed columns](../ray-colors/shifts.md#2-changed-columns). Each comparison with an isolated residual therefore cancels by the properties just proved. The shift probability estimate uses only the ordinary unweighted law. In the surviving-column induction a translated block can be dropped, retained, or restricted to its linear part alone. In the last case keep no prescribed relation in that block. Indeed the original prescribed relation has nonzero offset coordinate, so a relation with that coordinate zero cannot use it. Changing the sign of the offset only changes the sign convention in its relation. Thus the joint exclusion outside the prescribed span persists. The projected coefficient tests and unweighted approximations on the actual data work as in [the surviving-column argument](../ray-colors/shifts.md#3-the-surviving-columns).

Finally the ordinary prime lines at the extra levels are independent across distinct new primes conditionally on the old ordinary level alone. On a fixed finite prime block each transformed chart test uses fixed rational changes of columns from the source chart, on a sufficiently fine ordinary cover. The cancellation just proved permits the same [prime graph argument](../ray-colors/primes.md#2-controlling-the-sixth-moment) and [smoothed maximal estimate](../shorter-colors/README.md#4-a-smoothed-prime-block). In particular it requires cancellation with arbitrary remaining colors, including additional affine colors on coincident lines at other primes, which is supplied by the new decomposition in [the linear-column proof](fiber.md#3-cancellation-on-a-linear-line). The prime identities and old-window errors use the original counts and ordinary observations only. Thus the [same final estimates](../shorter-colors/README.md#5-returning-to-the-actual-counts) prove both conclusions including the pair induction step. This proves the theorem.

## 3. Consequence for almost covers

Let $`V`$ consist of at most $`N`$ distinct positive integers. Call it an almost cover if, for uniform time modulo one,

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for every }v\in V)\longrightarrow0.
```

Write $`g[L]=\{gj:1\le j\le L,\ j\in\mathbb Z\}`$ and $`H(v,w)=\max(v,w)/\gcd(v,w)`$.

**Corollary.** Suppose $`V`$ almost covers and $`\sup_{g\ge1}|V\cap g[CN]|=o_C(N)`$ for every fixed $`C`$, where $`g`$ is integral. Remove **any subset** of the intersection of $`V`$ with one translated progression of length $`O(N)`$, leaving $`W`$. If $`E_+(W)=o(N^3)`$, then some constants $`c>0`$, $`C<\infty`$ satisfy, for all sufficiently large $`N`$,

```math
\begin{aligned}
  \#\{(v,w)\in W^2:H(v,w)\le N^{\beta-c}\}&\ge cN^2,\\
  \max_{g\ge1}|W\cap g[N^{\beta-c}]|&\ge
    N\exp(-C\log N/\log\log N).
\end{aligned}
```

[Small pairs among the remaining speeds](outside.md) proves this with no bound on the speeds, step or offset. It gives a uniform version and extends the conclusion to simultaneous selections in §2 and to [nested floor selections](../nil-marks/README.md#1-a-sparse-majority). The proof conditions on avoiding the removed labels at one or two times. The only pair-height test needed in the moment argument concerns $`W`$. The height reduction preserves the relevant observations by clearing a bounded set of denominators.

The results leave open the conjectured separation for general lists.

## 4. Finite checks

Run the three standalone scripts with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_outside.py
python3 -IB check_rows.py
python3 -IB check_translated.py
```

* [Height reduction](check_outside.py) checks 37,968 translated congruence and relation cases, 34,976 surviving layers and 99,840 joint comparisons of shifted absence and winning errors on prefixes.
* [Two horizontal rows](check_rows.py) checks 78,000 row moves, 7,616 reversed moves, 6,240 four-step matrices of full rank and 14,336 instances of the box norm contraction.
* [Translated frames](check_translated.py) checks 4,752 frame and lift cases, 160,230 increments preserving an affine constraint and 12,000 reversed increments.

The arithmetic in these checks is exact. The limiting results use the proofs above.
