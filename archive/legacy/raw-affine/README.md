# Weighted affine triples and arbitrary starting phases

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We bound the full sum of reciprocal heights of rational ratios of differences. One of the three sets needs a fixed power saving in additive energy. The result allows unbounded label heights and puts no cap on the weight at a fixed pair. We use it to obtain positive miss for a class of torus systems with arbitrary initial phases. In particular the latter argument handles proportional rows, including clusters of overlapping hits.

Write

```math
E_+(X)=\#\{(x,y,z,w)\in X^4:x+y=z+w\}.
```

All size bounds are in terms of $`N\to\infty`$. All lists in the first three results are sets, except that different roles may use overlapping sets.

## 1. Weighted ratios

**Theorem 1.** For any $`\kappa>0`$ there is $`\delta>0`$ as follows. Let $`X,Y,Z`$ be three sets of at most $`N`$ real numbers each, with $`E_+(X)\le N^{3-\kappa}`$. For each triple of pairwise distinct $`x\in X,y\in Y,z\in Z`$ with rational ratio $`(x-y)/(z-y)=a/b`$ in lowest terms, $`b>0`$, put $`h=\max(|a|,b,|b-a|)`$. Then

```math
\sum_{x,y,z}\frac1h\ll_\kappa N^{2-\delta}.
```

Without the energy assumption the bound $`N^{2+o(1)}`$ holds.

The height is symmetric. A key step is an estimate for edges $`u/v=a/b`$ with a large divisor of $`a\pm b`$ prescribed by a short list at the starting vertex. Its saving is independent of any fixed polynomial height bound used to construct the lists.

* [Divisibility along closed walks](trace.md) proves the kernel estimate and the starting-vertex lemma.
* [Transferring the ratios](ratios.md) gives Theorem 1 via many short progressions. The repeated indices are controlled even if only one of the three sets occupies the progressions densely.

## 2. Individual perpendicular vectors

For a triple $`v=(x,y,z)`$ of nonzero labels in a rational vector space, a normal $`k`$ is a primitive integral relation $`k_1 x+k_2 y+k_3 z=0`$, with all three coefficients nonzero, oriented by $`k_1>0`$. Its height is $`h=\|k\|_\infty`$. A tag is any nonzero $`t\in\mathbb Z^3`$ with $`k\cdot t=0`$. It is proper if $`v`$ is not $`(t_1 u,t_2 u,t_3 u)`$ for a single vector $`u`$.

**Theorem 2.** For three sets of at most $`N`$ nonzero labels each, let $`W`$ be the sum of $`1/h`$ over all triples and all their normals that admit a proper tag of norm at most $`T\ge1`$. Then $`W\le T^4 N^{2+o(1)}`$. If two of the sets have energy at most $`N^{3-\kappa}`$, then for some $`\tau>0`$ depending only on $`\kappa`$,

```math
W\ll_\kappa T^4 N^{2-\tau}.
```

If only tags with three nonzero entries are used, one such energy saving suffices.

[The proof and an application at the original radius](relations.md) also bound simultaneous integer-speed hits at three distinct centers when the normal of the actual hit admits a short tag. That application allows the tags to depend on the numerators as well as the speeds.

## 3. Arbitrary starting phases

Let $`V\subset\mathbb Z^d\setminus\{0\}`$ have at most $`N`$ rows and take $`s`$ uniform on $`\mathbb T^d`$, with no bound on $`d`$ or on the entries. For arbitrary real phases $`\alpha_v`$ define

```math
p=\Pr(\|v\cdot s+\alpha_v\|>1/N
\text{ for every }v\in V),
```

using distance to the nearest integer.

**Theorem 3.** Suppose $`E_+(V)\le N^{3-\kappa}`$. There is $`\gamma>0`$, depending only on $`\kappa`$, for which the following suffices for $`p\ge 1/72-o(1)`$ uniformly in all phases. Every normal of height at most $`N^{1+\gamma}`$ on distinct rows has some tag of norm at most $`T=N^{o(1)}`$. Here improper tags are allowed. More generally, it suffices to satisfy [the weighted condition (A)](components.md) for some $`0<\tau<1`$ and $`\gamma=\tau/100`$, even without the energy bound.

In particular for the tagged version, for any $`c<1/72`$ there is a **fixed** $`\eta>0`$ such that tags of norm at most $`N^\eta`$ suffice for $`p\ge c`$ for all large $`N`$. Otherwise taking $`\eta\downarrow0`$ gives a contradicting sequence. In all versions one may add $`r`$ arbitrary nonzero rows with any phases at the cost of $`2r/N`$ in the miss bound. One example of the tag hypothesis is the existence of a rational linear functional taking nonzero integer values of subpower size at every row. Its three values give the tag, so this includes the affine phases $`s_1+v s_2`$ for arbitrary distinct integer speeds with the energy saving.

The proof does not require a lower bound on pair heights. Two short pair relations sharing a row generate many normals. The obstruction to this count leads to components of proportional rows. We count occupancy only once per component. Two projections in a cyclic variable recover the second moment even when the number of hits inside one component is unbounded.

* [Components](components.md) handles the pair heights and defines the observations.
* [Projection](projection.md) controls first witnesses and the full occupancy separately.
* [Transfer](transfer.md) estimates products of the projected tests in distinct components.
* [Counting changes](phase.md) proves the moment bounds and the conclusion.

## 4. A random phase version

**Theorem 4.** Let $`\Theta`$ have a law $`\mu`$ on $`\mathbb T^n`$, $`n\le N`$, with uniform marginal laws, independent pairs and invariance under common rotation. Suppose

```math
\mathbb E\#\{i,j,k,l:\Theta_i+\Theta_j-\Theta_k-\Theta_l
\in\mathbb Q/\mathbb Z\}
  \le N^{3-\kappa}.
```

For each frequency $`a\in\mathbb Z^n`$ supported on exactly three indices with $`\sum_i a_i=0`$ and $`\|a\|_\infty\le N^2`$, assume

```math
|\widehat\mu(a)|\le\Pr(a\cdot\Theta=0\bmod1).
```

Then the probability of avoiding one arbitrary interval of length $`2/N`$ per coordinate is at least $`1/72-O(N^{-\delta})`$ for some $`\delta=\delta(\kappa)>0`$.

[The random phase argument](random.md) gives also a version with a different one-parameter invariance and individual tags. The Fourier hypothesis is a restriction on the law itself, additional to pairwise independence.

## 5. Scope and checks

For ordinary integer speeds, one-dimensional time and zero initial phases this concerns the miss probability at the conjectured radius. The weighted hypothesis remains to be established or bypassed in general. None of these results establishes the unrestricted Lonely Runner Conjecture, or the unrestricted reduction of almost covers to one grid.

[Finite checks](checks.md) use Python 3.10 or later with assertions enabled.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
