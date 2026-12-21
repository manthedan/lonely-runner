# Simultaneous large counts on a periodic event

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Suppose a large return count for one list is invariant under shifting time by $`1/q`$. We bound the probability that a second list has a large count at the same time. The gain depends on the orders of the second list modulo $`q`$. The speeds and $`q`$ can be arbitrarily large.

## 1. Counts and orders

Use at most $`N`$ distinct positive integer speeds $`v`$ with radii $`r_v>0`$. For a real lift of a uniform time $`t`$ modulo one, count every hit $`(v,n)`$ with $`n\in\mathbb Z`$ and $`|vt-n|\le r_v`$. Its center is $`n/v`$ on the lift. Write

* $`X`$ for the total count, with $`\mu=\mathbb E X=2\sum_v r_v`$,
* $`T`$ for the count remaining after removing a most populated center,
* $`Y`$ for the number of distinct centers hit.

All three counts are periodic. Put $`F_q U(x)=q^{-1}\sum_{j\bmod q} U((x+j)/q)`$ for any periodic observable $`U`$, with $`q`$ a positive integer. Define

```math
g_v=\gcd(q,v),\qquad d_v=q/g_v,\qquad w_v=v/g_v.
```

The integer $`d_v`$ is the order of $`v`$ modulo $`q`$. At each contracted speed $`w`$ consider the parameters

```math
\lambda_w=\sum_{v:w_v=w}\frac1{d_v},\qquad
\theta_w=\Pr_{j\bmod q}(\exists v:w_v=w,\ d_v\mid j).
```

Set $`\lambda=\max_w\lambda_w`$, $`\theta=\max_w\theta_w`$ and
$`\Theta=\Pr_{j\bmod q}(\exists v:d_v\mid j)`$. In particular $`\theta\le\min(\lambda,\Theta)`$. We take empty maxima to be zero.

## 2. A conditional cubic estimate

**Theorem 1.** Suppose $`0<b\le1`$. In the following table take any row for which the indicated hypothesis holds. Here $`K\ge1`$ is arbitrary.

| Function $`Z`$ of $`x`$ | Hypothesis |
| --- | --- |
| $`F_q T`$ | $`\lambda\le b`$ |
| $`F_q((Y-1)_+)`$ | $`\theta\le b`$ |
| $`K(F_q(1_{\{X\ge K\}})-\Theta)_+`$ | $`\lambda\le b`$ |

If $`0<\mu`$, $`L\ge 2^{18}\max(\mu,b)`$, then for every $`0<\epsilon<1`$,

```math
\Pr_x(Z\ge L)\ll_\epsilon
N^\epsilon b \mu^2 L^{-3}
(L/b)^\epsilon (1+\log^+(b/\mu)).
\tag{1}
```

In particular if $`\mu,\mu^{-1},L,b^{-1}`$ are bounded by fixed powers of $`N`$, the right side can be written $`N^{o(1)}b\mu^2/L^3`$. The factor $`b`$ improves the ordinary cubic tail at large levels.

### Proof

Write $`t=(x+j)/q`$ with $`0\le x<1`$ and $`0\le j<q`$. On this branch a hit of $`v`$ projects to

```math
|w_v x-m|\le d_v r_v,\qquad
m=d_v n-w_v j,\qquad z=m/w_v=q(n/v)-j.
\tag{2}
```

For given $`v,m`$ the congruence $`w_v j\equiv-m\bmod d_v`$ cuts out a single class modulo $`d_v`$, and $`n`$ is determined on it. For a fixed projected center $`z=a/c`$ in lowest terms, every contributing $`w_v`$ is divisible by $`c`$, so $`c`$ is coprime to every contributing $`d_v`$. The congruences are just $`c j\equiv-a\bmod d_v`$. Translate by one solution modulo the lcm of these orders to see that the union of their branches has probability at most $`\Theta`$. Restricted to one $`w`$, the corresponding bound is $`\theta_w`$.

Discard terms with $`d_v r_v\ge1/2`$ at cost at most $`2\mu`$ in conditional mean, since there are at most $`4d_v r_v`$ projected integers for each such speed. For the others use the decreasing step functions

```math
a_w(s)=\min\left(b,\sum_{\substack{v:w_v=w\\s\le d_v r_v<1/2}}\frac1{d_v}\right),\qquad s\ge0.
```

Give each $`(w,m)`$ weight $`a_w(|w x-m|)`$ and center $`m/w`$. Let $`R(x)`$ be the total weight left after deleting a most heavily weighted center. Then

```math
Z(x)\le 2\mu+R(x).
\tag{3}
```

