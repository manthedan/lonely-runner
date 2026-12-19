# Sampling and small masks

[Statement and proof index](README.md)

Use any process $`X`$ under [Theorem 1](README.md#2-reduced-observations-and-singularity). Put $`L`$ equal to a finite-measure label band. Color each root independently given $`X`$, including separate occurrences of repeated roots, using colors $`1,\ldots,k`$ with fixed probabilities $`t_i>0`$ and a spare color with probability $`1-\sum_i t_i>0`$. Retain the original labels as well in this enlarged process.

## 1. Reading one root at a time

The enlarged law still has all required symmetries and raw and pair bounds, by independent coloring within the marks and across distinct times. Every announced time of $`X`$ is still announced in the enlarged process. Indeed the old predictable set remains predictable there and has countable sections. No actual time in such a set can have zero mass in the enlarged compensator, by compensation.

For each $`i`$, let $`Y_i`$ record only the ordinary roots in $`L`$ of color $`i`$, with the multiset observation of Theorem 1 on $`J_i`$. For one root write $`z_i`$ for its vector of valuations at $`J_i`$, and let $`\mu_i`$ be the probability law of this vector for a Haar coordinate on $`\widehat{\mathbb Z}`$. Fix $`D,H>0`$ as in [the experiment](README.md#3-a-finite-necessary-condition). Choose $`H'>H`$ with $`-D-H'`$ rational. Write $`O_i`$ for the sequence of marks of $`Y_i`$ in reverse order before that cutoff. Let $`F_i`$ be the [order-only test](order.md#1-a-smaller-record) on a candidate and this sequence, for all candidates in $`[-D,D]`$.

Almost surely, for **every** ordinary root in $`L`$ at an announced time $`s`$ of $`X`$ with $`|s|\le D`$,

```math
F_i(\{z_i\},O_i)=1. \tag{18}
```

Here $`\{z_i\}`$ is a singleton multiset even if that root is unobserved or there are other roots at the same time. To see this, condition on the original process and on all colors outside that time. The earlier observation is fixed. The root in question has probability $`t_i(1-t_i)^{r-1}>0`$ to be the only one of color $`i`$ among the $`r`$ ordinary roots in $`L`$ at this time. The number $`r`$ is finite almost surely on the whole observed time axis by the raw bound. Theorem 1 applies on this positive conditional probability event, so its almost sure selection yields (18) without a condition on the colors at the time. An enumeration using the original process permits the argument simultaneously at all occurrences and all observers.

We may require that this singleton test be null under $`\mu_i`$ times the ordinary law of the earlier observation. Indeed let $`\xi_i`$ be the intensity per unit time of all individual ordinary roots in $`L`$ projected onto $`z_i`$, ignoring the colors. Then $`\xi_i\le\sigma(L)\mu_i`$. The intensity of singleton multiset marks in $`Y_i`$, identified with their single entries, is equivalent to $`\xi_i`$. This follows by integrating the strictly positive probability above for each root. The test on singletons is null under $`\xi_i`$ times the law of the earlier observation by Theorem 1. Set it to zero also where $`d\xi_i/d\mu_i=0`$. This leaves (18) unchanged and gives the required null test. No lower bound on the density of projected root marks is used.

## 2. Finite approximations

For each observer there are two finite measures on a valuation vector $`z_i`$ and the earlier sequence $`O_i`$.

* Use the expected sum at all individual ordinary roots in $`L`$ at announced times of $`X`$ with $`|s|\le D`$, recording $`z_i,O_i`$.
* Use $`\mu_i`$ times the ordinary law of $`O_i`$.

The first has mass at most $`2D\sigma(L)`$, and the test is one almost everywhere for it. The test is zero almost everywhere for the second by §1. Approximate it in the sum of the two measures by a finite union of rectangles using a finite number of valuations with finite caps in $`z_i`$ and a finite initial segment of $`O_i`$ with finitely many capped valuations and capped multiplicities. These generate the relevant sigma fields. In particular multiplicities of all finite types on common refinements describe arbitrary finite multisets by exhaustion. Write $`d_i`$ for the product of the prime powers in these finite cuts, enlarging exponents as needed. Each vector of capped valuations is equivalent to the divisor of $`d_i`$ with those exponents.

This gives a mask for every input, with expected volume as small as desired and expected missed count in the first measure as small as desired. The probability of volume greater than $`\epsilon`$ is bounded by the mean volume divided by $`\epsilon`$. Replace every such output by the empty mask. With probability arbitrarily close to one **every** ordinary root as in (18) in $`[-D,D]`$ is then selected by every observer. Use the expectation bound on the number of misses before replacement and then the probability bound for replacement.

Lastly restrict each sequence to a sufficiently long bounded rational interval ending at $`-D-H'`$, using the empty symbol when too few observations are present. For positive rate the finite prefix is unchanged with probability tending to one as the interval grows by (19). In the zero-rate case the first measure vanishes as well and the masks may be empty. This constructs the finite rules with bounded observation windows, still without any input timestamps.
