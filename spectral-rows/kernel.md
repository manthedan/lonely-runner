# Centering from large multiplier sums on a progression

[Main results and proof index](README.md)

This note uses the elementary interval filling lemma of [paired peaks §5](../paired-peaks/README.md#5-comparable-steps-and-near-rational-centers).

## 1. A consequence of filling

Suppose $`1\le T\le N^{O(1)}`$ and $`X\ge T N^c`$, with $`c>0`$ fixed. If at least $`T N^{-o(1)}`$ positive integers $`j\le T`$ have

```math
\|j x\|\le (T/X)N^{o(1)},
```

there is an integer $`1\le q\le N^{o(1)}`$ with $`\|q x\|\le N^{o(1)}/X`$. For $`T=N^{o(1)}`$ take one such $`j`$. Otherwise pass to a subsequence with $`T`$ at least a fixed positive power of $`N`$. Filling gives $`q\le N^{o(1)}`$ such that every positive integer $`k\le T`$ has $`\|k q x\|\le (T/X)N^{o(1)}=o(1)`$, by summing differences. The nearest integers have constant successive difference, giving the assertion. Subsequences suffice since failure of the conclusion would give a fixed positive exponent gap along some sequence.

## 2. Prime sums

Let $`X`$ and $`N`$ be bounded by fixed powers of one another. Suppose an interval $`I\subset[X,2X]`$ has

```math
\left|\sum_{\pi\in I,\ \pi\ {\mathrm{prime}}} e(\pi x)\right|
  \ge X N^{-o(1)}. \tag{1}
```

Then $`1\le q\le N^{o(1)}`$ with $`\|q x\|\le N^{o(1)}/X`$ exists. We give an elementary proof for this accuracy.

By partial summation and the bound $`O(X^{1/2}(\log X)^2)`$ for prime-power contributions, a subinterval has von Mangoldt sum of size at least $`XN^{-o(1)}`$. Indeed write the prime terms as $`\Lambda(\pi)/\log\pi`$ with the inverse logarithm of bounded total variation. Put $`U=X^{1/4}`$ and use the identity for Dirichlet convolution

```math
\Lambda=\mu_{\le U}*\log-\mu_{\le U}*1*\Lambda_{\le U}
  +\Lambda_{\le U}+\mu_{>U}*1*\Lambda_{>U}.
```

Here $`\mu`$ is the Möbius function, $`1`$ is constant one, and subscripts indicate restriction. The identity follows from $`\log=1*\Lambda`$ and Möbius inversion.

The third term vanishes on this interval. For either of the first two, group the outer factors into a divisor $`d\le X^{1/2}`$, with coefficients of absolute value $`N^{o(1)}`$ by the divisor bound. The inner oscillatory sum in $`m`$ with $`dm`$ in the interval is bounded by

```math
N^{o(1)}\min(X/d,1/\|dx\|)
```

using partial summation for the logarithm where needed. If this term reaches the required size, some dyadic range $`d\asymp T`$ has at least $`T N^{-o(1)}`$ integers with $`\|dx\|\le (T/X)N^{o(1)}`$. Apply §1, enlarging $`T`$ by a fixed factor.

In the final term write $`m,n>U`$ for the variables carrying $`\mu_{>U}*1`$ and $`\Lambda_{>U}`$ respectively. Their coefficients are $`N^{o(1)}`$. Choose dyadic ranges $`m\asymp M,n\asymp T`$, $`MT\asymp X`$, retaining the required lower bound up to subpowers. Cauchy–Schwarz in $`m`$, expansion, and summation of the geometric progression in $`m`$ over the common interval give

```math
X^2 N^{-o(1)}
  \le M N^{o(1)}\sum_{n,n'\asymp T}\min(M,1/\|(n-n')x\|).
```

Zero frequency means the bound $`M`$. Since $`T\gg X^{1/4}`$, the diagonal is negligible. Each positive difference occurs $`O(T)`$ times, so there are at least $`T N^{-o(1)}`$ positive $`j\ll T`$ with $`\|jx\|\le N^{o(1)}/M`$. Another application of §1 proves the assertion.

## 3. The smooth kernel with optional prime tests

Let $`L`$ be bounded above and below by fixed positive powers of $`N`$, let $`A\le N^{O(1)}`$ be a positive integer and let $`\psi`$ be supported in a fixed compact subinterval of $`(0,\infty)`$ with supremum norm and total variation at most $`N^{o(1)}`$. Allow the following tests.

* An optional ordinary test $`\omega(m)=\sum_{\pi\in\mathcal P,\ \pi\mid m}1`$ with primes in one interval inside $`[D,2D]`$, omitting at most $`O(D^{1-c})`$ primes of the interval for fixed $`c>0`$. Here $`D`$ is between fixed positive powers of $`N`$.
* An optional signed test $`\sigma(m)=\sum_{\pi\in\mathcal Q,\ \pi\mid m}\varepsilon_\pi`$ on any fixed subset of the primes in $`[E,2E]`$, with $`E`$ between fixed positive powers of $`N`$. The signs are independent uniform signs. Assume its primes are disjoint from the ordinary interval.
* An optional restriction $`(m,Q)=Q_0`$ with $`Q\le N^{O(1)}`$ and $`Q_0\mid Q`$.

Use weight one in a missing position and let $`c(m)`$ be the product of these tests. Suppose

```math
\left|\sum_{n\ge1}\psi(n/L)c(An)e(nx)\right|
  \ge L N^{-o(1)}. \tag{2}
```

Then some positive integer $`q\le N^{o(1)}`$ satisfies $`\|q x\|\le N^{o(1)}/L`$. When signed tests occur this holds outside a set of choices of signs of probability smaller than every fixed negative power of $`N`$. The estimates are uniform in $`x`$ and polynomially many choices of the other data made independently of the signs.

Expand the gcd restriction as

```math
\sum_{e\mid Q/Q_0}\mu(e)\mathbf1_{Q_0 e\mid An}.
```

There are subpower many summands. Each forces $`n`$ to be divisible by $`j=Q_0e/(Q_0e,A)`$. Since the summands of (2) have subpower size, a contribution reaching the same threshold up to subpowers must have $`j=N^{o(1)}`$. Replace $`L,A,x`$ by $`L/j,Aj,jx`$ respectively, absorbing $`j`$ into the eventual denominator. Thus we may drop the gcd restriction.

In the signed test first separate the primes dividing $`A`$, contributing a bounded scalar factor. For the other primes write the sum as $`\sum_{\pi}\varepsilon_\pi S_\pi(x)`$, where $`n`$ in $`S_\pi`$ is divisible by $`\pi`$. We have $`|S_\pi|\le (L/E) N^{o(1)}`$, including the case when there are no terms. The sum of the squared bounds is at most $`(L^2/E)N^{o(1)}`$. By the exponential moment bound for independent signs in both coordinates, a bound $`(L/\sqrt E)N^{o(1)}`$ for this part holds outside probability $`O(\exp(-c'(\log N)^4))`$, using a $`(\log N)^2`$ enlargement. Indeed $`\prod_j\cosh(t a_j)\le\exp(t^2\sum_j a_j^2/2)`$ for real coefficients. Take a polynomial union bound on a sufficiently fine polynomial net in $`x`$, using the uniform polynomial derivative bound from the finite sums to extend to the circle. This part is negligible. Any additional omission of $`N^{o(1)}`$ primes not dividing $`A`$ costs at most $`(L/E)N^{o(1)}`$ by the individual bounds, even if chosen after seeing the signs.

The case of no remaining prime test gives $`\|x\|\le N^{o(1)}/L`$ directly by partial summation. For an ordinary prime test, separate off the bounded scalar from primes dividing $`A`$ as before. If the other primes contribute at the threshold we have $`D\ll L`$. If $`D\le L N^{-c'}`$ for some fixed $`c'>0`$, each prime contributes at most

```math
N^{o(1)}\min(L/D,1/\|\pi x\|).
```

Thus at least $`D N^{-o(1)}`$ primes have $`\|\pi x\|\le (D/L) N^{o(1)}`$, and §1 applies. Otherwise on a subsequence $`D=L N^{o(1)}`$. Write $`n=m\pi`$ and fix one of the $`N^{o(1)}`$ possible $`m`$ retaining the threshold up to subpowers. Restoring the omitted primes and those dividing $`A`$ costs $`O(D^{1-c}N^{o(1)}+N^{o(1)})`$. Partial summation removes the smooth weight with subpower losses and endpoints in the same prime interval. Section 2 at $`mx`$ gives the assertion, absorbing $`m`$ into the denominator.

## 4. Centered progression conclusion

Assume the row size and multiplicity hypotheses of [row inverse §1](README.md#1-statement) at $`Y,L`$. Let $`V\subset[1,Y]`$ be a set of at most $`N`$ integers. Suppose each $`s\in S`$ admits an angle $`\theta`$, a positive integer $`b\le N^{O(1)}`$, and a positive divisor $`A`$ of $`b`$ such that

```math
b/A\le N^{o(1)},\qquad
b\theta=s+O(N^{o(1)}/(YL))\pmod1.
```

Allow $`L'=LN^{o(1)}`$ and the tests of §3, and assume

```math
\left|\sum_n\psi(n/L')c(An)F(An\theta)\right|\ge L N^{-o(1)},
  \qquad F(t)=N^{-1}\sum_{v\in V} f(v)e(vt),\quad |f(v)|\le N^{o(1)}. \tag{3}
```

Then a centered symmetric progression of rank at most two and volume $`N^{1+o(1)}`$ contains $`N^{1-o(1)}`$ members of $`V`$, subject to the same signs qualification.

Indeed, expanding the sum on labels and using the trivial bound $`L N^{o(1)}`$ on each individual kernel, at least $`N^{1-o(1)}`$ labels for each $`s`$ give (2) up to subpowers at $`x=Av\theta`$. Its conclusion, multiplied by $`b/A`$, gives

```math
\|qsv\|\le N^{o(1)}/L
```

for some $`q\le N^{o(1)}`$. Fixing a common $`q`$ on $`|S|N^{-o(1)}`$ directions, each with $`N^{1-o(1)}`$ such labels, costs only subpowers by pigeonholing. Use the directions $`qs`$, keeping one preimage per direction. The old sets of multipliers on these preimages still have the required multiplicity, since the preimage under multiplication by $`q`$ of an arc of length $`1/Y`$ is covered by $`q`$ such arcs. Apply the centered weighted theorem of row inverse §1 with $`w=\mathbf1_V`$.

The same conclusion follows if, instead of (3), the large sum is over all $`m`$ with $`b/(b,m)\le T`$, where $`T=N^{o(1)}`$, and has summand $`\psi(m/M)c(m)F(m\theta)`$ with $`M/b=L N^{o(1)}`$. To see this expand that restriction in the form

```math
\sum_{A\mid b}\alpha_A\mathbf1_{A\mid m}
```

by Möbius inversion on the divisors of $`b`$. The coefficient $`\alpha_A`$ is a sum over $`e\mid A`$ of $`\mu(A/e)\mathbf1_{b/e\le T}`$, so is bounded by the divisor count and vanishes unless $`b/A\le T`$. A contributing term gives (3) with $`L'=M/A`$.
