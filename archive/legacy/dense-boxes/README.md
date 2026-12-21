# A dense three-term equation in sparse boxes

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

An almost cover by integer speeds in a fixed-dimensional arithmetic progression of the sizes below forces **one bounded equation on a positive fraction of pairs**. In a planar progression there is also a possible contribution from an ordinary progression through zero. One side of the planar box may have length one, so the result applies to sparse subsets of a single translated progression.

Take at most $`N`$ distinct positive integers $`V`$ and put

```math
\begin{aligned}
  p_N(V)&=\Pr_t(\|vt\|>1/N\text{ for every }v\in V),\\
  H(v,w)&=\max(v,w)/\gcd(v,w),\\
  E(V)&=\#\{(x,y,z,w)\in V^4:x+y=z+w\}.
\end{aligned}
```

Here time is uniform modulo one and $`\|\cdot\|`$ is distance to the nearest integer. An almost cover has $`p_N(V)\to0`$.

## 1. Theorem

Fix an integer $`d\ge2`$ and $`0<\delta<1`$. There exist $`0<c<1`$, $`B<\infty`$ and $`N_0`$ depending only on $`d,\delta`$ with the following property. Suppose $`N\ge N_0`$, $`p_N(V)<c`$, and for a primitive $`n\in\mathbb Z^d`$ and integral half-lengths $`1\le L_1\le\cdots\le L_d`$ we have

```math
V\subset\{n\cdot b:b\in\mathbb Z^d,\ |b_i|\le L_i\},\qquad
\prod_i L_i=NK,\qquad \max_i |n_i| L_i=NH.
```

Assume

```math
\log H\ge(\log N)^\delta,\qquad K\le H^c,\qquad
\begin{cases}
  L_2\ge H^{4-c},& d=2,\\
  L_1\ge H^{4-c},& d\ge3.
\end{cases}
```

There is no properness requirement. Then at least one of the following holds.

1. In dimension two at least $`cN`$ speeds lie in $`|n_2|\{1,\ldots,L_2\}`$.
2. There is a primitive integer triple $`a`$ with nonzero entries and $`\|a\|_\infty\le B`$ such that at least $`cN^2`$ ordered triples of distinct labels satisfy

```math
a_1v_1+a_2v_2+a_3v_3=0,\qquad
\min_{i<j}H(v_i,v_j)\ge N\sqrt H.
```

If every nonzero $`\nu\in\mathbb Z^d`$ in the kernel of $`n`$ has $`\max_i|\nu_i|/L_i>3B`$, the triples in the second alternative can also be required to satisfy

```math
a_1 b_{v_1}+a_2 b_{v_2}+a_3 b_{v_3}=0
```

on the coefficient vectors, with each pair of vectors linearly independent. These vectors are unique under that extra assumption.

The constants are ineffective. The theorem does not settle separation at radius $`1/N`$.

## 2. Consequences

In the second alternative $`E(V)\ge c^2 N^3`$. Indeed with $`r(s)=\#\{(x,y)\in V^2:a_1x+a_2y=s\}`$, Cauchy–Schwarz gives

```math
cN^2\le \sum_{z\in V}r(-a_3 z)
  \le\sqrt{N\sum_s r(s)^2}\le\sqrt{N E(V)}.
```

For the last inequality use Cauchy–Schwarz on the two scaled difference counts. In particular there is a positive fraction of the list with bounded doubling, by [the graph argument](../long-paths/README.md#3-consequence-for-a-positive-fraction-of-the-list). For any $`W\subset V`$ the solutions meeting $`W`$ number at most $`3\sqrt N(E(W)E(V))^{1/4}`$ by the same argument. Thus a subset of energy $`o(N^3)`$ supplies only $`o(N^2)`$ solutions even if the chosen coefficients vary with $`N`$.

Here are two applications.

* Suppose $`d=2`$, $`V\subset A+B_0[-J,J]`$ with $`\gcd(A,B_0)=1`$ and $`|B_0|\ge2`$. Use $`I=1`$, $`H=\max(|A|,|B_0|J)/N`$, $`K=J/N`$. Under the size assumptions the first alternative is impossible. In fact the scaled kernel minimum is $`H/K`$, so for large $`N`$ the equation holds on the coefficient vectors $`(1,j)`$. In particular $`a_1+a_2+a_3=0`$. Thus **one bounded translation-invariant equation** has $`\gg N^2`$ solutions on the selected indices. This allows $`J/N`$ to grow as a sufficiently small fixed power of $`H`$.
* Suppose $`K\le N^{o(1)}`$, with the long sides at least $`H^{4-o(1)}`$ in the respective cases of the theorem. An almost cover of energy $`o(N^3)`$ then has a common grid of length $`N^{1+o(1)}`$ containing $`\gg N`$ speeds, even without a lower bound on $`H`$. Indeed fix $`\delta=1/2`$. If the lower height or the volume condition fails, then $`H\le N^{o(1)}`$, and all speeds lie in $`[1,dNH]`$. Otherwise use alternative 1 and $`L_2\le NK`$. Thus the raw third moment at radius $`1/N`$ is at least $`N^{1-o(1)}`$ by [the common-grid criterion](../grid-inverse/README.md#the-equivalence). A common factor can be restored throughout, since multiplication of time by a nonzero integer preserves uniform measure and the counts of homogeneous equations are invariant under common scaling.

The [examples](examples.md) include sparse subsets where the energy condition is a genuine restriction. The [transverse estimates](transverse.md) hold after deletion of $`o(N)`$ labels and make no energy assumption on the remaining subset.

## 3. Proof map

* [The main argument](argument.md) projects away short kernel vectors and uses the [two-displacement inequality](../short-relations/moments.md#applying-the-shifts). It then bounds a primitive coefficient by counting simultaneous divisibility of a minor and a hit displacement.
* [Determinants of three hits](transverse.md) gives the shared reductions for a sharp upper bound on the contribution from nonzero vector levels. We use [Fourier sampling and divisor estimates](fourier.md).
* [The planar calculation](plane.md) uses a sum over noncentral slices of the cube. Its Fourier comparison has separate proofs for [two growing sides](intermediate.md) and [one short side](short.md). In [higher dimensions](higher.md) the main term comes from averaging a lattice of levels.
* [Exact recovery on vector equations](vector-recovery.md) recovers a bounded equation from positive score on the zero vector levels. It adapts [paths with unequal gcds](../freeze/README.md) using exact rational identities at the endpoints, and uses the small-coefficient estimates for [three retained hits](../rescaled-triples/README.md) and [one discarded hit](../mixed-triples/README.md).

## 4. Finite checks

Run the standalone scripts with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_sections.py
python3 -IB check_arithmetic.py
python3 -IB check_examples.py
python3 -IB check_powers.py
```

* [Sections](check_sections.py) compares 858 exact time sweeps to the determinant formula. It checks 1,941 central sections and 3,495 planar meshes.
* [Arithmetic](check_arithmetic.py) tests both character calculations against 10,800 planar congruence tests. It checks 52,970 factorizations of multiplier denominators, 250,047 higher-dimensional gcd bounds and 10,110 paths for exact recovery.
* [Examples](check_examples.py) checks 120 translated sets, 60 nonproper boxes and 53 covers on an axis.
* [Powers](check_powers.py) checks the strict exponent margins for 1,000 higher dimensions, 1,000 planar exponents and the short side.

All checks use integer or rational arithmetic. The proofs of the asymptotic estimates do not depend on their output.
