# Short paths with a denominator cutoff for each role

[Main results and proof index](README.md)

We give the minor arc estimate for the [moment argument](README.md). Let

```math
N\ge P^{5+\xi},\qquad P^{\kappa/8}\le H\le P,\qquad
H/P\le h\le H,\qquad 1\le Q\le H.
```

Here $`\xi,\kappa>0`$ are fixed and $`P`$ tends to infinity. Fix $`0<\epsilon<\min(.01,\xi/20)`$. The common rational arcs on the circle are

```math
\theta=c/q+u/(NH^2),\qquad (c,q)=1,\qquad
q\le H^3 P^\epsilon,\qquad q|u|\le H^3 P^\epsilon. \tag{1}
```

We use positive integer denominators and one copy of each reduced center. Distinct arcs are disjoint for large $`P`$ by rational spacing, since $`2H^4P^{2\epsilon}<N`$. In this chapter a role at height $`h`$ uses only the arcs in (1) with

```math
q\le H^2\max(1,h)P^\epsilon.
```

Its minor set is the complement of this smaller union, including the remaining common arcs. In particular for a minor point $`\theta`$ in this role,

```math
\|q\theta\|>\frac{HP^\epsilon}{N}
  \qquad(1\le q\le H^2\max(1,h)P^\epsilon).
```

Otherwise dividing a rational approximation by any common factor of its numerator and denominator gives membership in the union, since the offset test on the reduced denominator can only improve.

