# A gap above three halves for Lonely Runner almost covers

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

The total retained length of a Lonely Runner almost cover exceeds $`3/2+10^{-9}`$ in the limit unless a positive fraction of the speeds fit in one short progression of multiples. The improvement follows from an obstruction for random interval coverings of the line. It uses only first and second moment bounds.

## 1. Retained length

Let $`V=V_N`$ consist of at most $`N`$ distinct positive integers. At each center $`n/v`$ on the unit circle, with $`v\in V`$ and $`n\bmod v`$, use an interval of radius $`1/(Nv)`$. Keeping only the longest interval at each distinct center preserves the union. More generally, at each distinct center select at most one label and use any subinterval of its interval. Thus take

```math
|N(vt-n)-z_{v,n}|\le r_{v,n},
  \qquad |z_{v,n}|+r_{v,n}\le1.
```

The parameters depend only on $`v`$ and $`\gcd(n,v)`$, with $`r_{v,n}>0`$ for selected entries and $`r_{v,n}=z_{v,n}=0`$ for omissions. Use all integer lifts of the selected numerators. Write $`\omega_v=v^{-1}\sum_{n\bmod v}r_{v,n}`$. The total selected length, counting overlaps, is

```math
M_N=\frac{2}{N}\sum_{v\in V}\omega_v.
```

**Theorem.** Suppose the selected intervals leave uncovered length $`o(1)`$ as $`N\to\infty`$ and

```math
\sup_{g\in\mathbb N}
\#\{v\in V:v=gj,\ 1\le j\le CN,\ j\in\mathbb N\}
  =o_C(N)\qquad\text{for every fixed }C.
\tag{1}
```

Then

```math
\boxed{\displaystyle
  \liminf_N M_N>3/2+10^{-9},\qquad
  \liminf_N |V|/N>3/4+1/(2\cdot10^9).}
```

