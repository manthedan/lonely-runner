# Projecting a merged count onto multiples

[Main results and proof index](README.md)

Use the [frequency setting](frequency.md) and its $`W`$ and $`\beta`$. Take integers $`Q,D\ge1`$. Suppose

```math
D\mid b_v:=Q/(Q,v) \qquad (v\in V).
```

Then, under uniform time $`t`$ on the circle, for $`Y(y)=\mathbb E[X(t)\mid Qt=y]`$,

```math
\operatorname{Var}(Y)\ll_{\beta,C}
  \frac rD+\frac{r^{2-\beta}}{D^\beta}.
\tag{1}
```

In particular the sum of the nonconstant Fourier energies on $`Q\mathbb Z`$ is $`O_{\beta,C}(rD^{-\beta})`$. The actual size of $`Q`$, even relative to the speeds, plays no role. The statement permits very long projected intervals and repeated projected speeds.

## 1. Counting the lifts

Write $`a_v=v/(Q,v)`$. For real $`y`$ take $`t=(y+k)/Q`$ with $`k`$ uniform modulo $`Q`$. A real center $`m/v`$ gives

```math
y\in h/a_v + Q I_v,\qquad h=b_v m-a_v k.
```

For fixed $`h`$, the allowed $`k`$ form one class modulo $`b_v`$ since $`(a_v,b_v)=1`$. As $`k`$ ranges over that class, the numerator $`m`$ ranges uniformly over one class modulo $`a_v`$, namely $`b_v^{-1}h`$, within $`\mathbb Z/v\mathbb Z`$. Thus the weight of this projected center under the average is

```math
\gamma_v(h)=b_v^{-1}\!\!\!\!
\mathop{\mathbb E}_{m\bmod v:\,b_v m\equiv h\bmod a_v}
f_v(m).
```

This depends only on $`(h,a_v)`$ by lifting units from $`a_v`$ to $`v`$. We have

```math
Y(y)=\sum_{v\in V}\sum_{h\in\mathbb Z}
\gamma_v(h)\,1_{Q I_v}(y-h/a_v).
```

The expansion remains true even when $`Q I_v`$ is longer than one, since we count real lifted translates.

At a fixed real projected center $`z=c/q`$ in lowest terms, every such weight requires $`q\mid a_v`$ and $`q k\equiv-c\bmod b_v`$. In particular all require one and the same residue modulo $`D`$ since $`(q,b_v)=1`$. For a given $`k`$ all contributing original centers equal $`(z+k)/Q`$, where the total weight is at most one. Therefore

```math
\sum_{v:\,a_v z\in\mathbb Z}\gamma_v(a_vz)\le 1/D.
\tag{2}
```

In $`\int_0^1 Y^2`$, terms pairing a real center with itself total at most $`\mu/D`$ by applying (2) pointwise.

## 2. The other pairs

Fix speeds $`v,w`$ and write

```math
g'=(a_v,a_w),\quad A=a_v/g',\quad B=a_w/g',
  \quad L'=g' A B,\quad
\mathcal D=\max(B b_v,A b_w).
```

The ratio $`v/w`$ is $`A b_w/(B b_v)`$, with common divisor exactly $`(b_v,b_w)`$ by the three coprimality conditions. Consequently

```math
\mathcal D=(b_v,b_w)H(v,w),\qquad AB\mid vw/(v,w)^2.
\tag{3}
```

The larger of the two interval scales $`b_v/(Na_v), b_w/(Na_w)`$ is $`\mathcal D/(NL')`$, and their product times $`a_v a_w/(b_v b_w)`$ is $`1/N^2`$.

