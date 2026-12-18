# Removing centers with many coincident lifts

[Main results and proof index](README.md)

## 1. A criterion for conditional first moments

Here $`G`$ is an arbitrary positive integer depending on $`N`$. Consider a list $`V`$ of at most $`C N`$ distinct positive integral speeds in $`[A,CA]`$, with $`C\ge1`$ fixed and $`A>0`$ arbitrary. Let $`t`$ be uniform modulo one, and $`t'=t+J/G`$ with $`J`$ independently uniform modulo $`G`$. Suppose the following conditions hold for every fixed $`R>0`$.

1. The counts

```math
X_R(t)=\sum_{v\in V}\sum_{n\in\mathbb Z}
1_{\{|N(vt-n)|\le R\}}
```

are uniformly integrable.
2. With probability tending to one there is no pair of hits $`v,n`$ at $`t`$ and $`v',n'`$ at $`t'`$, both in these windows, with

```math
\frac{vt-n}{v}=\frac{v't'-n'}{v'}. \tag{1}
```

This includes pairs using the same speed.

**Lemma.** On any sublist take the count $`X`$ of [Projection cuts, Theorem 1](../projection-cuts/README.md#1-the-projection-theorem), with arbitrary weights in $`[0,1]`$ and subintervals of $`[-R,R]`$ depending on $`v`$ and $`\gcd(n,v)`$. There is no restriction on the total weight at each center. Then

```math
\|\mathbb E[X\mid Gt\bmod1]-\mathbb E X\|_1=o(1). \tag{2}
```

**Proof.** We may assume the original list has size at most $`N`$, splitting into a bounded number of lists. Center multiplicity is the number of speeds taking integer values at a given time. First delete the centers of multiplicity greater than an integer $`H`$. Whenever a hit is lost, all speeds at the same center hit a window of radius $`CR`$, because their ratios are bounded by $`C`$. Thus the discarded expectation is at most $`\mathbb E[X_{CR}1_{\{X_{CR}>H\}}]`$, uniformly small for large $`H`$. This deletion depends just on the reduced denominator of the center.

For $`z\in\mathbb R/\mathbb Z`$ count the incidences of surviving centers at the $`G`$ lifts of $`z`$ and divide by $`G`$. Denote the result by $`w_z`$, counting speeds separately. The value depends only on the denominator of $`z`$ for rational $`z`$. Indeed at a fixed speed the surviving numerators are a union of gcd classes. In one class the centers run over every reduced fraction of some denominator $`d`$ once. Multiplication by $`G`$ sends these uniformly onto the reduced fractions of denominator $`d/\gcd(G,d)`$ by surjectivity of reduction on units.

Fix $`\epsilon>0`$. Delete the remaining centers projecting to a $`z`$ with $`w_z>\epsilon`$. This is again a gcd condition at each speed. If $`t`$ hits at one such center, with conditional probability at least $`\epsilon/H`$ over $`J`$ the translated center lies among surviving centers of the list. Indeed at most $`H`$ speeds occur at any lift and translation by $`J/G`$ makes the chosen lift uniform. The second hit then occurs in the enlarged window with precisely (1). One can always choose the first such hit deterministically given $`t`$. Thus the chance of losing a hit at this step tends to zero for fixed $`H,\epsilon`$, and uniform integrability gives vanishing expected loss.

After both deletions divide the weights by $`H`$. They sum to at most one at a center and the maximal projected weight on every dyadic range is at most $`\epsilon/H`$. By [the projection bound](../projection-cuts/README.md#1-the-projection-theorem) the centered conditional expectation for the retained count, with weights restored, has $`L^2`$ norm at most $`O_R(H(\epsilon/H)^{1/4})`$. Conditional expectation contracts $`L^1`$. Take $`N\to\infty`$, then $`\epsilon\downarrow0`$ at fixed $`H`$, then $`H\to\infty`$ to prove (2).

## 2. Application to individual progression layers

Use the [mixing hypotheses](mixing.md#1-the-relative-haar-law), including (1) there, and one fixed layer $`k`$ of one factor. Restrict $`b`$ to any fixed bounded window. Keep any subset of its horizontal columns with positive speeds

```math
v=a(b)+h\cdot k.
```

There are $`O(N)`$ such columns by the shrinking mesh, and no two of these speeds coincide eventually by the relation condition. Negative speeds are treated by reversing signs and the zero vector is omitted. We claim (2) for these lists as well, with no comparability restriction on the sizes of $`v`$.

Uniform integrability of the full window counts follows from [Incidence §1](../progressions/incidence.md#1-conditional-counts) by enclosing the window in a fixed box. The unmarked law and this first-moment assertion apply without the grid restriction of the main progression theorem. Here we use level one, so $`t`$ may be taken modulo one.

Put $`A_0=\max(|a|,|h\cdot k|)`$, with $`|a|`$ the operator norm. Pass to subsequences with

```math
\ell_N(x)=\frac{a(x)+h\cdot k}{A_0}
  \longrightarrow\ell(x)
```

uniformly on the box. The affine function $`\ell`$ is not identically zero by normalization. Removing $`|v|\le\delta A_0`$ costs an expected count tending to zero as $`\delta\downarrow0`$ after the upper limit in $`N`$. Indeed the horizontal mesh gives Riemann sums in a shrinking neighborhood of a fixed null set, and each speed has expectation at most $`2R/N`$. All remaining speeds are comparable with constants depending on $`\delta`$.

A coincidence (1) for the remaining speeds gives points $`(x,z,k),(x',z',k)`$ in the two observations with

```math
|z|,|z'|\le R,\qquad
|\ell_N(x)|,|\ell_N(x')|\ge\delta,\qquad
z\ell_N(x')=z'\ell_N(x).
```

In the limiting product law this event with $`\ell`$ in place of $`\ell_N`$ has measure zero. The expected pair count on the indicated set vanishes by independence and Lebesgue intensity of the two point processes, omitting the origin in layer zero. This intensity is Siegel's formula in that layer and uniform translation in any other. With a closed horizontal box the upper limit of the probabilities is zero by [joint convergence](mixing.md). To see the closed-set step, relax the thresholds to $`\delta/2`$ and allow a fixed small tolerance in the equality. On converging lattice frames the bounded positions use bounded integer columns, so existence is a closed condition. Then send the tolerance to zero. The threshold also excludes the layer-zero origin since $`\ell(0)=0`$ in that layer.

The lemma applies for each fixed $`\delta`$, and restoring the removed terms proves the claim. The subsequences were arbitrary.

## 3. Arbitrary fixed vertical residues

The conclusion for one fixed integral layer persists for bounded horizontal marks and a restriction

```math
n\equiv r\pmod m
```

on the vertical integer, where $`m`$ is fixed. Use uniform time modulo $`T_N`$ as in [mixing](mixing.md), eventually a multiple of $`m`$. Test the conditional expectation against any measurable function $`\Omega_N(Gt)`$ with period one and absolute value at most one. For this assertion take the intervals to depend just on the horizontal index, with no gcd conditions. Fixed congruences on the horizontal index are allowed.

Here are the details. Divide the speeds temporarily by

```math
b_*=\gcd(g,h\cdot k).
```

For each prime $`p\mid m`$ the probability, in horizontal counting measure normalized by $`N`$, that $`v/b_*`$ is divisible by $`p^j`$ is $`O(p^{-j})`$ in the upper limit for each fixed $`j`$. Indeed if the horizontal form after division has no unit coefficient at $`p`$ in the original basis, the divided offset must be a unit. Otherwise the solutions are exactly a fraction $`p^{-j}`$ of the residues, which have the Riemann-sum law in any fixed enclosing box. This works also for varying residue classes by finiteness at fixed $`j`$. Thus we can discard arbitrarily little expected count and partition the rest into a bounded number of cells on which

```math
v=b_* c u,\qquad u\equiv u_0\pmod m,\quad
\gcd(u_0,m)=1,
```

with fixed $`c`$ on each cell. Here $`c`$ absorbs the full powers of primes dividing $`m`$ in $`v/b_*`$.

Choose $`s_0`$ integral with $`s_0u_0\equiv r\bmod m`$ and put $`\delta=s_0/(b_*c)`$. Then $`v\delta`$ is integral with the prescribed residue throughout that cell. The change of variables

```math
t=\delta+m s,\qquad n=v\delta+m n_1
```

takes uniform $`s`$ modulo $`T_N/m`$ onto uniform $`t`$ modulo $`T_N`$, and $`N(vt-n)=mN(vs-n_1)`$. The old test is now the function $`x\mapsto\Omega_N(G\delta+mx)`$ evaluated at $`Gs`$. This function has the original mean. The shifted hit count with unrestricted integer $`n_1`$ has period one in $`s`$. Section 2 applies directly. Summing the cells and then restoring the tail proves the assertion. Continuous tests of the real horizontal and vertical positions follow by step approximation on bounded boxes, by the uniform bound on the expected counts.
