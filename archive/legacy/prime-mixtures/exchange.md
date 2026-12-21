# Replacing one of the first agreeing primes

[Results](README.md) · [Determining the measures](measures.md)

## 1. Scaling a difference measure

Put $`K=\widehat{\mathbb Z}`$, let $`B`$ be any standard Borel space of extra marks, and write

```math
X=(0,\infty)\times K\times B,\qquad
L_n(h,a,b)=(nh,na,b)\quad(n\ge1).
```

Take a Borel measure $`\nu`$ on $`X`$, finite on each $`h\le R`$, satisfying

```math
(L_n)_*\nu=1_{\{a\in nK\}}\nu. \tag{1}
```

These conditions alone suffice for the measure calculation. For marked pairs, $`h`$ is the positive real gap, $`a`$ the difference of the finite coordinates and $`b`$ the ordered pair of extra marks. [The application](process.md) explains (1) and recovers the initial finite coordinate too.

At each prime $`p`$ the valuation of $`a_p`$ is finite almost everywhere. Indeed the mass on $`h\le R`$, $`a\in p^k K`$ equals the mass on $`h\le R/p^k`$, tending to zero. Write

```math
E(a)=\{p:a\in pK\}.
```

For finite $`E(a)`$, almost surely there is a unique representation $`a=n v`$ with $`n\ge1`$ and $`v\in K^\times`$. Thus the restriction to finite $`E(a)`$ is exactly

```math
\sum_{n\ge1}(L_n)_*\left(1_{\{a\in K^\times\}}\nu\right). \tag{2}
```

In the rest of this chapter assume $`E(a)`$ infinite almost everywhere, replacing $`\nu`$ by its restriction to this invariant event. We will prove that for every $`0<t<1`$ and every $`v\in K^\times`$,

```math
(D_{t,v})_*\nu\le t^{-1}\nu,\qquad
D_{t,v}(h,a,b)=(th,va,b). \tag{3}
```

The same result holds for every restriction of $`\nu`$ to an event invariant up to null sets under each $`L_n`$, since it too satisfies (1).

## 2. Ordered primes

Test on a nonnegative bounded function $`f(h,a,b)`$ which is continuous in $`h`$ with support in a fixed compact interval of $`(0,\infty)`$, depends on $`a\bmod m`$ for one fixed $`m\ge1`$ and uses finitely many measurable tests of $`b`$. We may take products of these tests and then finite sums. Write $`E_J(a)`$ for the first $`J`$ distinct primes of $`E(a)`$ in increasing order. For fixed $`0<\epsilon<\min(t,1-t)`$, set

```math
Q_p=\{q\text{ prime}:(t-\epsilon)p\le q\le(t+\epsilon)p,\
q\equiv vp\bmod m\}.
```

By the prime number theorem in fixed arithmetic progressions, for large $`p`$

```math
|Q_p|\sim\frac{2\epsilon p}{\varphi(m)\log p}.
```

Choose a cutoff $`P_0`$ sufficiently large that the sets are nonempty for $`p>P_0`$ and none of the primes used divide $`m`$. Average

```math
A_J=\frac1J\int\sum_{\substack{p\in E_J(a)\\p>P_0}}
  \frac1{|Q_p|}\sum_{q\in Q_p}
f(qh/p,qa/p,b)\,d\nu(h,a,b).
```

On the summands, $`qa/p\equiv va\bmod m`$. Uniform continuity of the real tests gives

```math
\limsup_{J\to\infty}\left|A_J-\int f\circ D_{t,v}\,d\nu\right|
  \le o_{\epsilon\downarrow0}(1),
```

where for fixed $`t`$ all the tests use a common bounded real range for sufficiently small $`\epsilon`$. The number omitted at $`p\le P_0`$ is bounded independently of $`J`$.

For fixed $`p,q`$ use the exact transport from $`a\in pK`$ to $`a'\in qK`$ given by $`L_q L_p^{-1}`$ in (1). The crucial point is

```math
p\in E_J(a)\quad\Longrightarrow\quad
q\in E_J(a').
```

Indeed $`q<p`$, and the number of agreeing primes below $`q`$ has not changed. This works even if $`q`$ already belonged to $`E(a)`$ or $`p`$ remains in $`E(a')`$.

Consequently

```math
A_J\le\int f(h,a,b)\,\frac1J
\sum_{q\in E_J(a)}
\sum_{\substack{p>P_0\\q\in Q_p}}
  \frac1{|Q_p|}\,d\nu.
```

As $`q\to\infty`$ through primes, the inner sum tends to

```math
\frac1{2\epsilon}
\log\frac{t+\epsilon}{t-\epsilon}.
```

Indeed $`p`$ ranges from $`q/(t+\epsilon)`$ to $`q/(t-\epsilon)`$ in the progression $`v^{-1}q\bmod m`$, with weight asymptotic to $`\varphi(m)(\log p)/(2\epsilon p)`$. Apply the same prime number theorem and partial summation. The estimate is uniform over the finitely many unit classes involved. Thus the sum is bounded, and the average over $`E_J(a)`$ has the stated limit for every infinite $`E(a)`$. Take $`J\to\infty`$, then $`\epsilon\downarrow0`$. This proves (3) on product tests and hence as a measure inequality, by approximation on the real coordinate and the monotone class theorem.

Letting $`t\uparrow1`$ on the same tests and using $`v^{-1}`$ shows that

```math
(D_{1,v})_*\nu=\nu \tag{4}
```

for every finite unit multiplier. In particular the distribution of the unit parts of $`a`$ is Haar independently of the valuations, real coordinate and extra marks. To see this, average (4) over a Haar random element of $`K^\times`$ and use finiteness of every individual valuation.

The exchange here can be compared to [the argument for Haar differences](../ratio-root/palm.md#2-a-one-variable-ergodicity-argument). Using the first $`J`$ primes avoids any hypothesis on how fast the number of agreements grows.
