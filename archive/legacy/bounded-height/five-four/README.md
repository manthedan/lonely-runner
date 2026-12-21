# A quarter of the mass from four unit sums

**AI-assisted computational preprint for independent review, 17 December 2026.** For powers of five we prove a residue weighting theorem using four allowed unit sums. It gives [uniform averaging](#averaging) under a class condition restricted to ranks between $`60.16\%`$ and $`68\%`$. Our sufficient configurations are forced above $`50.2\%`$ of the units when all four classes occur. An [example](#near-the-half-density-threshold) avoids them with just one point fewer than half of the units. The proof uses integer certificates and written arguments. It has no Lean verification.

## Four sums

For the [finite question](../README.md#a-finite-question) on $`G=\mathbb Z/(5n)`$, with $`n`$ any power of five, suppose $`E`$ contains one of

```math
z+\{-1,1,2,3\}h,\qquad z+\{1,2,3,4\}h,
  \qquad z\equiv0\pmod5,\quad5\nmid h. \tag{1}
```

Then the law assigning mass $`1/4`$ to the multiples of five is feasible, uniformly within the multiples and within the units. This uses just the indicated four sums. These are sufficient configurations in the finite weighting problem. The unrestricted runner application at height $`7N/3`$ remains open here.

## The local certificates

Use the [path and context argument](../five-progressions/history.md). After multiplying all labels by a unit, take $`h\equiv1\pmod5`$. In its notation take a single term, $`v_0=4/3`$, $`v_i=1`$ at other first digits, $`k=5`$, $`I=\{-2,-1,0,1,2\}`$, one past and one future symbol. The data for the two alternatives are

```math
\begin{array}{c|c|c|c}
  & q & e=q\bmod5 & S=\{i:q+ih\text{ used}\}\\
  \hline
  \text{gapped}& z+h & 1 & \{-2,0,1,2\}\\
  \text{straight}& z+2h & 2 & \{-1,0,1,2\}.
\end{array}
```

Use $`\sum_{r=0}^4\int d\mu_r(x)`$ as the average, where $`\mu_r`$ is uniform in first digit $`r`$. On each arc prescribe $`\alpha_r=\beta_r=v_r`$ and constant zero. For occupied sites $`a_i,b_j`$ in the two words, mark the double $`i`$ and difference $`i+j`$ when $`i-j\in S`$. All corresponding sums are units so every such pair is primitive. In a pure step additionally mark every occupied double as usual. Normalize nonnegative terminal prices by

```math
\sum_{r,j:\ e-2r-j\equiv s\bmod5} d_{r,j}=v_s.
```

These normalizations ensure the local cost averages to $`L`$ and the final price averages to at most $`M(D)`$. Use the same three shifts, monotone functions, gradients, local inequalities and telescoping as in the path argument. Normalizing by $`4+4/3`$ gives the asserted law.

The [checker](check.py) reads [gapped.gz](gapped.gz) and [straight.gz](straight.gz) in the order described in the path argument. It reconstructs all arcs, and checks monotonicity, the normalizations, and every binary word inequality with integer arithmetic. Run with standard Python.

```sh
python3 -IB check.py
```

Expected output

```text
Contexts 22 arcs 48
Verified 245760 inequalities. Denominator 3000000000000
Contexts 22 arcs 48
Verified 245760 inequalities. Denominator 3000000000000
Checked 130200 pattern exclusions and averaging margin 1/206250
```

## A sufficient condition on the number of unit sums

The [four-term configuration theorem](moments/README.md) proves (1) for every power of five $`n`$ whenever $`E`$ meets each of the four unit classes modulo five and contains more than $`2n+n/125`$ units. Thus the law of mass $`1/4`$ follows for every such $`E`$. In particular the count is automatic when $`|E|/(5n)>376/625=.6016`$.

For the configuration theorem use [the small-order test](order125.md), followed by the two integer checks in [moments](moments/README.md). These checks and the two word certificates above suffice for the full conclusion.

## Near the half-density threshold

There are $`4n`$ units. The configuration theorem applies above a fraction $`251/500`$ of them, provided that each of the four nonzero classes occurs. The fraction cannot be reduced below $`1/2`$ uniformly over $`n`$. In fact the following special case admits an exact answer.

**Proposition.** Suppose $`n\ge5`$. Among sets meeting all four nonzero classes and having a singleton in at least one of them, the largest number of units compatible with avoiding both patterns (1) is $`2n-1`$. More generally if the smallest nonzero class has size $`m\ge1`$, avoidance implies at most $`2n+m-2`$ units.

For the example take the two points $`1,2`$ and all the labels congruent to $`3`$ or $`4`$ except $`3,4/3,3/2`$. Fractions are taken modulo $`5n`$. The six orientations in [Section 2](moments/#2-common-triples-in-three-orientations) prescribe the following pairs in the last two classes when the first two points are fixed to $`1,2`$,

```math
(3,4),\quad (3,-1),\quad (1/2,3/2),\quad
(3,3/2),\quad (4/3,2/3),\quad (7/4,3/2).
```

Each pair meets the omitted list. The sizes of the four classes are $`1,1,n-2,n-1`$. Any set of multiples of five may be added.

For the bound fix a point in a class of size $`m`$ and call it the anchor. Let $`H_j`$ denote the omissions in each of the three other classes. Write $`e=\sum_j|H_j|-n`$. We prove $`e\ge2`$.

Fix one of these three classes $`j`$. By [the common triples argument](moments/#2-common-triples-in-three-orientations), there are three orientations in which the two remaining entries agree as we vary the progression through the anchor. Each of the two entries separately runs once through its class. The three alternatives on row $`j`$ are dilations of each other about the anchor. By [the ratio calculation](moments/#4-a-spectral-inequality-at-an-anchor), each nontrivial ratio is $`1`$ modulo five and is different from $`1`$ modulo 25. Therefore in at least

```math
n-\sum_{k\ne j}|H_k|=|H_j|-e
```

of the progressions all three alternatives must be in $`H_j`$, since neither of the other two entries is missing.

Each nontrivial dilation acts as a single cycle of length $`n`$ on row $`j`$. Indeed, differences from the anchor are units, and raising the ratio to the fifth power increases the valuation of its difference from one by exactly one, by the binomial theorem. The two dilations from the first alternative to the others commute and hence are distinct nonidentity powers of the same cycle.

On this cycle a nonempty set $`X`$ and its two translates, by one step and by any other nonzero step, have union of size at least $`\min(n,|X|+2)`$. If the one-step translate adds just one point then $`X`$ is a single consecutive run. Unless the first two runs already cover the cycle, the only translates of $`X`$ inside their union start at its first two points. Apply this to the available entries of row $`j`$, using inverse dilations. At most $`(|H_j|-2)_+`$ progressions have all three alternatives omitted. Thus $`e\ge\min(2,|H_j|)`$ for each $`j`$. If $`e<2`$, all three omission counts are at most one, contradicting their sum $`n+e\ge5`$. This proves the bound.

The example obstructs these two configurations. It does not establish failure of the weight law without them.

## Averaging

The two requirements of the [finite question](../README.md#a-finite-question) hold at every power of five for a family $`|E_k|=k`$ if **all four nonzero classes occur at every rank**

```math
\frac{376}{625}<x=\frac{k}{5n}\le\frac{17}{25}.
```

No condition is needed at other ranks, even if all sets with $`k\le n`$ consist entirely of multiples of five. The sets need not be nested.

Indeed, use as baseline the [uniform law if a unit occurs and the uniform law on units otherwise](../five-counts/README.md#6-averaging-across-ranks). Its average mass on multiples of five is $`(1-r)/5`$ where $`r\le1/5`$ is the fraction of all ranks with no unit. At the upper ranks increase the mass to the following values.

| Range of $`x`$ | Mass | Reason |
| --- | --- | --- |
| $`376/625<x\le78/125`$ | $`1/4`$ | The configuration theorem above |
| $`78/125<x\le17/25`$ | $`4/15`$ | [Progression tests](../five-progressions/) |
| $`17/25<x\le18/25`$ | $`4/15`$ | [Count tables](../five-counts/) |
| $`18/25<x\le4/5`$ | $`3/11`$ | [Matched steps](../five-matches/) |
| $`4/5<x\le1`$ | $`1/3`$ | [Matched steps](../five-matches/) |

In the second line, if the zero class is absent, the unit test in the same reference gives $`3/11`$, reducible toward $`1/5`$ by convexity. The increase is a nondecreasing step function. Its right endpoint sum divided by $`5n`$ is at least its integral,

```math
\frac{78/125-376/625}{20}
  +\frac{18/25-78/125}{15}
  +\frac{2}{25}\left(\frac3{11}-\frac15\right)
  +\frac15\left(\frac13-\frac15\right)
  =\frac1{25}+\frac1{206250}.
```

The baseline shortfall is $`r/5\le1/25`$. Interpolate with the baseline laws to reach exactly $`1/5`$ on average. All laws are uniform within each part, so this gives the uniform average. Each law puts at least $`2/3`$ of its mass on units, giving the second requirement with $`b_\delta=2\delta/3`$.

More generally let $`f_1,f_2,f_3`$ be fractions of **all** ranks which miss a nonzero class and belong to the respective intervals

```math
(376/625,78/125],\qquad (78/125,16/25],\qquad (16/25,17/25].
```

The same conclusion holds whenever

```math
\frac{f_1}{20}+\frac{f_2}{15}+\frac{f_3}{135}
  \le\frac{1/5-r}{5}+\frac1{206250}.
```

Use the baseline at the exceptional ranks in the first two intervals and [coupled rounding](../five-paired/) with mass $`7/27`$ in the last. These replacements subtract at most the left side from the average. This argument still leaves arbitrary families on powers of five open.

OpenAI Codex and collaborating AI agents developed the arguments and certificates under human direction. The code is covered by the [repository license](../../../../LICENSE). The written mathematics is excluded.