There is no bound on speed magnitudes. This improves the [previous retained-length estimate](../turnover/README.md#1-a-strict-retained-mass-bound). It leaves the Lonely Runner conjecture open.

By a diagonal argument, there are absolute $`C,\eta>0`$ such that for all sufficiently large $`N`$, uncovered length at most $`\eta`$ and $`M_N\le3/2+10^{-9}+\eta`$ imply that some progression in (1) contains at least $`\eta N`$ labels. Otherwise choose counterexamples with $`C`$ increasing to infinity and $`\eta`$ decreasing to zero. The argument does not specify effective values of $`C,\eta`$.

## 2. The obstruction for random intervals

For a finite measure $`\nu`$ on $`[0,\infty)`$ put $`\rho(du,de)=\nu(du)\,de/2`$. Suppose $`\nu(\{0\})<1`$ and for arbitrarily long segments of the line we have random point measures of intensity $`\rho`$ whose ordered second factorial measures are bounded by $`\rho\otimes\rho`$. A point $`(u,e)`$ covers the positions $`s`$ with $`|e+su|\le1`$. If the expected uncovered fraction tends to zero then

```math
\nu([0,\infty))>3/2+10^{-9}. \tag{2}
```

One may first translate the segment and average over it. Equivalently, for every fixed centered segment one can obtain arbitrarily small expected uncovered fraction by averaging over its translates inside the long segment.

* [Stationary coverings](line.md) reduces to a single stationary process and sharpens the integrated interval bound by charging the union of the cores. Near equality would give almost disjoint cores of mean total length close to $`1/2`$ per unit of line.
* [Gaps between cores](gaps.md) orders a large family of cores and determines how the distances to successive neighbors must be distributed. Two blocks of ten centers at two frequencies give incompatible bounds on the cosine transform of the radius law.

For equal interval lengths, the [Poisson gap argument](../poisson-gaps/applications.md#a-narrow-range-of-speeds) gives a larger improvement in a narrow speed range. Here the mix of lengths is arbitrary and can include a zero-velocity component.

## 3. Choosing the speed scale

Take a subsequence achieving the liminf of $`M_N`$. Use the [scale-mass theorem](../scale-mass/README.md) on the original list. Its full intervals almost cover, so for some fixed $`C_0`$ and suitable $`B=B_N>0`$ the band $`[B,C_0 B]`$ contains more than $`53N/100`$ speeds. We may remove labels at a loss $`o(1)`$ in selected length such that the remaining list $`U`$ satisfies

```math
\#\{(v,w)\in U^2:\max(v,w)/\gcd(v,w)\le LN\}
  =o_L(N^2) \tag{3}
```

for every fixed $`L`$. Indeed the [deletion argument](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) works unchanged. For each numerator parameter there the proof bounds the number of distinct admissible centers times a common upper bound for the full interval length. At most one chosen subinterval at each center is sufficient.

Put $`u_v=v/B`$. After taking a subsequence, the empirical measures $`N^{-1}\sum_{v\in U}\delta_{u_v}`$ converge weakly on $`[0,\infty]`$. Choose $`a_N,b_N\to\infty`$ with $`a_N/b_N\to0`$ so that the intermediate labels $`a_N<u_v\le b_N`$ number $`o(N)`$, and the measures restricted to $`u_v\le a_N`$ are tight on $`[0,\infty)`$. Take pairs of continuity points increasing to infinity with ratios tending to infinity and diagonalize slowly.

The selected intervals of the slow labels $`u_v\le a_N`$ still almost cover. Indeed let $`F`$ be their uncovered set. For the fast labels $`u_v>b_N`$ take the **full** intervals, keeping just the longest at each distinct center within this fast list, and let $`Z`$ count them at uniform time. Their number of labels is at most $`47N/100`$, so $`\mathbb E Z\le47/50`$. The boundary of $`F`$ has at most $`2N a_N B`$ points, and every fast interval has length at most $`2/(N b_N B)`$. Thus [averaging over a set with few boundary points](../scale-mass/README.md#4-averaging-inside-a-set-with-few-boundary-points) gives

```math
|F|-o(1)\le\mathbb E[1_F Z]=|F|\mathbb E Z+o(1).
```

Here the intermediate labels contribute $`o(1)`$ in length and each selected fast interval lies in the union counted by $`Z`$. It follows that $`|F|=o(1)`$.

## 4. The marked limit

Use only the slow labels in $`U`$, with their existing selections. Take a further subsequence on which

```math
\chi_N=\frac2N\sum_v\frac1v\sum_{\substack{n\bmod v\\r_{v,n}>0}}
\delta_{(u_v,z_{v,n},r_{v,n})}\ \longrightarrow\ \chi
```

weakly. Tightness holds by the preceding step. For uniform $`\theta`$ on the unit circle record the points

```math
(u,z,r,e)=(u_v,z_{v,n},r_{v,n},N(v\theta-n))
```

over all integer lifts of the selected numerators. Their intensity is exactly $`\chi_N\,de/2`$. We claim that the ordered second factorial measures converge on compact windows to the square of $`\chi\,de/2`$.

Test first two rectangles, each restricting $`(u,z,r)`$ to a continuity box for $`\chi`$ and $`e`$ to a fixed bounded interval. The restrictions on the first three coordinates give allowed gcd masks. For large $`N`$ each numerator class can contribute at most one lift in the union of the two windows. Since no center was selected twice, a pair in the factorial sum uses different centers.

Apply [the marked pair estimate (6)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) to the overlap of the error windows in time. In detail, for errors in $`I,J`$ the kernel of signed center separation $`x`$ is

```math
\left|\frac I{Nv}\cap\left(x+\frac J{Nw}\right)\right|.
```

Use it on each sign, reversing the pair for the negative sign. If $`A=\max(2/(Nv),2/(Nw))`$ and $`h_*=\min(2/(Nv),2/(Nw))`$, the kernel has support in $`[-K A,K A]`$, supremum and variation $`O_K(h_*)`$, for fixed $`K`$ depending only on $`I,J`$. Its integral over the line is $`|I||J|/(N^2 vw)`$. Thus after dividing the kernel by $`h_*`$ and the argument by $`A`$, the two integrals on the right of that estimate sum to $`|I||J|/4`$. Periodization gives exactly the two overlaps on the circle for large $`N`$. The result is the product of the two means up to $`o(1)`$, as claimed. Grids of such rectangles give the convergence for continuous tests of compact support.

Take a subsequential point-process limit as in [the stationarity argument](line.md#1-passing-to-one-stationary-law). The first intensity is $`\chi\,de/2`$, and the second factorial measure is bounded above by the product. At each fixed $`s`$ a hit at time $`\theta+s/(NB)`$ is precisely a point with

```math
|e+s u-z|\le r.
```

The expected number of hits outside $`u\le U_0`$ is bounded by the mass of $`\chi_N`$ there. On $`u\le U_0`$ the hit set is compact. By almost coverage and tightness, taking $`U_0\to\infty`$ after the limit shows that the hit probability is one. Points with $`r=0`$ contribute zero at each fixed $`s`$ by the first intensity.

On $`r>0`$ map each point to $`(u/r,(e-z)/r)`$. The new intensity is $`\nu(du')\,de'/2`$ where $`\nu`$ is the image of $`r\,d\chi`$ under $`u'=u/r`$ on $`r>0`$. This gives local finiteness and preserves the product upper bound on the second factorial measure. The new velocity atom at zero has mass at most $`47/50`$, since $`r\le1`$ and the original band $`[B,C_0B]`$ excluded all but at most $`47N/100`$ labels from $`u_v<1`$. The new process covers each fixed $`s`$ with probability one. Hence (2) gives

```math
3/2+10^{-9}<\int d\nu=\int r\,d\chi
  =\lim_N\int r\,d\chi_N\le\liminf_N M_N,
```

where the liminf refers to the original sequence. Finally $`M_N\le2|V|/N`$, completing the proof.

## 5. Finite checks

Use Python 3.10 or later with the standard library.

```sh
python3 -IB check_gaps.py
```

[The script](check_gaps.py) checks the rational inequalities in the gap proof, the two error sums and the counting of pairs within and between the blocks. It also tests the deletion and gap identities on periodic configurations. These checks do not verify the limiting arguments.
