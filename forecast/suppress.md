# A predictable atom must occur

[Main results and proof index](README.md)

Use the assumptions and conclusions of [Predictable](predictable.md). The variable $`a_t`$ below is a conditional probability of a hit at a time if that time can be announced before it occurs. We will get such a time with probability bounded below. The announced time can depend on the past.

## 1. Result

Let $`B`$ be any deterministic Borel window with $`m=\eta(B)\le2`$, and let $`E`$ be an event in the real-shift invariant sigma field $`\mathcal I`$ with positive probability. Suppose $`X(B)\ge1`$ almost surely on $`E`$. Write $`N,H`$ for the time projections of the restrictions of $`X,A`$ to $`B`$ respectively. Thus $`H`$ is the compensator of $`N`$, with $`0\le a_t=H(\{t\})\le1`$. Put $`n_t=N(\{t\})\in\{0,1\}`$.

**Theorem.** Under the law conditional on $`E`$,

1. with positive probability $`a_t=1`$ for some $`t`$,
2. this probability is at least $`2-m`$,
3. for any $`0<r<1`$, the probability of some $`a_t>r`$ is at least $`(1-r)^{(m-r)/r}`$.

An atom with $`a_t=1`$ gives an actual hit almost surely. We assert positive probability of at least one such atom, and do not claim that the set of such atoms by itself covers almost surely.

## 2. Conditioning

All subsequent expectations in this chapter use the conditional probability $`\mathbb P_E`$. The event $`E`$ belongs modulo null sets to the past before every deterministic time. Indeed approximate it in probability by finite time windows, then translate the windows sufficiently far to the left. Invariance of $`E`$ keeps the error unchanged. Thus $`E`$ may be inserted as a predictable multiplier in the compensator identity and in (1) of [Predictable](predictable.md).

The mean of $`N(\mathbb R)=X(B)`$ is still $`m`$. For a bounded rectangle, average its counts on disjoint translates. The variance of the average tends to zero by exact factorial moment measure, while the expected count on $`E`$ is the same for all translates. This proves the mean assertion on rectangles and hence on arbitrary windows by equality of intensity measures. In particular

```math
\mathbb E_E H(\mathbb R)=m,\qquad
\mathbb E_E\left[H(\mathbb R)\int z(t)\,d(N-H)(t)\right]=0 \tag{1}
```

for every bounded predictable $`z`$. The second assertion follows from (1) of [Predictable](predictable.md) applied to $`h(t,C)=\mathbf1_E z(t)\mathbf1_B(t,C)`$.

## 3. Suppressing hits of probability at most $`r`$

Fix a finite $`L>0`$. Define a predictable indicator

```math
u_t=\mathbf1_{\{a_t\le r,\ H((-\infty,t])\le L\}},
  \qquad 0<r<1.
```

The inclusive cumulative process of a predictable measure is predictable, as are its jumps. Integration of $`u_t`$ against $`H`$ costs at most $`L`$, even at a jump that crosses the cutoff because it is then excluded.

Define the nonnegative density process

```math
Z_v^r=
  \exp\left(\int_{t\le v}u_t\,dH^c(t)\right)
\prod_{\substack{t\le v\\u_t=1}}\frac{1-n_t}{1-a_t},
  \qquad c_r=\frac{-\log(1-r)}r.
```

Here $`H^c`$ is the diffuse part of $`H`$. Only countably many factors differ from one. Since $`-\log(1-a)\le c_r a`$ on $`[0,r]`$,

```math
0\le Z_v^r\le e^{c_r L}.
```

The process starts at one at $`-\infty`$, with the product and integral over the entire past well defined by the almost sure finiteness of $`N,H`$. The product rule or direct computation of each jump gives

```math
Z_\infty^r=1-\int Z_{t-}^r\,\frac{u_t}{1-a_t}\,d(N-H)(t),
```

where the fraction is zero if $`u_t=0`$. This is a bounded predictable integrand at each fixed $`r,L`$. Hence

```math
\mathbb E_E Z_\infty^r=1,\qquad
\mathbb E_E [Z_\infty^r H(\mathbb R)]=m. \tag{2}
```

Under this density there are no hits at times with $`u_t=1`$. On the event $`H(\mathbb R)\le L`$ there must therefore be some $`a_t>r`$, since the original hit condition holds under this absolutely continuous change of law. Markov's inequality under the new law gives

