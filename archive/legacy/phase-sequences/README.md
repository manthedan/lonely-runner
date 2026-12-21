# Countable support for a sequence of phase digits

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

At a pair with a singular conditional phase law, [sparse disclosure](../phase-prefixes/README.md#2-results) permits prediction of one digit with high probability. Here we obtain a countable list for the entire infinite sequence at the regular primes of agreement. A central step bounds the multiplicity of pulling a character back through many different products of primes.

## 1. Setting

Use the [singular pair experiment](../phase-rigidity/README.md#1-setting). In a stationary all-prime process with product factorial pairs, work on the ordered full extension at fixed positive rate thresholds and fixed ranks. Mark a finite list of cosets of real recurrent classes whose phases are independent Haar in almost every real ergodic component. One coset suffices.

Count ordered pairs of distinct points in the ordinary finite cell $`K=\widehat{\mathbb Z}`$, per unit time of the first point, with real gap $`|s|\le R`$ in a fixed bounded window. Require a residual first point, one with no recurring real gap. The usual preserved selections of pairs are allowed. For one marked coset of rank $`r`$ let $`\Phi`$ be its phase at the first point. The data $`z`$ comprise the real ergodic component $`\omega`$, the first label $`j\in K`$ and the displacement $`(s,a)\in\mathbb R\times K`$, optionally also the two extra marks and the phases of any of the other marked cosets at the first point.

Given $`z`$ the phase law is a [mixture](../phase-joint/tests.md#1-transport-with-additional-observations)

```math
\alpha_z m_{\mathrm{Haar}}+(1-\alpha_z)\rho_z,
```

where $`\rho_z`$ is singular when $`\alpha_z<1`$. Weight the data by $`1-\alpha_z`$ and call this finite measure $`\nu`$. Use any measurable basis of the rank $`r`$ [lattice](../phase-siegel/README.md#1-the-lattices) $`\Gamma(X)`$ of the chosen coset in the process $`X`$. Write phase representatives in this basis as $`x=(x_\infty,x_f)\in[0,1)^r\times K^r`$.

Use $`D_b`$ for multiplication of real and finite coordinates by the positive rational $`b`$, and $`X+c`$ for translation only of finite labels by $`c`$. At a prime $`p`$ with $`a\in pK`$ put $`X_p=D_{1/p}(X-j_p)`$, where $`j_p`$ represents $`j\bmod p`$. Call $`p`$ a **regular agreement** if

```math
p\Gamma(X_p)\subset\Gamma(X)
  \qquad\text{with index }p. \tag{1}
```

Write $`A(z)`$ for all such primes. At each $`p\in A(z)`$ choose a nonzero linear form $`\gamma_p`$ on $`\mathbb F_p^r`$ with kernel given by (1) modulo $`p`$, measurably from $`z`$. This is the [agreement digit](../phase-digits/place.md#2-the-digit-at-a-pair) with exceptional place equal to $`p`$.

## 2. Result

**Theorem.** For $`\nu`$-almost every $`z`$, under $`x\sim\rho_z`$ the joint law of

```math
(\gamma_p(x_p))_{p\in A(z)} \tag{2}
```

is supported on a countable set. Here $`x_p`$ is the $`p`$-component of $`x_f`$ reduced modulo $`p`$.

The result permits arbitrary dependence on $`z`$ of the countable set. We do not establish a single possible sequence or atomicity of the phase itself. A change of measurable basis or of phase origin preserves countable support. Indeed after applying the linear basis change and a fixed translation at given $`z`$, reducing the real representative uses only countably many possible lattice corrections.

[Random subproducts](sums.md) and [an upper sieve](sieve.md) give two counting lemmas. We then [exchange products of regular primes](profiles.md) and [select a range of sizes](regular.md). [Pulling back nearly constant characters](pullback.md) gives a measure on rows with bounded threefold convolution. [A sixth moment](atoms.md) proves the theorem.

The subproduct method and its application to atomicity were proposed by the collaborator who supplied the sparse disclosure argument.

## 3. Checks

Run the [finite tests](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

* All 127 exponents of the frequency bound pass the rational margin check. There are 35,800 small columns in 3,572 lower-dimensional antichain tests.
* The upper sieve checks 243 quadratic forms with 21,286 terms and 243 changes of the probability weights. The triple convolution test includes 41 local target values and 1,261 composite cases.
* The exchange tests 144,534 residue choices, including 20,640 with different products sharing a factor. There are 576 checks of the valuation condition for excluded primes.
* There are 21 sixth-moment identities, 193,536 reductions with carries and 344 difference masses in finite digit laws.

These computations test discrete steps only. The probability estimates, Fourier analysis and limiting argument are in the text.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
