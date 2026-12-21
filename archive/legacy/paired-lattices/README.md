# A prime-index lattice obstruction and the multiplier range beyond 10/27

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

## 1. Result

**Theorem.** There is an absolute $`\epsilon>0`$ such that the graph theorem and both applications in [Finer Rows §1](../finer-rows/README.md#1-results) hold at

```math
\alpha=10/27+\epsilon.
```

The gain here is qualitative.

In particular, let $`1\le h,P\le N^{\alpha+o(1)}`$, $`K=hP^2`$, $`Y=Nh`$, $`X=PY`$. Use $`\lesssim,\gtrsim,\asymp_*`$ for bounds allowing uniform factors $`N^{o(1)}`$. Take $`\asymp_*K`$ points $`x`$ on the circle with spacing $`\gtrsim1/X`$ satisfying the assignment bound

```math
\#\{x:\ |x-b/e|\le U/X\text{ for some }(e,U),\ b\in\mathbb Z\}
  \lesssim N^{-c_0}\left(K+\sum_{(e,U)}eU\right)
```

for some fixed $`c_0>0`$ and every finite family of pairs of positive integers $`e`$ and real numbers $`U\ge1`$. In a partition into equal bins of width $`\asymp_*1/Y`$, choose $`\lesssim h\ell^2`$ bins with $`1\le\ell\lesssim P`$. If each point has $`\gtrsim\ell`$ different positive integer multipliers of size $`\asymp_* P`$ taking it into a chosen bin, then $`\ell\lesssim1`$.

As in the cited statement, for sets $`V`$ of at most $`N`$ distinct positive integer speeds in $`[1,N^{1+\alpha}]`$ with additive energy at most $`N^{3-\kappa}`$ for fixed $`\kappa>0`$, the expected number of ordered triples of hits at distinct centers for radius $`1/N`$ is $`(2|V|/N)^3+o(1)`$ and the probability of no hit stays bounded below. The transfer and weighted one-list application there apply unchanged by taking $`1/\alpha>2.6`$. The unrestricted single-grid and exact Lonely Runner questions remain open.

**Single-grid corollary.** After decreasing $`\epsilon>0`$ if needed, [Explicit Grid, Theorems 1 and 3](../explicit-grid/README.md#1-concentration) hold with $`37/27`$ replaced by $`37/27+\epsilon`$. In particular let $`s<37/27+\epsilon`$ be fixed. For an almost cover $`V`$ of at most $`N`$ distinct positive integers, suppose only $`o(N^3)`$ triples have all three pair heights above $`N^s`$. This includes $`\max V/\gcd V\le N^s`$. Then for every prescribed $`H_N\to\infty`$,

```math
\min_{g\in\mathbb Z_{>0}}p_N\big(V\cap g[N H_N]\big)
  \longrightarrow0
```

in the notation there.

Indeed take $`\alpha=10/27+\epsilon`$ with $`1/\alpha>2.69`$. Use the graph theorem and both applications above in [the angular substitution](../explicit-grid/README.md#2-using-the-angular-estimate). At $`H^{1/\alpha}\le N`$ use $`N\ge H^{2.69}`$, giving $`H^2/N\le H^{-.69}`$ and $`H^5/N^2\le H^{-.38}`$. For Conditional Peaks use $`h_1 M\le H^2\le N^{2\alpha}<N^{3/4}`$. These bounds leave the required fixed power gaps. For any $`0<\alpha_0<\alpha`$ the subpower enlargement from $`H\le N^{\alpha_0}`$ still gives $`H'\le N^\alpha`$ eventually. In the positive-power normal cutoff, $`0<\gamma\le.9\theta`$ and $`\theta\le\alpha_0`$ give $`1+\gamma<1+\theta<1+\alpha`$, as required for the one-list application. Thus Lemma 2 there holds with these parameters. In [the pair-height argument](../explicit-grid/README.md#3-the-pair-height-obstruction) take any $`15/11<a<37/27+\epsilon`$ and choose $`a<A<1+\alpha_0<1+\alpha`$, keeping the upper exponents unchanged. This gives Theorem 3 there with the enlarged range. Choosing $`a>s`$ gives the corollary.

## 2. Strategy

Use the notation and equation numbers of [Finer Rows](../finer-rows/README.md). Its initial counts remain valid with one change, a [stronger comparison when there are few right vertices](ranges.md#2-few-right-vertices). In its only remaining case we take a limit in the exponents. The graph exclusion at (13) has a uniform power saving in this limit.

* At equality in the first pairing estimate, a [planar lattice argument](lattices.md) rules out many prime-index sublattices carrying nearly maximal sets of primitive vectors from one small set. It uses a subset with few differences and a count of possible short basis vectors. This forces [one set of exponents and repeated residues](improvement.md).
* Lift the repeated residues one more time to obtain finer rows $`w`$. The projection [to the original selected bins](projection.md) shows that the number of groups at one $`w`$ can be taken subpower. This step uses the counts over all systems of two primes before fixing one system.
* In the new graph [start and end at the coarser vertices](reverse.md). Four steps now give a rational assignment there. It returns to the prohibited congruences at (13).


## 3. Checks

With Python 3.10 or later and assertions enabled run

~~~sh
python3 -IB check.py
python3 -IB check_lattices.py
~~~

The [projection and traversal tests](check.py) check 3,013 occupied preimage cells, 3,604 diagonal terms and 2,074 cross terms. At 31 projected cells they check 56,178 legs, 36,358 with nonzero residues, and 6,238 finer cells admitting more than one prime. They also test 18,584 reversed paths, including 10,688 with both exception flags and 1,044 records independent from the first at their endpoints.

The [lattice checks](check_lattices.py) include 13,305 three-prime tests, 10,123 two-prime classes, 6,065 nonsingletons and 18,803 pairs. They exercise 129,694 starts, 91,696 hits and 17,062 triples with 1,098 short-side cases, as well as 161 box points, 73 equal-image pairs and 6,216 quotient tests with 5,328 nonzero shifts. These diagnostics are separate from the limiting arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
