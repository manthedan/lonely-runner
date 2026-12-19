# A weighted least-common-multiple estimate

[Main results and proof index](README.md)

The argument adapts [the graph maximization in Scale mass §1](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure). We include an elementary proof of the concentration at each prime. Here the vertices need no size restriction and the weights are Euler totients.

## 1. The estimate

Write $`[d,e]`$ for the least common multiple. For fixed $`C,\eta>0`$, let

```math
W(n)=\prod_{p\mid n}(1+C p^{-\eta}),\qquad
D(d,e)=[d,e]\big/W\left(de/(d,e)^2\right).
```

Take any finite nonnegative sequence $`P_d`$ of mass $`m`$, and write $`r_d=P_d/\varphi(d)`$. For $`0<a<1`$,

```math
\sum_{d,e} P_dP_e
  \left(\frac1{D(d,e)\max(r_d,r_e)}\right)^a
  \ll_{a,C,\eta} m^{2-a}. \tag{1}
```

Zero-weight indices are omitted. In particular sums at $`a=1/3`$ over any exceptional sets of pairs of product mass tending to zero are negligible for bounded $`m`$, by Cauchy–Schwarz and (1) at $`a=2/3`$.

We prove the graph bound

```math
\rho^{q} \Phi(A)\Phi(B)\ll_{q,C,\eta} T^2,\qquad
\Phi(A)=\sum_{d\in A}\varphi(d), \tag{2}
```

for $`q>2`$, finite sets of positive integers $`A,B`$, and any graph in $`A\times B`$ on which $`D(d,e)\le T`$. Here $`\rho`$ is the edge probability under independent sampling proportional to $`\varphi`$ on each side.

Assuming (2), choose $`2<q<2/a`$. By splitting above and below $`T=\sqrt{\Phi(A)\Phi(B)}`$ and summing geometrically, the mean of $`D^{-a}`$ is $`\ll(\Phi(A)\Phi(B))^{-a/2}`$. Group the indices into $`A_j`$ according to $`2^j\le r_d<2^{j+1}`$ and write $`m_j=\sum_{d\in A_j}P_d`$. Thus the contribution of $`A_j\times A_l`$ in (1) is

```math
\ll m_j^{1-a/2} m_l^{1-a/2} 2^{-a|j-l|/2}.
```

Use twice the product bounded by the sum of squares and $`\sum m_j^{2-a}\le m^{2-a}`$ to conclude.

## 2. Concentration at a prime

It suffices to take $`2<q\le3`$. Remove the factors of $`W`$ for all primes below a sufficiently large constant $`P=P(q,C,\eta)`$, changing the threshold by at most a constant. Write $`W`$ also for the resulting function. Fix a subset $`S`$ of the finite set of primes occurring in $`A\cup B`$. For each $`p\in S`$ prescribe valuations $`i_p`$ in $`A`$ and $`j_p`$ in $`B`$. Write $`A',B'`$ for the resulting restrictions, $`\rho'`$ for their induced density and $`F=\prod_{p\in S}p^{|i_p-j_p|}`$. Assume at least one edge. Over all these choices maximize

```math
L^{\#\{p\in S:p<P\}}
(\rho')^q\Phi(A')\Phi(B')\, F/W(F)^2
```

for a large absolute $`L=L(q)`$. At an unfixed prime $`p`$, write $`\alpha_i,\beta_j`$ for the proportions by weight in $`A',B'`$ at valuations $`i,j`$, and $`\mu_{ij}`$ for the corresponding edge proportions. Further restriction implies

```math
\mu_{ij}\le
  L^{-\mathbf1_{p<P}/q}\lambda_p^{|i-j|}(\alpha_i\beta_j)^s,
  \quad s=1-1/q,\qquad \lambda_p=p^{-1/q}W(p)^{2/q}.
```

By Cauchy–Schwarz on each diagonal, $`\sum_i(\alpha_i\beta_{i+h})^s\le1`$ since $`2s>1`$. Thus $`L`$ large forces every prime below $`P`$ in the support to be fixed.

Take $`p\ge P`$ unfixed and put $`\lambda=\lambda_p`$. The mass off the main diagonal is $`O(\lambda)`$. On that diagonal the sum is at most $`(\max\alpha_i)^{s-1/2}`$ by Cauchy–Schwarz, and similarly for $`\beta`$. Hence each vertex distribution has mass $`1-O_q(\lambda)`$ at a single index, necessarily the same index $`k_p`$ since otherwise $`\sum_i(\alpha_i\beta_i)^s=o(1)`$ by splitting off the first maximum. Put $`u=2-\alpha_{k_p}-\beta_{k_p}`$. The edge mass on pairs missing $`k_p`$ on both sides is $`O(u^{2s})`$ by the same diagonal estimate on the restricted sequences, and on pairs missing it on just one side is $`O(\lambda u^s)`$. Since

