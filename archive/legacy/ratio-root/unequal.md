# A finite tail bound for unequal radii

[Statement and proof index](README.md)

The [two prime powers in the abstract argument](abstract-tail.md) also give a direct proof at finite lists. Here the radii may be different at every speed and are not subject to an upper cutoff. The proof shares the large-class step of the [uniform distinct-center bound](../distinct-tails/README.md) and the projection method for variable levels. On the dispersed part it uses the variance estimate at two scales.

## 1. Statement

Let $`V`$ be any finite set of positive integers. Give each speed $`v`$ a radius $`r_v>0`$ in phase and put $`\mu=2\sum_v r_v`$. For uniform $`t`$ modulo one, using a real lift, let

```math
X(t)=\#\{z\in\mathbb Q:
vz\in\mathbb Z,\quad |vt-vz|\le r_v
\text{ for some }v\in V\}.
```

Thus we count each real center once, and different integer translates as separate centers. The count is periodic as a function of $`t`$. When every radius is below $`1/2`$, each center modulo one occurs at most once. Assume $`\mu>0`$.

**Theorem 4.** For any $`\epsilon>0`$ and $`K\ge\max(2,1024\mu)`$,

```math
\mathbb E[X^2 1_{\{X\ge K\}}]
  \ll_\epsilon \mu^2 (1+\log^+(1/\mu)) K^{-1+\epsilon}. \tag{1}
```

In particular for any fixed upper bound on $`\mu`$ the same estimate holds for all $`K\ge2`$, with the implied constant also depending on that upper bound. It extends by monotone convergence to countable lists with finite sum of radii, and to counts after shortening intervals, deleting hits or assigning nonnegative weights totalling at most one per center, by domination.

## 2. Pair and variance bounds

Write $`X_u`$ for the same count with every radius multiplied by $`u>0`$. A return at speed $`v`$ is an integer $`n`$ with $`|vt-n|\le u r_v`$ and center $`n/v`$. The count of all returns has expectation $`u\mu`$. At two speeds $`v,w`$ (possibly equal) write

```math
g=\gcd(v,w),\qquad d=(v n_w-w n_v)/g,\qquad
W=u(wr_v+v r_w)/g.
```

The two centers are different exactly when $`d\ne0`$. Their joint contribution requires $`|d|\le W`$. For each such $`d`$ the integral counting all the pairs of returns is bounded by

```math
2u g\min(r_v/v,r_w/w)\le \frac{4u^2 r_v r_w}{W}.
```

Indeed the centers move together in steps of $`1/g`$ and the intersection length is bounded by the shorter interval. More precisely the exact integral per $`d`$ equals $`g`$ times the length of intersection of two centered intervals of radii $`u r_v/v,u r_w/w`$ with centers displaced by $`dg/(vw)`$. This is even and decreasing on the positive half-axis in $`d`$, so its sum over nonzero integers is at most its integral over the real axis, equal to $`4u^2 r_v r_w`$. This also handles different integer lifts at the same speed.

In particular

```math
\mathbb E X_u\le u\mu,\qquad \mathbb E(X_u)_2\le (u\mu)^2,\qquad
\operatorname{Var} X_u\ll_\eta u\mu(1+u\mu)^\eta
  \quad(0<\eta<1). \tag{2}
```

For the last estimate use [the square-root bound, (3)](../projection-cuts/scales.md). At each reduced denominator $`q`$ use just the radius $`u\max_{v:q\mid v} r_v/v`$, independent of the numerator, omitting empty rows. These are the full intervals with all integer lifts as required by that theorem. The weights are one, and the sum of row means is at most $`u\mu`$.

## 3. Prime and prime-square projections

Take $`h=p^j`$ for $`j=1,2`$ and start with two distinguished different centers in $`X_h(t)`$. Use the largest level $`\nu_p(v)`$ among the returns at each center, and let $`e`$ be the smaller of these two maxima. Require a digit $`b\bmod h`$ for which, at both maximal representatives,

```math
n+b v/p^e\equiv 0\pmod h. \tag{3}
```

This condition is independent of ties and has a unique digit on success since at one representative $`v/p^e`$ is a unit. Keep the returns of level at least $`e`$ satisfying (3) with this digit. The change

```math
t'=(t+b/p^e)/h,\qquad n'=(n+bv/p^e)/h \tag{4}
```

gives exactly the returns of $`X_1(t')`$ at levels at least $`e`$. It preserves distinctness of centers and the two maximal levels at them. In detail, an original higher return at a surviving center would also satisfy (3) by proportionality. Conversely any small-window return above the cut lifts to an original return there, since multiplying the error by $`h`$ multiplies its own radius by the same factor. Thus computing the cut by its two distinguished maxima gives the same value in either direction.

Integrate over $`0\le t<1`$, summing over successful ordered pairs in the large window. For any nonnegative test of the transformed retained configuration with its pair that is periodic under simultaneous translation of $`t'`$ and all centers by $`1/p^e`$, the result equals $`h`$ times the integral in the original-radius window at $`t'`$, using all ordered pairs with the test on their level restriction. Indeed fix $`e`$ and sum (4) over $`0\le b<h`$, with Jacobian $`h`$. Before the Jacobian the new integration intervals have length $`1/h`$ and start at $`b/(hp^e)`$. Modulo $`1/p^e`$ the intervals cover each point exactly $`p^e`$ times up to endpoints, as each contains $`p^e`$ mesh steps. The test for $`e`$ itself only uses returns at levels at least $`e`$ and is periodic as required.

