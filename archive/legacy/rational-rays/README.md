# Actual rational multiples in a centered class

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Consider a decomposition of an almost covering list into an additively sparse set and countably many selections in generalized arithmetic progressions. With a hypothesis on shared centers in the sparse set, one progression class contains a rational multiple of almost every index of a fixed centered ball, in the sense below.

This applies to the **actual selections**, permitting arbitrary correlations of their colors along each rational line. The number, denominators and horizontal ranges of the structural parts can be unbounded. No rate of decay of their total density outside finite prefixes is required.

## 1. Statement

Use the minimal speed prefix, scale $`B`$, split $`V=W\sqcup S`$ and subsequences in [Central layers §§1–2](../central-layers/offsets.md#1-choosing-the-speed-scale), allowing centered layers. Thus $`V`$ has at most $`N`$ distinct positive integer speeds, almost covers at radius $`1/N`$, and has polynomial size. For some $`\mu>b_*`$, where $`b_*=2.704189443\ldots`$ is the [five-prime exponent](../three-omissions/README.md#1-weighted-triples), assume all but $`o(N^2)`$ pairs satisfy $`\max(v,w)/\gcd(v,w)\ge N^{\mu-\eta_N}`$ with $`\eta_N\to0`$. The sparse set $`W`$ has additive energy $`o(N^3)`$. Impose the [condition on shared centers](../dilation-groups/README.md#1-theorem) on $`W`$ with elections internal to $`W`$.

Use the [classes and rational layers](../progressions/horizontal.md#1-classes-and-rational-layers) for the disjoint positive-density parts of $`S`$. The total omitted density tends to zero along finite prefixes. In each class fix the common presentation with horizontal basis matrix $`P`$ of determinant $`1/N`$, shrinking columns and horizontal dimension $`d`$. Write its integral speed map as

```math
(j,k)\longmapsto aPj+h^Tk.
```

Every finite collection of parts uses bounded horizontal positions $`Pj`$ and finitely many layers $`k`$, with bounded denominators in both $`j,k`$. The offset list may grow along the exhaustion. Each finite system has no bounded nonzero relation, and the different classes are noncomparable. In dimension one every zero-layer part has zero density by the pair hypothesis. Use the velocity bounds per finite system of the cited reduction, adjoining new offset directions from actual parts. All these finite systems meet the polynomial size requirements in the conditional moment results.

**Theorem.** On a further subsequence there exist a class of dimension $`d\ge2`$ and a number $`\alpha>0`$ with the following property. For every $`\eta>0`$ there are finitely many parts in that class and a finite set $`T\subset\mathbb Q\setminus\{0\}`$ such that, writing $`A_N`$ for the selected zero-layer horizontal indices in those parts,

```math
\limsup_N \frac1N
\#\{j\in\mathbb Z^d:0<|Pj|<\alpha,\quad
tj\notin A_N\text{ for every }t\in T\}<\eta. \tag{1}
```

The selected positions use positive speeds only. In particular the speeds supplied on the line of $`j`$ are rational multiples of $`|aPj|`$.

For primitive $`j`$, if all zero-layer parts in that class use integral horizontal indices, one may take only integral multipliers. If also the selected horizontal positions stay in a common bounded region, the integral multipliers for primitive indices in any fixed annulus inside the ball have a uniform bound. The general assertion does not give one finite list $`T`$ independent of $`\eta`$.

## 2. Proof map

The proof argues by contradiction using a color on each line that says all its selections are missing. Marginal probabilities for these colors can be arbitrarily small, and even pairwise independence does not imply simultaneous occurrence in many classes.

1. [Candidates](candidates.md) supplies many primitive columns per class. Normalize each missing bit by its conditional mean. Pairwise independence makes products of these normalized bits average like one against bounded ordinary tests on the tuples.
2. [Prime denominators](denominators.md) assigns each tuple a fresh prime $`p`$ and imposes vertical divisibility by $`p`$ for the selected column of each class. At time $`j\theta/p`$ the columns survive and become short. Averaging the other divisibility conditions over independent prime choices removes their effect on any single class.
3. [The tail](tails.md) repeats each tuple with several distinct primes. Conditional on the ordinary data, the marks on unwanted lines are pairwise independent. Repetitions using the same line require an additional divisibility condition and can be deleted cheaply. This permits the use of the countable tail even when the missing probabilities are small.
4. [The line argument](line.md) applies the conditional sparse moment theorem averaged over integer dilations to the chosen base times. It gives the contradiction to the sparse mass bound.

## 3. Checks

Run [the finite diagnostics](check_rays.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_rays.py
```

The script tests 179,424 last-row transvections, 1,024 configurations of harmonic weights, 864,000 instances of three classes with a joint dependence, and 332,328 rational line collisions under two changes of time. The limiting estimates use the arguments in the proof chapters.
