# High speeds and shared primes

[Statement and proof map](README.md)

We continue with the notation of [caps](caps.md) and [low](low.md), in particular the main profile $`F`$, kernel $`K`$ and ordered cost $`R`$ of (3) in gain55.md. Put

```math
P=1.0004,\qquad \kappa=P-0.57=0.4304.
```

Only the regular speeds $`Gu`$ enter our graph. Positions are $`x=u/N`$. The kernel arguments for two regular speeds are their positions divided by $`g=\gcd(u,u')`$.

## 1. Estimates for the main profile

In addition to (6), for $`0<v\le y`$ we use

```math
\begin{aligned}
  K(v,y)&\le0.57 &&\text{if } y\ge40
    \text{ or } (v\ge4/3,\ y\ge16),\\
  R(v,y)&\le0.23 &&\text{if } v\le4/3,\ y\ge4.
\end{aligned} \tag{H1}
```

The first follows from (36),(37) and the integral sums in Section 9 of gain55.md, calculated in [profiles.py](profiles.py). The constants for the main profile there give $`m_F<0.588`$, slope variation $`2.48592`$ and trapezoid error at most $`0.87148/(vy)`$ for $`K`$. For $`y\ge40`$ and $`v\le2.5`$ use (36),

```math
2K(v,y)\le1+(2.5m_F+1+2.48592)/40<1.14.
```

For $`y\ge40`$ and $`v>2.5`$ use $`vy>100`$. The average of the two integral bounds is less than $`0.561`$, and adding $`0.87148/100`$ suffices. For $`v\ge4/3`$ and $`y\ge16`$ split $`v/y`$ at $`1/4`$ and $`1/2`$. In these three ranges the integral bounds are $`0.525,0.539,0.561`$, respectively, and the products $`vy`$ are at least $`64/3,64,128`$. Adding the errors proves the first line.

For the second line use $`R\le(0.6v+1)/y`$ from (36) when $`y\ge8`$. If $`v\le1/3`$ and $`4\le y<8`$, positivity requires $`y<2j<y+3v`$ by (3), leaving at most one index $`j`$, and requiring $`y>5`$ for a contribution. Thus $`R\le1/5`$. The remaining rectangle is verified by [check_hh.cpp](check_hh.cpp).

The interval check also bounds the cost of pairs with $`g=1`$. Let $`r(x)`$ be zero for $`x\ge16`$. For $`4/3\le x<16`$ it is constant on each half-open interval of length $`1/12`$, with value given by [hh_table.txt](hh_table.txt). Use the maximum of the two corresponding $`1/24`$ rows in the first numerical column after the index, in millionths. Then uniformly for high $`u`$ at position $`x`$ we have

```math
\frac1N\sum_{\substack{u'\ \mathrm{high}\\(u,u')=1}}
(K(x,u'/N)-0.57)_+\ \le\ r(x)\psi(u)+o(1),
  \qquad \psi(u)=\varphi(u)/u. \tag{H2}
```


Here are the details of both interval calculations. On a rectangle
$`[a,A]\times[b,B]`$ in the two arguments $`v,y`$ of $`R`$ we can skip terms with $`2j\le b`$ or $`2j>3A+B`$. Otherwise the upper $`F`$ term in (3) is largest at $`(a,B)`$. The lower $`F`$ term is bounded below by its value at $`(A,B)`$, using that it vanishes if $`2j\le B`$. The linear term is bounded below by its value at $`(a,b)`$ since $`2j>b`$. Apply the positive part, sum the resulting bounds and divide by $`b`$. The program rounds outwards in millionths, using the nonnegative lower $`F`$ term whenever the linear bound is negative. It bisects the mixed rectangle down to mesh $`1/3072`$ unless a bound of $`0.23`$ is already attained.