When $`j=1`$ and $`e\ge1`$, each integration interval covers an integral number of full periods. Restricting to nonzero digits thus retains a fraction $`1-1/p`$ of that integral. We will only restrict digits in this case. We apply the identity with tests involving level patterns and counts within the retained configuration. A band condition on the full $`X_1`$ is used only to give lower bounds **after** the change of variables.

## 4. A level with many centers

It suffices to estimate the second moment on $`K\le X<2K`$ for $`K\ge64`$ in the range of (1). Write $`P=K/(128\mu)\ge8`$ and use primes $`p\in[P,2P)`$. Classify the centers by their largest active $`p`$-level. Let $`B_p`$ be the event that the band condition holds and at least $`K/8`$ centers have one common level. Take pairs at that level, a fixed positive fraction of all ordered pairs. On their restriction at least $`K/8`$ centers remain.

Use §3 with $`h=p`$. Retain nonzero digits for positive cut and all digits at cut zero. Both lifted centers now have reduced denominators with $`p`$-valuation $`e`$. In fact for $`e\ge1`$ the lifted numerator $`pn'-b v/p^e`$ is a unit, and at level zero the denominator cannot be divisible by $`p`$. The displacement at their original lifting speeds is divisible by $`p`$ using (3) or (4). Since reduction of either speed to the denominator of its center loses no $`p`$-factor, any other representatives offering these centers, also at a larger radius, still have displacement divisible by $`p`$. Here displacement is the difference of the centers times the least common multiple of the two speeds, up to sign.

Set $`X^*=X_{2P}`$, choose one representative per center there independently of $`p`$, and write $`\omega(d)`$ for the number of these block primes dividing a nonzero displacement. The projection lower bound, followed by inclusion in the common larger window, gives

```math
\sum_{P\le p<2P}\mathbb E[X^2 1_{B_p}]
  \ll \frac1P\mathbb E\left[
  1_{\{X^*\ge K/8\}}\sum_{\mathrm{pairs}}\omega(d)\right].
```

The sum on the right is over ordered different centers of $`X^*`$. For every fixed integer $`b\ge2`$ we have

```math
\mathbb E\sum_{\mathrm{pairs}}\omega(d)^b\ll_b K^2.
```

To see this, sum over all returns using §2 with $`u=2P`$. Uniformly in $`W>0`$ one has $`\sum_{1\le d\le W}\omega(d)^b\ll_b W`$ by expansion and the bounded reciprocal sum of block primes. On the other hand $`\mathbb E X^*\le K/64`$ and (2) gives $`\mathbb E[(X^*)^2 1_{\{X^*\ge K/8\}}]\ll_\eta K^{1+\eta}`$. Apply Hölder over time and pairs in the displayed projection bound. Dividing by the number of primes, which is $`\gg P/\log P`$, gives the average estimate

```math
\frac{\sum_{P\le p<2P}\mathbb E[X^2 1_{B_p}]}{\#\{p:P\le p<2P\}}
  \ll_{b,\eta} \frac{\log P}{P^2}
(K^{1+\eta})^{1-1/b}(K^2)^{1/b}
  \ll_{b,\eta} \mu^2(\log P) K^{-1+\eta+1/b}. \tag{5}
```

## 5. The other levels

For the complementary event $`B_p'`$ in our band, order the centers by the largest active level and take the ordered pairs from the bottom quarter to the top quarter. This gives a fixed positive fraction of all ordered pairs. The top quarter contains at least $`K/5`$ centers at levels at least $`e+2`$, since levels $`e,e+1`$ together occupy fewer than $`K/4`$ slots. Use $`h=p^2`$ in §3. Every return of level at least $`e+2`$ on the small side gives a return on the large side with **both** its speed and numerator divisible by $`h`$, regardless of digit. The second distinguished center has such a return.

Let $`D`$ be the number of large-window centers with such a doubly divisible return. It is exactly the original-radius count for speeds $`v/h`$ with $`h\mid v`$, giving each speed $`v/h`$ radius $`r_v`$. In particular its budget is at most $`\mu`$. There are at most $`X_h D`$ relevant ordered pairs in the large window, so

```math
\mathbb E[X^2 1_{B_p'}]
  \ll h^{-1}\mathbb E[X_h D 1_{\{D\ge K/5\}}]. \tag{6}
```

Put $`V_*=\min(\mu^2,\mu^{1+\eta})`$. By (2)

```math
\mathbb E[D^2 1_{\{D\ge K/5\}}]\ll_\eta V_*.
```

Indeed for $`\mu\le1`$ use the factorial estimate, and for $`\mu>1`$ use $`\mathbb E D\le\mu\le K/1024`$ and the variance. Split $`X_h`$ in (6) into its mean and a centered count, use (2), and apply Cauchy to the latter. Since $`h\asymp K^2/\mu^2`$ we get

```math
\begin{aligned}
  \mathbb E[X^2 1_{B_p'}]
  &\ll_\eta \frac{\mu V_*}{K}
    +h^{-1}(h\mu)^{(1+\eta)/2}\sqrt{V_*}\\
  &\ll_\eta \mu^2 K^{-1+\eta}.
\end{aligned} \tag{7}
```

The first term uses $`V_*\le\mu^{1+\eta}`$ and $`\mu\le K`$. For the second use the same bound and $`h^{(-1+\eta)/2}\ll (K/\mu)^{-1+\eta}`$.

Average the two cases using (5),(7). Since $`\log P\ll \log K+\log^+(1/\mu)`$, choosing $`0<\eta,1/b<\min(1/8,\epsilon/4)`$ and summing over dyadic bands gives (1). The bounded values of $`K`$ above two cost $`O(\mu^2)`$ by the factorial estimate of (2). This proves the theorem.
