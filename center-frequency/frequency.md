# Low frequencies of counts at distinct rational centers

[Main results and proof index](README.md)

Let $`V`$ consist of at most $`N`$ distinct positive integers $`v\ge B>0`$, with
$`r=|V|/N`$. Fix a constant $`C>0`$ and let $`N>8C`$. Choose intervals
$`I_v\subset[-C/(Nv),C/(Nv)]`$ and weights $`0\le f_v(m)\le1`$ on $`m\bmod v`$ depending only on $`(m,v)`$. Suppose any given point of $`\mathbb T`$ occurs as a center $`m/v`$ with positive weight at most once. Write

```math
X(t)=\sum_{v\in V}\sum_{m\bmod v} f_v(m)\,1_{I_v}(t-m/v),
  \qquad \mu=\int X.
```

For each $`0<\beta<1`$ and real $`K\ge1`$,

```math
\sum_{0<|k|\le K}|\widehat X(k)|^2
  \ll_{\beta,C} r\,\min\left(1,\left(\frac K{NB}\right)^\beta\right).
\tag{1}
```

This has no upper height or reduced-ratio hypothesis. In particular the weights may select the largest symmetric arc at each center. Restricting this assignment to any sublist preserves the hypotheses.

For any finite union $`E`$ of arcs put $`J=\#\partial E`$, $`P=|E|`$ and $`Q=P(1-P)`$. Then

```math
\left|\int_E X-P\mu\right|
  \ll_{\beta,C}\sqrt r\min\left\{\sqrt Q,\,
Q^{(1-\beta)/2}\left(\frac J{NB}\right)^{\beta/2}\right\}.
\tag{2}
```

We develop the weighted GCD graph and off-center correlation methods of [Scale mass, §§1 and 3](../scale-mass/README.md). The key change is to charge the common primes to a convergent Euler product and allow the other primes a weight depending on $`\beta`$.

## 1. Prefix discrepancy for a pair

For $`v=g a,w=g b`$ with $`g=(v,w)`$ set $`L=gab`$, $`H=\max(a,b)`$. The difference $`n/w-m/v`$ equals $`D/L`$ for
$`D=an-bm\bmod L`$. At fixed $`D`$ there are $`g`$ solutions. From any one solution we obtain all of them by adding $`(ak,bk)`$ to $`(m,n)`$ with $`k\bmod g`$. This follows either by Bézout or by counting the kernel of the surjective difference map. Let $`P_D`$ be the probability law of $`((m,v),(n,w))`$ on these solutions, and $`P_*`$ the law from independently uniform $`m,n`$. For all real $`T>0`$,

```math
\left\|\sum_{1\le D\le T}P_D-TP_*\right\|_1
  \ll_\beta T^{1-\beta}W(ab),\qquad
W(h)=\prod_{p\mid h}(1+c_\beta p^{-(1-\beta)}).
\tag{3}
```

Here $`c_\beta`$ is a sufficiently large constant.

Indeed the laws factor by CRT. At $`p\mid L`$ the local law depends only on $`j=\min(v_p D,v_pL)`$ by simultaneous multiplication by units. Write it as $`P_p(j)`$ and put $`Q_p(0)=P_p(0)`$, $`Q_p(j)=P_p(j)-P_p(j-1)`$ for $`j>0`$. For positive $`j`$ the $`\ell^1`$ norm is at most 2. If $`p\nmid ab`$, each local numerator is uniform modulo the $`p`$-part of its speed by the solution parametrization. Thus the law assigns mass at least $`1-2/p`$ to the pair of zero valuations and $`\|Q_p(j)\|_1\le8/p`$.

For $`d\mid L`$ put $`Q(d)=\bigotimes_{p\mid L}Q_p(v_p d)`$. Telescoping gives $`P_D=\sum_{d\mid L,\,d\mid D}Q(d)`$ and hence
$`P_*=\sum_{d\mid L}Q(d)/d`$. The discrepancy in (3) is at most

```math
\sum_{d\mid L}\|Q(d)\|_1\min(1,T/d)
  \le T^{1-\beta}\prod_{p\mid L}
  \left(1+\sum_{j=1}^{v_pL}p^{-j(1-\beta)}\|Q_p(j)\|_1\right).
```

Factors with $`p\nmid ab`$ have product $`O_\beta(1)`$ by convergence of $`\sum_p p^{-(2-\beta)}`$, and all other factors are covered by $`W`$. The negative prefix has the same law by reflection. The argument uses positive distances only and avoids a separate discrepancy from the common center.

## 2. A weighted reduced-ratio bound

Take $`2<q<\min(3,2/\beta)`$ and $`q/(2q-2)<\theta<1`$. Put $`U(h)=W(h)^{2/\beta}`$. For a graph on $`A\subset[X,2X]`$, $`A'\subset[Y,2Y]`$ of positive integers with density $`\rho>0`$, if every edge satisfies $`ab/U(ab)\le Z`$ in the notation of §1, then