For (H2) we need only the square $`[4/3,16]^2`$ by (H1). With the first argument fixed in a cell of width $`1/3072`$, apply the rectangle estimate in each orientation, averaging and clipping at $`0.627`$ by (6). Bisect in the second argument to the same mesh, discarding any interval on which the bound is already at most $`0.57`$. The program sums the excess above $`0.57`$ times the cell widths for each first-argument cell, then takes the maximum in the indicated bins. These are upper sums also for the discrete problem after multiplying by $`\psi(u)`$ and adding $`o(1)`$. Indeed each interval of length $`t`$ in position contains $`Nt\psi(u)+O(\tau(u))`$ integers coprime to $`u`$, by inclusion-exclusion. The number of intervals is bounded absolutely and $`\tau(u)\le2\sqrt{u}=o(N)`$ here. This proves (H2).

## 2. Very fast rows and prime costs

Fix a rectangle $`J_0\le J\le J_1`$, $`\ell_0\le\ell\le\ell_1`$ from [boxes.txt](boxes.txt). For high position $`x`$ set

```math
\begin{aligned}
  B_\infty(x)=\kappa^{-1}\max\Bigg\{
    0,\ 0.3\ell_0-\frac{1.8\ell_0+0.8}{x},\
    \max_{\substack{k\in\{3,5,7,10,14,19,25\}\\4k\le x}}
    \left[\left(0.55-\frac1{2k}\right)\ell_0
    -\frac{0.8\ell_0+\tfrac43\big(k+1-
    \tfrac{x(k(k+1)/2+1)}{k(x+4)}\big)}{x}\right]\Bigg\}.
\end{aligned}
```

Ignore an empty maximum. Each available term increases with $`x`$ or is constant. Each positive term is nondecreasing if $`\ell_0`$ is increased.

For every column $`r_0`$ in (L2) for the main profile, the mixed row at $`x=u/N`$ saves at least $`\kappa B_\infty(x)`$ compared with the sum of $`r_0+(R-r_0)_+`$ over low partners, normalized by $`N`$. The first nontrivial term follows from (23). For the term indexed by $`k`$ put $`g=\gcd(u,w)`$ for a low partner $`w`$. We have $`R\le(0.8+g)/x`$ by (36). Charge $`0.8/x+1/(2k)`$ to each partner. Excess requires $`g>x/(2k)`$ and, by (3),

```math
0<2jg-x<3w/N\le4.
```

Hence $`j\le k`$, because $`j<k(1+4/x)\le k+1`$. At $`j=1`$ there are at most two integers $`g`$, and for each other $`j`$ at most one. Each $`g`$ covers mass at most $`4/(3g)`$ of partners. The excess for it is at most

```math
\frac4{3x}\left(1-\frac{x}{2kg}\right)
  \le \frac4{3x}\left(1-\frac{jx}{k(x+4)}\right).
```

Summing and comparing with $`r_0\ell\ge0.55\ell`$ proves the claim.

Choose parameters $`\lambda\in[0,0.7],T>0,d_0>1`$, integers $`64\le Y\le1024`$, and $`41\le P_s\le300`$. Use

```math
x_0=2Y,\quad L(x)=\log_+(x/x_0),\quad
\gamma=\frac{d_0}{\lambda+B_\infty(x_0)},\qquad b'_0=T-\gamma\log Y.
```

We require a positive denominator and

```math
\begin{aligned}
  b'_0&\ge0,\qquad \gamma\alpha_p<1\quad\text{for every prime},\\
  0.518\left(1+\frac\gamma T\log\frac4{2}\right)&\le1,\qquad
    \frac{0.107}{\kappa}\left(1+\frac\gamma T\log\frac{128}{2}\right)
    \le\frac12.
\end{aligned} \tag{H3}
```


Modify the costs after (30) in gain55.md as follows. Use $`G_{pj}=\max(T,b'_0+\gamma j\log p)`$ for $`j\ge1`$. For $`p\le P_s`$ put $`t=p^j`$ and

