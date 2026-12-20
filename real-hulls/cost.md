# The cost of changes

[Action](modules.md) · [Coding](coding.md)

Write $`T=T_p`$ for the fixed prime step of (3). At times $`j\ge0`$ use the finite modules $`L^j_\ell=p^j K_\ell(T^j\omega)`$ in common coordinates. Write

```math
a(j,k)=a_{p^{k-j}}(T^j x)
  \quad(0\le j\le k).
```

In particular $`a(j,k)_\ell=F_{\ell,p^j}F_{\ell,p^k}^{-1}`$.

**Lemma 1.** For any $`\eta>0`$, $`\epsilon>0`$, there is a finite set $`S`$ of primes and an event $`E`$ of probability $`>1-\eta`$, with the following properties. Call $`j`$ good if $`T^j x\in E`$.

1. At good $`j\le k`$ the modules satisfy $`L^k_\ell\subseteq L^j_\ell`$ outside $`S`$. For $`\ell\in S`$ the matrix $`a(j,k)_\ell`$ and its inverse have local norm at most $`C p^{k-j}`$ with $`C`$ fixed.
2. For all sufficiently large $`n`$, except on an event of probability $`<\eta`$, whenever $`0,n`$ are both good,

```math
\sum_{i}\sum_{\ell\notin S}
\log [L^0_{i,\ell}:L^n_{i,\ell}]\le\epsilon n.
\tag{4}
```

