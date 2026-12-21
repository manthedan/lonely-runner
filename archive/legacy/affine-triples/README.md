# Short integer vectors orthogonal to the normal of three returns

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Three speeds and the three numerators of simultaneous hits at different centers determine a primitive normal vector. We show that, with bounded scores for completing any pair, almost none of the mass at growing normal height can have a short vector orthogonal to that normal with all entries nonzero. This includes collinear triples of the points formed by plotting the numerators against the speeds. The speeds can have arbitrary size. We first give a weighted result on a finite subset of the rational line.

## 1. A weighted relation on the rational line

Let $`V`$ be a set of $`n`$ distinct rationals. For each three-element subset $`E=\{x,y,z\}`$ let $`b_E`$ be the unique primitive integral relation, up to overall sign, satisfying

```math
b_x+b_y+b_z=0,\qquad b_x x+b_y y+b_z z=0.
```

Here primitive means the entries have gcd one. Each entry is nonzero. Write $`h_E=\max_{i\in E}|b_i|`$. Assign nonnegative weights satisfying, for every distinct $`y,z\in V`$ and every positive integer $`d`$,

```math
\sum_{x\in V\setminus\{y,z\}:\ d\mid b_x}
w(\{x,y,z\})\le 1/d. \tag{1}
```

In this sum the coefficient always refers to that triple.

**Theorem 1.** For an absolute $`c>0`$, uniformly for all such data and all $`H\ge2`$,

```math
\sum_{E:\ h_E\ge H} w(E)
  \ll n^2\exp(-c\sqrt{\log H}). \tag{2}
```

If the right side of (1) is multiplied by a constant, the estimate in (2) scales by that constant as well. The cases $`d=1`$ and $`d=h_E`$ in the appropriate positions supply a pair bound and an individual bound $`w(E)\le 1/h_E`$.

The [proof](cuts.md) separates the set along cuts crossed by little weight. On a remaining part the distribution of the labels among $`p`$-adic balls is constrained by a count of coincidences between rational ratios modulo primes. At almost every prime large enough to matter, all but $`O(1/p)`$ of the part, up to a factor depending on the height scale, lie in a single ball. This gives a short list of possible coefficient factors at each label.

## 2. Three simultaneous returns

Let $`V_1,V_2,V_3`$ be lists of at most $`C N`$ distinct positive integers each. They may overlap or agree. Time $`t`$ is uniform modulo one. For an ordered triple $`v=(v_1,v_2,v_3)`$ with one label from each list, give a measurable periodic score $`S_v(t)\ge0`$, supported on hits

```math
|v_i t-n_i|\le K/N,\qquad n_i\in\mathbb Z,
```

at three different rational centers $`n_i/v_i`$ in the real lift. Take $`C,K`$ fixed and $`N>2K`$. Require that at each time and fixed labels in any two positions the sum of scores over the remaining label be at most one. There is no election requirement at a center.

At positive score let $`a`$ be a primitive integral normal to both $`v`$ and $`n=(n_1,n_2,n_3)`$. It is unique up to sign, it has no zero entry, and $`h=\max_i|a_i|`$ is unchanged by the choice of time lift. The normal may change even on the same speed triple.

**Theorem 2.** There exist absolute constants $`\gamma,c'>0`$ with the following property. Restrict the scores to occurrences where $`h\ge H\ge2`$ and some integral vector $`u`$ satisfies

```math
a\cdot u=0,\qquad
1\le |u_i|\le \exp(\gamma\sqrt{\log h})\quad(1\le i\le3).
\tag{3}
```

The resulting sum of expected scores is

```math
\ll_{C,K} \exp(-c'\sqrt{\log H}).
```

If at least one list has additive energy $`o(N^3)`$ as $`N\to\infty`$, the sum is $`o(1)`$ under (3) alone, including bounded $`h`$. Additive energy counts ordered quadruples with equal pair sums.

In particular one may take $`u=(1,1,1)`$. Under the sparse-list hypothesis the contribution of triples satisfying

```math
(v_2-v_1)(n_3-n_1)=(v_3-v_1)(n_2-n_1)
```

is $`o(1)`$. The collinearity condition here is exact in the plane of speeds and numerators.

The [transfer proof](returns.md) counts nonzero displacements before counting integer translates. This gives a bound proportional to $`1/d`$ even when $`d`$ exceeds the reduced pair height divided by $`N`$. It applies to the ordinary common-start problem. There is also an [independent phase calculation](independent.md) in which both the time and an extra common intercept are uniform.

Theorems on [small normal height](../rescaled-triples/README.md) and [large reduced speed height](../central-unbounded/README.md) address different restrictions. The present test imposes no hypothesis on the heights of the speeds or their ratios. It does require (3) for the selected part. Normals failing (3) remain possible. The results do not prove that every almost cover contains an almost-covering list of linear height, or decide the Lonely Runner conjecture.

## 3. Finite checks

Use Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check_cuts.py
python3 -IB check_returns.py
~~~

Details are in [the check notes](checks.md). The asymptotic arguments require proof review separately from the finite checks.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
