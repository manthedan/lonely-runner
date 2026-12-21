# An outside list tested against a rational grid

[Main results and proof index](README.md)

## 1. Statement

Use [the notation of the lifts](lifts.md#1-normalization), including $`L,\ell,D(H)`$ and the fixed size and interval bounds. Let A be a union of boundedly many lists, called the inside lists. Assume

```math
v/G\le NH,\qquad d_v=G/(G,v)\le D(H)
  \qquad(v\in A). \tag{1}
```

There is no upper bound on G. Allow an outside list B with either

```math
w/G>NH^2\qquad\text{or}\qquad \log d_w>\ell^{10}
  \qquad(w\in B). \tag{2}
```

On B let X be any count with fixed total cap on the weights at a common center and arbitrary gcd marks. On the inside lists use raw counts and internal winners. The tests may use sublists chosen after the internal election in one of the inside lists, intervals depending on the label, and counts of pairs of such hits having distinct centers. Let F be any uniformly bounded function of a fixed finite number of these inside statistics. Then

```math
\mathbb E FX=\mathbb E F\,\mathbb E X+o(1). \tag{3}
```

Moreover the expected number of winning intervals in A newly won after removing competitors in B is $`o(1)`$ if the inside election is on A and all intervals have the same centered error window. The latter conclusion concerns the change from the election in $`A\cup B`$. It also bounds the cost of losses to B in any larger election, meaning only those centers at which B has a smaller label.

## 2. Faster speeds

Split B according to (2), using the first condition first. For those labels apply [the outside first moment](../poisson-rows/close.md#5-an-outside-first-moment). Here the inside function has $`O(GN^2H)`$ boundary points on the time circle. Indeed the total number of hit intervals before any tests is at most this order and a comparison of centers is constant on each common interval of hits. Average X over translations of size at most $`r=1/(GN^2H^{3/2})`$. This costs $`o(1)`$ against F by Cauchy–Schwarz, since the r-neighborhood of its boundaries has measure $`O(H^{-1/2})`$ and $`\|X\|_2=O(1)`$ by the cap.

The averaged X tends in mean square to its expectation. As in the cited proof bound it above and below by sums of indicators centered at each of its rational centers, with radii $`r(1\pm O_C(H^{-1/2}))`$ and weights the original interval lengths times their marks divided by $`2r`$. Each total weight at a center is $`O_C(H^{-1/2})`$, and the weights are constant on reduced fractions of each denominator. The [variance estimate on reduced centers](../projection-cuts/scales.md) applies, giving (3).

## 3. Large denominators

It remains to treat $`w/G\le NH^2`$ with $`\log d_w>\ell^{10}`$. Define $`S=[d_v:v\in A]`$, the least common multiple, equal to one for empty A. This divisor of G has

```math
\log S=O(D(H)\log D(H)).
```

At each prime p dividing S independently keep its entire prime power in S with probability $`\theta=\ell^{-4}`$, writing J for the product kept. Use

```math
Q=(G/S)J.
```

A given inside v fails $`Q\mid v`$ with probability at most $`\theta\omega(d_v)=O(\ell^{-2})`$. Indeed a failure requires that at least one prime of $`d_v`$ be kept.

For each outside w put $`t_p=\nu_p(d_w)`$ and $`s_p=\nu_p(S)`$. Then

```math
\log\frac Q{(Q,w)}
  =\sum_p(t_p-s_p)_+\log p+
  \sum_{p\mid S}\mathbf1_{\{p\ {\mathrm{kept}}\}}\min(t_p,s_p)\log p.
```

Each coefficient in the random sum is at most $`\ell^2`$, since every prime power of S occurs in one inside denominator. The mean of the right side is at least $`\theta\ell^{10}=\ell^6`$. Its variance is at most $`\ell^2`$ times its mean. Thus for each w the probability of a resulting log denominator below $`\ell^6/2`$ is $`o(1)`$ uniformly. Choose one deterministic Q giving both conclusions with $`o(N)`$ exceptions apiece by expectation.

For F the exceptional inside labels may be ignored in mean square. Remove them and elect again in each affected inside list. Any changed observation requires a hit of a deleted label in an enclosing centered window, since a smaller competitor at a given center has a longer such interval. This event has probability $`o(1)`$ and F is bounded. All remaining inside labels are multiples of Q, so the resulting test is a function of $`Qt\bmod1`$, including the internal elections and comparisons of centers. Indeed translating by $`1/Q`$ permutes the full centers and preserves all errors. The outside exceptions cost $`o(1)`$ against the bounded test by their raw first moment, keeping the original marks. The other outside labels obey

```math
\log\!\left(\frac Q{(Q,w)}\right)\ge\ell^6/2,\qquad
w/(NQ)\le H^2 S,\qquad \log\log(e^e H^2 S)=O(\ell^2).
```

The parameter in [Projection cuts, window](../projection-cuts/window.md) tends to zero. Indeed the ratio $`\log\log(e^e H^2 S\,x)/\log x`$ is decreasing for the relevant x and tends to zero already at $`x=\exp(\ell^6/2)`$. Thus the outside first moment given $`Qt`$ is its mean up to $`o_{L^2}(1)`$, with normalization by the fixed center cap if needed. This proves (3).

## 4. Elections and scored triples

For the election conclusion use centered intervals of scaled radius $`\sigma>0`$ on both lists and count internal winners in each separately. Truncate the inside count at a fixed K in (3) and then let K tend to infinity. The error tends to zero by uniform integrability of the inside square and the outside second moment bound. The product expectation is therefore $`O(\sigma^2)+o(1)`$ for each fixed $`\sigma`$. Every inside interval at scaled radius one whose center is lost to a smaller outside label contributes its length times $`\sigma`$ to this product at the smaller radius. Let $`\sigma`$ tend to zero after the upper limit in N. This proves the assertion.

We record the consequence for a mixed or centered score as in [Lifts §4](lifts.md#4-a-large-denominator-in-a-scored-triple), with (6) there on the square of W. On any product with one outside position and two inside positions one has

```math
\mathbb E Z\le \mu_B\mu_1\mu_2+o(1). \tag{4}
```

Here the mean $`\mu_B`$ uses the original masks in the outside position. For an inside winner the mean on the right uses the receiving list's internal election among all **inside** labels of W, enlarging the masks if necessary. Raw means are unchanged.

To see this, first cap the raw role at the first k labels per center in its own list as in Lifts §4. Its rank count is also measurable after the Q restriction in §3 if this role is inside. A change due to the deleted labels requires one of their hits in the enclosing window by the speed order. If this role is outside apply (3) with the resulting fixed cap. Bound by the integral of the outside count times the number of distinct-center pairs in the two inside positions. For this application of (3) truncate the **inside pair count** at a fixed cutoff before dropping the original scores. The score on pairs exceeding the cutoff costs arbitrarily little by the uniform integrability from the two winning positions, since the probability is small by the distinct-center bound. The expectation of the truncated pair count is at most the product of its two single means plus $`o(1)`$ by [the marked pair formula](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers), using one inside W position and [Lifts §3](lifts.md#3-the-pair-calculation-on-the-projection). Let the cutoffs increase. This proves (4).

If the number of W labels outside the inside lists is at most $`\eta N`$, the two inside means in (4) exceed their original values by $`O_C(\eta)`$ at most. Each extra inside winner in the enclosing centered window forces a hit by a smaller outside competitor at that center, with distinct centers requiring distinct hits. If also $`|B|\le\eta N`$, replacing both inside means by their original means thus adds only $`O_C(\eta^2)`$ to (4).