```math
\rho^q |A||A'|\ll_\beta Z.
\tag{4}
```

We include the details of the adjustment to the [Green–Walker argument](https://arxiv.org/pdf/2012.02078#page=3), as both the exponent and weight matter. We may remove all primes $`p\le P_0`$ from $`U`$ at bounded cost to $`Z`$, for sufficiently large fixed $`P_0=P_0(\beta)`$. Use this truncated $`U`$ until after (4), so $`U(p)\le p`$ for all primes. Write $`D(h)=h/U(h)`$. Among prime sets $`S`$ from the vertex support and restrictions to fixed valuations $`i_p,j_p`$ on the two sides at every $`p\in S`$, maximize

```math
M^{\#\{p\in S:p\le P_0\}} \sigma^q |A_0||A'_0| D(F)^\theta,
  \qquad F=\prod_{p\in S}p^{|i_p-j_p|}.
```

Here $`A_0,A'_0`$ are the restricted sets and $`\sigma`$ their density. The constant $`M`$ will be sufficiently large in terms of $`q,\theta`$. The empty set is allowed.

For each still unfixed prime let $`x_i,y_j`$ denote vertex proportions by valuation and $`m_{ij}`$ edge proportions. Further restricting to $`(i,j)`$ gives, with $`\nu=1-1/q>1/2`$,

```math
m_{ij}\le M^{-\mathbf1_{p\le P_0}/q}
\lambda^{|i-j|}(x_i y_j)^\nu,\qquad
\lambda=(U(p)/p)^{\theta/q}.
```

For each shift $`j-i`$ the sum of $`(x_i y_j)^\nu`$ is at most one by Cauchy. Thus all $`p\le P_0`$ are fixed by choice of $`M`$ since then $`\lambda\le2^{-\theta/q}<1`$. At any other prime $`\lambda\ll_\beta p^{-\theta/q}`$ is small. The diagonal sum $`\sum_i(x_i y_i)^\nu\ge1-O(\lambda)`$ forces both $`x,y`$ to have an atom of size $`1-O_q(\lambda)`$, by Cauchy and $`\sum_i x_i^{2\nu}\le(\max_i x_i)^{2\nu-1}`$. The atoms must be at the same index $`k`$, as otherwise the diagonal sum is $`o(1)`$ by separating out the largest atom of $`x`$.

Write $`e=2-x_k-y_k`$. The $`(k,k)`$ bound is at most $`(1-e/2)^{2\nu}\le1-e/2`$. Terms with exactly one index $`k`$ sum to $`O(\lambda e^\nu)`$ and terms with neither sum to $`O(e^{2\nu})`$ by the same shift bound applied to the tails. Absorbing the latter gives $`e\ll_q\lambda^q`$. For $`|i-k|+|j-k|\ge2`$ the total mass is then

```math
O_q(\lambda^2 e^\nu+e^{2\nu})
  = O_q(\lambda^{2q-2}).
```

Here $`q+1\ge2q-2`$. Our choice of $`\theta`$ permits summing over $`p>P_0`$ at a total cost below half the maximizing edges.

Using the central indices $`k=k_p`$ at all unfixed support primes and $`i_p,j_p`$ at the fixed ones gives respective base integers $`z,z'`$. Write $`v/z=r/s`$ and $`w/z'=t/u`$ in lowest terms. Every surviving edge has disjoint prime supports in the factors $`F,rs,tu`$ and satisfies

```math
D(F)D(rs)D(tu)\le Z.
```

The number of vertices $`v`$ with $`D(rs)\le R`$ is $`O_\beta(R)`$. Indeed $`rs\le R`$ gives $`r\le\sqrt{2XR/z}`$ and $`s\le\sqrt{Rz/X}`$. For $`2^jR<rs\le2^{j+1}R`$ with $`j\ge0`$, use the larger such box with $`U(r)U(s)>2^j`$. Its contribution is $`O_\beta(2^{-j}R)`$ by

```math
\sum_{n\le T} U(n)^2
  \le T\prod_p\left(1+\frac{U(p)^2-1}{p}\right)\ll_\beta T.
```

This follows by divisor expansion and $`U(p)^2-1=O_\beta(p^{-(1-\beta)})`$. The same count holds on the other side. Discarding vertices with either height less than a sufficiently small constant times $`\sigma`$ times the respective vertex count leaves an edge, so $`D(F)\sigma^2 |A_0||A'_0|\ll_\beta Z`$. By maximality, $`q>2`$ and $`D(F)\ge1`$ this proves (4), restoring the original $`U`$ by changing the constant.

Take $`V_i=V\cap[B_i,2B_i)`$ for $`B_i=2^i B`$, $`i\ge0`$. The fraction of pairs in any nonempty $`V_i\times V_j`$ with $`H/W(ab)^{1/\beta}\le R`$ is at most

```math
O_\beta\left(\min\left\{1,
  \left(\frac{2^{-|i-j|}R^2}{|V_i||V_j|}\right)^{1/q}\right\}\right),
```

since $`ab\le 2^{1-|i-j|}H^2`$. Integrating against $`\beta R^{-1-\beta}dR`$ and using $`\beta<2/q`$ proves

```math
\sum_{v\in V_i,w\in V_j}\frac{W(ab)}{H^\beta}
  \ll_\beta (|V_i||V_j|)^{1-\beta/2}2^{-\beta|i-j|/2}.
\tag{5}
```

## 3. Smoothing at the target resolution

First $`\int X^2\ll_C r`$. Equal centers cost at most $`\mu\ll_C r`$. On an ordered pair of speeds with unequal centers, the representative of the distance $`D/L`$ in $`(-1/2,1/2]`$ has $`0<|D|\le2CH/N`$ for any contributing pair. Each integer $`D`$ gives $`g`$ solutions, each of cost at most $`2C/(N\max(v,w))`$. This gives $`O_C(N^{-2})`$ per speed pair including $`v=w`$.

It remains to bound (1) when $`K\le c NB`$ with $`c`$ small depending on $`C`$. Convolve $`X`$ with the normalized box of length $`\Delta=1/(8K)`$ centered at zero, giving $`Y`$. The box multiplier is at least $`1/2`$ in absolute value for $`|k|\le K`$. Take $`c`$ small enough that $`C/(Nv)\le \Delta/4`$ for all $`v`$. The smoothed kernel $`Y_v`$ for one unweighted arc then has support in $`[-3\Delta/4,3\Delta/4]`$ and sup norm and total variation $`O(|I_v|/\Delta)`$. Its correlation with the analogous kernel of speed $`w`$,

```math
F(u)=\int_\mathbb R Y_v(t)Y_w(t-u)\,dt,
```

has support in $`[-2\Delta,2\Delta]`$, integral $`|I_v||I_w|`$, and sup norm and total variation $`O(|I_v||I_w|/\Delta)`$.

In the moment $`\int Y^2`$, equal centers contribute

```math
\ll_C\sum_{v\in V}v|I_v|^2/\Delta\ll_C r K/(NB).
```

For one ordered pair $`v,w`$, the contribution from unequal centers is
$`g\sum_{0<|D|\le2\Delta L}F(D/L)\,P_D(f_v\otimes f_w)`$, evaluating the weights on the gcd marks. Put $`\alpha_v=v^{-1}\sum_{m\bmod v} f_v(m)`$. Since $`P_*(f_v\otimes f_w)=\alpha_v\alpha_w`$, partial summation on each of the two real half-intervals using (3) gives

```math
\begin{aligned}
  &g\sum_{0<|D|\le2\Delta L}F(D/L)P_D(f_v\otimes f_w)\\
  &\qquad=vw\,|I_v||I_w|\alpha_v\alpha_w
    +O_\beta\left(\frac{g|I_v||I_w|}{\Delta}
    (\Delta L)^{1-\beta} W(ab)\right).
\end{aligned}
```

The comparison is with the continuous integral, since the prefix discrepancy was stated for every real endpoint. The main term uses $`gL=vw`$. The error is $`O_{\beta,C}(N^{-2}W(ab)(K/L)^\beta)`$, including when no positive integer distance contributes.

The main terms sum to $`\mu^2`$. Put $`x_i=|V_i|/N`$. As $`L=H\min(v,w)`$, applying (5) gives

```math
\operatorname{Var}(Y)
  \ll_{\beta,C}r\frac K{NB}
  +\left(\sum_{i\ge0} x_i^{1-\beta/2}
  \left(\frac K{N B_i}\right)^{\beta/2}\right)^2
  \ll_{\beta,C} r\frac K{NB}+r^{2-\beta}\left(\frac K{NB}\right)^\beta.
\tag{6}
```

Here $`2^{-|i-j|/2}\min(B_i,B_j)^{-1}=(B_i B_j)^{-1/2}`$. This proves (1) by Plancherel.

## 4. Testing an event

The Fourier energy of $`1_E`$ on $`T\le|k|<2T`$ is $`O(\min(Q,J/T))`$ by Plancherel, using the translation by $`1/(8T)`$ for the second bound. Indeed the symmetric difference is contained in $`J`$ translated intervals of this length. The total energy gives the first bound in (2). For the second, combine (1) with the shell estimate by Cauchy and sum over dyadic $`T`$. When $`Q>0`$ the sum is bounded by

```math
\ll_{\beta,C} \sqrt r\,(NB)^{-\beta/2}
\sum_{T=1,2,4,\ldots}T^{\beta/2}\min(\sqrt Q,\sqrt{J/T})
  \ll_{\beta,C} \sqrt r\,(NB)^{-\beta/2}
J^{\beta/2} Q^{(1-\beta)/2},
```

splitting at $`T=J/Q`$. For $`Q=0`$ the discrepancy is zero.
