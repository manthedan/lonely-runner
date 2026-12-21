# Geometric progressions in almost covers

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose at most $`N`$ integer speeds almost cover the circle by returns within $`1/N`$ of an integer. If few pairs have small reduced height, the list must contain many geometric progressions of any fixed length. We can prescribe a base, for example two, and obtain a common ratio equal to a bounded positive power of that base. The first terms may all be required to be multiples of any prescribed fixed integer.

The proof finds one centered progression where every sufficiently small neighborhood of the origin contains many selected indices in every fixed sublattice $`h\mathbb Z^d`$. This gives geometric progressions together with the quadratic patterns of [Central layers](../central-layers/README.md).

## 1. The alternative

Let $`V`$ be a set of at most $`N`$ distinct positive integers. Write

```math
p_N(V)=\Pr_\theta(\|v\theta\|>1/N\text{ for every }v\in V),
  \qquad H(v,w)=\max(v,w)/\gcd(v,w),
```

where $`\theta`$ is uniform modulo one and $`\|\cdot\|`$ denotes distance to an integer. Fix $`\mu>b_*`$, where $`b_*=2.704189443\ldots`$ is the [five-prime exponent](../three-omissions/README.md#1-weighted-triples). For instance take $`\mu=2.7042`$.

**Theorem.** Fix integers $`k,l\ge3`$, $`a\ge2`$ and $`h\ge1`$. There exist $`\delta>0`$, $`C<\infty`$ and $`N_0`$ such that whenever $`N\ge N_0`$ and $`p_N(V)<\delta`$, at least one of the following holds.

1. At least $`\delta N^2`$ ordered pairs have $`H(v,w)\le N^{\mu-\delta}`$ and, for some positive integer $`g`$,

```math
|V\cap g[1,N^{\mu-\delta}]|\ \ge\ N\exp(-C\log N/\log\log N).
```

Here $`g[1,L]`$ denotes the set of positive multiples $`gj`$ with $`j\le L`$.
2. There is an integer $`1\le r\le C`$ with at least $`\delta N`$ positive integers $`v`$ satisfying

```math
h\mid v,\qquad v,a^r v,\ldots,a^{(k-1)r}v\in V.
```

In the second alternative we also obtain, for the same $`r`$, integers $`2\le q_1<\cdots<q_l\le C`$ in arithmetic progression and at least $`\delta N^2`$ distinct integer pairs $`(X,Y)`$ for which

```math
v_{ij}=h a^{ir}(q_j X+(q_j^2+1)Y)\in V
  \qquad(0\le i<k,\ 1\le j\le l). \tag{1}
```

Every array has distinct entries. Every pair in different columns has height greater than $`N^{\mu-\delta}`$. Entries in one column form a geometric progression. Within a row any three columns obey the [equation with no nonempty zero subsum of the coefficients](../central-layers/README.md#1-the-alternative).

The constants can depend on all the fixed parameters. The theorem leaves open the possibility of the second alternative occurring alone and does not establish the Lonely Runner conjecture.

## 2. Planar boxes

There is also a planar version for each fixed $`\epsilon>0`$. Use the hypotheses of [Planar moments](../planar-moments/central.md#2-nonconcentration-in-the-plane). More precisely suppose every $`v\in V`$ is $`A x_v+B y_v`$ with $`\gcd(A,B)=1`$, integral row $`(x_v,y_v)`$, $`|x_v|\le I`$, $`|y_v|\le J`$, and integral $`1\le I\le J`$. Set $`H=\max(|A|I,|B|J)/N`$.

**Planar theorem.** For constants $`\delta>0`$, $`C<\infty`$ and $`N_0`$ depending only on $`\epsilon,k,l,a,h`$, suppose $`H\ge N^\epsilon`$, $`IJ\le N^{1+\delta}`$, $`p_N(V)<\delta`$ and $`N\ge N_0`$. Then either at least $`\delta N`$ labels lie in $`|B|\{1,\ldots,J\}`$ or both geometric conclusions of §1 hold with the cross-column height cutoff in (1) replaced by $`N^{1+\epsilon/3}`$.

## 3. Proof map and checks

* [The index density](profile.md) gives the lower bound (3) after finitely many simultaneous real and finite-coordinate dilations. We condition on one short primitive vector per higher-dimensional class, preserving the usual intensity of independent columns. The vertical residue of this vector controls the denominators of the remaining rational multiples.
* [The progression argument](patterns.md) uses the bound at different scales on a single set of base indices. It proves both theorems and restores the original heights.
* [Thin slabs](slabs.md) gives a linear bound in the width, simultaneously for every direction and with a fixed sublattice condition, inside one bounded progression window. The independent [shear argument](../central-tails/README.md) gives a related bound over all centered parts in a class.

Run the [finite checks](check_rays.py) with Python 3.10 or later.

```sh
python3 -IB check_rays.py
```

The script checks 55,039 primitive markers, 2,798 conditional residues, 49,749 exact denominators, 88,338 quotient actions, 12,996 shears, 44,730 Jacobian identities and 1,512 index dilations. These calculations illustrate finite steps of the argument.