The index $`i`$ denotes factors. This lemma holds for every dominated law in [the action setup](modules.md#3-the-lattice-quotient).

## 1. Endpoint estimates

Work in one factor under the original law. Use any fixed small allowance for the failure probabilities, chosen in terms of $`\eta`$, the number of factors and the domination constant. We may add the common Haar translation in $`K`$ of [Modules §1](modules.md#1-a-common-group-of-dilations).
Denote the law of hidden location $`Y`$ by $`\mu`$ and the Haar label by $`Z`$ in the component. The hidden laws at future times $`k`$, in current units up to translations, are obtained by sampling $`Z`$ and conditioning on its successively longer prefixes $`Z\bmod p^k`$. This assertion about the sequence of measures uses a single uniform random prefix path. Its coordinates are uniform compatible residues by the common translation. In particular it applies to shape comparisons of the current modules with **all** the subsequent modules at once.

For a sufficiently large finite initial set $`S`$, the marginal on the complementary places is close in total variation to uniform measure on a translate of $`L^0_{S^c}=\prod_{\ell\notin S}L^0_\ell`$ with arbitrarily high probability. This follows by [tail approximation](../tight-erosion/windows.md#1-local-shapes), or by approximating the density in $`L^1`$ by sums using finitely many places and the integral tail. Choose the tolerance small. We can require mass at least $`1-\delta`$ in one coset, where $`\delta`$ is as small as needed. Furthermore the subset of that coset on which the marginal density relative to uniform probability is at most two has mass $`\ge1-\delta`$ as well after a sufficiently accurate approximation.

For each $`\ell\in S`$ similarly choose a set of mass $`\ge1-\delta`$ contained in at most $`B`$ cosets of $`L^0_\ell`$ and with density at most $`B`$ relative to Haar of mass one on this module. Use absolute continuity and exhaustion to choose a fixed $`B`$ outside arbitrarily small probability. For these finitely many tests one may take the error $`\delta`$ still smaller, separately from the tail test.

By the maximal inequality for nonnegative martingales, except with conditional probability $`\le10\delta`$ per test, its chosen set has mass $`\ge9/10`$ for every future conditional law. Apply this to the conditional probabilities of the complement given the growing prefix.
Use all these current and future requirements to define good times. If working on a projection, test on the original space with its sampled lift as in Modules §3. Thus $`E`$ may use the original data. All current probability tests are stationary there. Intrinsic coset choices can be made by using all cosets above a fixed positive mass and truncating their densities. For the tail use its unique coset of mass greater than $`1/2`$. The maximal inequality calculation therefore applies regardless of the choice of origins.

For good $`j,k`$, the almost uniform law at $`k`$ on a tail coset gives mass $`\ge9/10`$ to the earlier tail coset. Any two such cosets are disjoint or intersect in a coset of the intersection subgroup. A proper restriction of the latter-time module costs at least half the uniform probability, so we have the claimed inclusion. At each $`\ell\in S`$ the two chosen sets have intersection of mass $`\ge4/5`$ in the law at $`k`$. Their intersection lies in at most $`B^2`$ cosets of $`L^j_\ell\cap L^k_\ell`$. In common coordinates the law at $`k`$ is bounded as a measure by $`p^{k-j}`$ times that at $`j`$ from the prefix probability. Applying the two density bounds separately gives

```math
[L^j_\ell:L^j_\ell\cap L^k_\ell]\le2B^3 p^{k-j},\qquad
[L^k_\ell:L^j_\ell\cap L^k_\ell]\le 2B^3.
```

An index bounds the denominators of the basis change by annihilating the corresponding quotient. This proves part 1.

## 2. Little information at high places

With natural logarithms, in a single environment take the mutual information of $`Y_{S^c}`$ with $`Z\bmod p`$. Write $`b_S`$ for its average. Then $`b_S\to0`$ as $`S`$ increases to all primes.
Indeed approximate each of the finitely many label subdensities by the same type of $`L^1`$ approximation as in §1. The joint law becomes arbitrarily close to the product of the label law and the tail marginal. Equivalently the posterior label law is close on average to uniform. Use continuity and boundedness of entropy on this fixed simplex and then bounded convergence.

By the chain rule the mean mutual information for $`Z\bmod p^n`$ is exactly $`n b_S`$. After conditioning on each prefix the remaining label digits and the location, transformed by the affine changes at the individual places, are those of the projected component. These changes preserve information. Average over prefixes by stationarity, as in §1.

For a realized prefix the relative entropy of the conditional tail law against the original is a nonnegative random variable $`D`$ of mean $`n b_S`$. When $`0,n`$ are good, intersect the later tail coset with the earlier set of controlled density. The intersection has mass at least $`4/5`$ under the conditional law and at most

```math
2/[L^0_{S^c}:L^n_{S^c}]
```

under the original law by nesting. Testing this set and its complement gives

```math
D\ge (4/5)\log[L^0_{S^c}:L^n_{S^c}]-2\log 2.
```

Choose $`S`$ sufficiently large in advance for both §1 and the smallness of $`b_S`$. Markov's inequality and summing over the fixed tuple prove (4), then domination proves the stated version.

## 3. An eventual form

We will need (4) at **all** late good endpoints on a single large set. More precisely, given any $`\epsilon,\delta>0`$, we can obtain an event of arbitrarily high probability on which time zero is good, the upper density of bad times is at most $`\delta`$, and (4) holds for all sufficiently large good $`n`$.

Use the original law before domination. Apply Lemma 1 with $`\epsilon/2`$ and arbitrarily small $`\eta`$. On $`E`$ let $`g`$ be the sum of log indices up to the next return to $`E`$, finite almost surely by recurrence. Put $`g=0`$ off $`E`$. For good endpoints the sum in (4) is exactly $`\sum_{j<n}g(T^j x)`$ by nesting and stationarity of the local comparisons. The averages of $`g`$ converge almost surely to an extended nonnegative limit. Indeed apply the ergodic theorem to its truncations, then on the invariant sets where the increasing limit of their conditional means is bounded, apply it to $`g`$ itself by integrability there. Where the limit is infinite the assertion follows by the lower bounds alone.

If that limit exceeds $`\epsilon/2`$, for all sufficiently large $`n`$ either an endpoint is bad or (4) fails with $`\epsilon/2`$. Fatou and Lemma 1 bound this event by $`3\eta`$. The bad frequency exceeds $`\delta`$ on probability at most $`\eta/\delta`$ by ergodic averaging. This proves the claim. The same reasoning permits adding any further requirements of sufficiently high probability to good times. In that case keep the sum from the original returns, which still counts the total between any two retained good endpoints.
