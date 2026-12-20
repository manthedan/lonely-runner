# Two finite frequencies

[Statements](README.md) · [Exchanges](exchanges.md)

## 1. Spectral law

Suppose the operator of [Theorem 2](README.md#2-operator-theorem) is nonzero. Use the unitary Fourier transform with [the standard local pairing](../prime-entropy/white.md#2-a-conditional-mean), so that $`1_K`$ is self-dual on the finite side. We use the spectral theorem for translations with the signs chosen so the joint translation spectrum on the input is its Fourier variable. In these conventions $`V_q:f\mapsto f(q\,\cdot)`$ sends spectral sets to $`q`$ times those sets. The dilations $`V_{j,q}`$ on $`H_j`$ do the same.

The operator $`T^*T`$ on $`L^2(G)`$ is a Fourier multiplier since it commutes with translations. Its symbol is constant on each real half-space by dilation invariance and the [invariant function lemma](../prime-entropy/white.md#1-invariant-functions). Take one such half-space with positive constant, restrict the input to it and normalize the constant to one. Thus $`T`$ is isometric there. All subsequent real tests $`f`$ have Fourier support on the chosen half-line. Real functions of position are allowed to be complex valued.

Let $`\alpha,\beta\in F`$ denote the two finite frequency variables for the product spectral resolution of $`H_1\otimes H_2`$. The simultaneous finite frequency is $`\eta=\alpha+\beta`$. We explain precisely their law for vectors $`Th`$, $`\|h\|_2=1`$ on the chosen half-space. Write the input frequency as $`(x,\eta)`$. There is a fixed probability law $`\sigma`$ on $`\prod_p\mathbb Q_p`$ such that one can draw independently

```math
(x,\eta)\sim|\widehat h(x,\eta)|^2\,dx\,d\eta,\qquad
\zeta\sim\sigma,
```

and use

```math
\alpha=(1-\zeta)\eta,\qquad \beta=\zeta\eta. \tag{3}
```

This gives the probability measure assigning to a spectral set the squared norm of the projection of $`Th`$ on that set.

Indeed the total spectrum of $`Th`$ is the stated input law by intertwining. Thus $`\eta_p\ne0`$ for every prime almost surely. Take the spectral projection $`E`$ for any measurable test set of the ratios $`\beta_p/(\alpha_p+\beta_p)`$, defining the ratio to be zero where its denominator vanishes. This projection commutes with the translations and simultaneous dilations. The multiplier of $`T^*ET`$ is then constant on the chosen half-space. It gives the probability of this test set for any one fixed normalized input there. Taking also a total spectral restriction, which passes through $`T`$, proves independence and (3).

Almost surely $`\zeta\in F`$. To see this take $`\eta`$ uniform on $`K`$ using a product input $`f\otimes1_K`$ with $`\|f\|_2=1`$. For any fixed $`\zeta`$ having infinitely many nonintegral coordinates, $`\eta_p`$ is a unit at infinitely many such primes almost surely by independence. This contradicts $`\beta\in F`$.

## 2. A restriction to a factor

Denote by $`\rho`$ the joint distribution in (3) for $`\eta`$ uniform on $`K`$ and by $`\mu,\nu`$ its respective marginals. Then

```math
\rho\ll\mu\times\nu. \tag{4}
```

In fact in a spectral representation of each factor over a scalar spectral measure, a tensor has joint law with density the squared fiber norm against the product of the scalar measures. Off the positive sets of the two marginal densities this density vanishes almost everywhere, proving (4). Scalar spectral measures can be taken finite by separability.

For $`v\in F`$ say $`p`$ divides $`v`$ when $`v_p\in p\mathbb Z_p`$. For $`\rho`$-almost every $`(\alpha,\beta)`$ we claim

```math
\sum_{p:\ \alpha_p,\beta_p\ \text{both units}}\frac1p<\infty. \tag{5}
```

Indeed $`\rho`$ gives probability one to having only finitely many cancellations, meaning primes at which both coordinates are units and their sum is divisible by $`p`$. This follows from (3) and integrality of $`\zeta_p`$ outside finitely many primes. Now draw from $`\mu\times\nu`$ by using two independent copies of (3), one for each coordinate. Condition on both ratio vectors and on the valuations of all the $`\eta_p`$ in the two draws. At any prime where both resulting coordinates are units they are independent uniform units, independently over primes. A cancellation then has probability $`1/(p-1)`$. Consequently under this product law the set of pairs with finitely many cancellations and divergent sum in (5) is null. Apply (4).

We can now, on interchanging the two factors if necessary, restrict output to a nonzero part satisfying the following property. There is a deterministic set of primes $`S`$ with

```math
\limsup_{N\to\infty}
  \frac1{\log\log N}\sum_{\substack{p\le N\\p\in S}}\frac1p>0,
  \qquad
\sum_{\substack{p\in S\\ p\nmid\alpha}}\frac1p<\infty
  \quad\text{for }\mu\text{-a.e. }\alpha. \tag{6}
```

For almost every draw, the unit sets of the two coordinates together cover all primes except a set of finite reciprocal sum. Indeed the prime divisors of uniform $`\eta`$ have finite reciprocal sum almost surely by expectation. By the reciprocal prime sum, we can arrange that the unit set of $`\beta`$ has the positive upper density in (6) with positive probability. For almost every such $`\beta`$, (5) holds with conditional probability one, and the conditional law of $`\alpha`$ given $`\beta`$ is dominated in the sense of absolute continuity by $`\mu`$, by (4). Fix one such $`\beta_0`$ and use its unit set as $`S`$. The second condition in (6) now holds on a set of positive $`\mu`$ measure, since nonintegrality occurs at only finitely many primes.

That set of $`\alpha`$ is unchanged by multiplication by a positive rational, which affects the divisibility test only at finitely many primes. Project the first Hilbert space onto this spectral set. This preserves intertwining and cannot increase the kernel operator norm in (2). The new map is nonzero on the chosen half-space, so repeat the normalization in §1 and use the same notation for the new operator and laws. Conditions (3), (4) and (6) now hold together.
