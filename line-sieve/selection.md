# Repeated prime factors and the line conclusion

[Main result](README.md#1-the-result) · [Valuations](valuation.md) · [Curve estimate](curves.md)

## 1. A large set of exceptions

Suppose the conclusion on the exceptional set in Theorem 1 fails. Passing to a subsequence, take $`\asymp_*P^m`$ points of $`\mathcal X`$ each on no line with at least $`P^b`$ points of $`\mathcal X`$. We will obtain a subset of $`\gtrsim P^{1+g-u}`$ of these points on one homogeneous polynomial of degree $`\asymp_*P^{g-u+.005}`$ for certain $`0<u\le g`$, or directly a subset of $`\asymp_*P^m`$ points on a polynomial of degree $`\asymp_*P^d`$. In the former case we will also keep the stronger lower bound $`\gtrsim P^{m+\eta-1+g-u}`$ on the size of the subset. All the points in any such subset retain the original lower bound on the number of matches in $`\mathcal P`$.

Retain $`\asymp_*P^\eta`$ matches at each exceptional point. Write a modulus as $`p=ac`$ with $`a`$ the larger prime and $`c`$ the smaller, using $`c=1`$ for a prime modulus. At each $`a`$ collect the moduli into groups having identical prescribed line modulo $`a`$. By pigeonholing among dyadic sizes and passing to subsequences, retain $`\gtrsim P^{m+\eta}`$ matches with

```math
a\asymp_*P^\alpha,\quad c\asymp_*P^\beta,\quad
\alpha+\beta=1,\quad \beta\le .5,
```

and with each group having size $`\asymp_*P^\omega`$ within the chosen factor ranges. Thus $`0\le\omega\le\beta`$. Each $`a`$ has $`\lesssim P^{\beta-\omega}`$ groups.

First select a common dyadic number $`\asymp_*P^\rho`$ of retained matches at a point and a group. Next select a common dyadic number $`\asymp_*P^\chi`$ of these groups at a point and a prime $`a`$. Keep only the chosen point-prime pairs with their selected groups and matches. These two steps retain $`\gtrsim P^{m+\eta}`$ matches. Write $`t=\chi+\rho`$. We have

```math
\rho\le\omega,\qquad t\le\beta,\qquad t\le\eta.
```

By discarding points of small degree, use $`\asymp_*P^m`$ points each with $`\gtrsim P^{\eta-t}`$ such primes $`a`$ and $`\gtrsim P^\eta`$ retained matches. Indeed each point carries $`\lesssim P^\eta`$ matches, and removing points with fewer than half the average costs at most half the matches.

## 2. A fixed prime or a fixed group

If $`2t>\beta`$, take $`g=\beta`$, $`u=t`$. Fix a prime $`a`$ with at least

```math
\gtrsim P^{m+\eta-t-\alpha}=P^{m+\eta-1+g-u}
```

retained points. Each of these points matches $`\gtrsim P^u`$ distinct primes $`c`$ paired with $`a`$, out of $`\lesssim P^g`$ possibilities. We have $`\beta>0`$ here. The corresponding lines modulo $`c`$ are fixed since $`a`$ is fixed. Apply [the line criterion (1)](valuation.md#2-a-dimension-criterion) to this pool of points with $`e=g-u+.005`$. For any choice of rows group them at each $`c`$ into one group of all rows matching $`ac`$.

If $`2\rho>\omega`$, take $`g=\omega`$, $`u=\rho`$ and fix both $`a`$ and a group at $`a`$. There are $`\lesssim P^{1-\omega}`$ possibilities. Choose one with at least

```math
\gtrsim P^{m+\eta-\rho-(1-\omega)}
  =P^{m+\eta-1+g-u}
```

retained points. Use exactly the same line criterion with the primes $`c`$ in that group, again giving degree exponent $`e=g-u+.005`$.

In either case we have

```math
g-u\le.25,\qquad e\le .255.
```

## 3. Many groups at the first prime

It remains to treat

```math
2t\le\beta,\qquad 2\rho\le\omega.
```

Keep the entire selected pool of $`\asymp_*P^m`$ points and take $`e=d`$.

If $`\chi=0`$, use the line criterion at the first primes $`a`$. For each row and each of its retained $`a`$ choose just one group. This makes the rows disjoint between groups at that prime and gives

```math
g=1-\omega,\qquad u=\eta-t,\qquad
2u-g=2\eta-1+\omega-2\rho\ge.2.
```

Moreover $`g-u\le1-\eta<d`$. Thus (1) applies even if the number of groups per row at a prime grows subpolynomially.

If $`\chi>0`$, at each retained prime $`a`$ the reduction of the point lies on $`\gtrsim P^\chi`$ **distinct** prescribed lines. Each pair of distinct lines determines only one point modulo $`a`$. Therefore the number of possible such residue points at each $`a`$ is

```math
\lesssim P^{2\beta-2\omega-2\chi}.
```

Now group by these points. Each row is used at most once per prime. In [the point criterion (2)](valuation.md#2-a-dimension-criterion) take

```math
g=1+\beta-2\omega-2\chi,\qquad
u=\eta-t.
```

We have

```math
\begin{aligned}
  3u-g&=3\eta-1-\beta-t+2(\omega-\rho)
    \ge .8-1.5\beta\ge.05,\\
  g-u&=1+\beta-\eta-2\omega-\chi+\rho
    \le1.5-\eta=2d-.01.
\end{aligned}
```

Both inequalities in (2) hold with fixed slack.

## 4. Lines

Use [the estimate for nonlinear components](curves.md) at $`\epsilon=.005`$. For a polynomial of degree $`\asymp_*P^e`$ it allows $`\lesssim P^{3e+.005}+P^{e+1-\eta}`$ points on all the nonlinear irreducible components together.

For §2 this is negligible since $`e\le.255`$ and the pool has size $`\gtrsim P^{1+g-u}`$. Thus one line contains

```math
\gtrsim P^{m+\eta-1+g-u-e}
  = P^{m+\eta-1-.005}
```

points. This exceeds $`P^b`$ by a power since $`d>1-\eta`$. For §3, we have $`d+1-\eta<m`$ and

```math
m-3d\ge 2-\eta-3(.755-\eta/2)
  \ge .035.
```

One line then contains $`\gtrsim P^{m-d}`$ points. A line containing two distinct rational points is defined over the rationals. In both cases we contradict the choice of the exceptional set.

Finally let $`L`$ be the number of lines with at least $`P^b`$ points of $`\mathcal X`$ and $`S`$ the total memberships. Since two lines have at most one point in common, Cauchy–Schwarz gives

```math
S^2\le|\mathcal X|(S+L^2).
```

But $`S\ge L P^b`$ and $`2b-m=m-2d-.02\ge .47`$, so $`S\le(1+o(1))|\mathcal X|`$, as claimed. This completes Theorem 1.