```math
\begin{aligned}
  A_{pj}&=\max(T/3,\gamma\log t+b'_0/2),\\
  D_{pj}&=\max(A_{pj},0.249(T+\gamma\log_+(64t/Y))),\\
  M_{pj}&=\max(D_{pj},0.518(T+\gamma\log_+(4t/x_0))),\\
  F_{pj}(x)&=
  \begin{cases}
    G_{pj} & x\le2t,\\
    M_{pj} & 2t<x\le4t,\\
    \max(D_{pj},\min(T/2,T-b'_0/2-\gamma\log(x/(2t)))) & 4t<x.
  \end{cases}
\end{aligned}
```

These satisfy $`A_{pj}\le D_{pj}\le M_{pj}\le G_{pj}`$. For the last inequality use (H3) and $`\gamma\log 64\le T`$. At $`x=4t`$ the extra term on the last branch is at most $`T/2<M_{pj}`$.

For $`p>P_s`$ let $`d_p^*=\max(1,\lfloor\log Y/\log p\rfloor)`$ and take

```math
\Gamma_{p1}=G_{p1},\qquad
\Gamma_{pj}=\begin{cases}
  0&2\le j\le d_p^*,\\
  \gamma\log p&j>d_p^*,
\end{cases}\qquad
F_{pj}(x)=\sum_{i=1}^j\Gamma_{pi}\ge G_{pj}.
```

Use $`F_{p0}=0`$ for all $`p`$. The costs $`F_{pj}`$ are nonincreasing in $`x`$ and nondecreasing in $`j`$.

We use the height bound $`u\le NW_N`$ from the [reduction](README.md), where $`W_N=\sqrt{\log N}`$. For the rest of this chapter prime sums are restricted to $`p\le D_N=\lceil2W_N\rceil`$ and valuations are truncated at the highest exponent $`j`$ with $`p^j\le D_N`$. Write $`\nu_p(u)`$ for that truncated valuation. All primes and powers up to $`P_s`$ are eventually included.

## 3. Mixed partners sharing small primes

Set $`\rho=4/(3(P_s+1))`$. Use $`B(x)=B_\infty(x)`$ for $`x>x_0`$. For $`x\le x_0`$ take

```math
B(x)=\max\left(
  B_\infty(x),\
0.345\ell_0\mathbf1_{2\le x<2P_s-2},\
0.74(\ell_0-1.5\rho)\mathbf1_{x\ge4}\right).
```

At a high integer $`u`$, $`x=u/N`$, put

```math
\begin{aligned}
  e_p&=\frac1N\sum_{\substack{w\ \mathrm{low}\\p\mid w}}(1-\tau Nc_{Gw}),\\
  E_u&=\mathbf1_{x\le x_0}\min\left(
    B(x),\sum_{p\le P_s}e_p F_{p,\nu_p(u)}(x)/T\right),
  &\Pi_u&=B(x)-E_u.
\end{aligned}
```


For each main column of (L2) we claim

```math
N^{-2}\sum_{\mathrm{high,low}}R
  \le r_0h\ell+e-\frac{\kappa}{N}\sum_{u\ \mathrm{high}}\Pi_u
  +0.74\kappa h C_L. \tag{H4}
```

Compare each row to $`r_0+(R-r_0)_+`$ as above. If $`B=B_\infty`$, Section 2 suffices. For the other two terms we may assume $`E_u<B(x)`$, since otherwise $`\Pi_u=0`$. Write $`g=(u,w)`$ and $`y=x/g`$.

For $`2\le x<2P_s-2`$ aim for a saving $`0.345\kappa<0.15`$ per partner. Failure requires $`R>0.40`$ and hence $`y<2`$ by (6). Then $`g\ge2`$, and $`2g<x+4`$ by positivity. Thus $`g\le P_s`$. The sum of the costs over primes dividing $`g`$ is at least $`T`$. The case $`g=p^j`$ follows from the first branch. For two or more prime divisors use the argument for $`x\le2g`$ in Section 5 below.

