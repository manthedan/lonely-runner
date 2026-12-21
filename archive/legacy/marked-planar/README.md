# Two sparse hits conditioned on one arbitrary mark in a planar box

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose we observe the returns of several progressions, with the complete congruence data of their lattices. Choose one return using those observations. Reveal arbitrary colors attached to all the horizontal indices on its rational line. We show that two winning hits from an additively sparse list still have their expected product mean. The sparse speeds and the progression windows must lift to a common two-generator progression of volume $`N^{1+o(1)}`$.

The [earlier planar mixed formula](../planar-moments/mixed.md#1-hypotheses) gave the joint mean with a marked structural count. Here the conditional formula keeps the lattice data, permits selection of the column in the limiting law and includes polynomial observations in the ranges below. There is no almost-cover hypothesis.

## 1. Setting

Take $`N\to\infty`$, a primitive integral row $`n=(A,B)`$ and integral half-lengths $`1\le I\le J`$ with

```math
IJ=NK,\qquad K=N^{o(1)},\qquad
H=\max(|A|I,|B|J)/N\ge N^\epsilon
```

for fixed $`\epsilon>0`$. Throughout $`1/K`$ is subpower as well. Call $`b=(x,y)^T\in\mathbb Z^2`$ bounded if $`|x|\ll I`$, $`|y|\ll J`$. Call it shifted if $`x\ne0`$. Take a set $`W`$ of at most $`N`$ distinct positive speeds $`v=n b_v`$ with bounded shifted rows. Assume

```math
E_+(W)=\#\{v+w=v'+w':v,w,v',w'\in W\}=o(N^3).
```

Elect the least speed at each center $`m/v`$ in a given list containing $`W`$ with $`O(N)`$ distinct positive speeds of bounded rows. This may be $`W`$ itself. Keep the same election on passing to sublists. Let $`\omega_v`$ be the fraction of winning numerators modulo $`v`$. For two bounded intervals $`E_1,E_2`$ use possibly different sublists $`W_1,W_2\subseteq W`$ and write

```math
\mu_i=\lim_N\frac{|E_i|}N\sum_{v\in W_i}\omega_v.
```

Take subsequences for all such limits used. Write $`Y`$ for the number of ordered pairs of distinct winning hits in the two lists, where a hit in $`W_i`$ requires $`N(vt-m)\in E_i`$.

Use the [lattice observations](../pair-incidence/README.md#1-presentations-and-observations) at uniform time modulo $`N!`$. The finitely many presentations are pairwise noncomparable on all subsequences. In each factor take horizontal dimension $`d\ge1`$, a basis matrix $`P`$ of determinant $`1/N`$ with columns tending to zero and any fixed number of affine offsets. After any required fixed simultaneous scaling, the presentation lifts to the planar box. That is, the extended lattice has points

```math
(Pj,N(n(Cj+D_0 k)t-m),k),\qquad
j\in\mathbb Z^d,\quad m\in\mathbb Z,\quad k\in\mathbb Z^r,
```

for integral two-row matrices $`C,D_0`$. The rows $`Cj+D_0 k`$ are bounded on each fixed bounded window of $`(Pj,k)`$. Every such window eventually has no nonzero relation $`n(Cj+D_0 k)=0`$. See the [lifting result](../planar-moments/embedding.md) for positive-density progression pieces. The ordinary observation $`Z`$ records these lattices and all principal levels. In the coordinates of the original frames the integer column above is $`(j,-m,k)`$. A point residue at a level refers to the reduction of this original column.

In one **primary** factor at any fixed layer $`k_0`$, at a primitive point $`y`$ with original column $`(j,-m,k_0)`$, attach a deterministic weight $`r_N(j)\in[0,1]`$ independent of $`m`$. Primitivity is in the full extended lattice. The weight may vary arbitrarily with $`N`$. Use simultaneous limiting marks in local frame charts. The incidence measure sums over these primitive points and integrates over the underlying law. It is finite on bounded position windows.

## 2. Result

**Theorem.** In every joint weak limit, under the primary incidence law on any bounded position window, with limiting weight denoted by $`r`$,

```math
\mathbb E[Y r\mid Z,y]
  =\mu_1\mu_2\,\mathbb E[r\mid Z,y]. \tag{1}
```

The statement concerns the joint limiting law. It does not require convergence of the finite untruncated mixed third moments.

For arbitrary compact metric colors on rational horizontal columns, a fixed continuous function of the colors at finitely many rational multiples of the prescribed point is just one horizontal mark after rescaling and separating signs. Any validity tests on the vertical integer can be imposed using the unmarked levels. Thus given $`Z`$ one can select a single primitive point measurably and reveal the colors along its whole rational line while retaining the pair identity. For a null selection use the [unmarked pair identity](../planar-moments/mixed.md#3-unmarked-conditional-second-moments). Increasing finite sets of column tests and levels suffice. The theorem concerns the colors on one line at a time.

**Polynomial observations.** In (1) we may enlarge $`Z`$ by any fixed finite set of the [polynomial coefficient observations](../pair-incidence/README.md#1-presentations-and-observations), including their principal levels, with the scalar independence condition imposed jointly in each factor. We prove this for coefficients of degree one throughout the stated range. For $`H\ge N^{1+\delta}`$ with a fixed $`\delta>0`$ we allow all fixed degrees, including polynomial nilmanifold observations. No upper bound on $`H`$ is needed.

We may use arbitrary deterministic intervals $`E_{i,v}`$ per sparse label within a fixed bounded range, allowing empty intervals. Use $`\mu_i=\lim_N N^{-1}\sum_{v\in W_i}\omega_v|E_{i,v}|`$. Indeed take meshes of the endpoints and partition into sublists. Upper and lower counts for a nonnegative compact incidence test have limiting integrals differing by $`O(\text{mesh size})`$ by the fixed-interval theorem. Exhaustion and positivity give the assertion. The same argument works on unions with a bounded number of intervals. Increasing finite systems give the assertion for countably many observations with the stated finite-system hypotheses.

## 3. Proof map

We start with ordinary linear observations, with no offsets and with horizontal dimension at least two in the primary factor. We then give the changes needed for the full result.

1. [The torus model](reference.md) uses one time variable per generator. On the nonzero numerator levels each triple of labels has a simple area bound.
2. [Lifting three hits](lifts.md) compares prime changes of time on this torus. Averaging over the dual of the lattice spanned by the three labels restores exactly one divisibility test on the numerator level.
3. [Compact transport and residues](residues.md) permits an auxiliary translation that can change the primary lattice.
4. [Insufficient span at a prime](shifts.md) treats the remaining exceptional rows by shifts on the incidence fiber.
5. [The conditional formula](fiber.md) combines the two types of prime calculation. [Transferring linear observations](transfer.md) returns to scalar time by enumerating the rational coordinates of bounded chart columns in the three rows augmented by their numerators.
6. [Affine layers](affine.md) includes all offsets and horizontal dimension one, using orthogonality across primes in a remaining family of offset frequencies.
7. [Rational shifts at a prescribed column](incidence-shift.md) proves a projection lemma for polynomial data. [The coefficient argument](coefficients.md) gives the extended theorem, including all fixed degrees without a height restriction in the model with independent phases.

## 4. Finite checks

These calculations test finite identities used in the proof. The asymptotic arguments are independent of them. Use Python 3 and its standard library with assertions enabled.

```sh
python3 -IB check_arithmetic.py
python3 -IB check_lifts.py
python3 -IB check_orientations.py
```

* [Arithmetic checks](check_arithmetic.py) classify 66,712 losses among 246,412 source winners, test 372,519 one-sided discrepancies, and reconstruct 5,000 chart columns including 4,164 nonunit determinants.
* [Lifting checks](check_lifts.py) enumerate 49,518 target residues, compare 1,031 choices of restricting forms and check 7,875 pairs of projected shifts.
* [Orientation checks](check_orientations.py) count 381,024 homogeneous and 3,240 affine orientations, and test 11,922 phase calculations in the exceptional dimension.
