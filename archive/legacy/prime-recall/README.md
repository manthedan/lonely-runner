# Recovering labels from a sparse ordinary record

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

In a hard cover satisfying all the prime projections, we keep an arbitrarily small positive fraction of the points independently. The observer knows their order, interval lengths and profinite labels. We prove that the observation determines the exact profinite label of every point which is ever alone covering part of the line, in the original process or after any of the projections. The decoder knows these labels as a set. It requires no times and no observations with nonintegral finite coordinates.

## 1. Setting

Use the [all-prime process](../prime-lags/README.md#1-setting). For clarity, let $`X`$ be a stationary process of points

```math
(s_i,\lambda_i,\ell_i)\in
\mathbb R\times K\times [a,b],
  \qquad K=\widehat{\mathbb Z},\qquad 0<a\le b<\infty.
```

Assume intensity $`ds\,d\lambda\,\nu(d\ell)`$, with Haar probability on $`K`$ and $`0<c=\nu([a,b])<\infty`$. Assume the product square of this intensity for ordered distinct pairs. At each prime $`p`$ and each residue $`j`$ retain only points with $`\lambda_i\equiv j\bmod p`$ and change coordinates by

```math
(s,\lambda,\ell)\longmapsto
(s/p,(\lambda-j)/p,\ell).
```

Assume this preserves the law. Thus we can also project at every positive integer $`d`$ by iteration. Times are distinct and labels $`\lambda_i`$ are distinct almost surely by product pairs.

Require coverage of the real line almost surely by the intervals of lengths $`\ell_i`$ centered at $`s_i`$. This holds in all projections simultaneously. Call a point **active** if, after projecting to its own residue at some $`d\ge1`$, there is a nonempty open interval covered by that point alone. The choice $`d=1`$ is included. In this definition one may always avoid all endpoints.

## 2. What can be recovered

Independently disclose each point with a fixed probability $`\theta\in(0,1]`$. Observe the doubly infinite sequence of pairs $`(\lambda_i,\ell_i)`$ from the disclosed points in time order, indexed with zero at the first such point at or after time zero. Disclosures exist infinitely often on each side by the first and second moments.

**Theorem 1.** The set of profinite labels of **all active points**, including undisclosed ones, is determined almost surely by this observation. More precisely there is a measurable enumeration from the observation giving exactly that countable set, up to a null event. Equivalently, two conditionally independent completions given the observation have exactly the same active labels almost surely.

The assertion still holds if the observation is reindexed by any finite shift, possibly unknown. In the proof we will obtain the same conclusion for any coupling of two realizations of the process with the stated disclosure law in each marginal and with the same observed sequence up to such a shift.

An active point is a useful test when the mean coverage $`m=\int\ell\,d\nu`$ is at most two. Indeed at a fixed time the number of covering points has mean $`m`$, variance $`m`$ and is positive almost surely. If it were at least two almost surely this would contradict either the mean or the variance. Thus there is positive intensity of points already active at $`d=1`$.

We recover neither the times nor the full lengths by this argument. No assertion that the cover is impossible follows yet.

## 3. Proof guide

A point remains active along many products of prime projections in a precise averaged sense. We sample independent primes with $`\Pr(\log p>u)`$ of order $`1/u`$. In a dictionary of $`n`$ draws, we use products of small random subsets and suppress the largest draw. [Random prime products](dictionary.md) proves two facts about this experiment.

* After fixing a typical point, the activation test succeeds on a positive fraction of the products at every sufficiently large dyadic $`n`$, for suitable subset proportions.
* The products themselves are small compared with the modulus of any agreement on all but $`O(\log n)`$ draws. Product pairs then ensure that at most one point in the relevant time range has such agreement with a candidate label.

We test the counts at a fixed offset in the projections for one label. [Disclosed counts](counts.md) recovers the empirical distribution of the counts without the possible exceptional point. Indeed no other point can influence many tests. Uniform concentration for the disclosure bits holds over all labels at the resolutions used. We invert binomial thinning by uniqueness of power series.

At an undisclosed active point this distribution must have mass at zero, using an offset where the point is essential. [Reconstruction](reconstruction.md) applies the same test to another completion. Unless an exceptional undisclosed point is present, all the projected counts there before thinning are positive by coverage. Agreement on nearly all draws thus becomes compulsory. Uniqueness between adjacent dyadic scales makes the exceptional point fixed, and the repeated draws force exact equality at every digit.

The [spatial Pinsker theorem](../prime-entropy/README.md) uses an enlarged process with poles. The present approach uses only the ordinary record and differs also in the output, which concerns labels recovered without locations.

## 4. Checks

Run the [finite diagnostics](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The exact tests replay 43,680 successive projections and 325 subset comparisons, 16,870 avoidance bounds and 70,350 agreement tests with prime powers, 90 disclosure averages and 495 inversions. They also check 1,536 count truncations and 21,504 changes of single disclosure bits. The almost sure limits and the coupling argument require separate proof review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
