# THM_PRIME_DILATIONS

[THM_PRIME_DILATIONS](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_ROUGH_AXIS].** Let $`V_N\subset[1,CN]`$ be positive integers for fixed $`C`$, with $`\Pr_{t\bmod1}(\min_{v\in V_N}\|vt\|>1/N)=o(1)`$. One may first discard $`o(N)`$ arbitrary outliers by a union bound. For $`u>0`$ integral write $`A(u)=\{m\ge1:mu\in V_N\}`$ and $`d=u/N`$. Let $`L`$ denote ordinary clearance on positive integers, taking $`L(\varnothing)=1`$. Put $`Q=\prod_{p\le P}p`$ over primes and $`H=\varphi(Q)/Q`$. For every $`0<a<b<1`$ and $`\epsilon>0`$,

```math
\lim_{P\to\infty}\limsup_{N\to\infty}
  \frac{\#\{a\le d\le b:(u,Q)=1,\ L(A(u))\ge d+\epsilon\}}{HN}=0. \tag{1}
```

This is a test on the actual multiplier lists. It needs no approximation hypotheses on selections. The [diagonal test](../../archive/legacy/diagonal-frames/README.md) instead works on tight grids with a joint approximation assumption.

2. **Step 2 [uses 1, INPUT_SZEMEREDI].** Take $`B`$ an integer exceeding $`10(1+C)/a`$, $`D=\operatorname{lcm}(1,\ldots,B)`$, $`P>B`$ and $`0<\eta<1`$ sufficiently small in terms of $`a,b,C,\epsilon`$. Suppose the fraction in (1) exceeds a fixed $`\alpha>0`$ for arbitrarily large fixed $`P`$ and arbitrarily large $`N`$ for each. In $`\gg_\alpha\varphi(Q)`$ invertible classes modulo $`Q`$ a positive fraction of the indices through $`N`$ are bad, by averaging. In each such class keep a common bad mask $`A(u)\subset[1,B]`$ of relative density at least $`c(\alpha,B)>0`$. For $`\gg\varphi(Q)(N/Q)^2`$ pairs $`(u,r)`$ with $`0<Dr<\eta N`$, $`Q\mid r`$, all

```math
u+jr,\qquad -BD\le j\le BD
```

are bad with identical mask. All implied lower constants are independent of $`P`$.

