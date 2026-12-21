# Projective tests at arbitrary moduli on a plane lattice

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We give even-moment estimates for averages of functions on the finite projective lines at all moduli in a dyadic interval. They are uniform over the shape of a Gaussian window in the plane after exclusion of a single line. The argument uses [the Fourier identity at prime moduli](../projective-lifts/moments.md#2-a-product-of-distinct-prime-tests) and a separate treatment of prime factors shared by several terms of the moment. We include the complete proof.

## 1. Statement

For an integer $`q\ge1`$ let $`\mathcal P_q`$ denote the primitive pairs modulo $`q`$, up to simultaneous multiplication by a unit. Primitivity means $`\gcd(x_1,x_2,q)=1`$. The space $`\mathcal P_1`$ has one point. If $`d\mid q`$, reduction gives a map to $`\mathcal P_d`$.

Call a complex function $`f_q`$ on $`\mathcal P_q`$ **primitive** when for every prime $`p\mid q`$ it sums to zero on every fiber over $`\mathcal P_{q/p}`$. Regard it as a function on $`\mathbb Z^2`$ by reduction, assigning zero at every pair that is not primitive modulo $`q`$.

Take $`J\ge1`$ real and arbitrary primitive functions $`|f_q|\le1`$ for the integers $`q\in[J,2J]`$, allowing zero functions. Write

```math
F(x)=\frac1J\sum_{J\le q\le2J} f_q(x).
```

For any invertible real two by two matrix $`T`$, put

```math
G_T(x)=e^{-\pi\|Tx\|_2^2},\qquad W=|\det T|^{-1}.
```

Let $`\ell`$ be the line through zero and any shortest nonzero integer vector measured by $`\|T x\|_2`$.

**Theorem.** For every fixed positive integer $`k`$ and every $`\eta>0`$,

```math
\sum_{x\in\mathbb Z^2\setminus\ell} G_T(x)|F(x)|^{2k}
  \ll_{k,\eta} J^\eta
  \left(\frac{W}{J^k}+J^{k+1}\right). \tag{1}
```

The same bound applies to the unweighted sum over $`\|Tx\|_\infty\le1`$ off the same line, by Gaussian domination. It also holds there over **all** integer vectors with $`\gcd(x_1,x_2)=1`$, since at most two such vectors lie on $`\ell`$.

For nonnegative $`k`$ write $`U_k(J,W)=W/J^k+J^{k+1}`$. For $`k=0`$ we use just the sharper bound $`O(W)`$ for the Gaussian mass off $`\ell`$, proved below.

The exclusion of a line is needed for the full sum. A fixed matrix shape parameter $`W`$ allows arbitrarily many short multiples of one vector. For example take $`J=2`$, one nonzero test modulo $`2`$ with values $`1,-1,0`$ on the three directions, and make a lift of the first direction arbitrarily short at determinant one.

## 2. Proof and checks

1. [Projective identities](identities.md) proves the finite Fourier identity, the Gaussian transformation off the shortest line and two geometric bounds on that complement.
2. [The moment](moment.md) proves (1) by induction. When the product of the shared prime powers is small we apply the Fourier identity and reduce the moment order. When it is large we keep the same moment order and reduce the moduli on sublattices.

Run Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) checks projective decomposition and finite Fourier identities at each modulus through 36. There are 698 fiber cancellations and 16,206 frequency tests, including 2,862 frequencies that are not primitive. It checks 686,307 sublattice membership tests and 2,401 tuples for prime coloring. The analytic estimates require separate verification.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
