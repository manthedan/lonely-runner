# A cubic bound for sparse pairs at comparable speeds

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We improve the size condition in [conditioning at a sparse speed](../slope-palm/README.md#1-statement) from exponent four to exponent two. This applies when two families of gcds have tight distributions, in particular for distinct prime speeds. We estimate a mixed third moment with an unsigned third factor to control absolute values. This forces us to allow one frequency on the exceptional axis.

## 1. Statement

Use the hypotheses of [the sparse tail criterion](../cusp-pairs/README.md#1-statement) without condition (T). Thus $`W_N`$ consists of at most $`N`$ distinct positive integer speeds. It meets every generalized arithmetic progression of fixed rank and volume $`O(N)`$ in $`o(N)`$ members uniformly for fixed bounds. At a rational center $`m/v`$ elect the least speed with that center. The election may also be made in a given containing list.

Use uniform time $`t`$ modulo $`N!`$. For interval families $`I_v,J_v\subset[-K,K]`$ varying with $`v,N`$, let $`Y_{I,J}`$ count ordered pairs at distinct centers of winning hits from $`W_N`$, with $`N(vt-m)`$ in the corresponding interval for each label. Take a joint limit with limiting means $`m_I,m_J`$ of the individual counts.

Observe the ordinary lattices, offsets and fixed principal levels of a finite or countable family of pairwise noncomparable presentations as in the cited criterion. At a given factor the underlying linear lattice is

```math
L(t)=\{(B j,N((aB j)t+n)):
j\in\mathbb Z^d,\ n\in\mathbb Z\}.
```

The horizontal dimensions are bounded and $`d\ge2`$. Here $`B`$ shrinks with determinant $`1/N`$, $`aB`$ is integral, and the presentations satisfy the no-bounded-relation hypothesis including offsets. Denote the limiting observation by $`Z`$. The means and pair expectations pass to joint limits by [uniform integrability](../cluster-pairs/README.md#1-the-theorems).

**Theorem 1.** Suppose $`W_N\subset[M/C,CM]`$ with fixed $`C`$ and $`X=M/N\to\infty`$. For each factor assume

```math
\|a\|\ll M,\qquad X^{2+\epsilon}\|B\|\ll1 \tag{1}
```

for some fixed $`\epsilon>0`$, possibly depending on the factor. Assume that the following two quantities tend to zero in upper limit as $`T\to\infty`$,

```math
\frac1N\sum_{v\in W_N}\frac{\#\{0\le m<v:(m,v)>T\}}{v},\qquad
  \frac1{N^2}\#\{v,w\in W_N:(v,w)>T\}. \tag{2}
```

Then

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J. \tag{3}
```

In particular the conditional variance at a common radius equals the ordinary mean. The result includes distinct primes, since they are coprime in different positions and the only exceptional numerator at each prime is zero modulo that prime.

**Theorem 2.** For arbitrary sparse lists the same conclusion holds if, at each factor separately, the following requirement holds on every subsequence. Whenever $`M\ge\|a\|`$ and $`C`$ is a fixed constant with

```math
|W_N\cap[M/C,CM]|\gg N,
```

require (1) for this factor and (2) for the sublist in this range. The implied constants and $`\epsilon`$ may depend on the sequence and range. There are no requirements on other factors at this scale.

For example, if $`\|B\|\ll N^{-1/d}`$, the second size bound in (1) holds up to speeds $`O(N^{1+\lambda})`$ for any fixed $`\lambda<1/(2d)`$. This reaches every fixed $`\lambda<1/4`$ in horizontal dimension two. For general gcds see [the fourth-moment result](../slope-alias/README.md) under a stronger size bound.

## 2. Proof

Use [the witness reduction](../cusp-pairs/witness.md) with narrowing prime $`q`$. We must exclude the mass of sparse pairs with both errors at most one in the narrowed units and a primitive linear lattice column in any fixed bounded region, in the prescribed prime averages with weights $`q^2`$. At each block the $`N`$ limit is taken first.

Follow [the composite center calculation](../slope-palm/composite.md), writing $`J`$ there for the first numerator gcd and $`g`$ for the gcd of the second speed with $`v/J`$. These are separate from the interval notation. Use the enlarged pairs with no election and the signed observable $`S_v`$ evaluated at the first center. The reduction to fixed $`J,g`$ uses (2). In place of §3 there use the following two chapters.

* [Nonzero terms after clearing denominators](aliases.md) counts all surviving nonzero congruence terms in the mixed moment. The new estimate for a two-dimensional solution space uses a sum of squared reciprocal covolumes taken over rational planes.
* [A mixed cubic estimate](cubic.md) shows that the common divisor of the observed row and a retained anchor is $`X^{o(1)}`$. Low heights use the previous exact fourth moment. At high heights a second moment with no loss in $`X`$ bounds the zero frequency of the unsigned factor. The other frequencies give a power saving by the preceding count and exact collisions.

Equation (2) of [the cubic estimate](cubic.md#1-reduction-to-the-lift-sum) gives, at fixed $`J,g`$ on retained anchors,

```math
q^2\left|\mathbb E\sum^{\mathrm{enlarged}}_{v,w} S_v\right|
  \ll q^{-1/3}+o_q(1). \tag{4}
```

Indeed at each anchor, the time length per lift is $`2/(qNv)`$. Multiplying by $`q^2`$ and using $`R=v/(JN)`$, the absolute contribution of that anchor is at most

```math
\frac{2}{JN^2}\sum_{w:(w,v/J)=g}|q\mathcal A(w/g)|.
```

The term $`o_q(1)`$ tends to zero at fixed $`q`$ as $`N\to\infty`$. The first term then vanishes on the escaping prime blocks.

Now [removal of the translated term](../slope-palm/composite.md#4-removing-the-translation) applies. It uses the limiting signed estimate at fixed translation distance, which is exactly what (4) supplies. The pointwise lower bound on $`S_v`$ is uniform in that distance. The exceptional mass where translated points can occur tends to zero as the distance tends to infinity after the prime limit. Hence there is zero linear witness mass, including with the original election.

The remainder is the [deduction from vanishing witnesses](../slope-palm/README.md#2-proof-of-the-theorems). Homogeneity, affine elimination and the product and level argument give (3) for the full observation. If Theorem 2 fails, the [comparable-speed reduction](../cusp-extra/README.md#1-statement) produces one factor and one such sublist with nonconstant conditional factorial second moment for its linear lattice. Sparsity forces $`M/N\to\infty`$ on that range. Theorem 1 applies there retaining the original election and gives a contradiction.

## 3. Checks

Run [the finite checks](check_cubic.py) with Python 3.9 or later and assertions enabled.

```sh
python3 -IB check_cubic.py
```

The checks compare lifted characters on 3,392 small cases by exact residue multisets. Among 883,136 surviving frequency triples, 865,600 give nonzero terms after clearing denominators, including 208,064 with a frequency on the first axis. The script also checks 35,612 ratio identities, 810 direction tests, 339,971 rank estimates and 679,942 axis estimates. These finite checks illustrate the counting arguments. All asymptotic bounds are proved in the chapters above.