3. **Step 3 [uses 2].** Indeed after rescaling a class to $`[1,R]`$, $`R\sim N/Q`$, divide into a fixed number $`>4D/\eta`$ of comparable subintervals and choose one with density at least $`c`$. For interval length $`T`$ take $`k`$ large enough that density $`c/2`$ on $`[1,k]`$ forces a progression of length $`2BD+1`$, by [Szemerédi's theorem](https://arxiv.org/pdf/math/0405251#page=2), Theorem 1.2. For each integer $`1\le h\le cT/(10k)`$ the average density on $`k`$-term progressions of step $`h`$ inside the interval is at least $`4c/5`$, by discarding at most $`2kh`$ boundary positions. Thus $`\gg_{c,k}T^2`$ progressions contain the required subprogression. Each resulting subprogression is counted at most $`k^2`$ times by choosing its first two positions.

4. **Step 4 [uses 2–3].** Retain only $`(u,Dr)=1`$. Per residue class the cost of excluding a common prime $`p>P`$ is at most

```math
\sum_{P<p\le R+2}(R/p+2)(R+2)/p
  \ll R^2/P+R\log(2R).
```

Choose $`P`$ large before taking $`N\to\infty`$. For each surviving pair put $`s=Dr`$, choose integers $`j,k`$ with $`s j-u k=1`$, and choose $`\theta\in[0,1]`$ with $`\|m\theta\|\ge d+\epsilon`$ for all $`m\in A(u)`$. For $`|\tau|<\eta`$ set

```math
t=\frac ju+\frac{\theta}{u^2}+\frac{\tau}{Nu},\qquad
B_t=\begin{pmatrix}d&s/N\\ N(ut-j)&N(st-k)\end{pmatrix}
  =\begin{pmatrix}d&z\\Y&(1+zY)/d\end{pmatrix},\quad
Y=\theta/d+\tau,\ z=s/N.
```

5. **Step 5 [uses 4].** A hit would supply an integral $`(m,n)`$ with $`v=m u+n s\in V_N`$ and vertical coordinate in $`[-1,1]`$, since $`(u,j),(s,k)`$ are an integral basis. The inverse matrix gives $`|m|,|n|\le B`$. The case $`m<0`$ gives $`v<0`$ for small $`\eta`$, while $`m=0`$ forces $`|n(1+zY)/d|>1`$. For $`m>0`$, membership of $`v`$ gives $`m\in A(u+nDr/m)=A(u)`$ by Step 2. Multiplying the vertical inequality by $`d`$ now gives

```math
|m\theta+n|\le d+ B\eta(1+1/a+\eta)<d+\epsilon,
```

a contradiction. Each pair therefore yields a missed time interval of length $`\gg N^{-2}`$. At any given time modulo one these intervals have bounded multiplicity. Use the same real lift of $`t`$ by translating $`j,k`$ by the corresponding multiples of $`u,s`$. All $`B_t`$ belong to a fixed compact set and any two differ on the right by an integral unimodular matrix, giving boundedly many possibilities. The first row recovers $`(u,r)`$. For fixed $`P`$ we obtain a positive lower bound for the missed measure, proving (1).

6. **Step 6 [uses 1, INPUT_TWELVE_SPEEDS].** Let $`K=\widehat{\mathbb Z}`$ with Haar probability. Extract any weak profile $`N^{-1}\sum_{v\in V_N}\delta_{(v/N,v)}\to F(x,J)\,dx\,dJ`$, $`0\le F\le1`$ by counting on intervals and fixed residue classes. For every bounded nonnegative step function $`w`$ supported in $`[1/14,1]`$,

```math
\liminf_{P\to\infty}\int_0^1 w(d)\sum_{m\ge1}\mathbb E_{U,P} F(md,m U)\,dd
\ \ge\ \int_0^1 w(d)\lfloor1/d\rfloor\,dd, \tag{2}
```

where $`U`$ is Haar on $`K`$ conditioned on $`(U,Q)=1`$. Indeed the left integral for fixed $`P`$ is the subsequential limit of $`\sum_{(u,Q)=1}w(u/N)|A(u)|/(HN)`$. The substitution $`v=mu`$ imposes a fixed clopen test on $`v`$ and only $`m\le14 C`$ matters. Away from small neighborhoods of the finitely many reciprocal endpoints, $`|A(u)|<\lfloor1/d\rfloor`$ implies $`L(A(u))\ge d+\epsilon`$ for some uniform $`\epsilon>0`$ by [Sungkawichai and Trakulthongchai, Theorem 1.3](https://arxiv.org/pdf/2604.23906#page=2) through twelve moving speeds. This uses their computer-assisted result. Apply (1) and then shrink the neighborhoods, whose normalized counts are bounded by their lengths in the inner limit.

7. **Step 7 [uses 6, OBJ_VALUATION_COUPLING].** Write $`\nu(J)=(v_p(J))_p`$ and $`G(x,\nu)=\mathbb E(F(x,J)\mid x,\nu(J)=\nu)`$. An admissible coupling at each $`x`$ is a probability law of $`\nu`$ absolutely continuous with respect to the product geometric law, with the same **individual** marginals $`\Pr(\nu_p=e)=(1-1/p)p^{-e}`$. Then

```math
\sup_{\pi}\int_0^C\int G(x,\nu)\,d\pi_x(\nu)\,dx
\ \ge\ c_*=\frac{3873307}{5045040}>\frac34, \tag{3}
```

over measurable such families. In particular if the raw mass is below $`c_*`$ there must be a positive-measure set of positions where $`G`$ has nonzero interactions between distinct primes. More precisely, the mass is at least $`c_*`$ if for almost every $`x`$, $`G(x,\cdot)`$ belongs to the closed $`L^2`$ span of functions of individual valuations. This allows an arbitrary change of prime with position and unrestricted unit-digit dependence before averaging. It requires no joint information on multiples. The same lower bound holds on the integrated cost of any majorant in $`[0,1]`$ of this form.

8. **Step 8 [uses 7].** For that last implication, an additive $`G`$ has a nonnegative single-coordinate expansion. Indeed set $`g_0=\mathbb E G`$ and $`g_p=\mathbb E(G\mid\nu_p)-g_0`$ under the product law at fixed $`x`$. The partial sums $`g_0+\sum_{p\le T}g_p`$ are conditional expectations by independence and the closed-span hypothesis. They converge almost surely to $`G`$. Thus $`c_p=-\operatorname{ess\,inf}g_p\ge0`$ satisfy $`\sum c_p\le g_0`$ by nonnegativity and independence. The expansion $`G=(g_0-\sum c_p)+\sum(g_p+c_p)`$ has the same mean under every admissible coupling by absolute continuity and monotone convergence.

9. **Step 9 [uses 6–7].** Take $`w(d)=w_{\lfloor14d\rfloor}`$ with $`w_j=0`$ outside $`1\le j\le13`$. Recursively set

```math
w_j=\min_{p\in\{2,3,5,7,11,13,17\}}\left(\frac{p-1}p-
  \sum_{\substack{2\le m\le j\\p\nmid m}}\frac{w_{\lfloor j/m\rfloor}}m\right).
```

The weights are nonnegative, the right side of (2) equals $`c_*`$, and for every $`x>0`$ and prime $`p`$,

```math
W(x)=\sum_m w(x/m)/m\le16/17,\qquad
W_p(x)=\sum_{p\nmid m} w(x/m)/m\le1-1/p. \tag{4}
```

Only $`p<17`$ require a separate check. The [oracle](../oracle.py) tests all $`0\le n=\lfloor14x\rfloor<512`$ exactly by grouping $`n/(j+1)<m\le n/j`$. For $`n\ge512`$ in each bin divide the count into its density $`\rho=1`$ or $`1-1/p`$ and discrepancy. Use the following common relative error bound.

10. **Step 10 [uses 9].** More explicitly, for $`W_p`$ the error from the origin at real $`b`$ is $`(\lfloor b\rfloor\bmod p)/p-\rho\{b\}`$, with range of length $`2\rho\le2`$. Using the error $`2\rho`$ on arbitrary intervals, summation by parts bounds the bin sum by

```math
\rho\big(\log(1+1/j)+2(j+1)/n\big).
```

For the unrestricted sum use error one. The oracle upper bounds each logarithm by $`\sum_{\ell=100j}^{100(j+1)-1}1/\ell`$ and verifies (4) with these tails.

11. **Step 11 [uses 6,9–10].** In (2) replace $`d`$ by $`x/m`$. At each $`x`$, take the finite measure

```math
\lambda_{P,x}=\sum_{m\ge1}\frac{w(x/m)}m\operatorname{Law}(\nu(m U)).
```

It has mass $`W(x)`$ and is absolutely continuous, since each fixed multiplication sends Haar to normalized Haar on an open subgroup. The units conditional on these valuations are still uniform, so the left integrand in $`dx`$ is $`\int G(x,\nu)\,d\lambda_{P,x}`$. For $`P\ge14C`$ and $`p>P`$ each marginal is $`W(x)`$ times the geometric law. For $`p\le P`$ its mass at $`e`$ is $`p^{-e} W_p(x/p^e)`$, at most the target by (4). Complete the marginals to an admissible coupling by adding $`1-W(x)`$ times the independent product of the normalized marginal deficits. Only finitely many factors differ from the geometric law. This measurable construction proves (3) by nonnegativity and (2).