Write $`Y=Nh`$, $`M=H/Q`$ and use $`\lesssim`$ for losses $`H^{o(1)}`$, equivalently $`P^{o(1)}`$. For a set of at most $`\mu N`$ labels in $`(Y/2,Y]`$, $`P^{-5}\le\mu\le1`$, assume energy at most $`N^3 H^{-\kappa}`$ and the divisor bound of [Energy exponent, §1](../energy-exponent/README.md#1-deletion-and-pair-estimates) through $`P^{1000}`$. Put

```math
F(t)=N^{-1}\sum_v f(v)e(vt),\qquad
B_Q(\theta)=H^{-1}\sum_{m\asymp M} c_m F(m\theta),
  \qquad e(x)=e^{2\pi i x},
```

where $`|c_m|,|f(v)|\lesssim1`$. The multiplier range has fixed positive comparison constants, and $`m`$ is a positive integer. We will show that for some fixed $`\gamma>0`$,

```math
NH^2\int_{\mathrm{minor}}|B_Q|^3\ll \mu H^{-\gamma}. \tag{2}
```

## 1. Two amplitude levels

Counting factorizations of $`mv`$ gives

```math
NH^2 \int |B_Q|^2\lesssim \mu M.
```

In fact the multiplicity of any represented product is at most the number of its divisors through a fixed multiple of $`H`$. Each such divisor splits into a divisor of $`m`$ and one of $`v`$, so this number is subpower.

Suppose there is no power saving, and work on a sequence with minor arc cubic at least $`\mu H^{-o(1)}`$ in the normalization of (2). We can discard $`|B_Q|<H^{-2}`$. Choose a dyadic level $`\delta`$ contributing at least $`\mu H^{-o(1)}`$. A maximal set of minor points at that level with spacing $`1/(YM)`$ has cardinality at least $`K_0 H^{-o(1)}`$, where

```math
K_0=\mu h/(QH\delta^3).
```

Indeed a ball at that spacing has normalized measure $`2QH/h`$. Keep all the points if there are fewer than $`\lceil K_0\rceil`$, otherwise keep $`\lceil K_0\rceil`$ of them. The resulting number $`K`$ and the amplitude satisfy

```math
\delta\gtrsim 1/M,\qquad
K=\max(1,K_0)H^{o(1)},\qquad \delta\lesssim\mu/Q. \tag{3}
```

The first bound follows from the square estimate. Keeping the maximum with one allows a level occupying only part of one cell.

Bin the inner frequencies at scale $`1/Y`$ and keep the bin maxima at a common dyadic level $`\lambda`$ in one of a bounded number of separated colors. Write $`L`$ for the number of bins kept, $`I`$ for incidences

```math
m\theta=t+O(1/Y)\pmod1
```

with these bins represented by a point $`t`$ of the indicated level. As in [the sampling proof](../speed-energy/minor.md#from-incidence-to-the-cubic-estimate), one can arrange

```math
K H\delta\lesssim\lambda I,\qquad
L\lambda^2\lesssim\mu h,\qquad L\lambda^4\lesssim h H^{-\kappa}. \tag{4}
```

Indeed the discarded inner frequencies with bin maximum below $`H^{-4}`$ contribute at most $`K M H^{-4+o(1)}=o(KH\delta)`$ to the sum before division by $`H`$. For the other terms there are $`O(\log H)`$ levels. Taking the maxima on closed bins and separating adjacent bins gives the first inequality of (4) by the triangle inequality and pigeonholing. The separated samples of $`F`$ and $`F^2`$ cost at most a constant times $`Y`$ times their respective squared integral norms, by the degree bound $`O(Y)`$. Parseval and the energy hypothesis give the remaining two inequalities. No lower bound on $`K`$ beyond $`K\ge1`$ is needed. Set $`D_1=I/K`$, $`D_2=I/L`$. Then

```math
D_1\gtrsim H\delta/\lambda,\qquad D_1 D_2\gtrsim
(K/K_0)(M/\delta)\max(1,\mu H^\kappa\lambda^2). \tag{5}
```

Pass to limits of logarithms to base $`H`$, with $`\delta=H^{-p+o(1)}`$, $`\lambda=H^{-a+o(1)}`$, $`Q=H^{z+o(1)}`$, $`\mu=H^{-y+o(1)}`$. Write $`H/h=H^{\rho+o(1)}`$ and use $`k,k_0`$ for the exponents of $`K,K_0`$. Thus

```math
0\le a,\quad y+z\le p\le1-z,\quad
\rho\ge0,\quad k_0=3p-y-z-\rho,\qquad k=\max(0,k_0). \tag{6}
```

All exponents used here are bounded. For example $`\lambda\ge H^{-4}`$ gives $`L\lesssim H^9`$. The last factor in (5) has exponent $`\sigma=(\kappa-y-2a)_+`$.

## 2. Path data

We recall the [divisor choices in Energy exponent](../energy-exponent/minor.md#divisors-at-both-ends) with the parameters of this chapter. Consider the bipartite graph of incidences, retaining their labels $`m`$. Both vertex counts and all degrees are polynomial in $`H`$, since each left point and each given $`m`$ have boundedly many possible right points.

First fix a small tolerance $`\varepsilon_0>0`$ unrelated to the arc parameter $`\epsilon`$. At an endpoint with original degree $`d_v>0`$, call a divisor frequent at threshold $`\tau`$ if at least $`d_v H^{-\tau}`$ incident labels are multiples of it, counted with multiplicities. There are at most $`H^{\tau+o(1)}`$ such divisors, by the subpower divisor bound on the integers $`m\ll H`$.

Choose a fixed geometric list of thresholds of ratio $`100`$, ending at $`\varepsilon_0`$ and with more than $`10/\varepsilon_0`$ consecutive pairs. For each edge at each of its two ends take the largest frequent divisor of its label, at each threshold. The values are nondecreasing and $`O(H)`$, so for some consecutive pair $`\tau,100\tau`$ both increases have ratio at most $`H^{\varepsilon_0}`$. Fix such a pair working for at least a fixed positive fraction of the edges, and restrict to these edges. At either endpoint fix the chosen divisor $`b`$ at threshold $`\tau`$. If $`a>H^{\varepsilon_0}`$, then at most $`d_v H^{-100\tau}`$ of the retained incidences with that choice have $`a\mid m/b`$. Otherwise $`ab`$ was eligible for the higher threshold, contradicting the growth restriction.

Write $`b,c_0`$ for the two choices, with $`b`$ at the left point. Set

```math
c=c_0/(b,c_0),\qquad m=bcx,\qquad x\mid m/c_0.
```

Use copies of the left point indexed by $`b`$, and of the right point indexed by $`(c_0,c)`$. Each incidence specifies its copies uniquely. There are at most $`H^{\tau+o(1)}`$ copies per original vertex. Fix common dyadic ranges $`b\asymp B,\ c\asymp C`$ and dyadic ranges of the original degrees $`d_{\mathrm{left}}\asymp D_A,\ d_{\mathrm{right}}\asymp D_B`$, keeping at least $`I H^{-o(1)}`$ edges. In particular $`D_A\gtrsim D_1`$ and $`D_B\gtrsim D_2`$. Put $`R=M/(BC)`$, so $`x\asymp R\gg1`$.

Iteratively remove copies below current degree $`D_A H^{-3\tau}`$ or $`D_B H^{-3\tau}`$ on the respective sides. The total cost is at most $`I H^{-2\tau+o(1)}`$ by summing original degrees over copies. A left copy has at most $`O(M/B)`$ possible multipliers and boundedly many right points per multiplier, whence

```math
B\lesssim H^{3\tau}M/D_1.
```

Use as directed steps all ordered pairs of incidences through one right copy, including repetitions. From $`(\theta,b)`$ to $`(\theta',b')`$ the multipliers are $`bcx,b'cy`$ with $`x,y\asymp R`$. Here $`y`$ denotes a multiplier distinct in meaning from the exponent in (6). With $`s=b\theta,\ s'=b'\theta'`$ on the circle, subtraction gives

```math
xs-ys'=\alpha+O(1/(CY))\pmod1,\qquad
\alpha=a'/d\bmod1,\quad (a',d)=1,\quad d\mid c.
```

The translation is unique since $`Y\to\infty`$. It can be zero with denominator one.

Fix a dyadic denominator size $`d\asymp D`$ retaining at least $`I D_B H^{-3\tau-o(1)}`$ steps, still closed under reversal. Iteratively remove left copies below current outdegree $`D_A D_B H^{-8\tau}`$, deleting both directions. There are at most $`(I/D_A) H^{\tau+o(1)}`$ such copies to process, so a nonempty graph remains.

For any fixed length $`j`$ count paths starting at one surviving copy. Before step $`i`$ let $`Z_i`$ be the product of all preceding $`c_s,x_s,y_s`$. Require

```math
(c_i x_i,Z_i)\le H^{\varepsilon_0},\qquad
(y_i,x_i Z_i)\le H^{\varepsilon_0}.
```

For failure of the first condition apply the frequency estimate at the left end to divisors of $`Z_i`$ above $`H^{\varepsilon_0}`$, then use $`O(D_B)`$ choices at the right. For failure of the second use $`O(D_A)`$ first edges, then apply the estimate at the right to divisors of $`x_i Z_i`$, since $`y_i`$ divides the second multiplier divided by $`c_0`$. Fixed-length products have subpower divisor counts, so the cost at either test is at most $`D_A D_B H^{-100\tau+o(1)}`$. This leaves at least half the choices at each step.

Let $`\varepsilon_0`$ decrease to zero sufficiently slowly. This is possible because for each fixed tolerance the list of thresholds is finite with positive minimum, and we can require the preceding estimates for all lengths up to any fixed bound before increasing it. The estimates below have subpower losses for each fixed $`j`$ on the resulting sequence. In particular $`B\lesssim M/D_1`$, and there are at least $`(D_1 D_2)^j H^{-o(1)}`$ paths of each fixed length satisfying the stated restrictions. Pass to the limits for $`B,RD`$ below before choosing $`j`$.

Put

```math
P_1=\prod_i x_i,\quad W_1=\prod_i y_i,\quad
\alpha_*=\sum_{i=1}^j\left(\prod_{s<i} y_s\prod_{s>i} x_s\right)\alpha_i
\pmod1,\qquad T_1=\prod_i d_i.
```

Then $`P_1,W_1\asymp_j R^j`$, $`T_1\asymp_j D^j`$. Write $`\alpha_*=A_1/T_1\bmod1`$. By the coprimality restrictions and iteration,

```math
(P_1,W_1),(A_1,T_1)\lesssim1,\qquad
P_1 s_0-W_1 s_j=\alpha_*+O_j(R^{j-1}/(CY))\pmod1. \tag{7}
```

Indeed the product gcds are bounded by multiplying the pairwise gcd bounds for $`x_i,y_s`$. To check the translation, put $`M_i=\prod_{s<i}y_s\prod_{s>i}x_s`$. Reduction modulo $`d_i`$ gives

```math
A_1\equiv a_i' M_i T_1/d_i\bmod d_i,\qquad
(A_1,d_i)=(M_i T_1/d_i,d_i)\lesssim1.
```

This follows since $`d_i\mid c_i`$ and the restrictions bound $`(d_i,y_s)`$ for $`s<i`$, $`(d_i,x_s)`$ for $`s>i`$ and $`(d_i,d_s)`$ for all $`s\ne i`$. Multiply these bounds over $`i`$ to obtain the bound on $`(A_1,T_1)`$, without assuming the denominators pairwise coprime.

Write $`B=H^{b_*+o(1)}`$, $`RD=H^{w+o(1)}`$ on a subsequence. Thus

```math
0\le b_*\le p-a-z,\qquad 0\le w\le1-z-b_*. \tag{8}
```

## 3. Counting slopes by determinants

Fix a terminal copy. Use lengths with $`jw\le2`$ and $`3jw+z+b_*\le6`$. Use $`X=(RD)^j`$ and $`Z=YM/B`$. By (7) there are positive integers $`U=T_1 P_1`$, $`V=T_1 W_1`$ of size $`\asymp_j X`$ and an integer $`n`$ with

```math
|U s_0-Vs_j-n|\ll_j X/Z,\qquad \gcd(U,V,n)\lesssim1. \tag{9}
```

Use fixed real representatives for $`s_i`$ so $`n\equiv A_1\bmod T_1`$. The gcd in (9) is at most $`(P_1,W_1)(A_1,T_1)`$. We have $`Z\ge P^{4+\xi}H^2/(QB)\ge H^{6+\xi-z-b_*-o(1)}`$ by $`h\ge H/P`$. In particular $`X^3/Z=o(1)`$ by the restriction on $`j`$. The triples in (9) have real rank at most two. Indeed in a determinant of three such rows we may subtract the indicated linear combination in the last column, giving an integer of size $`O_j(X^3/Z)`$.

Put $`E_1=Us_0-Vs_j-n`$. The points $`(U/V,E_1/V)`$ lie on a single affine line and in a rectangle with side lengths $`O_j(1)`$ and $`O_j(1/Z)`$. Equal slopes give proportional triples, since cross multiplying gives an integer $`O_j(X^2/Z)=o(1)`$. The gcd condition allows only subpower multiplicity of any slope.

If there are $`J\ge2`$ distinct slopes, rescale the rectangle to bounded side lengths. Two of the points are within $`O_j(1/J)`$ there, by ordering on the line. For these two triples, put $`\Delta=UV'-U'V`$. Their starting point is $`s_0=b_0\theta_0\bmod1`$. We obtain

```math
0<|b_0\Delta|\ll_j B X^2/J,\qquad
\|b_0\Delta\theta_0\|\ll_j X^2/(J Z).
```

Since $`\theta_0`$ belongs to the minor set for this role, either $`|b_0\Delta|>H^2\max(1,h)P^\epsilon`$ or $`\|b_0\Delta\theta_0\|>HP^\epsilon/N`$. Use $`Z HP^\epsilon/N=H^2 h P^\epsilon/(QB)`$ and $`Q\ge1`$ to deduce

```math
J\ll_j 1+X^2 Q B/(H^2 h P^\epsilon). \tag{10}
```

For each triple, factoring $`U,V`$ gives only subpower choices of $`T_1,P_1,W_1`$ and the $`x_i,y_i,d_i`$. Now $`\alpha_*`$ is given by $`n\bmod T_1`$. As in [the endpoint calculation](../energy-exponent/minor.md#recovering-data-from-the-endpoints), reduce $`n`$ modulo each $`d_i`$ to recover all individual translations up to subpower multiplicity. The choices of $`c_i`$ cost $`O_j((C/D)^j)`$. The interior $`b_i`$ cost $`O_j(B^{j-1})`$.

For these fixed data replace an approximate path by an exact trajectory solving each step relation on the circle, starting at $`s_0`$ and using the nearest inverse branch at step $`i`$. Its displacement from each original $`s_i`$ is $`O_j(1/(RCY))=O_j(1/Z)`$, since $`x_i,y_i\asymp R`$. Exact terminal values are spaced by at least $`1/W_1`$ by (7) with zero error. Only one can fit since $`W_1\ll_j X`$. At stage $`i`$ all exact preceding values lie in one translate of the subgroup of order $`\prod_{s<i} y_s`$. Multiplication by $`x_i`$ identifies at most $`(x_i,\prod_{s<i} y_s)\lesssim1`$ of them. Inducting backwards thus gives subpower multiplicity for exact trajectories with the prescribed endpoint.

For each exact interior value and fixed $`b_i`$ the inverse image of the error interval under multiplication by $`b_i`$ has $`b_i`$ branches of lengths $`O_j(1/(YM))`$. Separation of the original angles leaves $`O_j(B)`$ options. The incidence labels fix the right vertices to bounded multiplicity.

Consequently

```math
(D_1 D_2)^j\lesssim K B^{2j-2}(C/D)^j
\big(1+X^2 Q B/(H^2 h P^\epsilon)\big).
```

Substitute (5), recall $`M=BCR`$, and take exponents. For every fixed positive integer $`j`$ with $`jw\le2`$ and $`3jw+z+b_*\le6`$,

```math
k\ \ge\ 2b_*+j(p-b_*+\sigma+k-k_0)
  +\min\{jw,3+\epsilon-\rho-z-b_*-jw\}. \tag{11}
```

## 4. Choosing a length

By (8) we have $`p-b_*\ge a+z`$. Also $`a\ge y`$ since $`\lambda\lesssim\mu`$. Hence $`p-b_*+\sigma>0`$, as $`a=0`$ would give $`\sigma=\kappa`$.

If $`w=0`$, take $`j`$ sufficiently large to contradict (11). For $`w>0`$, use (6) and $`(j-1)(k-k_0)\ge0`$ in (11). In detail (11) would imply

```math
(3-j)(p-b_*)+b_*-y-z-\rho
\ \ge\ \min\{jw,3+\epsilon-\rho-z-b_*-jw\}.
```

The loss $`\rho`$ in the second entry is exactly compensated by the corresponding term from $`k_0`$. To contradict the inequality we need only make both comparisons

```math
(3-j)(p-b_*)+b_*<jw,\qquad
(3-j)(p-b_*)+b_*+jw<3+\epsilon-z-b_* \tag{12}
```

hold together.

* For $`2w>p`$ take $`j=2`$. The second left side is $`p+2w\le3-3z-2b_*`$ by (6), (8).
* For $`2w\le p`$ and $`3w>b_*`$ take $`j=3`$, with $`jw\le3/2`$. The second left side is at most $`b_*+3(1-z-b_*)`$.
* Otherwise use the least $`j\ge4`$ with $`jw>b_*`$. We have $`jw\le b_*+w\le1-z`$. The second left side is at most $`b_*+1-z\le3-z-b_*`$.

In every case $`jw\le2`$. The other length restriction $`3jw+z+b_*\le6`$ follows for $`j=2`$ from $`w\le1-z-b_*`$. It holds for $`j=3`$ by $`jw\le3/2`$ in that case, and at all later choices by $`jw\le1`$. This proves (2).
