# Pair measures from prime projections alone

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For a stationary point process with all prime projections, we classify the possible terms of the factorial pair measure **without assuming product pairs**. Infinite prime agreement together with a subpower bound on the number of agreements forces the product law at fixed intensity. Either condition alone allows other pair measures. Examples below realize a continuum of exponents with superlinear count variance.

## 1. Setting

Use a real-stationary point process with points $`(s_i,x_i,\lambda_i)`$, where $`s_i`$ are distinct real times, $`x_i`$ optional marks in a standard Borel space $`E`$ and $`\lambda_i\in K=\widehat{\mathbb Z}`$. Assume the count in a unit interval has finite second moment. For every prime $`p`$ and each $`0\le j<p`$, retain the points with $`\lambda_i\equiv j\bmod p`$ and apply

```math
(s_i,x_i,\lambda_i)\mapsto
(s_i/p,x_i,(\lambda_i-j)/p).
```

Assume the result always has the original law. No coverage is required.

Write $`\eta`$ for the random intensity of the $`x`$ marks per unit time in the ergodic component for real translations. The full first intensity there is $`ds\,\eta(dx)\,d\lambda`$ with $`d\lambda`$ Haar probability on $`K`$.

**Theorem 1.** Under these assumptions the following are equivalent.

1. After conditioning on $`\eta`$, almost surely the factorial pair intensity is $`(ds\,\eta(dx)\,d\lambda)^{\otimes2}`$.
2. Almost surely at every pair of distinct points the agreement set

```math
\{p:\lambda_i\equiv\lambda_j\bmod p\}
```

   is infinite, with at most $`P^{o(1)}`$ members up to $`P`$.
3. Almost surely every pair agrees at infinitely many primes, and the expected number of ordered pairs with first time in $`[0,1)`$ and positive gap at most $`R`$ is $`O(R)`$ as $`R\downarrow0`$.

When $`\eta`$ is fixed, this is the pair law used for [recurrence of real gaps](../prime-lags/README.md#1-setting) and the [finite pattern test](../prime-ratios/README.md#1-the-results). The conditioning in general is on the intensity measure only, which can be coarser than the real ergodic component.

## 2. The measure decomposition

Count ordered pairs with first time in $`[0,1)`$ and gap $`h=s_j-s_i>0`$. Record the difference $`a=\lambda_j-\lambda_i`$ and the marks $`b=(x_i,x_j)`$. Write $`\nu`$ for the expected measure of $`(h,a,b)`$. For $`0<\beta\le1`$ write $`\rho_\beta`$ for the probability on $`K`$ with independent prime valuations of tails

```math
\Pr(v_p(a)\ge k)=p^{-k\beta}\qquad(k\ge0)
```

and independent Haar unit parts at all primes. In particular $`\rho_1`$ is Haar probability on $`K`$.

**Theorem 2.** There is a unique decomposition

```math
\nu=\sum_{n\ge1}
\big((s,v,b)\mapsto(ns,nv,b)\big)_*\xi
  +\int_{(0,1]}\beta h^{\beta-1}\,dh\,\rho_\beta(da)\,
\Theta(d\beta,db),
```

where $`\xi`$ is the restriction of $`\nu`$ to $`a\in K^\times`$ and $`\Theta`$ a finite measure on $`(0,1]\times E^2`$. The first term counts exactly the pairs agreeing at only finitely many primes. At each exponent $`\beta`$ in the second term the number of agreements up to $`P`$ is asymptotic to $`\sum_{p\le P}p^{-\beta}`$ almost surely. The initial finite mark there is independent Haar, while on the first term its law is obtained from the unit case by [the residue formula (10)](process.md#2-pair-transport-and-the-initial-finite-coordinate). The two terms satisfy

```math
\int s^{-1}\xi(ds,dv,db)+\Theta(\{1\},db)
  =\mathbb E\,\eta^{\otimes2}(db).
```

For the unmarked process, the possible terms of exponent below one are exactly the obstruction to the linear close-pair estimate in Theorem 1, even in the presence of pairs agreeing at only finitely many primes. The same criterion holds with extra marks by taking their full marginal.

## 3. Proof and examples

1. [Prime exchange](exchange.md) works on the part with infinite agreement. Replace one of the first $`J`$ agreeing primes by a smaller prime at a prescribed relative scale. It is still among the first $`J`$ in the image. Summing gives one-sided domination under each real contraction, including on every invariant restriction.
2. [Derivatives of the contractions](measures.md) are invariant and give the exponent $`\beta`$. This proves the measure classification directly from the multiplicative restriction identity.
3. [Application to point processes](process.md) proves the identity, normalizes the measures and deduces Theorem 1. One may also use a linear variance bound for long intervals in place of the short-interval estimate.
4. [Real Cantor measures](fractal.md) and [the examples](examples.md) give for each $`1/2<\beta<1`$ a process with a positive component of exponent $`\beta`$ and otherwise just exponent one. Independent rotations of digit schedules at all primes compensate for the nonintegrality of $`p^\beta`$. A separate lattice example shows why infinite agreement is needed even under coverage.

The decomposition classifies measures satisfying the scaling identity. We do not claim that arbitrary choices of $`\xi`$ and $`\Theta`$ arise from a process. In particular the construction with variable exponent only covers the range above one half. We obtain no all-prime covering process at mean two with product pairs.

## 4. Checks

Run [the diagnostics](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The script checks 122,472 descending prime exchanges, including 61,236 retaining the original prime and 81,648 with the target prime already present, 56,700 initial residues, 10,920 changes of Cantor root, and 980 agreement integrals over 3,920 intervals with their scale identities. The limiting measure arguments and the stochastic constructions require proof review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
