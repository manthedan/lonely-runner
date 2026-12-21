# Selected pairs leave bounded windows

[Overview](README.md) · [Partner comparison](partners.md)

Use [the averages](partners.md#1-a-family-of-averages) at fixed $`D`$ and fixed preliminary data. Write $`\limsup_*`$ for the successive upper limits as $`J\to\infty`$, then $`\sigma\downarrow0`$, then $`\epsilon\downarrow0`$.

**Lemma.** For any bounded time window and $`0<l<h<\infty`$, the probability that two complement points in the window form a selected pair with real gap in $`[l,h]`$ has $`\limsup_*`$ zero.

## 1. Around a root

Use $`f:\mathbb R\to[0,1]`$ continuous of compact support equal to one on $`[\log_2 l,\log_2 h]`$. Under the complement root law consider

```math
X_j=U_{f(\cdot-j)},\qquad j\in\mathbb Z,
```

with $`U`$ defined by [the log-distance scores](partners.md#3-a-change-of-distance). In the indicated limits every successive limit law of $`(X_j)`$ is stationary under the index shift, in the following precise sense. Take weak subsequential limits as $`J\to\infty`$ at fixed $`\sigma,\epsilon`$. Then take weak subsequential limits of any such choices as $`\sigma\downarrow0`$ at fixed $`\epsilon`$. Finally take weak subsequential limits of these laws as $`\epsilon\downarrow0`$. These steps use only the compact metrizable space $`[0,1]^{\mathbb Z}`$.

To prove stationarity, (11) of the partner comparison gives invariance of the expectation of each finite maximum

```math
\max_{j\in F}g_j(X_j)
```

for continuous nondecreasing $`g_j:[0,1]\to[0,1]`$ with $`g_j(0)=0`$. Indeed this maximum is the score for the single continuous compactly supported test $`\max_{j\in F} g_j(f(\cdot-j))`$. Use the continuity of the displayed maximum at each step of weak convergence. Approximating the events $`X_j>t_j`$ from below by such functions then gives invariance of the probability of their union. Taking complements for all thresholds gives stationarity of the finite-dimensional distributions.
In a stationary law, for positive integers $`A,H`$ we have

```math
\Pr\!\left(X_0=1,\quad
  \#\{j\in[-H,0]\cap\mathbb Z:X_j>0\}\le A\right)
  \le\frac{A}{H+1}. \tag{12}
```

Indeed count the corresponding events ending at each of $`0,\ldots,H`$. Only the first $`A`$ indices with positive value in this range can contribute, by the condition on the preceding indices. Take expectations. The event in (12) is closed in the product space. Hence the same bound holds for $`\limsup_*`$ of its root probabilities, by taking successive subsequences attaining upper limits and using the closed-set inequality at each stage.

Choose a finite interval $`[a,b']`$ containing the support of $`f`$. A root with a selected partner at distance in $`[l,h]`$ has $`X_0=1`$. If it has at most $`M`$ complement partners of any kind at positive distances up to $`2^{b'}`$, then among $`j\le0`$ at most

```math
A=M(\lceil b'-a\rceil+1)
```

can have $`X_j>0`$. Each such positive value is witnessed by one of those partners, which can contribute at only the indicated number of scales. Thus (12), followed by $`H\to\infty`$, gives $`\limsup_*`$ zero for the joint root event.

## 2. Ordinary windows

By stationarity take the time window to be $`[0,B]`$. The probability of more than $`M`$ complement points in $`[0,B+2^{b'}]`$ is at most $`c(B+2^{b'})/M`$ by the unchanged first intensity. On the other samples, an occurrence in the lemma supplies a root of the kind just estimated in $`[0,B]`$. Its expected count is bounded by $`cB`$ times the corresponding root probability. Take $`\limsup_*`$ and then $`M\to\infty`$ to prove the lemma.

This argument concerns positive gaps bounded away from zero. Possible coincidences of limiting times will be handled using the projection laws.
