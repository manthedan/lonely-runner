# A sharper moment bound by scaling the lattice points

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Homogeneity improves the error term of [the moment theorem at arbitrary moduli](../projective-composite/README.md#1-statement) to a square root of the product of the area and the modulus scale. This form gives an application to extra congruences at large moduli.

## 1. The moment estimate

For each integer $`q\in[J,2J]`$, $`J\ge1`$, let $`\mathcal P_q`$ be the space of pairs primitive modulo $`q`$ up to simultaneous multiplication by a unit. Use functions $`f_q`$ on $`\mathcal P_q`$ with $`|f_q|\le1`$ whose sum over every fiber above $`\mathcal P_{q/p}`$ vanishes, at every prime $`p\mid q`$. Regard them as functions on $`\mathbb Z^2`$, zero at pairs not primitive modulo $`q`$. Put

```math
F(x)=\frac1J\sum_q f_q(x).
```

For an invertible real two by two matrix $`T`$ write

```math
W=1/|\det T|,\qquad G_T(x)=e^{-\pi\|Tx\|_2^2}.
```

Let $`\ell`$ be a line through zero containing a shortest nonzero integer vector for the norm $`\|T x\|_2`$.

**Theorem 1.** For each fixed integer $`k\ge1`$ and $`\eta>0`$,

```math
\sum_{x\in\mathbb Z^2\setminus\ell} G_T(x)|F(x)|^{2k}
  \ll_{k,\eta} J^\eta\left(\frac W{J^k}+\sqrt{W J}\right). \tag{1}
```

For primitive integer vectors, that is, $`\gcd(x_1,x_2)=1`$, one can include the line with an additional term $`O_k(1)`$. The analogous unweighted estimates hold on $`\|Tx\|_\infty\le1`$.

**Proof.** We first prove (1) for primitive vectors off $`\ell`$ with $`\eta/2`$ in place of $`\eta`$. Use

```math
R=J^{k+1/2}/\sqrt W.
```

If $`R\le J^{\eta/4}`$, the [previous estimate](../projective-composite/README.md#1-statement) with exponent loss $`\eta/4`$ suffices, since

```math
J^{k+1}=R\sqrt{W J}.
```

We can suppose $`J`$ sufficiently large in terms of $`k,\eta`$, as the [Gaussian mass off the line](../projective-composite/identities.md#4-two-geometric-bounds) is $`O(W)`$ and $`|F|\le2`$.

Otherwise let $`r`$ range uniformly over primes in $`[R,2R]`$. Put $`\rho_q=\Pr_r(r\nmid q)`$, which is at least $`1/2`$ for sufficiently large $`J`$. Indeed each $`q`$ has $`O_\eta(1)`$ prime divisors in this range, whereas the prime number theorem gives $`\gg R/\log R`$ primes. Define

```math
F_*(y)=\frac1J\sum_q f_q(y)/\rho_q.
```

Then $`F(x)=\mathbb E_r F_*(r x)`$, since $`f_q(r x)=1_{r\nmid q}f_q(x)`$. In particular

```math
|F(x)|^{2k}\le\mathbb E_r|F_*(r x)|^{2k}.
```

All products $`r x`$ with primitive $`x`$ are distinct as $`(r,x)`$ varies, since the gcd of the coordinates recovers $`r`$. Also $`G_T(x)\le G_{T/(2R)}(r x)`$, and the excluded line does not change under scalar dilation. Thus, applying the previous estimate with exponent loss $`\eta/4`$ and allowing bounded tests, we obtain

```math
\begin{aligned}
  \sum_{\substack{x\notin\ell\\ x\ {\mathrm{primitive}}}}G_T(x)|F(x)|^{2k}
  &\ll \frac{\log R}{R}
    \sum_{y\notin\ell}G_{T/(2R)}(y)|F_*(y)|^{2k}\\
  &\ll_{k,\eta} J^{\eta/4}\log R
    \left(\frac{R W}{J^k}+\frac{J^{k+1}}R\right)
    \ll_{k,\eta} J^{\eta/2}\sqrt{W J}
\end{aligned} \tag{2}
```

provided $`\log R\ll_k1+\log J`$. If $`W<J^{-1}`$ we can use $`O(W)`$ Gaussian mass directly, so this proviso is harmless.

For all integer vectors off $`\ell`$, (1) follows directly from the previous estimate if $`W\ge J^{2k+1}`$. Otherwise write $`x=d y`$ with $`y`$ primitive and $`d\ge1`$. The tests at $`d y`$ can be included in the primitive-vector bound with matrix $`dT`$ by setting to zero all tests with $`(q,d)>1`$. Summing for $`1\le d\le D=\max(1,\sqrt W)`$ gives

```math
\ll_{k,\eta} J^{\eta/2}
  \left(\frac W{J^k}+\sqrt{W J}\log(2D)\right),
```

which is sufficient since $`D\le J^{k+1/2}`$.

The tail $`d>D`$ costs $`O_k(\sum_{d>D} W/d^2)\ll_k\sqrt W`$ by Gaussian mass. This proves (1). At most two primitive integer vectors are on $`\ell`$, and the unweighted estimates follow by Gaussian domination.

## 2. Application to predictions

Use the notation and data of [the prediction argument](../joint-large-values/prediction.md#1-primitive-components) at a fixed sample $`u`$. Thus $`N=H^{\nu+o(1)}`$, $`5/2\le\nu\le C`$, $`1\le h\le H`$, $`Y=N h`$, $`0<\beta<10^{-4}`$ fixed and $`P=H^\beta`$. Write $`\lesssim`$ for an upper bound up to $`H^{o(1)}`$. The test vectors $`x\in\mathcal X`$ are primitive, lie in a parallelogram $`\|T x\|_\infty\le1`$ with inverse determinant $`\lesssim Y`$ and number $`\lesssim N`$.

At integers $`l\in[J,2J]`$ with $`1\le J\lesssim H`$ take families of primitive projective tests $`f_{l,i}`$ as above, indexed by predictions $`i=(p,a,b)`$, with

```math
\sum_i |f_{l,i}|\lesssim1,\qquad
f_{l,i}\ne0\ \Longrightarrow\ \nu_p(l)<a
```

pointwise for the bound, and with nonzero denoting a nonzero function. Here $`p\in[P,2P]`$ is prime, $`1\le a\le1+2/\beta`$ is an integer, $`b`$ is a residue modulo $`p^a`$ and $`\nu_p`$ is the $`p`$-adic valuation. Write $`i\sim x`$ for

```math
p\nmid x_1,\qquad x_2+b x_1\equiv0\bmod p^a.
```

**Corollary 2.** Put $`w_i=J^{-1}\sum_l f_{l,i}`$. If

```math
\sum_{i\sim x}|w_i(x)|\gtrsim1
  \quad\text{on }\gtrsim N\text{ vectors }x\in\mathcal X,
```

then $`J\lesssim1`$. In particular no hypothesis $`J^3\ll N H^{-\epsilon}`$ is needed in this step.

Indeed take a limiting exponent $`j=\lim\log_H J`$ on a subsequence and suppose $`j>0`$. The signed test in [Prediction §3](../joint-large-values/prediction.md#3-a-moment-estimate) now gives for every fixed $`k\ge1`$

```math
N/P^k \lesssim \sum_{x\in\mathcal X}\left(\sum_i |w_i(x)|^2\right)^k
  \lesssim Y/J^k+\sqrt{Y J}.
```

For the lower bound there are only $`O_\beta(P)`$ compatible predictions per vector. For the upper apply (1) in the primitive-vector version with arbitrary exponent loss to $`\sum_i\sigma_i f_{l,i}`$ for independent random signs $`\sigma_i`$. Average over signs and use Jensen's inequality at each $`x`$.

If $`j\ge(12/5)\beta`$, use the first integer $`k>1/(j-\beta)`$. The first term is then negligible. The second is also negligible because

```math
1+j+2k\beta\le 1+j+2\beta/(j-\beta)+2\beta<5/2,
```

by convexity and the bounds at $`j=(12/5)\beta`$ and $`j=1`$.

If $`0<j<(12/5)\beta`$, take $`k>1/j`$. The sum over $`x`$ above is smaller than $`N`$ by a fixed power, so we can impose (23) of [Prediction §5](../joint-large-values/prediction.md#5-the-remaining-exponents) and follow that argument unchanged. Indeed it uses only the hypotheses stated here, and gives $`N\lesssim J^m+Y/P^m`$ with $`m`$ the first integer greater than $`1/\beta`$. This is impossible since $`m j<5/2`$. This proves the corollary.

Thus condition (1) of [the large cluster theorem](../joint-large-values/README.md#1-theorem) can be dropped from its prediction step. Its use in [the repeated path estimate](../joint-large-values/paths.md#3-choosing-the-path-length) remains.

## 3. Checks

Run with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) tests the scaling identity on 50,400 inputs, including 4,116 where a nonzero entry is removed, and 6,048 averaged Jensen inequalities. It also checks 38,435 exponent choices in Corollary 2. These tests concern finite calculations, leaving the asymptotic estimates for independent review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
