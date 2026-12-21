# A change of law by short vectors

[Overview](README.md)

## 1. Working at fixed class intensities

Mark a fixed finite number of classes above a positive threshold for $`W`$, weighting by summing over all such ordered tuples and normalizing. Assume this is possible. Condition on the speed measures of all the colors, including the complement of the chosen classes. Work throughout at almost every such choice, as in [the marked class law](../prime-contact/lattice.md#1-the-data-in-a-real-component). Write $`\beta_0`$ for the speed measure of the complement, $`c=\beta_0(E)`$ and $`m_0=\int(2/x)\,\beta_0(dx)`$. The [simultaneous coverage bound](../prime-directions/README.md#1-result) already gives $`m_0\ge1`$. In particular $`c>0`$.

Given $`\gamma>0`$, make the preliminary invariant restrictions of [the block construction](../prime-blocks/README.md#1-result) and work with the extended law of [the joint construction](../prime-contact/lattice.md#2-a-joint-law-on-flags-and-samples). The following are the properties we use.

* There are $`b\ge1`$ representatives with marked lattices $`L_i=(D_i,\theta_i)`$ of dimensions $`r_i\ge2`$. In the notation of [the lattice theorem](../prime-joinings/README.md#1-lattice-data), write $`\theta_i=(\lambda_i,\rho_i)`$, with $`\lambda_i`$ the first finite coordinate. These are full markings, using the equivariant compact completions of [the simultaneous application](../prime-joinings/process.md#3-simultaneous-application). Their joint law is product Haar. They are unchanged by real time translations.
* Before weighting, the ordinary process has the projection laws. The extension transports the lattice data by $`T_t`$ at rational scale $`t>0`$, also when the projections use specified residues. On the ordinary real components the complement intensity is $`ds\,\beta_0(dx)\,d\lambda`$. Conditioning further on invariant lattice observations preserves this first intensity. Indeed such conditioning merely reweights the ordinary component laws, by the same joint construction.
* Whenever all $`D_i`$ have nonzero vectors shorter than some fixed threshold $`\epsilon_0>0`$, the marked classes cover the origin with probability at most $`\gamma`$ in that component. This is the [short-vector consequence](../prime-blocks/README.md#1-result), using the threshold for representatives. The component bound still applies under invariant lattice observations.
* On ordered complement pairs with positive real gap, per unit root time, the [product theorem](../prime-joinings/products.md#1-product-flags) applies with the normalization $`1/c^2`$. The displacement $`h=(s,a)`$ has measure $`ds\,da`$ in that normalization. The pair intensity with speeds included before normalization is the product of the two first intensities. Almost surely for the pair measure there is at most one aligned direction among all representatives. Given the displacement, speeds and invariant row with its possible index, the other lattices are independent Haar. In the aligned lattice one primitive vector $`v`$ with positive first coordinate and its full marking are prescribed, and the rest has the prescribed-vector Haar law.

The restrictions and dimensions may change with $`\gamma`$. The speed measures are held fixed.

## 2. The probability weights

Fix $`0<\epsilon<1/2`$ small and let $`0<\beta\le\epsilon`$. In factor $`i`$ put

```math
A_i(\beta)=\{w=(w_1,w_*):0<w_1<\beta,\quad
\|w_*\|_2<\epsilon\}.
```

The dependence on $`\epsilon`$ is suppressed. For a positive integer $`n`$, attach to each sample all tuples of primitive vectors $`w_i\in D_i\cap A_i(\beta)`$ with

```math
\lambda_i(w_i)\in nK. \tag{2}
```

Sum over tuples in expectation and divide by $`M(\beta,n)=\prod_{i=1}^b M_i(\beta,n)`$, where

```math
\begin{aligned}
  M_i(\beta,n)&=\frac{|A_i(\beta)|}{\zeta(r_i)}\,d_{r_i}(n),\\
  d_r(n)&=\frac1n\prod_{\ell\mid n,\ \ell\ \mathrm{prime}}
    \frac{1-\ell^{1-r}}{1-\ell^{-r}}.
\end{aligned}
```

Write $`P_{\beta,n}`$ for this law on the sample and the chosen tuple. It is a probability law by [primitive unfolding](../relative-affine/cusp.md#1-a-test-on-the-target-lattice) and product Haar. Indeed the expected count of primitive vectors in the region is its volume divided by $`\zeta(r_i)`$. At each prime the marking of one primitive vector is uniform among integral rows primitive there. The first coordinate of a Haar integral row is divisible by $`\ell^k`$ with probability $`\ell^{-k}`$. When $`k\ge1`$, primitivity then requires a unit among the last $`r-1`$ coordinates, giving the formula upon conditioning on primitivity.
The first intensity of complement points is unchanged under $`P_{\beta,n}`$. More precisely, counting complement roots per unit time against a nonnegative observation of the lattices and $`w_i`$ gives $`c`$ times the probability integral of that observation. This follows from the component property in §1 by summation, also for the unbounded count of tuples. For $`\sqrt2\epsilon<\epsilon_0`$ the probability that the complement leaves the origin uncovered is at most $`\gamma`$ under every one of these laws.

## 3. Fixed modulus projections

Let $`d\mid n`$ with every prime of $`d`$ still dividing $`n/d`$. Under projection to any fixed residue modulo $`d`$, the law $`P_{\beta,n}`$ becomes

```math
P_{\beta/d,n/d}. \tag{3}
```

Here one transports the vectors by $`w_i\mapsto w_i R_{1/d}`$ with $`R_t=\operatorname{diag}(t,1,\ldots,1)`$. Indeed the new physical marking is $`\lambda_i(w_i)/d`$. At primes of $`d`$ the hidden marking already contains a unit by (2) and primitivity. Conversely a candidate in the target has the same property there since its first entry is divisible by all primes of $`d`$. Elsewhere the markings change only by units. Thus the correspondence is a bijection of the counted tuples, including the real window change. The normalizations are equal by the formula in §2. Use the unweighted projection identity with the lattice transport from §1 to obtain (3).

## 4. Comparing two primes

Take distinct primes $`p,q`$ prime to an integer $`D\ge1`$. Use (2) at $`n=pD`$, change scale by $`t=q/p`$, and compare with (2) at $`qD,\ \beta'=t\beta`$. Here we allow any positive $`\beta,\beta'`$ in the definition of the weights. If each $`\rho_i(w_i)`$ contains a unit at $`q`$, the vectors $`w_i R_t`$ are primitive in the new lattices $`T_t L_i`$ and satisfy all target conditions. This follows from the marking rule just used. The exceptional probability is at most

```math
\sum_i\frac{q-1}{q^{r_i}-1}=O_b(q^{-1}), \tag{4}
```

by primitive unfolding with the test at $`q`$ independent of (2). Also

```math
\frac{M(\beta',qD)}{M(\beta,pD)}
  =1+O_b(1/p+1/q). \tag{5}
```

We will compare **root scores**. Their expectations are taken by summing over complement roots with time in $`[0,1)`$, dividing by $`c`$ and taking expectation in the indicated probability law. An observation is centered on its root and is equivariant under translating the sample and its root together. Suppose the source gives each root a nonnegative score by choosing at most one partner with finite displacement in $`pK`$. Require the score to vanish if the condition on the hidden coordinates at $`q`$ just above fails. Suppose further that in the transformed observation with the transported tuple the target root has score at least the source score, whenever the chosen pair survives. Then

```math
\mathbb E_{\beta,pD}^{\mathrm{root}}[\text{source score}]
\ \le\
  \frac{M(\beta',qD)}{M(\beta,pD)}
\mathbb E_{\beta',qD}^{\mathrm{root}}[\text{target score}]. \tag{6}
```

This is the [chosen-root comparison](../prime-contact/lattice.md#3-change-of-scale-for-ordered-pairs) with tuple counts. To check it directly, take an unweighted common parent at rational index $`q`$. Sum over its $`q`$ projections modulo $`q`$, with parent root time in $`[0,q)`$, dividing by $`q`$. This gives exactly the unnormalized source expectation including tuple counts. Each parent root occurs in just one of these observations. Both chosen points have the same residue modulo $`p`$ in the parent because the parent difference belongs to $`pqK`$. In the projection to that residue modulo $`p`$ they both occur and the lattice data have changed from the source by $`T_t`$. The map of counted tuples for this root is injective. Bound the sum of scores there by all the target contributions. The $`p`$ target observations have root interval length $`q/p`$ each, so the original divisor $`q`$ gives the target expectation per unit root time. This argument uses the common extension with all flag data transported, exactly as for the cited comparison. Dividing by the normalizations proves (6).
