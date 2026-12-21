# Paths when the coefficient height is subpolynomial

[Main results and proof index](README.md)

We give a weighted exclusion for relations on three speeds. The method extends the [weighted path calculation](../high-primes/main.md#3-a-weighted-path-calculation) to lengths tending to infinity. We allow large factors of the coefficients coming from pair gcds by first dividing them out. We also track the number of choices for an intermediate vertex after the other data are known.

## 1. Statement

Let $`N\to\infty`$ and let $`H`$ satisfy

```math
\log H=(\log N)^{1-o(1)},\qquad \log H=o(\log N). \tag{1}
```

In particular $`H=N^{o(1)}`$. Work with at most $`N`$ distinct positive integers bounded by $`N^C`$, for fixed $`C`$. Consider a family of ordered triples of distinct speeds with one primitive relation

```math
a x+b y+c z=0,\qquad abc\ne0,\qquad
H/2<\max(|a|,|b|,|c|)\le H
```

per triple. Put

```math
\begin{aligned}
  G&=\gcd(x,y,z),\\
  u_x&=\gcd(y,z)/G,\qquad u_y=\gcd(x,z)/G,\qquad u_z=\gcd(x,y)/G,\\
  X&=x/(G u_yu_z),\qquad
    Y=y/(G u_xu_z),\qquad
    Z=z/(G u_xu_y).
\end{aligned}
```

The $`u_i`$ are pairwise coprime, and $`u_x\mid a`$ since $`\gcd(x/G,u_x)=1`$. Likewise $`u_y\mid b`$ and $`u_z\mid c`$. Thus $`X,Y,Z`$ are integers, the $`u_i`$ are at most $`H`$ and

```math
a' X+b' Y+c' Z=0,\qquad (a',b',c')=(a/u_x,b/u_y,c/u_z). \tag{2}
```

Assume for fixed $`\nu>0`$ every pair in every triple has height at least $`N^{2+\nu}`$, where the height of $`x,y`$ is $`\max(x,y)/\gcd(x,y)`$. Give each triple a nonnegative weight $`w\le H^{-1+o(1)}`$. At each pair assume the opposite divisor bound

```math
\sum_{z:\ d\mid c'} w(x,y,z)\le H^{o(1)}/d
  \qquad(d\ge1), \tag{3}
```

with the same hypothesis at the other two pairs and uniform losses.

**Path lemma.** Under these hypotheses one cannot have total weight at least $`N^2 H^{-o(1)}`$.

We shall repeatedly use, for any fixed $`A,B>0`$,

```math
\max_{1\le n\le N^A}
\#\{d\mid n:\ d\le H^B\}=H^{o(1)}. \tag{4}
```

For a fixed $`0<\sigma<1`$, the expression on the left is at most

```math
H^{B\sigma}\prod_{p\mid n}(1-p^{-\sigma})^{-1}.
```

The logarithm of the product is $`O_{A,\sigma}((\log N)^{1-\sigma})`$, by splitting at $`\log N`$, summing over integers on the lower range and bounding the number of prime factors on the upper range by $`O_A(\log N)`$. Use (1) and then take $`\sigma`$ arbitrarily small. In particular the bound persists under fixed polynomial enlargements of $`H`$ and $`N`$. For $`H\le N`$ it also bounds all divisor counts of the coefficients.

Suppose the total weight lower bound holds. Call a family large if it still satisfies this lower bound. We work throughout on large subfamilies, passing to subsequences as needed.

## 2. Local divisors of the coefficients

Use a vertex for each ordered pair of positions with their speed values specified. There are six types of vertices, for example $`(x,y)`$ and $`(y,x)`$. The first position is the anchor, the second the moving label. The **own** coefficient at $`(x,y)`$ is $`b'`$ and the opposite one is $`c'`$. Every edge here means one weighted triple and is incident to its six vertices. All degrees use weights. By (3) each degree is at most $`H^{o(1)}`$.

First discard triples with $`\gcd(b',xz)>H^{o(1)}`$, in the following precise sense. For fixed $`\eta>0`$ the weight with $`\gcd(b',xz)>H^\eta`$ is at most $`N^2 H^{-\eta+o(1)}`$ by (3) at $`x,z`$ summed over the divisors in (4). Apply this to all three coefficients, taking $`\eta\downarrow0`$ sufficiently slowly. We therefore have

```math
\gcd(a',yz),\quad\gcd(b',xz),\quad\gcd(c',xy)
  \le H^{o(1)}. \tag{5}
```

In particular any two of $`a',b',c'`$ have gcd $`H^{o(1)}`$, since for example $`\gcd(b',c')\mid X`$ by (2) and primitivity. This uses no bound on $`G`$.

For each vertex of a triple we now choose a positive factor of its own coefficient. Write $`F_{y|x}\mid b'`$ for the choice at $`(x,y)`$. We use a separate copy of a vertex for each such factor it receives. For the graph with anchor $`x`$ a triple joins the copies at $`(x,y)`$ and $`(x,z)`$. We will use the following properties at all six positions.

* The number of copies per vertex is $`H^{o(1)}`$. At each copy the selected factor is fixed.
* After pruning, the degree at every occupied copy is at least $`H^{-3\sigma}`$ for a parameter $`\sigma=o(1)`$.
* Writing $`r_y=b'/F_{y|x}`$ at $`(x,y)`$, the local weight there with any prescribed $`s>H^\eta`$ dividing $`r_y`$ is below $`H^{-100\sigma}`$. The corresponding opposite residual $`r_z=c'/F_{z|x}`$ at this edge satisfies the local bound $`H^{o(1)}/s`$ for $`s\mid r_z`$ by (3).

Here $`\eta\downarrow0`$ and $`\sigma\le\eta^2`$ can be taken sufficiently slowly that every initial $`H^{o(1)}`$ loss and the bounds (4) needed below are $`H^{o(\sigma)}`$. We detail the selection to keep track of this point.

For a fixed $`\eta`$ let $`k_0=\lceil12/\eta\rceil`$ and choose

```math
0<\sigma_1<\cdots<\sigma_{k_0+1}=\eta^2,\qquad
\sigma_{j+1}=100\sigma_j.
```

Take $`\eta`$ slowly decreasing by using these parameters for sufficiently long ranges of $`N`$ at each fixed $`\eta`$. Require all initial losses, $`k_0`$, $`\log N`$ and all needed estimates (4) to be $`H^{o(\sigma_1)}`$. Measure degrees and divisor frequencies before the following selection. Discard triples meeting a vertex of degree less than $`H^{-\sigma_1}`$ at cost $`O(N^2H^{-\sigma_1})`$.

At an incident vertex of a remaining edge choose the largest positive divisor of its own coefficient whose multiples there have degree at least $`H^{-\sigma_j}`$. At threshold $`j`$ the possible choices there number at most $`H^{\sigma_j+o(\sigma_1)}`$ by summing divisor frequencies using (4). On each edge the six choices are nondecreasing with $`j`$, and each is at most $`H`$. For some $`j\le k_0`$ they all grow by at most $`H^\eta`$ in the next step, since each can violate this for fewer than $`1/\eta`$ steps. Keep one common index $`j`$ at cost at most a factor $`k_0`$ and use those six choices as the selected factors, with $`\sigma=\sigma_j`$.

If $`s>H^\eta`$ divides the own residual at a given copy, then the product of $`s`$ and the selected factor divides the original own coefficient. Were the local weight of such edges at least $`H^{-100\sigma}`$, this product would have qualified at the next threshold, a contradiction. Thus the asserted residual bound holds even before pruning.

Restrict to common dyadic bands for the $`u_i`$, the absolute coefficients in (2), the six selected factors and the original speeds. The cost is at most $`(1+\log N)^{O(1)}=H^{o(\sigma_1)}`$. Prune edges at copies whose remaining degree falls below $`H^{-3\sigma}`$ until stable. This costs at most $`6N^2 H^{-2\sigma+o(\sigma_1)}`$ in total, so the family remains large. All the local bounds persist.

## 3. Choice of anchor

Take subsequences so that on the surviving family

```math
|a'|=H^{1-D_x+o(1)},\qquad u_x=H^{U_x+o(1)},\qquad
F_{y|x}=H^{f_{y|x}+o(1)}
```

and similarly at the other entries. The letters in the exponents are constants, all nonnegative, and $`U_x\le D_x\le1`$ since $`u_x\cdot |a'|\le H`$. The dyadic restrictions make these estimates uniform. We claim that

```math
D_x+D_y+f_{x|y}+f_{y|x}\le1 \tag{6}
```

and likewise at the other two pairs.

Indeed fix $`x,y`$. The values $`u_x,u_y,u_z`$ have $`H^{o(1)}`$ possibilities by (4) since $`u_x\mid y`$ and $`u_y,u_z\mid x`$. The two indicated selected factors also have $`H^{o(1)}`$ possibilities by the copy bound. Thus the number of choices for $`a,b`$ is at most

```math
H^{2-D_x-D_y-f_{x|y}-f_{y|x}+o(1)}.
```

For each, $`c`$ is a signed divisor of the nonzero integer $`ax+by`$ of absolute value at most $`H`$ and determines $`z`$. Use (4) again. Multiplication by the pair count $`N^2`$ and the weight bound proves (6).

For each edge set $`L=\max(X,Y,Z)`$. Take limits of $`\log_H(X/L),\log_H(Y/L),\log_H(Z/L)`$, allowing $`-\infty`$, and denote them by $`l_x,l_y,l_z`$. These limits are uniform on the bands since $`X:Y:Z=xu_x:yu_y:zu_z`$. By (2), the maximum among

```math
l_x-D_x,\quad l_y-D_y,\quad l_z-D_z
```

is achieved at least twice. If there is a unique largest, the corresponding summand in (2) dominates the sum of the other two by a fixed power of $`H`$.

Choose as anchor an index $`x`$ with $`l_x=0`$ if

```math
\bar f=(f_{y|x}+f_{z|x})/2<1.
```

If $`\bar f=1`$, both factors have exponent one. Then (6) gives $`D_x=D_y=D_z=0`$ and $`f_{x|y}=f_{x|z}=0`$. Another index has $`l_i=0`$ by the preceding maximum property, and at that anchor the corresponding average exponent is at most $`1/2`$. Rename positions accordingly. We have proved in all cases

```math
Y,Z\le X H^{o(1)},\qquad 0\le\bar f<1. \tag{7}
```

The fixed positive gap $`1-\bar f`$ can be small and will determine the path length.

## 4. Long paths

Fix $`0<\xi<\min(1/10,\nu/10)`$ and take an even integer

```math
m=(1+\xi+o(1))
  \frac{\log N}{(1-\bar f)\log H}.
```

This tends to infinity by (1). Fix any occupied copy on the left at the selected anchor, so $`x`$ is fixed. Follow paths of length $`m`$ alternating between the $`y`$ and $`z`$ sides. At each step the two residuals are $`r_y=b'/F_{y|x}`$ and $`r_z=c'/F_{z|x}`$, as defined in §2. Do not use an edge if either residual has gcd exceeding $`H^\eta`$ with the product of the absolute residuals at all earlier steps.

All products so far have size at most $`N^{10}`$ for large $`N`$. Indeed each pair of residuals has product bounded by

```math
H^{2-D_y-D_z-2\bar f+o(1)},
```

and $`m\log H/\log N`$ stays bounded with the fixed choice in (7). The full exponent of $`N`$ is at most $`2(1+\xi)+o(1)`$. Thus the count of divisors up to $`H`$ of any such product is $`H^{o(\sigma)}`$ by the original choice in (4). The total excluded weight at a step is at most

```math
H^{o(\sigma)}
\big(H^{-100\sigma}+H^{-\eta+o(\sigma)}\big)
  =o(H^{-3\sigma})
```

by the two local residual bounds. Hence the sum of products of weights over all allowed paths from the starting copy is at least

```math
(H^{-3\sigma}/2)^m=N^{-o(1)}. \tag{8}
```

### The congruence along a path

For a moving speed $`v`$ write

```math
g_v=\gcd(x,v),\qquad M_v=x/g_v,\qquad n_v=v/g_v.
```

On each edge $`(y,z)`$,

```math
\gcd(M_y,M_z)=X,\qquad
M_y=Xu_y,\quad M_z=Xu_z,\quad n_y=Yu_x,\quad n_z=Zu_x.
```

Indeed $`g_y=G u_z`$ and $`g_z=G u_y`$. Multiplying (2) by $`u_x`$ gives

```math
r_y F_{y|x} n_y\equiv -r_z F_{z|x} n_z\pmod X. \tag{9}
```

Also $`M_y,M_z\ge N^{2+\nu}H^{-O(1)}`$ uniformly. For example the pair-height hypothesis gives $`\max(M_y,n_y)\ge N^{2+\nu}`$ and (7) gives $`n_y/M_y\le H^{1+o(1)}`$.

For a path with vertices $`v_0,\ldots,v_m`$ let $`M_*=\gcd(M_{v_0},\ldots,M_{v_m})`$. On adding vertex $`z`$ from $`y`$ this cumulative gcd decreases by a factor at most $`M_y/X=u_y`$, and on the reverse type of step the factor is at most $`u_z`$. Therefore

```math
M_*\ge N^{2+\nu-o(1)}
H^{-m((U_y+U_z)/2+o(1))}. \tag{10}
```

Write $`S`$ for the product of the **departing** residuals on the path, and $`T`$ for the product of the **arriving** residuals. Multiply the congruences (9) modulo $`M_*`$. The interior factors $`n_{v_i}`$ are coprime to $`M_*`$ and the selected factor at an interior vertex is fixed by the copy traversed. All selected factors divide their respective normalized coefficients, so each has gcd at most $`H^{o(1)}`$ with $`x`$ by (5). Cancelling the interior factors therefore loses at most $`H^{m o(1)}=N^{o(1)}`$ in the modulus. We obtain a divisor $`M'`$ of $`x`$ with the lower bound (10) up to $`N^{o(1)}`$, for which

```math
S\,F_{v_0|x} n_{v_0}
\equiv T\,F_{v_m|x} n_{v_m}\pmod {M'}. \tag{11}
```

Here the factor notation records the corresponding copy on its side. The sign is positive as $`m`$ is even.

Fix the ending copy and $`M'`$ in addition to the starting copy. There are at most $`N^{1+o(1)}`$ choices, by the copy bound and the ordinary divisor estimate $`\tau(x)=N^{o(1)}`$. For any two such paths, form the determinant $`S_1 T_2-S_2 T_1`$. By (11) it vanishes modulo $`M'/\gcd(M',F_{v_0|x}n_{v_0})`$, of size at least $`M' H^{-o(1)}`$. This is the only endpoint loss needed. On the other hand

```math
|S_i|,|T_i|\le H^{m(1-\bar f-(D_y+D_z)/2+o(1))}
```

by alternating the sides equally. The product of these bounds times the factor lost in (10) is at most

```math
H^{m(2-2\bar f-D_y-D_z+(U_y+U_z)/2+o(1))}
  \le N^{2(1+\xi)+o(1)},
```

using $`U_i\le D_i`$. This is smaller than $`N^{2+\nu-o(1)}`$, hence the determinant is zero. The reduced ratio $`S/T`$ is fixed.

Moreover $`\gcd(S,T)=N^{o(1)}`$. At each step the gcd of the two new residuals is $`H^{o(1)}`$ by (5), and each new residual has gcd at most $`H^\eta`$ with the preceding product by construction. Multiplying these bounds over $`m`$ steps gives the assertion. Thus even the ordered signed pair $`(S,T)`$ has only $`N^{o(1)}`$ possibilities at the fixed endpoints and modulus.

### Recovering the vertices

For fixed $`(S,T)`$, specifying the two signed residuals at every step costs $`N^{o(1)}`$ choices. Each divides one of $`S,T`$ and has magnitude at most $`H`$, so use (4) at most $`2m`$ times.

Suppose the current vertex copy is $`(x,y)`$ and the next is on the $`z`$ side. Given $`x,y`$ the three values $`u_x,u_y,u_z`$ have $`H^{o(1)}`$ possibilities by (4), as observed in §3. They determine $`G=\gcd(x,y)/u_z`$ and hence $`X,Y`$. We know $`F_{y|x}`$ from the current copy, so $`b'=r_y F_{y|x}`$ is known. Equation (2) gives

```math
r_z\,(F_{z|x} Z)\equiv - b'Y\pmod X.
```

The gcd of $`r_z`$ with $`X`$ is $`H^{o(1)}`$ by (5). The positive integer $`F_{z|x}Z`$ is at most $`H^{f_{z|x}+o(1)}X`$ by (7). Thus it has at most $`H^{f_{z|x}+o(1)}`$ possibilities. For each such product, (4) gives $`H^{o(1)}`$ choices for $`F_{z|x}`$ since this factor is at most $`H`$. We then know $`Z`$, the speed $`z`$ and the next vertex copy. There is at most one edge per ordered triple.

The reverse type of step costs $`H^{f_{y|x}+o(1)}`$ by interchanging the labels. Thus at the fixed data the number of paths is at most $`H^{m(\bar f+o(1))}`$. Including the endpoint, modulus, products and their factorizations gives an upper bound for the total weight of paths of

```math
N^{1+o(1)} H^{m(\bar f-1+o(1))}
  = N^{-\xi+o(1)}.
```

This contradicts (8) and proves the path lemma.
