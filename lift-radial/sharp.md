# Sharp intervals

[Theorem](README.md) · [Smooth tests](smooth.md) · [Example](example.md)

We use two smooth approximations. For any fixed $`0<\zeta<1`$ convolve $`1_I`$ on the real line with a smooth nonnegative probability density supported on $`[-\zeta,\zeta]`$. The difference has magnitude at most one and is supported within $`\zeta`$ of an endpoint, regardless of endpoint conventions. We estimate the number of indices in each such boundary region after scaling. Write $`d`$ for the endpoint in question.

## 1. Separated directions

Fix $`C_0>2`$ and take $`\zeta=1/(4C_0)`$. First suppose there is **no** integer $`q`$ with

```math
1\le q\le C_0 H,\qquad \|q u_i\|\le 1/L_i\quad(i=1,2), \tag{15}
```

where $`\|\cdot\|`$ is distance to an integer. Then there are $`O(N/(C_0H))`$ indices in the boundary region, with an absolute constant.

Indeed with $`K=\lfloor C_0 H\rfloor`$, majorize the indicator of $`\|t\|\le\zeta/H`$ by a constant times

```math
\left|\frac1K\sum_{l=0}^{K-1}e(lt)\right|^2,
```

using the geometric sum. This polynomial has coefficients bounded by $`1/K`$. Use $`t=j\cdot u-d/H`$ and a nonnegative smooth compactly supported majorant $`w`$ of the unit box in scaled index coordinates.

Poisson summation gives

```math
\left|\sum_j w(j_1/L_1,j_2/L_2)e(m j\cdot u)\right|
  \ll N(1+\max_i L_i\|m u_i\|)^{-5}.
```

For $`0\le m<K`$ the points $`mu`$ are one-separated in the displayed scaled torus distance. At most $`O((1+R)^2)`$ lie within distance $`R`$ of zero, by packing unit squares. The decay therefore sums to a constant, also for negative $`m`$. This proves the bound. Fix $`C_0`$ large enough that both boundary counts combined, multiplied by $`H/N`$, cost less than $`\delta/2`$. The [smooth assertion](smooth.md#3-the-smooth-strip) suffices on these directions.

## 2. Rational directions

Now consider (15), and allow a different, arbitrarily small fixed $`\zeta`$. Write

```math
qu=a+\Delta\bmod q,\qquad a\in(\mathbb Z/q\mathbb Z)^2,\qquad
|\Delta_i|\le1/L_i.
```

Fix $`0<\gamma<1`$. Under either law for $`u`$, each $`q`$ in (15) costs $`O(1/N)`$ in probability. For $`\gamma H\le q\le C_0 H`$, each given $`(q,a)`$ costs

```math
O_{\gamma,C_0}(1/(Nq^2)). \tag{16}
```

Under Haar measure this uses just the small rectangles of side lengths $`2/(q L_i)`$.

For $`u=st`$ take $`t\in[0,1)`$ and write $`qt=k+\tau`$, $`0\le k<q`$ integral, $`0\le\tau<1`$. Then $`s\tau=n+\Delta`$ with $`n`$ integral and $`a\equiv n+ks\bmod q`$. The integer

```math
D=s_1 n_2-s_2 n_1
```

is $`O(H)`$ by (3). For each $`D`$ all choices of $`n`$ differ by multiples of $`s`$, so only boundedly many are possible in this range of $`\tau`$. Each $`k,n`$ specifies an interval in $`t`$ of length $`O(1/(NHq))`$ by (3). There are $`O(q H)`$ choices in all. At fixed $`a`$, $`D`$ is prescribed modulo $`q`$, and $`k`$ is unique for each admissible $`n`$ by primitivity of $`s`$. This gives $`O_{\gamma,C_0}(1)`$ intervals per $`(q,a)`$ on the indicated range, proving (16).

Discard $`q<\gamma H`$ at probability cost $`O(\gamma H/N)`$. For the remaining $`q`$ also discard pairs with $`\gcd(a_1,q)>B`$, for a fixed $`B\ge1`$. By (16) their total probability is at most

```math
\ll_{\gamma,C_0}\frac1N
\sum_{q\le C_0H}\sum_{\substack{l\mid q\\l>B}}\frac1l
  \ll_{\gamma,C_0}\frac H{B N}.
```

## 3. Boundary counts on each branch

For the retained $`(q,a)`$, any $`j`$ with $`|H\langle j\cdot u\rangle-d|\le\zeta`$ must satisfy

```math
a\cdot j\equiv l\bmod q,\qquad |l|\le C_0(|d|+1)+2.
```

This follows by multiplying the near-integer relation by $`q`$ and using $`|j\cdot\Delta|\le2`$. For fixed $`j_2`$, in any interval of length $`X`$ there are $`O(1+X/H)`$ possible $`j_1`$, allowing constants depending on $`B,\gamma,C_0,d`$ and the constants of (3) from here on. Indeed each congruence, if soluble, gives a progression of spacing $`q/\gcd(a_1,q)`$. As $`L_1/H\to\infty`$, this gives $`O(N/H)`$ candidates in all.

In the winding model, omit the candidates with $`|s\cdot j|\le\xi NH`$ for a sufficiently small fixed $`\xi>0`$. If $`|s_1| L_1\ge\sqrt\xi NH`$, they occupy length $`O(\sqrt\xi L_1)`$ in each row. Otherwise (3) forces $`|s_2| L_2\gg NH`$ and these candidates have $`|j_2|\ll\sqrt\xi L_2`$. In the Haar model omit $`|j_1|\le\xi L_1`$. In both cases this removes at most $`O((\sqrt\xi+o(1))N/H)`$ candidates per pair. Thus at a time with a retained witness to (15) we may ignore the omitted candidates for that witness with arbitrarily small cost on the normalized count.

For each remaining candidate the boundary condition holds in the corresponding branches for $`(q,a)`$ on measure at most

```math
\ll \frac{\zeta}{\xi N q^2}.
```

In the winding model use derivative $`|s\cdot j|\ge\xi NH`$ on each of the boundedly many intervals. The variation of the phase on one interval is $`O(1/q)`$, so only boundedly many integer translates need consideration. Thus the length is $`O(\zeta/(\xi N H^2))`$. In the Haar model integrate first along $`u_1`$ with derivative $`|j_1|\ge\xi L_1`$, giving length $`O(\zeta/(\xi H L_1))`$, and multiply by $`2/(qL_2)`$.

Sum over the $`O(N/H)`$ candidates, the $`q^2`$ possible residues and then $`q`$. After multiplication by $`H/N`$ this bounds the integral of the remaining normalized count by $`O((\zeta/\xi)H/N)`$, even summing over all retained witnesses. Use Markov's inequality at a fixed positive threshold.

To conclude, make the discarded probabilities as small a multiple of $`H/N`$ as desired by first decreasing $`\gamma`$, then increasing $`B`$. Next fix $`\xi`$ to make the omitted normalized counts less than $`\delta/4`$ in total. Finally decrease $`\zeta`$ to make the Markov bound arbitrarily small on the same probability scale. For every such fixed approximation the smooth assertion applies at threshold $`\delta/2`$. Together with §1 this proves (4).