Indeed, on each branch the removed center represents at most one original center by (2). In the first row of the table deleting that one costs at most what is already removed in defining $`T`$. In the second row we may delete one center from $`Y`$, and at a fixed $`w,m`$ the probability of any occurrence is bounded both by $`\theta_w`$ and by the sum of the branch probabilities. In the last row omit all branches incident to the removed center, which cost at most $`\Theta`$ in conditional probability. Each remaining branch with $`X\ge K`$ contributes at least $`K`$ hits. In the first and last rows the minimum with $`b`$ does not decrease the sum, by the bound on $`\lambda`$.

Independently for each $`w`$, choose a radius $`r'_w`$ with
$`\Pr(r'_w\ge s)=a_w(s)/b`$ for $`s\ge0`$, permitting absence with probability $`1-a_w(0)/b`$. This is a finite distribution on the jump locations and absence. The resulting list of distinct speeds has mean count $`\mu'=2\sum_w r'_w`$ over the speeds present, with

```math
\mathbb E\mu'=2\sum_w\int_0^\infty a_w(s)\,ds/b\le \mu/b.
```

Fix $`x`$ where $`Z\ge L`$. Then $`R(x)\ge L/2`$. Partition the projected centers into two classes of weight at least $`L/8`$ each. A single center of that weight suffices as the first class. Otherwise stop when the first class reaches $`L/8`$, before exceeding $`L/4`$.

Each class receives a sum of independent indicators with mean at least $`L/(8b)`$, since at most one $`m`$ occurs per $`w`$. With probability at least $`1/2`$ both counts are at least $`L/(16b)`$ and $`\mu'\le 8\mu/b`$, by Chebyshev and Markov. On this event, deleting any one center leaves at least $`L/(16b)`$ hits.

Now integrate over $`x`$ and reverse the averaging. Each list with $`\mu'\le 8\mu/b`$ obeys the [raw count estimate](../raw-center-tail/tail.md#1-statement) at level $`L/(16b)\ge\max(2,1024\mu')`$. Apply that estimate, using monotonicity of $`u^2(1+\log^+(1/u))`$ for positive $`u`$. This proves (1).

## 3. Simultaneous high counts

Let $`A`$ be any measurable event invariant under shifting $`t`$ by $`1/q`$, with $`a=\Pr(A)`$. Assume $`0<b\le1`$, $`K\ge2`$, and $`\mu,\mu^{-1},K,b^{-1}`$ bounded by fixed powers of $`N`$. Then

```math
\Pr(A,\ U\ge K)\ \le\ \eta a+
  \frac{O((\mu+b)a)+N^{o(1)} b^{1/3}\mu^{2/3}a^{2/3}}{K}
\tag{4}
```

in each of the following cases.

* $`U=T,\ \eta=0`$ when $`\lambda\le b`$.
* $`U=Y,\ \eta=0`$ when $`\theta\le b`$.
* $`U=X,\ \eta=\Theta`$ when $`\lambda\le b`$.

Indeed, $`A`$ is a condition on $`x`$. In (1) each $`Z`$ is bounded by a polynomial, since $`X\le N+\mu`$. Integrate its distribution on this condition, using the smaller of $`a`$ and the tail bound above $`2^{18}\max(\mu,b)`$. For $`Y`$ use $`K-1\ge K/2`$.

**Corollary 2.** Suppose $`K\ge N^\delta(\mu+b)`$, $`b\le N^{-\delta}`$ for fixed $`\delta>0`$, and
$`a\le N^{o(1)}\mu^2/K^3`$. In the raw case also require $`\Theta\le N^{-\delta}`$. Then

```math
\Pr(A,\ U\ge K)\le N^{-\delta/3+o(1)}\mu^2/K^3.
\tag{5}
```

For example, take $`q`$ with $`N^{o(1)}`$ divisors, and $`d_v\ge N^{2\delta}`$ for all labels of the second list. Each $`w`$ determines a unique $`v`$ for each given $`d_v`$, so $`\lambda,\Theta\le N^{-2\delta+o(1)}`$. The event $`A`$ can be a large residual count $`T_1\ge K`$ for any other list of at most $`N`$ distinct multiples of $`q`$, with mean at most $`\mu`$. It is invariant since shifting adds an integer to each speed times time, translating all centers by the same amount. The [raw count estimate](../raw-center-tail/tail.md#1-statement) bounds $`a`$ as required. This gives (5) even for the full count $`X`$ of the second list, including repetitions at a common center.

## 4. Further results and checks

* [Distinct hits](distinct.md) removes the loss in the list size for the full distinct count under a bound on $`\Theta`$.
* [Fourier peaks](peaks.md) uses a periodic choice of the removed center for arbitrary speed heights. A large value of any factor in a product with at least two residuals gives a power saving in the integral when one residual comes from multiples of $`q`$ and one partner satisfies the order condition.

Run the [exact checks](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The script tests the branch inequalities at 2,448 fiber parameters, enumerates 2,330 choices of contracted radii, and checks 48 mixed integrals on 3,302 cells with 1,296 label triples. These computations test finite steps of the proofs. They do not verify the asymptotic estimates.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
