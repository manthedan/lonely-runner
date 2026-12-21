# Reduction of conditional sparse pairs to one polynomial-size list

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

If the conditional sparse pair formula fails at arbitrary height, it fails with polynomially bounded integer speeds. It suffices to test one linear lattice, at level one and with the same symmetric error interval on every label. The reduction permits electing the least speed at each center inside the selected list.

## 1. Statement

Use [the conditional sparse pair problem](../slope-exterior/README.md#1-conditional-pairs). The list $`W_N`$ contains at most $`N`$ distinct positive integer speeds of additive energy $`o(N^3)`$. At each center keep the least speed having it, possibly in a containing list. On taking joint limits with the ordinary lattice observations $`Z`$, let $`Y_{I,J}`$ be the count of ordered winning pairs at distinct centers, with scaled errors in bounded intervals that may depend on the labels. Write $`m_I,m_J`$ for the limiting single means. The ordinary observations allow offsets, levels and countably many factors. Write $`B`$ for a factor's horizontal matrix, $`b=aB`$ for its integral speed row and $`\gamma=\gcd(b)>0`$.

Fix any $`2.70<\lambda<2.702`$ admitted in the [three-hit estimate](../central-unbounded/README.md#1-the-interval-estimate).

**Theorem.** If

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J \tag{1}
```

fails, there are, on a subsequence, a single factor, fixed $`C\ge1`$, a scale $`M\ge\|a\|`$, an exponent $`1\le\rho<\lambda`$ and a sublist

```math
V\subseteq W_N\cap[M/C,CM]
```

of positive limiting winning mean at radius $`1/N`$ with the following properties.

* Formula (1) fails on $`V`$ given only the limiting linear lattice of this factor at level one with both intervals $`[-1,1]`$, both for the original election and for the election within $`V`$.
* With $`G=\gcd(\gamma,\{v:v\in V\})`$ we have

```math
M/G=N^{\rho+o(1)},\qquad \|b/G\|\ll M/G,\qquad
\gamma/G=o(M/(NG)),\qquad
\max_{v\in V}(v/G,\gamma/G)\le N^{o(1)}. \tag{2}
```

In particular all the $`v/G`$ and all entries of $`b/G`$ are integers. For every fixed $`A,\xi>0`$,

```math
\sup_{m\in\mathbb N,\ m\le N^A}
\#\{v\in V:(m,v/G)\ge N^\xi\}=o(N). \tag{3}
```

* With the election within $`V`$, the same failure holds after dividing **all** labels of $`V`$ and the speed row $`b`$ by $`G`$. The resulting list still has energy $`o(N^3)`$ and the shape $`B`$ is unchanged.

For instance, in order to prove (1) for all lists it suffices to treat lists of comparable speeds $`N^{\rho+o(1)}`$ with $`1\le\rho<\lambda`$, (3) at $`G=1`$, and a single linear observation satisfying (2) at $`G=1`$. The gcd of its speed coefficients together with all these labels is one. The theorem leaves this polynomial range open.

There is also a sufficient condition at arbitrary height. If for each factor and each fixed $`\xi>0`$ one has

```math
\sup_{G\mid\gamma}\#\{v\in W_N:G\mid v,\
N\le v/G\le N^{\lambda-\xi}\}=o(N),
```

then (1) holds. Indeed the reduced labels in (2) exceed $`N`$ for all sufficiently large $`N`$ by the third estimate there and comparability.

## 2. Selection and normalization

Apply the [order reduction](../slope-orders/README.md#1-the-reduction), retaining its original election. In particular $`v/\gamma=a_v/d_v`$ in lowest terms has both entries bounded by a fixed power of $`N`$, $`a_v=N^{\rho+o(1)}`$ uniformly, and $`M/(N\gamma)\to\infty`$. Also $`d_v/(d_v,d_w)\le N^{o(1)}`$ uniformly for every ordered pair on that list, by [the selection in its proof](../slope-orders/README.md#3-selecting-a-group-with-small-distances).

1. [Pair projections](projection.md) compare the original winning masks on a shift orbit when the two orders on that orbit are coprime. At primes where both masks depend on the same first digit, we charge the potential gain to a divisor of the nonzero center displacement.
2. [Denominator selection](cluster.md) retains a fixed discrepancy against a centered continuous lattice test by grouping orders according to their prime powers. It controls prime sums on the numerator side even after extracting a common part of the denominators.
3. [Residual orders](residual.md) uses random subsets of primes, comparing two groups ordered by their numbers of residual primes. It retains a discrepancy bounded away from zero on a list $`V`$ for which $`D_1=\operatorname{lcm}_{v\in V}d_v`$ satisfies $`D_1/d_v\le N^{o(1)}`$ uniformly.

Thus $`G=\gamma/D_1`$ has the required gcd description,

```math
v/G=a_v D_1/d_v,\qquad (v/G,\gamma/G)=D_1/d_v.
```

This proves (2) using $`\|a\|\le M`$ and the shrinking $`B`$. The uniform divisor bound in the order reduction holds for $`a_v`$ since it divides the numerator there. It implies (3) using $`\xi/2`$ in place of $`\xi`$. Pass to joint limits. The retained discrepancy gives failure on $`V`$ with its original election and positive limiting winning mean, by [uniform integrability](../cluster-pairs/README.md#1-the-theorems) and the [unconditional pair law](../conditional-pairs/moments.md#2-the-one-line-estimate).

## 3. Enlarging the winning sets

We justify the change of election for this single linear test. Consider the two sequences of counts on the very same labels $`V`$. Every original winner remains a winner when electing within $`V`$. We show that if the conditional pair formula with the common interval were true under the latter election in a joint limit, it would be true under the former as well.

Use the [linear witness construction](../cusp-pairs/witness.md#2-construction-and-absolute-continuity) for both counts on a common diagonal. More explicitly, make the preliminary sparse deletion for the election within $`V`$ and freeze both masks when deleting labels. The deleted original count is bounded by the deleted count for the larger winning sets, so this same deletion works by [the sparse deletion and uniform integrability](../cusp-pairs/lift.md#1-setting). The subsequent [restriction on ordered pairs](../cusp-pairs/lift.md#3-a-common-restriction-for-one-product-of-tests) uses the same label gcd tests for both elections. Take the cutoff large enough for the finite lists of tests and errors for both at each stage. Thus we may use the same retained pairs and prime blocks, and designate the same primitive witness at each time. The positive finite measures of original winning pairs are termwise dominated by those of the new election on each compact window. The domination passes to their vague limits. In particular the even primitive densities for both error intervals $`[-1,1]`$ satisfy

```math
0\le h_{\mathrm{old}}\le h_{\mathrm{new}}
```

almost everywhere. The two error endpoints may be omitted by the absolute continuity of the error marginal.

By [the conditional covariance identity](../cusp-extra/scales.md#1-positivity-for-a-finite-family-of-counts) at radius one for each count separately, its conditional covariance is a constant plus the primitive lattice sum of the corresponding integrable density. The conditional first moment is constant. Thus if the conditional pair formula held for the new election, its primitive sum would be constant almost surely. The [primitive incidence calculation](../cusp-extra/scales.md#3-selecting-a-band) forces $`h_{\mathrm{new}}=0`$. Hence $`h_{\mathrm{old}}=0`$, giving the conditional pair formula for the original election by the same identity and the unconditional pair law. This proves the required implication.

Finally, with the election within $`V`$, change time to $`Gt`$ modulo one. The conditions on hits, centers, least labels and the level-one linear lattice agree exactly with those for $`V/G`$ and $`b/G`$ at the new time. For example the center $`m/v`$ maps to $`m/(v/G)`$ before reduction modulo one, and every label is divisible by $`G`$. Uniform time remains uniform. Additive energy is preserved by a common dilation and the absence of bounded relations for a single linear factor is unchanged. This completes the reduction.

## 4. Finite checks

Run [the arithmetic checker](check_standard.py) on Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_standard.py
```

It tests 8,950 pairs of projected indices with nonzero displacement, including 123 simultaneous prime roots. It checks 80,550 mask comparisons, of which 14,735 have joint weight strictly above the unadjusted product. It also checks 70,200 denominator profiles, 842,400 coordinate cuts and 4,448 cases of selecting prime subsets. These tests illustrate finite steps. The limiting estimates are proved above.

OpenAI Codex and collaborating AI agents developed this argument and checker under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
