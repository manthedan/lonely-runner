# Predicting locations from independent observations

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Two independent observations can each conceal an event that they determine together. Under the translation and rational dilation laws on the adèles this cannot happen for the locations of a point process in the following sense. Any location predictable on a countable list from the observations together is predictable on a countable list from one observation alone.

## 1. Location theorem

Write $`F=\mathbb A_f`$, $`K=\widehat{\mathbb Z}`$, $`G=\mathbb R\times F`$ with Haar volume $`|[0,1]\times K|=1`$. Use standard Borel spaces and simultaneous actions by translations of $`G`$ and dilations by positive rationals. All laws below are jointly invariant under these actions. Each observation carries its own action. Independence of observations means ordinary joint independence of their entire values.

Take a simple point process $`X`$ on $`G`$ of finite intensity $`c\,dg`$ with product ordered factorial pairs. Extra marks in a standard Borel space are allowed, with the first intensity and pair law understood on marked points. The actions transport the marks with the points. For an observation $`B`$ call a point **located** by $`B`$ if its position is an atom of $`\mathbb E[X\mid B]`$ on $`G`$. This is the largest sublist of actual points on any countable list of positions known from $`B`$, up to null sets for each such list. For instance every point observed directly belongs to it.

**Theorem 1.** For any finite or countable family of independent observations $`B_i`$, the points located by the joint observation are precisely the union of the lists located separately, almost surely.

Let $`Z`$ consist of the remaining points and $`Y=X-Z`$. Write $`\mathcal I`$ for the events invariant under translations and all positive rational dilations of the entire law. There is a bounded $`\mathcal I`$-measurable random rate on marks $`\alpha_Z`$ such that

```math
\mathbb E[Z\mid (B_i)_i,\mathcal I,Y]
  =\mathbb E[Z\mid(B_i)_i,\mathcal I]
  =dg\,\alpha_Z(dx). \tag{1}
```

The conditioning gives the entire marked $`Y`$ including which candidates occur. In particular the location theorem still holds on revealing the marks and occurrence states of all the located points.

We also prove the following variant. For a nonnegative random measure $`M`$ on $`G`$ with intensity $`c\,dg`$ and $`\operatorname{Var} M(f)\le C\|f\|_2^2`$, if $`\mathbb E[M\mid B_i]=c\,dg`$ for every input, the same holds given all of them. This applies to arbitrary independent observations beyond the [Poisson and Gaussian cases](../prime-locality/README.md#2-the-operator-and-its-consequences).

## 2. Operator theorem

Take separable complex Hilbert spaces $`H_1,H_2`$ with unitary actions of the same affine group, strongly continuous for translations. The input action on $`L^2(G)`$ is given by translating tests and by $`f\mapsto f(q\,\cdot)`$. The tensor product uses the simultaneous action. For $`Y\in H_1\otimes H_2`$ put

```math
\|Y\|_{\mathrm{op}}=\sup_{\|u\|,\|v\|\le1}
|\langle Y,u\otimes v\rangle|.
```

This is the operator norm of its Hilbert–Schmidt matrix.

**Theorem 2.** Suppose $`T:L^2(G)\to H_1\otimes H_2`$ is a bounded intertwiner. For a Schwartz function $`f`$ on the real line put $`f_t(x)=\sqrt t\,f(tx)`$. If

```math
\lim_{t\to\infty}
\|T(f_t\otimes1_K)\|_{\mathrm{op}}=0 \tag{2}
```

for every such $`f`$, then $`T=0`$.

For the application the kernel operator norm in (2) is $`O_f(t^{-1/2})`$ by the two separate conditional intensity bounds. The theorem uses both the full translation action and the dilations. No regular spectrum condition is imposed on the individual factors.

## 3. Application to two recurrence tests

Use $`X`$ as in §1 with the product pair law also on extra marks. A recurring real gap is a [nonzero atom of the real displacement law in a real ergodic component](../prime-locality/recurrent.md#1-ordinary-process), using the consistent selections on ordinary cells. A recurring finite displacement is [the analogous test in a component for $`F`$](../finite-blocks/README.md#1-stationary-process) with both times in a bounded window. Write $`Y_R,Y_F`$ for the lists of actual points in such pairs. Set

```math
Y=Y_R\cup Y_F,\qquad Z=X-Y.
```

**Theorem 3.** Suppose the law of $`X`$ is ergodic under the full translation group $`G`$. Then the two lists $`Y_R,Y_F`$ are disjoint almost surely, and the conditional intensity of $`Z`$ given both lists, with their marks, equals its ordinary intensity.

For a cover suppose points with finite coordinate in $`K`$ cover the real line by closed intervals centered at their times, of lengths $`\ell`$ given by their marks, bounded above and away from zero. Suppose their mean total coverage is $`m\le2`$.

* Under the ergodicity hypothesis of Theorem 3 the points in $`Z`$ contribute mean at least $`1+1/1000`$.
* Without this ergodicity hypothesis the points in $`Z`$ contribute mean at least $`2+1/500-m\ge1/500`$. This uses a new estimate on each list separately.

No ergodicity under either individual direction is required. We do not know the first bound in the general translation mixture, where the ergodic components need not individually have the dilation symmetries.

## 4. Proof guide

* [Two frequencies](frequencies.md) identifies the joint distribution of the two finite frequencies of a tensor. Their sum is Haar on $`K`$, independent of their ratios to that sum. Recombining two independent samples forces one frequency to be divisible by almost every prime of a suitable set, in harmonic measure.
* [Exchanges](exchanges.md) chooses comparable prime pairs from that set and transfers a positive trace-class operator at a prescribed frequency of the other factor.
* [A fourth moment](fourth.md) couples two frequencies agreeing at large primes, then resamples them independently. It obtains a nonvanishing fourth moment of singular values at arbitrarily large real scales.
* [Location](location.md) proves the results in §1.
* [Directional factors](directions.md) proves Theorem 3.
* [Covers](cover.md) gives the two numerical bounds by testing nineteen times together.

## 5. Checks

Run [the finite diagnostics](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The first tests count 1,289 cancellations in 11,569 unit trials and verify the variance sum on 6,911 residue classes. The local projections use 36,540 pairs with 1,680 retained, including 600 with a pole away from the two selected primes. The matrix tests check 5,824 projections, 992 of zero trace and 9,664 comparisons on the others. The resampling calculation uses 10,640 trace products across 18 steps. The last test checks 20 possible miss counts, 18 extremal vectors and 1,140 mixtures in the cover estimate. These are finite tests of individual steps. They do not verify the limiting or spectral arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
