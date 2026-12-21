# Two sparse counts at a random displacement

[Theorems](README.md) · [Shifts](shifts.md) · [Prime averaging](lift.md)

## 1. Three kinds of labels

Use the [shift construction](shifts.md#2-choosing-the-shift). For the proof of (4) of [the statement](README.md#1-the-projection-result), discard $`o(1)`$ retained mean if necessary so that

```math
\#\{(v,w)\in W^2:H(v,w)\le JN\}=o_J(N^2),
  \quad H(v,w)=\frac{\max(v,w)}{\gcd(v,w)}
  \quad\text{for each fixed }J>0. \tag{1}
```

Use [the sparse deletion](../slope-colors/pairs.md#1-enclosing-count-and-reduction) with the original masks. All restrictions keep those masks.

Split the labels, up to an arbitrarily small fraction in units of $`N`$, into lists of the following types.

* Both $`Q/\gcd(Q,v)`$ and $`v/B`$ are bounded.
* The first ratio tends to infinity uniformly.
* The second ratio tends to infinity uniformly.

Indeed extract a weak limit for the empirical measures of the two ratios on $`[0,\infty]^2`$. Take a fixed large cutoff at a continuity point to capture the bounded part, then take a divergent cutoff growing sufficiently slowly. The mass missed between these choices is arbitrarily small. Assign overlaps arbitrarily and reduce the growth rates of $`m_N,A_N`$ so that in the second type $`Q/\gcd(Q,m_Nv)\to\infty`$ uniformly and in the third $`e^{-3A_N}v/B\to\infty`$ uniformly. The error in a bounded first moment test from the omitted labels is bounded by $`2K`$ times their proportion.

In the first type the restricted count changes by $`o(1)`$ in mean absolute value under $`S`$, uniformly in the shift choices. Indeed the real part changes each test with probability $`O(e^{-A_N}/N)`$ by the raw interval endpoints. The discrete translation changes the numerator by $`m_N v j/Q`$, an integer. The gcd test is preserved at primes off $`Q`$. At a fixed prime of $`Q`$ the increment is divisible by a power tending to infinity, since $`Q/\gcd(Q,v)`$ is bounded. Only numerators themselves divisible by that power need be charged, and only if the speed contains at least that power. At a growing prime of $`Q`$ it suffices to charge numerators divisible by the prime before or after translation if the prime divides the speed. These charges have sum $`o(1)`$ by counting the corresponding residues at each speed, since the number of prime factors in question is bounded.

## 2. Projection of one count

Now take one list of the second or third type. Use $`Z`$ for a count on it. All statements also hold for arbitrary sublists, with any fixed enclosing bound on the error intervals. Then

```math
\left\|\mathbb E_S Z(t+S)-\mathbb E Z\right\|_2=o(1).
\tag{2}
```

In the second type put $`L=Q/\gcd(Q,m_N)`$. The discrete shift averages over $`j/L`$ modulo one, and $`L/\gcd(L,v)=Q/\gcd(Q,m_Nv)`$. The sum of the distinct denominator reciprocals tends to zero. Indeed the divisors of $`Q`$ at least $`R`$ have reciprocal sum at most

```math
R^{-1/2}\prod_{p\mid Q}(1-p^{-1/2})^{-1}=O(R^{-1/2}).
```

Apply [the height-free projection theorem](../projection-cuts/README.md#1-the-projection-theorem) with the union bound. In the third type use [the fast-speed comparison](../relative-grid/outer.md#2-faster-speeds), uniformly for the radii $`r=R/(NB)`$ of the continuous shift. Indeed $`Nvr\to\infty`$ uniformly. The averaged intervals at each center are bounded above and below by centered intervals of radii $`r(1\pm o(1))`$ with weights the original lengths divided by $`2r`$. These weights are $`o(1)`$ per center, and constant on the reduced fractions of each denominator. The [weighted variance bound](../projection-cuts/scales.md) applies with no height restriction. In each case further independent shifts preserve the estimate by contraction. Symmetry gives (2) also with $`\Delta`$, or its negative, in place of $`S`$.

Take two counts $`Z_1,Z_2`$ on this list. Write $`Z_{i,s}`$ for the corresponding counts with error intervals divided by $`s\ge1`$ and $`A_{i,s}`$ for the same counts using the whole enclosing interval $`[-K/s,K/s]`$. Set

```math
Y_s=Z_{1,s}(t)Z_{2,s}(t+\Delta).
```

For every fixed $`s`$ we have

```math
\mathbb E Y_s=s^{-2}\mathbb E Z_1\,\mathbb E Z_2+o(1).
\tag{3}
```

This follows by (2) and the bounded second moment of the first count. Thus $`\mathbb E Y_s=s^{-2}\mathbb E Y_1+o(1)`$ also with both products restricted to any given Boolean combination of a bounded number of rectangles on the labels. Use disjoint refinement and apply (3) on each rectangle.

## 3. Conditional bounds and the product identity

Use the entire [joint observation](shifts.md#3-a-common-base-and-extra-offsets) $`\mathcal J_N`$. The individual counts at either time have their usual first and second moments conditional on its limiting value. Indeed (6) of [the shift argument](shifts.md#4-two-conditional-consequences) allows replacement of each bounded continuous test by its conditional mean on that one time. Truncate the squared count before this step and remove the truncation by uniform integrability. The [two-count theorem](../slope-colors/README.md#1-statement) gives both the uniform integrability and the conditional moments on the individual system. In particular, if a count has limiting mean $`a`$ then its conditional second moment is $`a+a^2`$, using the same retention for both copies. These statements hold after extraction of any needed limits.

It follows that the products $`Y_s`$ are uniformly integrable for fixed $`s`$. With respect to the Haar observation law, their limiting conditional expectations have bounds

```math
0\le \mathbb E[Y_s\mid\mathcal J]\ll_K 1/s,\qquad
\|\mathbb E[Y_s\mid\mathcal J]\|_1\ll_K s^{-2},\qquad
\|\mathbb E[Y_s\mid\mathcal J]\|_2\ll_K s^{-3/2}.
\tag{4}
```

Use conditional Cauchy–Schwarz and (3). These upper bounds hold for any restrictions on the label pairs by domination. For $`s=1`$ we will use the bounded density even on small regions of the space of lattices.

**Product identity.** For every bounded continuous test $`F`$ at a fixed level,

```math
\mathbb E[Y_1 F(\mathcal J_N)]
  =\mathbb E Y_1\int F\,d\nu +o(1), \tag{5}
```

where $`\nu`$ is the joint observation's product Haar law. This also holds on separate sublists. The proof occupies [the lift](lift.md) and [the short-vector argument](cusp.md).

## 4. Pairs of small reduced height

We can discard pairs with $`H(v,w)\le J_N N`$ in these product estimates for a sufficiently slowly increasing $`J_N\to\infty`$. By (1) choose $`J_N`$ so that the number is $`o(N^2)`$. Here and below we discard them at each fixed $`s`$, with the enclosing intervals. We give details because a fixed relative shift of two times could place a large mass on such pairs.

First use only the discrete part $`m_N j/Q`$ of $`\Delta`$, with $`j`$ uniform modulo $`Q`$. For a pair put

```math
g=\gcd(v,w),\qquad L=\operatorname{lcm}(v,w),\qquad
q=Q/\gcd(Q,Lm_N).
```

Let $`U`$ be the convolution on the real line of the two time intervals centered at zero. Without the continuous part of the shift and ignoring both masks the expected pair count is

```math
\frac{g}{q}\sum_{n\in\mathbb Z} U\big(n/(Lq)\big).
\tag{6}
```

Indeed there are $`g`$ representatives per displacement in the original mesh of spacing $`1/L`$, and the discrete shifts refine it by $`q`$. For the full $`\Delta`$ convolve $`U`$ additionally with the law of the continuous difference. Both kernels are even and nonincreasing on the positive half-line by convolution of centered uniforms and mixing. The nonzero mesh points cost at most $`gL\int U\le4K^2/N^2`$, by integrating inwards from each point. Hence on the discarded pairs they cost $`o(1)`$.

For the **zero** mesh point keep both numerator masks. In place of $`g/q`$ in its contribution use the average over $`j`$ of the sum of mask products at exactly aligned centers per time period of length one. These centers are compared after the discrete shift alone. Their mask products depend neither on the continuous perturbation nor on the window width. Thus the zero term uses this same coefficient times the kernel at zero, also when the kernel is convolved with the continuous shift law.

For the second type, bound the zero term by its value without the continuous shift. With enclosing radii $`K/(sN)`$ in phase this value scales exactly as $`1/s`$. The sum over **all** pairs without the continuous shift is at most $`4K^2/s^2+o(1)`$ by the discrete projection in §2. Thus the sum of the zero terms even at $`s=1`$ is negligible by letting the fixed $`s`$ grow after $`N`$.

For the third type the sum of the zero terms before the continuous shift is bounded by Cauchy–Schwarz using the two marginal counts. The support radius of $`U`$ is at most $`2K/(N\min(v,w))`$. The continuous difference has density at most $`NB e^{2A_N}`$, so convolution reduces each zero term to $`o(1)`$ times its old value, uniformly. This proves the deletion for both types.