Unfold the integral by common integer translation of the two centers. The distance $`z'-z=j/L'`$ runs over all nonzero integers $`j`$ in units of $`1/L'`$ and each has $`g'`$ solutions modulo common translation. Their joint gcd law is exactly the one in [frequency §1](frequency.md#1-prefix-discrepancy-for-a-pair) for speeds $`a_v,a_w`$, including when the labels $`a_v,a_w`$ coincide. Test with weights $`b_v\gamma_v,b_w\gamma_w`$, of absolute value at most one. The overlap at displacement $`u`$ is the real-line correlation of the two interval indicators. It is supported on $`|u|\le 2C\mathcal D/(NL')`$ and has sup norm and variation at most a constant depending on $`C`$ times the smaller interval scale.

Partial summation with the two real prefix estimates (3) of frequency §1 thus gives the product of the two projected means plus error

```math
\begin{aligned}
  &\ll_{\beta,C}
    \frac{g'}{b_v b_w}\min\left(\frac{b_v}{Na_v},\frac{b_w}{Na_w}\right)
    \left(\frac{\mathcal D}{N}\right)^{1-\beta} W(AB)\\
  &\ll_{\beta,C}
    \frac1{N^2}\left(\frac{N}{D H(v,w)}\right)^\beta
    W\!\left(\frac{vw}{(v,w)^2}\right).
\end{aligned}
```

Indeed the product term uses $`g'L'=a_v a_w`$ and the integral of the correlation, and the error uses (3) and $`D\mid (b_v,b_w)`$. The real prefixes allow arbitrarily many translates without any endpoint loss.

Sum using [frequency §2, (5)](frequency.md#2-a-weighted-reduced-ratio-bound) on the original distinct speeds grouped by dyadic sizes. Writing $`x_i`$ for their counts divided by $`N`$, the remaining sum is bounded by a constant times

```math
D^{-\beta}\sum_{i,j} (x_i x_j)^{1-\beta/2} 2^{-\beta|i-j|/2}
  \ll_\beta D^{-\beta}\sum_i x_i^{2-\beta}
  \le D^{-\beta} r^{2-\beta},
```

by Cauchy at each shift. Together with (2) this proves (1).

## 3. Arithmetic cuts

Write $`P=p(V)`$ as in [the quantitative speed cutoff](quantitative-scales.md). Suppose $`M`$ is the sum of lengths in a merged count of all the hits from speeds not divisible by $`Q`$, obtained by choosing the widest arc at each center among those speeds. Suppose $`M\le1-\delta`$ and $`D\mid b_v`$ on those speeds. The miss event of the multiples of $`Q`$ depends only on $`Qt`$. If it has measure $`S`$, (1) gives

```math
S-P\le M S+O_\beta(\sqrt S\,D^{-\beta/2}),
  \qquad S\ll_{\beta,\delta}P+D^{-\beta}.
\tag{4}
```

This applies for instance when $`Q`$ is prime, with $`D=Q`$.

For a prime power $`Q=p^a`$, suppose at most $`(1-\delta)N/2`$ speeds fail divisibility by $`Q`$, with no restrictions on the defect sizes. For $`R\ge2`$ put $`Q(R)=p^{(a-\lfloor\log_p R\rfloor)_+}`$. Then

```math
p(V\cap Q(R)\mathbb Z)\ll_\delta P+
  \exp\big(-c_\delta\sqrt{\log R\log(2+\log R)}\big).
\tag{5}
```

Indeed put $`T=\log R`$, $`n=\lfloor\sqrt{T/\log T}\rfloor`$ for large $`T`$, and $`L=\lfloor T/(n\log p)\rfloor`$. For $`0\le j\le n+1`$ let $`E_j`$ be the miss event of the multiples of $`Q_j=p^{(a-jL)_+}`$, and $`P_j=|E_j|`$. If $`L=0`$, (4) gives (5) since $`\log p>T/n`$. For $`L\ge1`$ put $`m_j=2\#\{v:Q_{j+1}\mid v,\ Q_j\nmid v\}/N`$ counting labels of $`V`$. Then $`\sum m_j\le1-\delta`$. In the step $`j\to j+1`$ for $`j\ge1`$ all new speeds fail the earlier condition $`Q_{j-1}\mid v`$ by a factor divisible by $`p^L`$. If $`Q_j=1`$ no new speeds occur. Apply (1) against $`E_{j-1}`$, with weights elected within the new band. Apply it again against $`E_j`$ for the speeds not divisible by $`Q_{j+1}`$, with a separate election among these outsiders. Nonempty lists in this second application also have defects divisible by $`p^L`$ relative to $`Q_j`$. Thus with $`\beta=1/2`$,

```math
P_j-P_{j+1}\le m_j P_{j-1}+O(p^{-L/4}),
  \qquad
P_{j+1}-P\le(1-\delta)P_j+O(p^{-L/4}).
```

The two elections may differ, since these bands are ordered by divisibility rather than interval length. Now $`L\log p\ge T/(2n)`$, and [the same iteration](quantitative-scales.md#1-the-estimate) gives (5) since $`Q(R)\mid Q_n`$.

As with the speed cutoff, the condition for (5) may be relaxed to at most $`(1/2+\kappa)N`$ failures with absolute constants for sufficiently large $`N`$. Indeed for $`P`$ sufficiently small there is an absolute $`R_0`$ such that at most $`.49N`$ speeds fail divisibility by $`Q(R_0)`$. Otherwise choose a sequence with $`P\to0`$, $`N\to\infty`$ and $`R_0\to\infty`$ contradicting [Uniform turnover, Theorem A](../uniform-turnover/README.md#1-simultaneous-restrictions) using the single condition $`Q`$ and the largest factorial at most $`R_0`$, together with the uniform miss bound for $`.51N`$ labels. Apply (5) starting with $`Q(R_0)`$ and relaxation $`R/R_0`$, since the two prime-power relaxations discard at most $`\lfloor\log_p R\rfloor`$ powers. For $`P`$ away from zero or $`R\le R_0^2`$, enlarge the constant.
