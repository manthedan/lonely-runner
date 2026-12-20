# THM_PRIME_FLOW

[THM_PRIME_FLOW](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_MARKED_FLOW, OBJ_PRIME_FLOW]. Use the setting and subpower conventions of [Marked Flow](THM_MARKED_FLOW.md) Steps 1–2 with $`V\subset[1,Nh]`$, $`h\ge1`$ polynomial. Restrict the marked dilations to primes $`p\in[P,2P)`$, write $`R=P/L`$ and suppose for fixed $`\delta>0`$ and integer $`k\ge1`$

```math
\min(L,R)\ge N^\delta,\qquad
N^\delta h L/A \le P^k\le T R N^{-\delta}. \tag{1}
```

Then for some $`c>0`$ the integrated mark count $`I`$ is at most $`\sigma L N^{-c}`$ for large $`N`$.

Step 2 [uses THM_MARKED_FLOW, THM_LIFT_TAIL]. Otherwise pass to $`I\gtrsim\sigma L`$. By Marked Flow Steps 5–11, with $`W'=W/P`$, $`T'=TR`$ and $`\sigma'=\sigma L^3/P`$, we have $`\int\sum_b R_b\gtrsim\sigma'R^2`$, retained on $`\{S_1\gtrsim T'\}`$ of measure $`\lesssim\sigma'`$. Here $`R_b`$ is the marked preimage count retaining $`\gtrsim T`$ original hits with $`(v,p)=b`$ and $`S_1`$ is the surviving projected count at a common enlarged width $`\lesssim1/W'`$. Formula (3) there at $`D=P`$ removes $`b=p`$ at power saving. Also remove $`S_1>T'N^\eta`$ for each fixed $`\eta>0`$: this set has measure $`\lesssim\sigma' N^{-3\eta}`$ by the raw tail, so (3) with $`D=1`$ saves a power. A slow diagonal gives some $`y`$ with

```math
S_1(y)\lesssim T',\qquad R_1(y)\gtrsim R^2.
```

Step 3 [uses Step 2]. Projected hits $`(v,n)`$ with $`|vy-n|\lesssim1/W'`$ have at most $`S_1+1`$ distinct centers. Divide by the vector gcd and keep just one point per center to obtain a set $`\mathcal U`$ of $`\lesssim TR`$ primitive integer points. For each $`p`$ select the preimages $`(y+j)/p`$ counted by $`R_1`$ and let $`J_p`$ consist of the projective directions $`[1:-j]`$ mod $`p`$ for these digits. Keep $`\asymp_*R^2`$ preimages in total, thinning if necessary. Each such direction contains $`\gtrsim T`$ points of $`\mathcal U`$: the selected projected vector has $`p\mid n+jv`$, $`p\nmid v`$, so division preserves its direction.

Step 4 [uses Step 3]. Give direction spaces counting measure and set

```math
a_p=|J_p|/(p+1),\qquad f_p=1_{J_p}-a_p,\qquad
r(x)=\sum_p1_{J_p}(x\bmod p).
```

We have $`\sum_{\mathcal U} r(x)\gtrsim TR^2`$ and $`\nu=\sum_p a_p\lesssim R/L`$. Restrict to points with $`r(x)\gtrsim R`$ using a sufficiently small common cutoff $`R N^{-o(1)}`$ to preserve at least half the incidence count. For all these points $`r\ge8k^2`$ and $`\nu\le r/(4k)`$ eventually.

Step 5 [uses Step 4]. On this restriction the sum $`F(x)`$ over ordered tuples of $`k`$ distinct primes of $`\prod_{i=1}^k f_{p_i}(x)`$ is at least $`r(x)^k/2`$. Indeed the unrestricted sum is $`(r-\nu)^k\ge3r^k/4`$. Repeated indices cost at most $`\binom k2(r+\nu)^{k-1}`$ by $`|f_p|\le1`$. Thus on the retained set $`\sum F\gtrsim TR^{k+1}`$.

Step 6 [uses THM_DET_DELTA, Steps 3–5]. For squarefree $`q=\prod_i p_i`$ the corresponding function $`k!\bigotimes_i f_{p_i}`$ sums to zero along every fiber over $`q/p_i`$. Its squared norm equals $`(k!)^2\prod_i |J_{p_i}|(1-a_{p_i})`$; summed over $`q`$ this is $`\lesssim R^{2k}`$. The points are in an origin-centered ellipse of area $`\lesssim Nh/W'=T hP/A`$ by the shear $`(v,n)\mapsto(v,n-vy)`$. By [Determinant Delta](THM_DET_DELTA.md) Steps 1,12 the squared operator norm of evaluation and summation of the fiber-centered functions is

```math
\lesssim P^k+T hP/(A P^k)
```

on this ellipse: its output Gram matrix is the sum of the $`K_q`$, with $`O_k(1)`$ dyadic pieces. Cauchy therefore gives

```math
TR^{k+1}\lesssim (TR)^{1/2}\big(P^k+T hP/(A P^k)\big)^{1/2}R^k,
```

contradicting (1).

Step 7 [uses Steps 1–6]. If $`hW\le N^{1+o(1)}`$ then every band with $`\min(L,P/L)\ge N^\delta`$ satisfies (1) after decreasing $`\delta`$ and taking a subsequence. Indeed $`h L^2/(A T)=hW/(N A'^2)\le N^{-2\epsilon+o(1)}`$ and $`L/T=W/(N A')\le N^{-\epsilon+o(1)}`$. Take the least $`k\ge1`$ with $`P^k\ge N^{\epsilon/3}hL/A`$; it stays bounded, and the upper bound in (1) follows also at $`k=1`$.

Step 8 [uses THM_MARKED_FLOW, Step 7]. Consequently in this range saturation $`I\gtrsim\sigma L`$ forces $`L\asymp_*1`$ or $`L\asymp_*P`$ after passing to a subsequence. Indeed $`L\lesssim P`$ by Marked Flow and $`L\gtrsim1`$ since $`(P/L)^2\lesssim P^2`$ by counting all preimages. In particular suppose $`P\ge A`$, $`h\le N^{1-\epsilon}`$ and $`V\subset[Nh/2,Nh]`$ with $`W/(AP)\le N^{6/17-\epsilon}`$. Then

```math
\int_E\sum_{p\in[P,2P)\ {\mathrm{prime}}}
  \frac{X_B(pt)}{\mu}1_{X_B(pt)\ge N^\epsilon\mu}\,dt
  \le \sigma A N^{-c}
```

for some $`c>0`$ unless $`\gtrsim N`$ original labels lie in a centered rank-two progression of volume $`\lesssim N`$ along a subsequence. Otherwise a dyadic band saturates. Since $`L\le A/N^\epsilon`$, only $`L\asymp_*1`$ remains. Apply Marked Flow Step 12 at $`W'/A'=WL/(AP)`$ with decreased $`\epsilon`$.
