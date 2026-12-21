# Conditional prices varying with depth

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We extend the [prime allocation](../bounded-height/reflection/tail.md) to prices depending on one additional real variable. Throughout, the primes are a finite initial segment of the primes from eleven on, through at least 263. Enlarging the segment is allowed.

## 1. Statement

Let $`S,T`$ be independent random subsets of these primes with independent inclusion probabilities $`1/p`$. Write $`K_T`$ for expectation over $`S`$ conditioned to avoid $`T`$. Given $`c>0`$, let $`F(S,d)`$ be real for $`0\le d\le c`$, nondecreasing in $`d`$ with Lipschitz constant at most $`\rho=.349`$. Put

```math
Q_T(d)=K_T F(S,d),\qquad \delta_p(T,d)=Q_T(d)-Q_{Tp}(d)
```

where adjoining primes to sets is denoted by juxtaposition and $`p\notin T`$. For $`0<u\le1`$ use the ordinary and tagged rates $`\lambda_p(u),\eta_p(u)`$ in [the allocation, Section 1](../bounded-height/reflection/tail.md#1-prices-and-levels). Suppose $`0\le f_T(d)\le1`$ are measurable on $`[0,c]`$ and, almost everywhere, $`f_T(d)<u`$ implies all three lower bounds on $`d`$ below.

```math
\begin{aligned}
  Q_T(d),\qquad
    Q_T(d)+(p-1)\lambda_p(u)\delta_p(T,d),\\
  Q_T(d)+(p-1)\eta_p(u)
    \left[\delta_p(T,d)-(1-1/q)\delta_p(Tq,d)\right].
\end{aligned}
```

Use every $`p\notin T`$, and for the last bound every $`q<p`$, $`q\le61`$, $`q\notin T`$. Require the bounds also at $`c`$ for all $`u`$.

Extend $`F`$ constantly to $`d<0`$. Write $`a_T`$ for the unique real solution of $`a_T=Q_T(a_T)`$ on $`(-\infty,c]`$. Then

```math
\boxed{\displaystyle \mathbb E_T\int_0^c f_T(d)\,dd\ \ge\ a_\varnothing.} \tag{1}
```

The conclusion concerns only this averaging step. In applications one must separately prove all the indicated local tests for the same speed price.

A version allowing secant slopes in $`[-a,b]`$ for $`a\ge0`$ follows immediately if $`(a+b)/(1+a)\le .349`$. Replace $`F`$ on $`[0,c]`$ by $`(F+a d)/(1+a)`$, then extend constantly to the left. The inequalities and nonnegative roots stay unchanged. When the empty-set root is negative, (1) is automatic.

## 2. The allocation with different arguments

All displayed tests in Section 1 are expectations under probability laws. The ordinary tilt mixes in conditioning on $`p\in S`$ with weight $`\lambda_p(u)`$, and the tagged tilt makes this change only when $`q\in S`$, with weight $`\eta_p(u)`$. Therefore each right side is nondecreasing in $`d`$. Also $`f_T=1`$ almost everywhere before $`a_T`$. Extending $`f_T`$ by one for negative arguments gives

```math
\int_0^c f_T-a_T=\int_{a_T}^c f_T.
```

In bounding the latter integral from below the tests may be frozen at $`a_T`$. In fact for each level $`u`$ the interval beginning at $`a_T`$ of length equal to the positive part of the corresponding frozen increment is within $`(-\infty,c]`$ by the endpoint test. The density there is at least $`u`$ almost everywhere.

Use [the allocation, Section 4](../bounded-height/reflection/tail.md#4-allocation) with its notation $`A,C,V,W_p`$ and let $`b_0=13/20`$. The shares for each group with base $`P`$ are divided among actual primes $`p`$ so the delivered root value at $`p`$ is exactly $`W_p/b_0`$, discarding slack. This is possible since $`b_0 V_{P,\varnothing}\ge \operatorname{need}_P\ge\sum_{p\text{ in group }P} W_p`$ using the full infinite group demand rounded up. As before, split the used tagged part at $`U`$ proportionally to the child offers $`qV_{P,Uq}/(q-1)^2`$. Let $`\theta_{P,U,q}`$ be the fraction of the root value sent through the edge $`U\to Uq`$, multiplying down the path the fractions sent from each node. Missing edges and subtrees receiving nothing have fraction zero.

Fix $`p`$, write $`T_0=T_{>p}`$, and abbreviate $`A=T_0U`$. In the recursion of the allocation a tag compares the child increment at $`a_A`$ with its actual value at $`a_{Aq}`$. The only error is bounded, in units of the corresponding parent share, by

```math
(1-1/q)\left[\delta_p(Aq,a_A)-\delta_p(Aq,a_{Aq})\right]_+.
```

Indeed $`(x-\alpha y)_++\alpha z_+\ge x_+-\alpha(y-z)_+`$ for $`\alpha=1-1/q`$. The errors down a path carry the successive factors $`\alpha`$, so keeping only that of the final edge increases our upper bound. Since $`(p-1)W_p\prod_{k\le p}(1-1/k)=1/p`$, integrating with the original prefix probabilities gives

```math
b_0\,\mathbb E\left[\int_0^c f_T-a_T\right]
  \ge \sum_p\frac1p\mathbb E\left[\delta_p(T_0,a_{T_0})_+\right]-\mathcal E,
```

```math
\mathcal E=\sum_{p,U,q}\frac{\theta_{P,U,q}(1-1/q)}p
\mathbb E_{T_0}\left[\delta_p(Aq,a_A)-\delta_p(Aq,a_{Aq})\right]_+. \tag{2}
```

All products and sums indexed by primes start at eleven. Ordinary and tagged shares fit together even at different arguments, since they are used at the same $`a_T`$ whenever the full mask $`T`$ is the same.

## 3. Paying for argument changes

For each prime $`r`$ and $`B=T_{>r}`$ call $`B\to Br`$ its natural edge. Put $`D=a_B-a_{Br}`$, $`b_M(s)=Q_M'(s)`$ almost everywhere, and

```math
Z_r(B)=\mathbf1_{D>0}\int_{a_{Br}}^{a_B}(\rho-b_{Br}(s))\,ds.
```

Let $`X,Y,Z`$ be the respective sums over $`r`$ of the expectations over $`B`$ of $`D_+,(-D)_+,Z_r(B)`$, each with factor $`1/r`$. Successively adjoining primes in decreasing order gives $`\mathbb E a_T=a_\varnothing-X+Y`$. The positive root increment on a natural edge is

```math
\delta_r(B,a_B)_+=(1-\rho)D_++Z_r(B)
```

by integrating the derivative at the child. We shall prove

```math
\mathcal E\le \tfrac14(Z+\rho Y)+\tfrac{\rho}{800}X. \tag{3}
```

This suffices since $`(1+1/800)\rho+b_0<1`$ and $`\rho/4<b_0`$.

For any $`M`$ avoiding $`p`$, differentiation of the two conditional expectations gives

```math
|\delta_p'(M,s)|\le \rho/p,\qquad
\delta_p'(M,s)\le\frac{\rho-b_M(s)}{p-1}. \tag{4}
```

Here the prime on $`\delta_p`$ means the derivative in $`s`$. In (2) the node $`U`$ is empty or a singleton $`\{v\}`$ with $`v<q`$. Compare the arguments along

```math
a_{T_0v}\ \longrightarrow\ a_{T_0}\ \longrightarrow\
a_{T_0q}\ \longrightarrow\ a_{T_0qv},
```

omitting both end steps if $`U`$ is empty. These are natural edges, with the first reversed, because the specified masks omit all other primes up to $`p`$. On the middle and last step, a positive natural drop is paid by $`Z_r(B)/(p-1)`$ from (4), with $`r=q`$ or $`v`$ respectively. For the middle step only, if $`U=\{v\}`$, multiply by $`v/(v-1)`$ since $`\rho-b_{T_0qv}\le v(\rho-b_{T_0q})/(v-1)`$ by conditioning. Negative natural drops on every step cost at most $`\rho(-D)_+/p`$.

On the reversed first step a positive natural drop costs at most $`\rho D_+/p`$. For $`p\le61`$ use instead $`qZ_v(T_0)/(q-1)`$. Indeed

```math
-\delta_p'(T_0vq,s)\le \rho-b_{T_0vq}(s)
  \le\frac{q}{q-1}(\rho-b_{T_0v}(s)),
```

where the first inequality uses $`b_{T_0vqp}\le\rho`$.

## 4. Coefficients

For a natural edge at $`r`$ put $`\pi_r=\prod_{k\le r}(1-1/k)`$. In (2), changing from the law of $`T_0`$ to that of $`B=T_{>r}`$ with the required intervening pattern costs $`\pi_r/\pi_p`$ times the product of $`k-1`$ over present intervening primes. Only the last step has one present prime, namely $`q`$. Including the weight $`1/r`$ of the natural edge, the coefficient at rate $`1/(p-1)`$ is therefore

```math
\theta_{P,U,q}(1-1/q)\frac{r\pi_r}{p(p-1)\pi_p}
  =\theta_{P,U,q}(1-1/q)W_p r\pi_r,
```

with the extra factor $`q-1`$ for the last step. This also majorizes the coefficient at rate $`1/p`$.

Use the same formulas summed by group with $`W_p`$ replaced by $`\operatorname{need}_P`$. For each $`r`$ sum the middle coefficients including the possible $`v/(v-1)`$, and the first coefficients for $`p\le61`$ enlarged by $`pq/(q-1)`$. Add the sum of first coefficients for $`p>61`$ without enlargement. Add the maximum over $`q>r`$ of the total last coefficient for that $`q`$, since it must be the least member of $`B`$. [The exact checker](check_moving.py) verifies a total below $`1/4`$ for every $`r`$, and below $`1/800`$ for just the unenlarged first coefficients for $`p>61`$. This proves (3). The checker uses the rates and prime budget routine of [the earlier checker](../bounded-height/reflection/check.py), whose local rate certificates are unchanged.

## 5. Infinite tails and checks

The same conclusion holds over all primes from eleven on for jointly measurable uniformly bounded $`F`$, with the same slope conditions and the tests for almost every mask. Almost surely $`\sum_{p\in T}1/p<\infty`$ by its finite expectation, so $`K_T`$ is conditioning on an event of positive probability. Fix the denominator tail beyond a cutoff, averaging the speed tail conditioned to avoid it before using the finite result. The right side then uses the root at this fixed denominator tail. As the cutoff grows, its speed law tends in total variation to the original law. Thus the prices converge uniformly in $`d`$ and the roots converge since the root equation has contraction constant $`\rho<1`$. The roots are uniformly bounded, so averaging over the fixed tail and taking limits gives (1).

Run the additional checks with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_moving.py
```

The calculation uses only the standard library. It checks 18 groups, 106 nodes and all 14 earlier primes using the files in the sibling [reflection directory](../bounded-height/reflection/). It assumes the previously proved local tests.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