For $`x\ge4`$ aim for $`0.74\kappa=0.318496<0.32`$ per partner. Failure requires $`R>0.23`$, so $`y<4`$ by (H1), and $`g\ge2`$. For $`g\le P_s`$, if $`y\ge2`$ the loss is at most $`0.318496-0.15<\kappa/2`$, since $`R\le0.4`$ by (6). If $`g=p^j`$, the price is at least $`0.518T`$ because $`x<4g`$. Otherwise the sum of the prices is at least $`2T/3`$. When $`y<2`$ the preceding argument supplies at least $`T`$.

For $`g>P_s`$ we have $`g\ge42`$, and $`0<2jg-x<4`$ with $`x/g<4`$ requires $`j=1`$ or $`2`$. For each such $`g`$ there is only one contributing index and the mass is at most $`4/(3g)\le\rho`$. For $`j=1`$ there are at most two choices of $`g`$. Charge the full loss $`0.318496`$ at the smaller (or only) one. At the larger one $`2g-x\ge2`$, so as in (23) we have $`R\le0.59/(2-4/g)<0.312`$. For $`j=2`$ there is at most one $`g`$, with $`R\le1/(4-4/g)<0.257`$. At these last two choices the losses are at most $`0.312-0.231504`$ and $`0.257-0.231504`$, respectively, since $`r_0\ge0.55`$. Thus all losses at $`g>P_s`$ together cost at most $`1.5\rho\cdot0.74\kappa`$.

For either saving the losses at $`g\le P_s`$ are covered on the fraction $`1-\tau Nc_{Gw}`$ of each partner by $`E_u`$ in units of $`\kappa`$. On the rest the cost is at most $`0.74\tau C_L\le0.74 C_L`$ in the same units, counting each discarded weight once. Therefore the row saves at least $`\kappa(\Pi_u-0.74C_L)`$. Summing and applying (L2) proves (H4).

## 4. Selection

Use the [ratio discount](ratios.md) with the positions of the two high integers and put

```math
f_0=(K-0.57)/\kappa,\qquad
f=(K-0.57+\Delta_*)_+/\kappa.
```

By (R1), $`f_0\le1`$ and $`0\le f\le1`$, the latter with zero diagonal. Write $`y_*=\max(u,u')/(Ng)`$. By (6) and (R1), using $`\Delta_*\le0.05`$,

```math
f>0\implies 0.74<y_*<128,\qquad
f\le\begin{cases}
  0.222/\kappa& 2\le y_*<4,\\
  0.107/\kappa& y_*\ge4.
\end{cases}
```

Both upper bounds apply when $`y_*\ge4`$.

Repeat the proof of (26) in gain55.md. For clarity let

```math
\begin{aligned}
  A_*&=\max_{r_0,e}\big((P-r_0)h\ell-e\big),\\
  \mathcal D&=h(0.070428+0.4746z)+C_0+\Delta-A_*,\\
  m&=\min(1,h-\tau C_0-0.0146 s_0).
\end{aligned}
```

Here $`s_0=\min(1,z^2/b^2)`$ with $`b=.084171`$, the maximum ranges over the main columns, and $`\tau\in[0.5,1]`$ was chosen in [caps](caps.md). The first test in (4) on high rows has charge at most $`C_0-C_L`$. Use $`0.57h^2+\kappa N^{-2}\sum f_0`$ for the internal sum, $`1.475hz`$ for exceptional partners, and (H4) across the cutoff. Since $`P\mu-1=0.070428`$ and $`0.74\kappa\mu<1`$, this gives

```math
N^{-2}\sum f_0-N^{-1}\sum \Pi_u\ge h^2-\mathcal D/\kappa+\nu C_L-o(1).
```

