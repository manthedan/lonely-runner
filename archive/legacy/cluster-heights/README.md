# Joint high counts at larger label heights

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

The radius and count threshold determine two parameters. If the radius is $`1/M`$ and the threshold is $`A N/M`$, we need a bound on the quotient $`L=M/A`$. The radius itself may be polynomially small. We extend [the common progression characterization](../cluster-planes/README.md#1-the-characterization) up to label heights $`N^{5/3-\epsilon}`$.

## 1. The result

Write $`\lesssim,\gtrsim,\asymp_*`$ for comparisons allowing uniform factors $`N^{o(1)}`$ in sequences as $`N\to\infty`$. Use $`[a]`$ for a limiting exponent $`\lim\log_N |a|`$ after passage to a subsequence.

Fix $`0<\epsilon<1/10`$, $`C>1`$ and a positive integer $`k`$. Let $`\alpha`$ be the absolute constant in [Active Lifts](../active-lifts/README.md#1-results), $`4/11<\alpha<.37`$. For each $`1\le i\le k`$ take

```math
1\le h_i\le N^{2/3-\epsilon},\quad
Y_i=Nh_i,\quad V_i\subset[Y_i/2,Y_i]\cap\mathbb Z,\quad |V_i|\le N,
```

```math
N^\epsilon\le A_i\le M_i\le N^C,\qquad
L_i=M_i/A_i,\qquad \sigma_i=L_i/(N A_i^2),
  \qquad \sigma=\Big(\prod_i \sigma_i\Big)^{1/k}.
```

Assume in each role at least one line of the table, with both bounds on that line. The roles may use different lines.

| Bound on $`h_i`$ | Bound on $`L_i`$ |
| --- | --- |
| $`N^{2/3-\epsilon}`$ | $`N^{5/14-\epsilon}`$ |
| $`N^{5/11}`$ | $`N^{4/11-\epsilon}`$ |
| $`N^\alpha`$ | $`N^\alpha`$ |
| $`N^{1/8}`$ | $`N^{3/8-\epsilon}`$ |

At uniform $`t\bmod1`$ choose a real lift. Count the pairs $`(v,n)\in V_i\times\mathbb Z`$ with $`|v t-n|\le 1/M_i`$. Let $`T_i(t)`$ be the count remaining after deleting all pairs at a most frequent center $`n/v`$ in that role. Use zero when the count is empty. These counts are periodic.

**Theorem 1.** The following are equivalent.

1. There exist measurable time sets $`E`$ with

```math
|E|\gtrsim\sigma,\qquad T_i(t)\gtrsim N/L_i\quad(t\in E,\ 1\le i\le k). \tag{1}
```

2. Writing $`h,A,M`$ for the respective maxima over roles, we have

```math
h_i\asymp_* h,\qquad A_i\asymp_* A,\qquad M_i\asymp_* M,\qquad A\lesssim h. \tag{2}
```

There is a single progression

```math
\{a x+b y:\ x,y\in\mathbb Z,\ |x|\le I,\ |y|\le J\},\qquad
I\ge J\ge1,\quad I J\asymp_*N,\quad \max(|a|I,|b|J)\lesssim Nh \tag{3}
```

with nonzero integer steps $`a,b`$, containing $`\gtrsim N`$ labels of each $`V_i`$ represented with $`y\ne0`$. For some $`R\asymp_* A`$, the map $`(x,y)\mapsto a x+b y`$ is injective even with bounds $`RI,RJ`$ in place of $`I,J`$.

In particular a power discrepancy among the scales in (2) forces a power saving over $`\sigma`$. The same follows if for every progression as in (3) with the volume and step upper bounds relaxed by $`N^\kappa`$ and properness required at $`\max(1,A N^{-\kappa})`$, some role has fewer than $`N^{1-\kappa}`$ labels represented with $`y\ne0`$, for fixed $`\kappa>0`$. Indeed, if

```math
\Pr\{T_i(t)\ge N^{-\delta}N/L_i\ \text{for every }i\}
  \le N^{-\delta}\sigma
```

failed to hold eventually for every sufficiently small fixed $`\delta>0`$, one could take $`\delta\downarrow0`$ on a violating subsequence, giving (1).

## 2. Proof guide

* [From raw counts to congruences](samples.md) uses the graph theorem at multiplier scale $`L_i`$ and a second path test for large common divisors.
* [A product estimate](sieve.md) extends the planar sieve at rough moduli to prime powers. [Predicting one extra digit](prediction.md) uses that estimate on products of congruence tests at any $`h_i\le N^{2/3-\epsilon}`$.
* [Passage to a common progression](boxes.md) checks the remaining estimates in the common progression argument at the new scales.

## 3. Additional counts and Fourier sums

[Proposition 3](axis.md) allows additional lists on which a *single* center must carry $`\gtrsim N/L`$ hits, at a common level and radius. Those lists force a subpower short side and many labels on the long axis. The proof counts the two coordinate errors in order to handle very different label sizes.

[Corollary 4](fourier.md) treats a smooth cubic integral by subtracting the center of maximum absolute Poisson mass. It works even for $`h_i M_i>N`$, where neighborhoods of different centers can overlap. The square and cubic estimates there hold at arbitrary polynomial heights. The inverse conclusion for the residual terms uses the table at the ratio of the multiplier bound to the imposed minimum large level.

The unrestricted single-grid question and the Lonely Runner conjecture remain open.

## 4. Checks

With Python 3.10 or later and assertions enabled run

```sh
python3 -IB check.py
```

The [diagnostics](check.py) check 10,322 restriction classes including 25,866 lifts and 6,583 zero extensions, with 83 total squared norm comparisons. They check 101,130 predicted digits and 59 bounds for sums of the resulting tests. They count differences for 246,016 pairs of grid points, checking 17,983 unequal-center overlap bounds. The scale check covers 23,681 parameter choices with product lengths up to 200. These checks address finite identities. The limiting conclusions use the written arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
