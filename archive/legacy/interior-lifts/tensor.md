# The tensor estimate at intermediate steps

## 1. Proposition

Use $`N,H,D,V,\delta`$ and the loss convention $`\lesssim`$ from [the inverse theorem](inverse.md#1-inverse-theorem). Use three lists of positive integers with $`\lesssim N`$ distinct labels each, of the forms

```math
\begin{gathered}
v_1=z\lesssim NH,\qquad v_2=b u,\qquad v_3=c v,\qquad
b,c\asymp_* H,\quad u,v\asymp_* N,\\
(b,c)\lesssim1,\qquad (z,bc)\lesssim1.
\end{gathered} \tag{1}
```

The pair $`b,c`$ is fixed on the lists. For a fixed $`\epsilon>0`$ suppose

```math
\#\{z\in a[1,N^{1+\epsilon}]\}\le N^{1-\epsilon}
  \qquad (a\in\mathbb N). \tag{2}
```

Give the labels complex weights $`|f_i(v_i)|\lesssim1`$ such that every triple on their support is primitive. Use primes $`\pi\in[D,2D]`$ coprime to $`bc`$ with arbitrary weights $`|a_\pi|\lesssim1`$. For each $`i`$ take a smooth function $`\psi_i`$ supported in $`[-S,S]`$ with $`S\lesssim1`$ and with derivative bounds $`\lesssim1`$ at each fixed order.

**Proposition.** With $`\mathbf y=\mathbf v/(NH)`$, there exists $`\gamma>0`$ such that

```math
\begin{aligned}
  &\frac1{N^2H}\sum_{\mathbf v,\mathbf m:\,\mathbf m\cdot\mathbf v=0,\ m_1m_2m_3\ne0}
    \left(\sum_{\pi\mid m_1}a_\pi\right)
    \prod_i f_i(v_i)\psi_i(m_i/H)\\
  &\quad=\left(\sum_\pi\frac{a_\pi}{\pi}\right)
    \frac1{N^3}\sum_{\mathbf v}\frac{\prod_i f_i(v_i)}{|\mathbf y|}
    \int_{\mathbf y^\perp}\prod_i\psi_i(t_i)\,d\mathcal H^2(\mathbf t)
    +O(D^{-\gamma}).
\end{aligned} \tag{3}
```

The vectors $`\mathbf m`$ are integral and the planes use Euclidean area. The saving is uniform in the sense of subsequence contradiction for fixed $`\epsilon,\delta`$.

As in the [linear-scale proof](../rectangle-transfer/tensor.md#1-hypotheses), suppose the discrepancy is $`\gtrsim1`$ along a sequence, and choose $`T=D^{o(1)}`$ tending to infinity so rapidly that all initial $`D^{o(1)}`$ losses, including this reciprocal discrepancy, are $`T^{o(1)}`$. Put $`e(t)=\exp(2\pi i t)`$ and

```math
G_1(\theta)=\frac1N\sum_{z,\pi} f_1(z)a_\pi
\sum_{n\in\mathbb Z\setminus\{0\}}\psi_1(\pi n/H)e(\pi n z\theta).
```

Define $`G_2,G_3`$ similarly using $`v_i,f_i,\psi_i`$ and replacing the prime by the single value $`1`$ of weight one. Thus the first term of (3) equals $`V\int G_1G_2G_3`$. Parseval and the divisor bound on nonzero frequencies give

```math
\int |G_i|^2\le T^{o(1)}/V,\qquad
|G_i|\le H T^{o(1)}
```

since each has at most $`NH T^{o(1)}`$ summands.

## 2. Scalar arcs

Set $`g=(b,c),B=b/g,C=c/g,L=gBC`$. Condition on $`x=L\theta\bmod1`$, writing $`\theta=(x+j)/L`$. Then $`\beta_2=b\theta,\beta_3=c\theta`$ are conditionally independent, given by $`(x+j)/q_0`$ with $`q_0=C,B`$ respectively, and $`j`$ uniform modulo $`L`$.

Suppressing one of these two indices, the scalar expression is

```math
F(\beta)=\frac1N\sum_u f_u\sum_{m\ne0}\psi(m/H)e(mu\beta).
```

Use disjoint arcs at reduced fractions

```math
\|\beta-r/t\|\le W_t/(NH),\quad W_t=T\big(H(t,q_0)/t^2\big)^{1/8},
  \qquad t^2/(t,q_0)\le H/T^{10}. \tag{4}
```

Disjointness follows from $`t\le H/T^{10}`$ and $`W_t\le T(H/t)^{1/8}`$. On each arc keep in $`Z`$ the terms with $`t\mid u`$, including their $`m=0`$ terms. Set $`Z=0`$ elsewhere and $`U=F-Z`$. We have

```math
\begin{aligned}
  |Z|&\le T^{o(1)}(H/t)(1+NH\|\beta-r/t\|)^{-5}
  &&\text{on its arc},\\
  \int |Z|^2+\int|U|^2&\le T^{o(1)}/V,\qquad
    \sup_x\mathbb E_{j\bmod q_0}|U((x+j)/q_0)|^2
    \le T^{10+o(1)}.
\end{aligned} \tag{5}
```

For the first bound, Poisson summation costs

```math
(H/N)T^{o(1)}(1+H\|u\beta\|)^{-10}
```

per label including zero. On the arc for $`t\mid u`$ one has $`\|u\beta\|=u\|\beta-r/t\|`$, since $`u\asymp N`$ up to $`T^{o(1)}`$ and $`W_t/H`$ is small. Count the multiples and integrate, using at most $`t`$ numerators per denominator and $`\sum_{t\le H}1/t\le T^{o(1)}`$.

For the last assertion delete all $`m=0`$ terms at cost $`T^{o(1)}`$ pointwise after summing over labels. Apply the [lattice count for the scalar arcs](../rectangle-transfer/tensor.md#2-conditioning-and-the-scalar-arcs) with tolerances $`H\|u\beta\|\le R`$, $`1\le R\le H`$. In the spanning case there are $`O((NR/H)T^{o(1)})`$ labels by area, so the estimate per label gives $`T^{o(1)}`$ after summing dyadic $`R`$ using the decay.

In a collinear dyadic class the primitive line gives $`t\mid u`$,

```math
\|\beta-r/t\|\le R T^{o(1)}/(NH),\qquad
\text{amplitude}\le T^{o(1)} R^{-10}H/t.
```

Writing $`e_0=(t,q_0)`$, no such contribution remains unless $`H e_0/t^2\le T^{10}+R^8`$, by (4). For $`t\asymp J`$ and fixed $`e_0`$ the projected fractions $`q_0 r/t`$ must be within $`R T^{o(1)}/N`$ of $`x`$, since $`q_0=H T^{o(1)}`$. Their reduced denominators $`t/e_0`$ imply at most

```math
T^{o(1)}(1+R J^2/(N e_0^2))
```

choices by separation. Each gives at most $`e_0`$ original fractions and each admits $`T^{o(1)}`$ lifts. The resulting conditional mean square is at most

```math
T^{o(1)} R^{-20}
  \left(\frac{H e_0}{J^2}+\frac{R H}{N e_0}\right)
  \ll T^{o(1)}R^{-20}(T^{10}+R^8).
```

This proves (5) by the triangle inequality over the dyadic and divisor choices.

## 3. Residuals

Expand $`G_i=Z_i+U_i`$ for $`i=2,3`$. In any term with at least one $`U_i`$, let $`A_i(x)`$ be the square root of the conditional mean square of the selected factor. By (5),

```math
\int A_2 A_3\le T^{o(1)}/V,\qquad
\int A_2^2 A_3^2\le T^{10+o(1)}/V. \tag{6}
```

Discard $`n`$ in $`G_1`$ with $`(n,bc)>T^{100}`$. Per prime there are at most $`H T^{-100+o(1)}/D`$ such multipliers by the divisor bound, giving integrated square at most $`T^{-100+o(1)}/V`$ for the sum of the discarded terms. By conditional independence the integrated square of the other two factors together is given by (6), so this is negligible even with the outside factor $`V`$.

Now apply the [fourth trace bound](../rectangle-transfer/tensor.md#3-the-rectangle-estimate), splitting the sign of $`n`$ and $`g_1=(z,g)`$ and first averaging over the $`g`$ remaining lifts given $`x,j\bmod BC`$. Only $`g\mid\pi n z`$ survives, so the kernel $`\mathcal K_x`$ on the two uniform lift coordinates has frequencies, up to a common sign,

```math
w=\pi\frac{|n|}{g/g_1}\frac z{g_1}.
```

The coefficients have size at most $`T^{o(1)}/N`$ by the divisor bound. Writing $`W`$ for these positive frequencies, the cited bound is

```math
\int\|\mathcal K_x\|_{\mathrm{op}}^4\,dx
  \le \frac{T^{o(1)}}{N^4}
\#\{(w,l,m)\in\mathbb Z^3:w,w+B l,w+C m,w+B l+C m\in W\}.
```

Here the matrix uses normalized counting measures. The proof integrates $`x`$ after taking the trace, forcing the exact additive relation.

The [inverse theorem](inverse.md#1-inverse-theorem) applies at steps $`B,C`$. Indeed $`|n|/(g/g_1)\lesssim H/D`$, $`(w,BC)\lesssim1`$, and $`z/g_1`$ still satisfies (2). Thus the rectangle count is $`O(N^3H D^{-\gamma_0})`$ for some $`\gamma_0>0`$, or a subsequence with count $`\gtrsim N^3H`$ would contradict (2). It follows that

```math
\int\|\mathcal K_x\|_{\mathrm{op}}^4\,dx
  \le V^{-1} D^{-\gamma_0+o(1)}.
```

The absolute conditional average of the product is at most $`\|\mathcal K_x\|_{\mathrm{op}} A_2 A_3`$. Hölder and (6) give

```math
\|A_2 A_3\|_{4/3}
  \le \|A_2 A_3\|_1^{1/2}\|A_2 A_3\|_2^{1/2}
  \le T^{5/2+o(1)} V^{-3/4}.
```

This gives the required gain after multiplication by $`V`$ and summation over the $`T^{o(1)}`$ choices. Only

```math
V\int G_1 Z_2 Z_3 \tag{7}
```

remains, with the full original $`G_1`$.

## 4. The central terms

We detail the remaining scale changes in [the calculation of preimages](../rectangle-transfer/tensor.md#4-distinct-preimages). An arc in (4) at position $`i=2,3`$ projects to $`x`$ within

```math
\Delta_i=q_i W_{t_i}/(NH),\qquad q_2=C,\quad q_3=B,
```

of a fraction of reduced denominator $`s_i=t_i/(t_i,q_i)`$. Distinct actual preimages of the two central fractions give different projections, since an agreement would place them at least $`1/L`$ apart and $`\Delta_i=o(1)`$. For a fixed projected fraction and $`t_i`$, the conditional first absolute moment is at most

```math
T^{o(1)}\frac{H(t_i,q_i)}{t_i q_i}
  =T^{o(1)}\frac H{s_i q_i}
```

by (5) and the at most $`(t_i,q_i)`$ choices of original fraction.

There are $`O(s_2s_3(\Delta_2+\Delta_3))`$ distinct projected fraction pairs close enough, by counting nonzero cross differences, and each has intersection of length at most $`2\min_i\Delta_i`$. Conditional independence gives

```math
\int |Z_2 Z_3|\mathbf1_{\mathrm{different}}
  \le T^{o(1)}W_{t_2}W_{t_3}/N^2
```

for these denominators. As in the cited calculation, (4) gives

```math
\sum_t W_t\le T\sum_{e_0\mid q_0}
(H/e_0)^{1/8}\sum_{s\le\sqrt{H/e_0}/T^5}s^{-1/4}
  \le T^{-11/4+o(1)}\sqrt H.
```

By $`|G_1|\le H T^{o(1)}`$ this part of (7) costs at most $`V^{-1} T^{-11/2+o(1)}`$.

For [matching preimages](../rectangle-transfer/tensor.md#5-matching-preimages) set $`M=(v_2,v_3)`$, $`M_\pi=(\pi z,M)`$. The only eligible reduced fractions $`r/q`$ have $`q\mid M`$, subject to (4) with $`t_2=q/(q,b)`$ and $`t_3=q/(q,c)`$. Use

```math
s=NH^2(\theta-r/q),\qquad
|s|\le\min(H W_{t_2}/b,H W_{t_3}/c).
```

The endpoint lies between $`T^{1-o(1)}`$ and $`H^{1/4}`$. Here $`V\,d\theta=ds/H^3`$, so the three multiplier sums are each divided by $`H`$ before the global normalization $`N^{-3}`$. With $`J_i(s)=\int\psi_i(t)e(s y_i t)\,dt`$, the last two normalized sums are $`J_i(s)+O(N^{-10})`$ by Poisson summation and decay as $`T^{o(1)}(1+|s|)^{-5}`$. Arbitrarily high fixed derivative orders are available and $`H\ge N^\delta`$.

Summing over reduced numerators at a given denominator in the first normalized sum costs at most

```math
\frac{T^{o(1)}}H
\sum_{1\le |n|\le S H/\pi} (q,\pi z n)
  \le T^{o(1)} M_\pi/\pi
```

by the Ramanujan sum and divisor bounds. The same bound holds after integration with the other two factors and summation over $`q\mid M`$.
By primitivity $`M_\pi=1`$ except when both $`v_2,v_3`$ are divisible by $`\pi`$, when $`M_\pi=\pi`$. The exception costs $`D^{-1+o(1)}`$ overall since there are at most $`N T^{o(1)}/\pi`$ labels in each such position. Also discard $`M>D^{1/4}`$ on the rest, with a power saving in $`D`$ as in the cited calculation. Either $`M/(M,c)>D^{1/8}`$ restricts $`v`$ at fixed $`v_2`$, or a divisor of $`c`$ exceeding $`D^{1/8}`$ divides $`bu`$ and restricts $`u`$. Both deletions also work on the continuum side, whose plane integral divided by $`|\mathbf y|`$ equals $`\int\prod_i J_i(s)\,ds`$ and is $`T^{o(1)}`$.

Now all $`q\mid M`$ are eligible and we can restrict to $`|s|\le T^{1/2}`$ with tail cost $`O(T^{-3+o(1)}/\pi)`$ by decay. Summing the first normalized multiplier over all these reduced fractions yields

```math
\frac M H\sum_{n'\ne0}\psi_1(\pi M n'/H)
e(s y_1\pi M n'/H)
  =\frac{J_1(s)}{\pi}+O(H^{-1+o(1)}).
```

Indeed the numerator sum over all fractions is $`M\mathbf1_{M\mid n}`$ since $`M_\pi=1`$, and Poisson summation at length $`H/(\pi M)`$ gives the formula, including the cost of omitting zero. Thus after restoring the tails and summing the errors over the primes we get exactly the second term of (3) up to an error smaller than the supposed discrepancy. This proves the proposition.