Here $`\nu=(1-0.74\kappa\mu)/\kappa>1`$. Begin with weights $`1-\tau Nc_{Gu}`$ on the high integers. They have total mass at least $`h-\tau C_0`$. As explained in [the prime calculation](caps.md), remove at most $`0.0146 s_0`$ mass of high weight so that, after clipping the four low weights $`e_p`$ at their caps where necessary, the combined prime constraints hold. Such clipping changes no $`\Pi_u`$ on vertices of positive remaining weight. Scale down further to weights $`w_u`$ of mass exactly $`m>0`$. For a subset $`S`$ write

```math
s_S=N^{-1}\sum_{u\in S}w_u,\quad
\mathcal H_S=N^{-2}\sum_{u,u'\in S}w_uw_{u'} f(u,u'),\quad
\mathcal B_S=N^{-1}\sum_{u\in S}w_u\Pi_u.
```

Write $`\Xi_{\mathrm{raw}}`$ for the **unweighted** sum over all high pairs of $`\Delta_*/\kappa`$ from [Section 2 of the ratio calculation](ratios.md#2-averaging-over-reference-positions). First replace $`f_0`$ with $`f\ge f_0+\Delta_*/\kappa`$ in the unweighted pair sum. Since $`f\le1`$, inserting the weights afterwards loses at most $`h^2-m^2`$. Inserting them in the subtracted row sum can only help since $`\Pi_u\ge0`$. Hence

```math
\mathcal H_{\mathrm{all}}-\mathcal B_{\mathrm{all}}
  \ge m^2-\mathcal D/\kappa+\Xi_{\mathrm{raw}}+\nu C_L-o(1).
```

With $`q_{pj}=N^{-1}\sum_{u\in S,\ \nu_p(u)\ge j}w_u`$ and $`q_p=q_{p1}`$ we also have $`q_p+e_p\le\alpha_p`$ by the prime caps, since all counted weights come from multiples of the next prime power beyond $`G`$.

Choose $`S`$ maximizing $`\mathcal H_S-\mathcal B_S-\lambda s_S`$ and set $`s=s_S`$. With $`b_0>0`$ any lower bound up to $`o(1)`$ on $`m^2-\lambda m-\mathcal D/\kappa`$, we have

```math
\mathcal H_S-\mathcal B_S-\lambda s\ge m^2-\lambda m-\mathcal D/\kappa+\Xi_{\mathrm{raw}}+\nu C_L-o(1),\qquad
s^2-\lambda s\ge b_0-o(1),\qquad s\le m. \tag{H5}
```

For $`t\ge0`$ remove the vertices with $`L_u=L(u/N)>t`$. Each removed vertex has $`\Pi_u\ge B_\infty(x_0)`$ since $`u/N>x_0`$. By maximality, integrating the loss of edge weight in $`t`$ and multiplying by $`\gamma`$ yields

```math
\frac{d_0}N\sum_{u\in S}w_u L_u
  \le\frac{\gamma}{N^2}\sum_{u,u'\in S}w_uw_{u'} f(u,u')\max(L_u,L_{u'}).
\tag{H6}
```


## 5. Paying for edges

If $`g=\gcd(u,u')\ge2`$, then

```math
f(u,u')\big(T+\gamma\max(L_u,L_{u'})\big)
  \le\sum_p\min\left(F_{p,\nu_p(u)}(u/N),F_{p,\nu_p(u')}(u'/N)\right).
\tag{H7}
```

For $`f>0`$ we have $`g<1.5W_N<D_N`$, so all powers in $`g`$ are available. Write $`x=\max(u,u')/N`$ and $`G_*=\max(T,b'_0+\gamma\log g)`$. When $`x\le2g`$ the left side is at most $`G_*`$. For $`2g<x<4g`$ it is at most $`0.518(G_*+\gamma\log(4/2))\le G_*`$ by (H3). When $`4g\le x<128g`$ the bound is

```math
(0.107/\kappa)(G_*+\gamma\log(128/2))\le G_*/2.
```

If $`g=p^j`$, both endpoints contribute at least $`F_{pj}(x)`$. For $`p\le P_s`$ use the three respective branches. On the last branch the estimate $`0.107/\kappa<0.249`$ permits using $`D_{pj}`$.

If $`g=t_1\cdots t_a`$ is the product of $`a\ge2`$ prime powers with distinct bases, the sum of the corresponding minimum prices is at least $`aT/3`$ and at least $`\gamma\log g+b'_0`$. These suffice when $`g\ge Y`$ or $`a\ge3`$. When $`g<Y`$ and $`2g<x<128g`$ they suffice again, since $`0.518(T+\gamma\log 2)<2T/3`$ by $`Y\ge64`$. It remains to cover $`a=2`$ and $`x\le2g`$. If one price, say for $`t_1`$, is below $`T/2`$, it is on the last branch of a small prime and at least $`T-b'_0/2-\gamma\log(x/(2t_1))`$. The other price is at least $`\gamma\log t_2+b'_0/2`$, giving a sum at least $`T`$. This last argument also proves the claim used in Section 3 for $`g\le P_s`$, where all prime powers of $`g`$ occur in the truncated valuations.

There is an additional saving in (H7). Whenever $`p\le P_s`$ divides both integers and both positions are less than $`0.74p`$, we have $`y_*<0.74`$. The left side then vanishes. The summand at each such prime is at least $`T`$, since both positions are below $`2p`$. Thus we can subtract $`T`$ from **every** such summand at once. After summing with weights this gives, for each small prime, the correction

```math
-T q_{p,<}^2\le -2T\tau_p q_{p,<}+T\tau_p^2,\qquad
q_{p,<}=\frac1N\sum_{\substack{u\in S,\ p\mid u\\50u<37pN}}w_u,
```

where $`\tau_p\in[0,1]`$ is any chosen parameter.

For $`g=1`$ the left side vanishes unless both positions are below $`16`$ by (R2). Then $`L_u=L_{u'}=0`$ and $`\Delta_*=0`$. Thus after multiplication by $`w_u w_{u'}/N^2`$ and summation over these pairs, (H2) gives the bound

```math
\frac{T}{\kappa N}\sum_{u\in S}w_u r(u/N)
  \left(1-\sum_{p\mid u}\omega_p\right)+o(1).
```

Here $`\omega_2,\omega_3,\omega_5,\omega_7`$ are $`1/2,1/6,1/15,4/105`$, with all other $`\omega_p=0`$. Indeed expanding $`1-\prod_{p\mid u}(1-1/p)`$ by telescoping in increasing prime order gives a contribution of at least $`\omega_p`$ for each prime present.

For $`p\le P_s`$, $`a=\alpha_p`$, before the additional correction, the weighted contribution on the right of (H7) plus the corresponding upper bound for the $`E_u`$ part of $`T\mathcal B_S`$ with reversed sign is at most

```math
\begin{aligned}
  (q_p+e_p)\frac1N\sum_{\substack{u\in S\\p\mid u}}
    w_u F_{p,\nu_p(u)}(u/N)
  &\le a A_{p1} q_p
    +\frac aN\sum_{\substack{u\in S\\p\mid u}}
    w_u(F_{p,\nu_p(u)}(u/N)-A_{p1}).
\end{aligned}
```

In fact we simply use the cost at the first endpoint for each ordered pair and sum the defining upper bound on $`E_u`$. For any **real** $`\theta_p`$,

```math
a A_{p1} q_p-\theta_p q_p+T\tau_p^2
  \le R_p^*:=\max(0,A_{p1}a^2-\theta_p a)+T\tau_p^2.
```

For $`p>P_s`$ use the bound $`\sum_{j\ge1}\Gamma_{pj}q_{pj}^2`$ from (H7), retaining its first term and using $`q_{pj}^2\le\alpha_p q_{pj}`$ for $`j\ge2`$.

Set $`\widetilde H_{p0}=0`$. For $`j\ge1`$ put

```math
\widetilde H_{pj}(x)=
\begin{cases}
  \theta_p+\alpha_p(F_{pj}(x)-A_{p1})-Tr(x)\omega_p/\kappa-2T\tau_p\mathbf1_{50x<37p} &p\le P_s,\\
  \theta_p+\alpha_p\sum_{i=2}^j\Gamma_{pi}&p>P_s.
\end{cases}
```

Use $`W(x)=\exp(-d_0L(x)-T B(x)+Tr(x)/\kappa)`$. Combining the preceding estimates with (H6) yields

```math
\begin{aligned}
  T(\mathcal H_S-\mathcal B_S)
  &\le \frac1N\sum_{u\in S}w_u
    \left(\log W(u/N)+\sum_p\widetilde H_{p,\nu_p(u)}(u/N)\right)\\
  &\quad+\sum_{p\le P_s}R_p^*
    +\sum_{P_s<p\le D_N}(G_{p1}q_p^2-\theta_p q_p)+o(1).
\end{aligned} \tag{H8}
```


For the [final calculation](entropy.md) use (H8) with the [weighted median refinement](median.md) at $`p=2,3`$ whenever $`\ell_1\le0.16`$. This only changes $`\widetilde H_{pj}(x)`$ for positive $`j`$ by the subtraction in (M). The final calculation uses the height bound again to average the right side exactly over the residue classes with these truncated valuations.

## 6. Low partners already divisible by small primes

We retain the charge $`C_L`$, together with a deduction in (H8). Put $`\nu=(1-0.74\kappa\mu)/\kappa>1`$. For $`p\in\{2,3,5,7\}`$ write $`\widehat e_p`$ for the original $`e_p`$ before clipping. Let

```math
c_p=\min\left(1,\ \frac{\alpha_p}{\alpha_p+w_p}
  \left(\frac{\alpha_p}{3}-\frac{\theta_p}T\right)_+\right),
```

where $`w_p`$ is the widening coefficient from [the prime comparison](caps.md). By (P1), $`\widehat e_p\le\alpha_p+w_p`$. Indeed these low partners are a subset of the speeds used in (P1) and their weights are the corresponding $`1-\tau Nc_v`$. Since $`q_p+e_p\le\alpha_p`$ and $`e_p=\min(\widehat e_p,\alpha_p)`$,

```math
\alpha_p-q_p\ge\frac{\alpha_p\widehat e_p}{\alpha_p+w_p}.
```

Recall $`A_{p1}\ge T/3`$. Thus in bounding $`(\alpha_p A_{p1}-\theta_p)q_p`$ by $`\max(0,\alpha_p^2 A_{p1}-\alpha_p\theta_p)`$ we can subtract $`T c_p\widehat e_p`$. This applies with or without the [median correction](median.md).

Order the four primes so that $`c_{p_1}\ge\cdots\ge c_{p_4}`$ and set $`c_{p_5}=0`$. The unweighted count of integers up to $`4N/3`$ coprime to $`p_1\cdots p_i`$, divided by $`N`$, is $`\rho_i+o(1)`$ with

```math
\rho_i=\frac43\prod_{j=1}^i(1-1/p_j).
```

The total low weight is $`\ell-\tau C_L\ge\ell-C_L`$. Therefore $`\sum_{j\le i}\widehat e_{p_j}\ge(\ell_0-C_L-\rho_i)_+-o(1)`$. Consequently our combined improvement in units of $`T`$ is at least

```math
\begin{aligned}
  \nu C_L+\sum_{i=1}^4 c_{p_i}\widehat e_{p_i}
  &\ge \sum_{i=1}^4(c_{p_i}-c_{p_{i+1}})
    (\ell_0-\rho_i)_+-o(1)\\
  &=:\mathcal P-o(1).
\end{aligned} \tag{H9}
```

Here replacing $`C_L`$ by zero in the positive parts costs at most $`c_{p_1}C_L\le C_L`$. The set $`S`$ maximizing the score need not change for this improvement.
