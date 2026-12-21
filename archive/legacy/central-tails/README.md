# Small speeds in a single class of centered progressions

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

An almost cover with few pairs of low reduced height must contain [many labels in a centered progression](../central-layers/README.md) and [many small speeds](../shifted-spans/README.md). We connect these conclusions. Within one class of comparable progression bases, the centered layers alone supply a positive linear lower bound on the proportion of small speeds. We also give a uniform bound for thin slabs in every horizontal direction.

## 1. Setup and the small speeds

Let $`V`$ consist of at most $`N`$ distinct positive integers, with $`N\to\infty`$. Write

```math
p_N(V)=\Pr_\theta(\|v\theta\|>1/N\text{ for every }v\in V),
  \qquad H(v,w)=\max(v,w)/\gcd(v,w),
```

for uniform $`\theta`$ modulo one and distance $`\|\cdot\|`$ to an integer. Fix $`\mu>b_*`$ for the [five-prime exponent](../three-omissions/README.md#1-weighted-triples) $`b_*=2.704189443\ldots`$. Suppose

```math
p_N(V)\to0,\qquad
\#\{(v,w)\in V^2:H(v,w)<N^{\mu-\eta_N}\}=o(N^2)
  \quad\text{for some }\eta_N\to0. \tag{1}
```

Use the [fixed-height theorem](../fixed-height/README.md) to pass to an almost-covering sublist and divide by its common gcd. This keeps (1) and preserves ratios of the retained speeds. Pass to a subsequence and an almost-covering speed prefix minimizing the limiting number of labels divided by $`N`$. Write $`V`$ for this list. By [the scale selection](../central-layers/offsets.md#1-choosing-the-speed-scale) we can take $`B=B_N>0`$ so that for some fixed $`C_0`$,

```math
|V\cap[B,C_0B]|\ge53N/100,\qquad
  \lim_{L\to\infty}\limsup_N N^{-1}\#\{v\in V:v>LB\}=0. \tag{2}
```

As in [the progression decomposition](../central-layers/offsets.md#2-the-two-lists), write $`V=W\sqcup S`$ with additive energy $`E_+(W)=o(N^3)`$ and $`S`$ exhausted to within $`o(N)`$ in the iterated limit by countably many positive-density parts on progressions. Use their [comparability classes and rational layers](../progressions/horizontal.md#1-classes-and-rational-layers). In a class one has a common horizontal basis $`P`$ of determinant $`1/N`$ with shrinking columns, and a real row $`a`$ with $`aP`$ integral. Each fixed part uses a bounded horizontal window, finitely many offset layers and a bounded common denominator in the indices. Its speeds are

```math
aPj+h_0^T k,\qquad j\in\mathbb Q^d,
```

where $`k`$ records the offset indices and $`h_0`$ the corresponding integer offsets. The **centered layer** consists of labels with $`k=0`$.

**Theorem.** Along a further subsequence, one fixed class of dimension $`d\ge2`$ has a centered list $`U\subseteq S`$ and constants $`c,t_0>0`$ such that

```math
\liminf_N \frac1N\#\{v\in U:v<tB\}\ge c t
  \qquad(0<t<t_0). \tag{3}
```

One can take $`U`$ to be the union of the centered portions of successively longer finite prefixes of this class along a diagonal sequence. Every fixed part lies in a centered generalized arithmetic progression after restriction to $`U`$, by clearing its fixed denominators. The class is fixed for all $`t`$. The statement allows contributions from different parts as $`t`$ decreases.

The scale $`B`$ refers to the retained list. Restoring the common gcd scales $`B`$ by the same factor and preserves (2) and (3) on that list. In particular the lower bound on the small speeds also holds within the original list.

## 2. A stronger bound in every direction

Here is the precise distributional conclusion. Write $`y=Pj`$ and record also $`w=j`$ in the finite adeles $`\mathbb A_f^d`$, with Haar measure normalized by $`\widehat{\mathbb Z}^d`$ having volume one. Use the [limiting index densities](../progressions/incidence.md#1-conditional-counts) for the **positive** speeds. For any fixed part, the empirical measure of its centered indices,

```math
\frac1N\sum_{j}\delta_{(Pj,j)},
```

has, after extraction, a limit $`f_0(y,w)\,dy\,dw`$. Let $`f`$ be the sum over the parts in the class of these centered densities. Then $`0\le f\le1`$ by disjointness and $`\int f\le1`$. Let $`Q(w)`$ be the least positive integer with $`Q(w)w\in\widehat{\mathbb Z}^d`$. This records the full denominator of the horizontal index at the finite primes.

For each fixed class take the limit $`\alpha=\lim a/B`$ after extraction. Boundedness follows from (2) and the [fixed-window argument](../central-layers/offsets.md#2-the-two-lists). In a positive-density part one fixed layer contains a positive fraction of $`N`$ labels with bounded $`v/B`$. If $`\|a\|/B`$ diverged, their indices would lie in a strip of vanishing width in a fixed ball, impossible by the shrinking mesh. Each fixed positive-density layer then also has bounded offset divided by $`B`$. On the centered list the limiting speed ratio is $`u=|\alpha y|`$.

**Slab theorem.** The class in (3) can be chosen so that, for constants $`c_1,t_1>0`$, every unit vector $`e\in\mathbb R^d`$ and every $`0<t<t_1`$ satisfy

```math
\boxed{\displaystyle
  \int_{|e\cdot y|\le t(1+u)}
  \frac{f(y,w)}{Q(w)(1+u)}\,dy\,dw\ \ge c_1 t.} \tag{4}
```

Thus the pushforward of the indicated weighted measure by $`y\mapsto y/(1+u)`$ has at least linear mass in every centered slab of small width, uniformly over directions.

For $`\alpha\ne0`$ use $`e=\alpha^T/\|\alpha\|`$ in (4) with parameter $`t/(4\|\alpha\|)`$. The slab implies $`u\le(t/4)(1+u)<t`$ for small positive $`t`$, where the last inequality follows by solving for $`u`$. Removing the weights only increases the integral. Use weak convergence on each finite prefix and the open set $`v/B<t`$, then increase the prefix, to get (3). When $`\alpha=0`$ the centered distribution has positive total mass by (4) and all of it lies at limiting speed ratio zero. The same open-set argument gives (3).

## 3. Proof map

* [The local estimate](kernel.md) averages a vertical spacing over a factor of two. The zero vertical coordinate pays for the indicated slab with weight $`1/Q(w)`$. The remaining vertical coordinates cost only a constant times the omitted density.
* [The class selection](proof.md) chooses an independent shear in each of finitely many classes. If every class had arbitrarily small normalized slab mass, the structural hit probability averaged over any fixed segment could be made arbitrarily small. The [sparse line argument](../central-layers/line.md) contradicts this.

## 4. Finite checks

Run `python3 -IB check_tails.py` with Python 3.10 or later and assertions enabled. The script integrates the random-spacing sum on rational examples and checks the harmonic, phase and slab inequalities.