```math
\mathbb P_E\{\exists t:\ a_t>r\}\ge (1-m/L)e^{-c_r L}.
```

For the stronger estimate, on $`H(\mathbb R)\le L`$ under the new law at least one unsuppressed hit costs more than $`r`$ in $`H`$ and contributes no factor to $`Z_\infty^r`$. Thus

```math
(Z_\infty^r)^{-1}\ge \exp(-c_r(H(\mathbb R)-r)).
```

Let $`q_L`$ be the new probability of $`H(\mathbb R)\le L`$, so $`q_L\to1`$ by (2). Taking the new expectation on this event, Jensen's inequality and (2) give

```math
\mathbb P_E\{\exists t:\ a_t>r\}\ge
  q_L\exp(-c_r(m/q_L-r)).
```

Let $`L\to\infty`$ to obtain assertion 3.

## 4. Suppressing all hits of probability below one

Fix $`L`$ and send $`r`$ up to one. On each path the resulting density stabilizes for $`r`$ sufficiently close to one. Indeed the number of time atoms larger than $`1/2`$ before the cutoff is at most $`\lceil 2L\rceil`$. We show that the limiting density still has mean one.

Write $`\mathcal T`$ for the predictable set of times with $`1/2<a_t<1`$ and $`H((-\infty,t])\le L`$, and set $`R_t=(1-n_t)/(1-a_t)`$ on this set. For every nonnegative predictable $`Y_t`$ and every predictable subset $`\mathcal S\subseteq\mathcal T`$,

```math
\mathbb E_E\sum_{t\in\mathcal S}Y_t R_t
  =\mathbb E_E\sum_{t\in\mathcal S}Y_t. \tag{3}
```

For bounded $`Y`$ and restricted to $`a_t\le1-1/j`$, this just replaces $`n_t`$ in the summed expression by $`a_t`$ by compensation. Truncation and monotone convergence give (3).

The product $`\prod_{t\in\mathcal T}(1+R_t)`$ is integrable. Index the times in increasing order. The set selecting the $`i`$-th time is predictable since the previous count is the left limit of the adapted integral of $`\mathbf1_{\mathcal T}(t)/a_t`$ against $`H`$. For the product over the first $`i`$ times that exist, the increase over the product through the first $`i-1`$ equals the previous product times $`R_t`$ at the $`i`$-th time, if it exists. Its expectation is at most the expectation of the previous product by (3), using the product over strictly earlier times as predictable weight. Thus the product expectation is at most $`2^{\lceil2L\rceil}`$.

Consequently $`e^{2L}\prod_{t\in\mathcal T}(1+R_t)`$ is an integrable upper bound for all $`Z_\infty^r`$, using $`c_{1/2}<2`$ for the smaller atoms and the diffuse term. Write $`Z`$ for the limit. By (2), dominated convergence and Fatou,

```math
\mathbb E_E Z=1,\qquad
\mathbb E_E[Z H(\mathbb R)]\le m. \tag{4}
```

Under the density $`Z`$, whenever $`H(\mathbb R)\le L`$ every actual hit has $`a_t=1`$. Taking $`L>m`$ proves assertion 1. Under the original law an atom with $`a_t=1`$ is hit almost surely, since the expected sum of $`1-n_t`$ on this predictable set is zero by compensation.

For assertion 2 take $`L=2`$. Under $`Z`$ on $`H(\mathbb R)\le2`$ there is at least one unit atom, contributing no factor to $`Z`$. The total mass suppressed is thus at most $`H(\mathbb R)-1`$. On this event,

```math
Z^{-1}=\exp(-H^c(\mathbb R))\prod_{t:\ 0<a_t<1}(1-a_t)
  \ge 1-H^c(\mathbb R)-\sum_{t:\ 0<a_t<1} a_t
  \ge 2-H(\mathbb R).
```

Here the product estimate uses $`1-\prod(1-u_i)\le\sum u_i`$ for $`u_i\in[0,1]`$, and $`1-e^{-u}\le u`$. Integrating against the new law and using (4) gives

```math
\mathbb P_E\{\exists t:\ a_t=1\}\ge
  \mathbb E_E[Z(2-H(\mathbb R))_+]\ge 2-m.
```

This proves assertion 2.
