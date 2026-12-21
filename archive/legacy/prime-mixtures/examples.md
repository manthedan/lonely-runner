# Examples with infinitely many agreements

[Results](README.md) · [Real Cantor measures](fractal.md)

We construct for each $`1/2<\beta<1`$ a process satisfying the [projection and moment assumptions](README.md#1-setting), with every pair almost surely agreeing at infinitely many primes, for which the component of exponent $`\beta`$ in the pair measure has strictly positive mass. The only other exponent is one. The examples give no almost sure covering with bounded intervals.

## 1. A random measure on the finite coordinates

For each prime $`p`$ put

```math
k_p=\lfloor p^\beta\rfloor,\qquad
l_p=\log((k_p+1)/k_p),\qquad
t_p=\log(p^\beta/k_p).
```

Take independent phases $`u_p`$ uniform on $`[0,l_p)`$. Let $`T_p`$ translate its own phase by $`t_p`$ modulo $`l_p`$, fixing the other phases. Let $`\pi`$ be the joint probability law of all phases $`u`$. Set

```math
r(u)=\exp\sum_p(u_p-l_p/2),\qquad
b_p(u)=
\begin{cases}
  k_p,&u_p+t_p<l_p,\\
  k_p+1,&u_p+t_p\ge l_p.
\end{cases}
```

The sum defining $`\log r`$ converges almost surely by the independent centered variance criterion since $`\sum_p l_p^2<\infty`$ for $`\beta>1/2`$. All fixed real moments of $`r`$ are finite. Indeed the expectation of each exponential factor at a fixed exponent is $`1+O(l_p^2)`$ by centering, so use independence on partial products and Fatou. The choice of $`b_p`$ gives

```math
r(T_pu)=r(u)\frac{p^\beta}{b_p(u)}. \tag{18}
```

All identities hold simultaneously off a null set. In particular this rule allows nonintegral $`p^\beta`$.

Conditional on the phases define independent probabilities $`\omega_p`$ on $`\mathbb Z_p`$ by random trees. At each node of depth $`n\ge0`$ keep a uniformly chosen subset of

```math
b_p(T_p^n u)
```

of the $`p`$ children. Split the mass equally over them. Choices at different nodes and primes are independent. We read digits from the least significant one. The numbers are between $`1`$ and $`p`$. This gives a random probability $`\omega=\bigotimes_p\omega_p`$ on $`K`$ of conditional mean Haar probability, by the uniform choice at each node.

Fix a residue $`j\bmod p`$. The probability of retaining any mass at this residue is $`b_p(u)/p`$. On success the mass is $`1/b_p(u)`$. Its normalized pushforward under $`\lambda\mapsto(\lambda-j)/p`$ has the random probability law at phases $`T_pu`$. At $`p`$ this follows by passing to the next level. At any other prime the change is an invertible affine map preserving the tree of residue balls, and the law is unchanged under every automorphism of that tree.

## 2. A random collection of intensity measures

Use the real measure $`\mathcal L`$ constructed [from typical Cantor sets](fractal.md#2-removing-the-choice-of-location). Take a Poisson process on parameters $`(\xi,u,\omega)`$ of intensity

```math
\mathcal L(d\xi)\frac{\pi(du)}{r(u)}
\Pr(d\omega\mid u).
```

Independently for every parameter in this collection sample a Poisson process on $`\mathbb R\times K`$ with intensity

```math
r(u)\,\xi(ds)\omega(d\lambda).
```

Superpose all the sampled points. The first intensity is $`ds\,d\lambda`$ by (15) and the conditional mean of the random probabilities. In particular there are finitely many points in each bounded real interval almost surely. The construction is stationary by translation invariance of $`\mathcal L`$.

Under projection to residue $`j\bmod p`$, discard all parameters where the tree retains no mass at that residue. For each remaining parameter set

```math
\xi'=p^{-\beta}D_{1/p}\xi,\qquad u'=T_pu
```

and let $`\omega'`$ be the normalized image just described. The intensity of its projected points is

```math
r(u)\frac{p^\beta}{b_p(u)}\,\xi'\otimes\omega'
  = r(u')\,\xi'\otimes\omega'
```

by (18). The surviving transformed parameters are Poisson with the original intensity. Indeed the real measure change gives $`p^{1-\beta}`$ by (16), survival gives $`b_p(u)/p`$ and $`\pi`$ is preserved by $`T_p`$. Thus the combined weight is

```math
\frac{p^{1-\beta} b_p(u)}{p\,r(u)}
  =\frac1{r(u')}.
```

By the restriction and mapping properties of Poisson processes this proves invariance under every projection.

## 3. Pairs of points

Pairs from different parameters have product intensity by the Poisson factorial moment formula. Within one parameter use the same formula first conditionally. The resulting factorial pair measure after averaging is

```math
ds\, C\beta |s'-s|^{\beta-1}ds'\,
\int r(u)\,\mathbb E[\omega(d\lambda)\omega(d\lambda')\mid u]\,
\pi(du)
```

by (17). This gives finite second moments locally and distinct real times almost surely. The coefficient $`C\int r\,d\pi`$ is positive and finite.

For clarity, normalize the last finite-coordinate measure to a probability. Its phases are independent with one-coordinate densities proportional to $`e^{u_p}`$ on $`[0,l_p)`$. This follows by independence and the factorization of $`r`$ into any finite part and the independent tail. The two marks agree modulo $`p^j`$ with conditional probability

```math
\prod_{i=0}^{j-1} b_p(T_p^i u)^{-1}
  =p^{-j\beta}\frac{r(T_p^j u)}{r(u)}
```

by (18). Averaging gives exactly $`p^{-j\beta}`$ since $`T_p`$ preserves $`\pi`$. These tests are independent across primes. In particular every pair almost surely agrees at infinitely many primes by Borel–Cantelli and countable exhaustion of windows, using ordinary independent Haar for the pairs from different parameters. This realizes precisely the two exponents claimed. It violates the product law even after conditioning on component intensity by [the pair criterion](process.md#4-when-product-pairs-follow).

The process does not guarantee coverage by intervals of any bounded length. Given the parameter collection, any bounded real interval has a finite sum of intensities almost surely by the first moment calculation. Thus the conditional probability it is empty is positive.

## 4. The finite-agreement alternative

For comparison, at rate $`c>0`$ take the process

```math
(U+n/c,\ V+n v),\qquad n\in\mathbb Z,
```

where $`U`$ is uniform on $`[0,1/c)`$, $`V`$ is independent Haar on $`K`$, and $`v\in K^\times`$ is fixed. This is stationary by reducing the initial time modulo $`1/c`$ and adjusting the second coordinate by the same number of steps. In a projection to $`j\bmod p`$ the retained indices are $`n_0+p\mathbb Z`$, where $`0\le n_0<p`$ is determined by $`V+n_0v\equiv j\bmod p`$. The index $`n_0`$ is uniform, and $`(V+n_0v-j)/p`$ is Haar independently of it and $`U`$. Hence the projected initial time $`(U+n_0/c)/p`$ and finite mark have the original joint distribution.

Every pair has finitely many agreeing primes. The measure $`\xi`$ of [the unit part](process.md#3-normalization-from-long-intervals) in this case is $`c`$ times a point mass at $`(1/c,v)`$, and $`\Theta=0`$. The process covers by intervals of length $`1/c`$ and meets the linear bound near zero. Thus infinite agreement is essential to the product criterion even under coverage.

One may superpose two independent such lists of rates $`z,1-z`$ given $`z`$ uniform on $`[1/3,2/3]`$. The combined component rate is fixed at one and intervals of length two cover since the higher rate is at least $`1/2`$. Even the unconditioned real gaps now have an absolutely continuous measure by variation of $`z`$ and independence across lists. Pairs in each individual list still have finite agreement. Alternatively one may superpose one list of rate one and the process of §§1–3 independently to obtain coverage at mean two with both the unit part and a subunit exponent.
