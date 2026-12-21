# Pair geometry at arbitrary scales

[Main results and proof index](README.md)

We prove [Theorem 1](README.md#1-a-grid-witness). Use the notation there. The constants implicit in estimates may depend on $`C,K`$. We count ordered pairs of distinct centers with their two elected speeds, using the least speed in $`W`$ at each center. These elections retain the longest interval, so count $`A_q`$ exactly. Impose $`A_q\le B_0`$ for any fixed $`B_0\ge2`$. We show

```math
\lim_{q\to\infty}\limsup_N
q^2\mathbb E\left[(A_q)_2 1_{\{A_q\le B_0\}}1_{S_q}\right]=0,
  \qquad (a)_2=a(a-1). \tag{1}
```

Call the expectation multiplied by $`q^2`$ the cost. We may choose any witnessing grid hit for each pair and time. By reducing its center $`n/j`$, we may assume $`(j,n)=1`$.

## 1. Two pair marginals

At distinct centers two arbitrary labels have joint hit probability at most $`4K^2/(qN)^2`$ by [the interval overlap bound](../grid-pairs/README.md#removing-the-cap-for-probabilities). The probability of any common sparse and grid hit center is $`o_N(1)`$ at fixed $`q`$. In fact the proof of [the coincidence lemma](../progressions/coincidence.md#2-normalizing-a-coincidence) uses only rank one in its sparsity hypothesis when applied to a rank-one grid. It first restricts, at arbitrarily small cost, to rows and sparse speeds comparable to $`gN`$, using a single longest interval per center in each family. Then [the first range of that proof](../progressions/coincidence.md#3-splitting-by-denominator-size) uses sparsity in fixed rational dilates of the grid. Equivalently apply [the comparable-scale result](../grid-pairs/README.md#applying-the-divisor-estimate) after this restriction. Thus coincidences can be omitted in (1), using the cap and taking $`N\to\infty`$ first.

For the chosen grid index $`j`$ and either one sparse label $`v`$ in the pair, the cost of restrictions on $`(v,j)`$ is consequently bounded by

```math
\frac{4K^2 B_0}{N^2}\sum_{v\in W,\ j\le CN}1_{\{\text{restrictions}\}}. \tag{2}
```

Indeed there are at most $`B_0`$ choices of the partner. Omit $`j<\varepsilon N`$ at cost $`O_{B_0}(\varepsilon)`$.

We order the sparse pair $`v>w`$ and multiply upper bounds by two. Write

```math
r=(v,w),\qquad a=v/r,\quad b=w/r,\qquad h=\frac{a}{qN}.
```

The numerator pair $`(n_v,n_w)`$ has displacement

```math
d=a n_w-b n_v,\qquad 0<|d|\le 2K h.
```

For a fixed signed $`d`$ all solutions of the displacement equation differ by a multiple of $`(a,b)`$. Choose one solution $`M=(M_1,M_2)`$. The time lifts with that displacement are obtained from a single real interval of values $`u`$ satisfying

```math
|a u-M_1|,\ |b u-M_2|\le K/(qN)
```

by taking $`t=(u+m)/r`$ with $`m`$ uniform modulo $`r`$ and adding $`m(a,b)`$ to the numerators. The interval has length at most $`2K/(qNa)`$. Integrate in $`u`$ with this lift average, dropping all masks for an upper bound. In particular the second cost marginal, on pair and displacement, is dominated by

```math
\frac{2K}{N^2}\sum_{v>w}\frac1h
\sum_{0<|d|\le 2K h}1_{\{\text{restrictions}\}}. \tag{3}
```

These are two separate bounds. We will not assume independence of $`d`$ and $`j`$. Restrict to $`|d|\ge\varepsilon h`$ at cost $`O(\varepsilon)`$.

### When the grid is faster

If $`v<c gN`$ for a small fixed $`c>0`$, work on each lifted interval in the original time variable. It has length at most $`2K/(qNv)`$. Distinct primitive grid centers $`n/(gj)`$ in that range of time are separated by at least $`1/(C^2 g N^2)`$. Each hit interval for $`j\ge\varepsilon N`$ has length at most $`2K/(\varepsilon q g N^2)`$. Thus the intersection of the lifted interval with the union of these grid intervals has length at most

```math
O_\varepsilon\left((1+gN/(qv))\frac1{qgN^2}\right)
  \ll_\varepsilon (c+1/q)/(qNv).
```

Here we count possible centers also within one grid radius of either end. Summing over the $`r`$ lifts and displacements gives total cost $`O_\varepsilon(c+1/q)`$. We may henceforth assume $`v\ge c g N`$.

## 2. A restricted lattice window

Define

```math
U=\frac{r}{(r,g)},\qquad G=\frac{g}{(r,g)}.
```

Then $`(U,G)=1`$, $`G\le U q h/c`$. At $`t=(u+m)/r`$ the grid witness satisfies (1) of [Averaging common lifts](lifts.md) with $`\lambda=G u`$. Indeed $`gt=G(u+m)/U`$, and $`m`$ is uniform modulo $`U`$ before imposing the tests. Fix $`\kappa=1/100`$ and a large constant $`D`$. By the lemma there, using the lift bound of §1 at each $`u`$ before applying the cap and elections, we may require

```math
f=(U,j)\ge U^{1-\kappa}/D \tag{4}
```

at cost $`O(q^{-1/2}+D^{-1})`$. We used that the total mass of (3) is bounded.

Write $`R=U/f,\ l=j/f,\ z=Rn-G l m`$. Set

```math
k=z(a,b)-G l M,\qquad
\Delta(k)=\frac{b k_1-a k_2}{G}=l d.
```

Neither coordinate of $`k`$ vanishes, since such a zero would give a common center. Since $`R\le D U^\kappa`$, $`l\le C D N U^{-1+\kappa}`$ and $`|G l u-z|\le K R/(qN)`$, we have

```math
|k_i|\ll_{c,D} h U^\kappa,\qquad
|\Delta(k)|\ll_D Nh U^{-1+\kappa}. \tag{5}
```

For the full vector $`Y=f k`$ the bounds use $`U`$ in place of $`U^\kappa`$ and $`1`$ in place of $`U^{-1+\kappa}`$, independently of $`D`$.

The lattice

```math
\mathcal L=\{k\in\mathbb Z^2:G\mid b k_1-a k_2\}
```

can be written in coordinates $`(k_1,\Delta)`$ as the pairs of integers satisfying $`b k_1\equiv G\Delta\bmod a`$. Thus its covolume in these coordinates is $`a`$, and $`\Delta`$ takes every integer value because $`(a,b)=1`$. Use the rectangle (5) in these coordinates, dropping the bound on $`k_2`$. All lattice points in the rectangle have $`|k_2|\ll_{c,D} h U^\kappa`$ in any case, since $`b\le a`$ and $`G\le U q h/c`$.

Apply a reduced basis as in [the rectangle calculation](lifts.md#2-the-two-dimensional-part). In this basis our integer points have coordinates $`m',n'`$ with

```math
|m'|\le L_1,\quad |n'|\le L_2,\quad
L_1\ge L_2>0,\quad
L_1 L_2\asymp_{c,D}\frac{h}{q U^{1-2\kappa}},\qquad
\Delta=A m'+B'n',\quad(A,B')=1. \tag{6}
```

The product follows from the rectangle area divided by $`a=qNh`$. The basis can depend on the pair but does not involve $`d,j`$ or the lift. We first treat $`n'=0`$.

## 3. The distinguished line

The argument here adapts [the bound for one direction](../grid-pairs/outer.md#2-directions-and-random-divisors) to the two different side lengths in (5). Let $`Y_0`$ be the primitive generator of the line in $`\mathcal L`$, and write

```math
y=\det((a,b),Y_0)/G=-\Delta(Y_0),\qquad
M_0=U y,\qquad
T=\max\big(|Y_0|_\infty,|M_0|/N\big).
```

Only lines with $`y\ne0`$ and both entries of $`Y_0`$ nonzero can occur. The full vector $`Y=f k`$ would give a nonzero multiple $`\nu Y_0`$ with

```math
|\nu|T\ll_c U h\ll_{c,\varepsilon} U |d|. \tag{7}
```

The lifts impose an extra restriction. Choose $`M_*`$ with $`\det((a,b),M_*)=1`$ and take $`M=d M_*`$ in §1. Write $`Y_0=x(a,b)+G y M_*`$ with $`(x,y)=1`$, by primitivity in $`\mathcal L`$. The full vector is

```math
U n(a,b)-G j(dM_*+m(a,b)).
```

Therefore $`d\mid\nu y`$. Set $`e=(|d|,|y|),\ d'=d/e,\ y'=y/e`$. Write $`\nu=d' t'`$ so $`j=-y' t'`$. The remaining condition is

```math
U\mid t'(d'x-Gm y').
```

The smallest possible absolute value of $`\nu`$ under these divisibilities is

```math
|d'|U/(U,d'x-Gm y').
```

This necessary condition and (7) give $`T\ll_{c,\varepsilon} e(U,d'x-Gm y')`$.

For $`s\mid U`$ the divisibility $`s\mid d'x-Gm y'`$ is impossible if $`(s,y')>1`$, and otherwise has probability $`1/s`$ in $`m`$. Indeed $`(d'x,y')=1`$ and $`(G,U)=1`$. Thus the mean square root of the latter gcd is at most $`\sigma(U)`$ for

```math
\sigma(z)=\sum_{s\mid |z|}s^{-1/2}\qquad (z\ne0).
```

Under the displacement bound (3) the weighted sum of $`\sqrt e`$ at the pair is at most $`O_K(\sigma(y))`$, by counting multiples of each divisor of $`y`$. Hence by Markov the cost from this line, in units of $`1/N^2`$ per pair, is at most

```math
O_{c,\varepsilon}\big(T^{-1/2}\sigma(M_0)^2\big). \tag{8}
```

In any case the cost per pair is bounded in these units.

To sum, use

```math
v(Y_0)_2-w(Y_0)_1=g M_0.
```

For $`T\in[L,2L)`$ there are $`O(L^2)`$ coefficient pairs $`Y_0`$ and $`0<|M_0|<2NL`$. For each such choice fixing $`v`$ determines $`w`$. As in [Pair geometry (4)](../grid-pairs/outer.md#2-directions-and-random-divisors), the average of every fixed power $`\sigma^k`$ on an initial interval is bounded, by expanding over divisors with joint divisibility charged the reciprocal of their least common multiple. The resulting Euler product is bounded by

```math
\prod_p\left(1+\sum_{i\ge1}(i+1)^k p^{-3i/2}\right)<\infty.
```

Consequently the proportion of pairs with $`T\in[L,2L)`$ and $`\sigma(M_0)>L^{1/8}`$ is $`O_k(L^{3-k/8})`$ relative to $`N^2`$. Use $`k=40`$ and sum over dyadic $`L`$ above a large cutoff. The other pairs in this tail have small cost by (8). For bounded $`T`$, at each fixed $`v,Y_0`$ the allowed $`w`$ lie in an arithmetic progression of $`O_T(N)`$ terms, since the integer solutions require one residue for $`M_0`$ modulo $`|(Y_0)_1|/(g,(Y_0)_1)`$. Hypothesis (1) of the theorem therefore excludes all but $`o(N^2)`$ pairs. This proves vanishing cost of the line for every fixed $`c,\varepsilon,D,q`$.

## 4. Choosing the scale from one label

Suppose $`n'\ne0`$. Then $`L_2\ge1`$ and (6) implies

```math
q U^{1-2\kappa}\ll_{c,D} h. \tag{9}
```

In particular $`S=\min(h,N)`$ tends uniformly to infinity as $`N`$ and then $`q`$ tend to infinity on these pairs.

For a speed $`x`$ write $`x/g=s_x/t_x`$ in lowest terms and set $`T_x=\max(s_x/N,t_x)`$. Put $`T_*=\max(T_v,T_w)`$. From $`(a,b)=1`$ and $`(U,G)=1`$ we have

```math
U=(s_v,s_w),\quad G=\operatorname{lcm}(t_v,t_w),\qquad
\sqrt{U q h}\le T_*\le \max(1,c^{-1})U q h.
```

For the lower bound, $`s_v=U a/(a,G)`$ and $`(a,G)\mid t_w`$, so $`(s_v/N)t_w\ge U q h`$. For the upper bound use $`G\le U q h/c`$. Thus $`\sqrt h\le T_*\le h^4`$ for large $`h`$, using (9).

Take $`C_0\ge\max(2,2K,C)`$ in [regularity](regular.md#1-typical-integers). Given any small $`\rho>0`$ choose its parameters $`\eta,B`$ with error $`\rho`$. The displacement $`|d|`$ is regular at $`S`$ except at cost $`O(\rho)`$ by (3) and Lemma 1 there with $`X=h,\ X_0=S`$. To treat $`j`$ choose $`x=v`$ or $`w`$ attaining $`T_*`$. Then $`X_0=\min(N,T_x)`$ satisfies

```math
\sqrt S\le X_0\le S^4.
```

Consequently $`S`$ lies in the allowed range of that lemma with $`X=N`$. For each $`x`$ the parameter $`X_0`$ is known from $`x,g,N`$ alone. The lemma permits **all** candidate scales $`S`$ simultaneously. Thus $`j`$ is regular at the actual $`S`$ except at cost $`O_{B_0}(\rho)`$ by (2) on each of the two possible sides. All these statements hold for sufficiently large $`q`$ and then sufficiently large $`N`$, with earlier constants fixed.

## 5. Counting on the other rows

For each pair we may drop all lift restrictions at this point. Every admitted $`|d|`$ gives some point of the box (6) with $`n'\ne0`$ and

```math
|d|\mid|\Delta|,\qquad l=|\Delta|/|d|,\quad
\varepsilon h\le |d|\le 2K h,\qquad j=f l,\quad f\mid U.
```

We count possible displacements, with a factor two for signs. Since $`l\le CN`$ and $`|d|\le2K h`$, $`\min(|d|,l)\le C_0 S`$. The regularity conditions give exactly (1) of [the row estimate](sieve.md).

If $`L_1\ge S^{1/5}`$, the number of displacements divided by $`h`$ is

```math
\ll_{c,D,\varepsilon,B,\eta} \frac{\exp(C'\omega(U))}{q U^{1-2\kappa}}
  \ll_{c,D,\varepsilon,B,\eta} 1/q, \tag{10}
```

since $`\exp(C'\omega(U))=U^{o(1)}`$ as $`U\to\infty`$.

If $`L_1<S^{1/5}`$, use the crude count $`O(S^{2/5})`$ of box points since $`1\le L_2\le L_1`$. By regularity the number of possible divisors for each point is at most $`(\log S)^{O_B(1)}`$. Indeed all prime factors above $`C_0 S`$ must go to one side, and those through $`C_0 S`$ have count $`O_B(\log\log S)`$ with bounded exponents. Dividing by $`h\ge S`$ gives $`o(1)`$ uniformly.

These are upper bounds on (3) after summing over the $`O(N^2)`$ pairs. We have proved (1). Explicitly, first take the upper limits in $`N`$ and then $`q`$ at fixed positive $`\varepsilon,c,\rho`$ and fixed $`D`$. The remaining cost is

```math
O_{B_0}(\varepsilon+\rho)+O_\varepsilon(c)+O(D^{-1}).
```

Take $`D`$ large and $`c,\rho`$ small and finally send $`\varepsilon`$ to zero. All exceptional pairs and all marginal errors have been charged before dropping the cap.

## 6. Probability and subquadratic scores

The distinct-center bound gives $`q^2\mathbb E(A_q)_2\le 4K^2`$. Above the cap $`B_0`$ the cost for the indicator of two or more centers is at most $`4K^2/(B_0(B_0-1))`$. The analogous bound for $`f(A_q)`$ is $`4K^2\sup_{a>B_0}f(a)/(a)_2`$. Both tend to zero. Below the cap use (1), which proves Theorem 1.