```math
\mu_{k_p k_p}\le(\alpha_{k_p}\beta_{k_p})^s\le1-u/2,
```

we get $`u\ll_q\lambda^q`$. The proportion with $`|i-k_p|+|j-k_p|\ge2`$ is now

```math
O_q(u^{2s}+\lambda^2u^s)
  \ll_q \lambda^{2q-2}
  \ll_q p^{-2+2/q}.
```

This series converges. Taking $`P`$ large gives at least half the maximizing edge mass satisfying $`|i-k_p|+|j-k_p|\le1`$ at every unfixed prime.

## 3. The remaining factors

Set $`z_A=\prod_{p\in S}p^{i_p}\prod_{p\notin S}p^{k_p}`$ using the finite support, and define $`z_B`$ similarly. Write $`d/z_A=r/s'`$ in lowest terms and set $`h_A(d)=r/(W(r)W(s'))`$ with the same convention for $`h_B`$. Each surviving edge satisfies

```math
\frac{[z_A,z_B]}{W(F)} h_A(d) h_B(e)=D(d,e)\le T.
```

For all $`R>0`$,

```math
\sum_{h_A(d)\le R}\varphi(d)\ll_{C,\eta} z_A R^2. \tag{3}
```

Indeed for any $`b>0`$, $`\sum_{r\le x} W(r)^b\ll_{b,C,\eta}x`$ by expanding the product and counting multiples, using $`\sum_p p^{-1-\eta}<\infty`$. Consequently $`\sum_{r/W(r)\le x}r\ll x^2`$ by grouping $`W(r)`$ dyadically and using $`b=4`$. Use $`\varphi(r z_A/s')\le r\varphi(z_A/s')`$ to bound the left side of (3) by

```math
O\left(R^2\sum_{s'\mid z_A}\varphi(z_A/s')W(s')^2\right).
```

At a prime power $`p^j\parallel z_A`$ the sum over that prime gives
$`p^j(1+(W(p)^2-1)/p)`$, by the identity $`\sum_{d\mid n}\varphi(d)=n`$. This proves (3).

Thus a surviving edge exists with

```math
h_A(d)\gg\sqrt{\rho'\Phi(A')/z_A},\qquad
h_B(e)\gg\sqrt{\rho'\Phi(B')/z_B}.
```

Indeed choose the implicit constants sufficiently small, losing less than a quarter of the edge mass at either end. Substituting and using $`[z_A,z_B]^2/(z_A z_B)=F`$ gives

```math
(\rho')^2\Phi(A')\Phi(B') F/W(F)^2\ll T^2.
```

Comparison with the empty choice of $`S`$ proves (2), since $`q>2`$ and $`L^P`$ is a fixed constant.

## 4. Application to divisor classes

Suppose $`d,e\mid b_0`$, $`h=(d,e)`$, $`x=d/h`$, $`y=e/h`$. If $`r_d\le r_e`$, the price in (1) before taking its $`a`$-th power is exactly

```math
\frac{\vartheta(e)\,W(xy)}{x P_e},
  \qquad \vartheta(e)=\varphi(e)/e.
```

It suffices to have the factors $`1-1/p`$ for $`p\mid h`$ and $`p\nmid xy`$, since all missing factors can be absorbed by increasing $`C`$ and decreasing $`\eta`$ in $`W`$. For example, in [the second-moment estimate](beta-one.md#5-a-second-winner-restriction) take $`d=g_v`$, $`e=g_w`$, $`x=\delta'`$, $`y=\delta`$, $`R_0=x`$ and $`\beta=1`$. Then $`(W_{\mathrm{label}},d)=x`$, $`(C_v,d)=1`$ and $`(W_{\mathrm{label}},C_v)=1`$. Thus the modulus $`E`$ in that estimate can include both $`C_v`$ and all primes dividing $`h`$ but not $`xy`$, with the required gain. Keep its exact local upper bounds $`1+O(p^{-.4})`$ on the factors at $`p\mid R_0`$ in place of the coarser $`R_0^\eta`$. With these prices, (1) sums all pairs of divisor classes using the stated orientation.
