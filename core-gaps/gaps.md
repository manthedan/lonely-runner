# Gaps between interval cores

[Main results and proof index](README.md)

Use the [stationary law and the cores](line.md#2-counting-the-union-of-the-cores), including the assumption $`3/2\le m\le3/2+10^{-9}`$. We will prove the line theorem by contradiction.

For a fixed $`\lambda>0`$, positive finite cores have a stationary process of centers $`C_i`$ and radii $`a_i>0`$. Write the intensity as $`dC\,\mu(da)`$, where $`\mu`$ is the image of $`u\,d\nu(u)/2`$ on $`0<u<1/\lambda`$ under $`a=1/u-\lambda`$. It is finite and

```math
2\int a\,d\mu(a)=c-h.
```

The ordered second factorial measure is bounded by the product of the two intensities. In particular ties of centers, left endpoints or right endpoints have probability zero. The mean number of whole-line cores is $`h`$. Recall that $`d`$ is the mean excess count beyond the first core at zero, including whole-line cores.

## 1. Ordering a large subfamily

Take $`D>0`$ and $`0<\tau<1`$ satisfying

```math
d\le D,\qquad c-h>D+D/\tau. \tag{1}
```

Remove all positive finite cores if there is a whole-line core. Otherwise remove every core contained in another. At zero the number removed is at most the excess count almost surely. Indeed the original number covering zero is finite almost surely, so among these there is a maximal interval whenever any are present. Consequently the mean length removed per unit of line is at most $`D`$.

These stationary deletions give a new intensity $`dC\,s(a)\mu(da)`$ with $`0\le s\le1`$, since the intensity is dominated by the original one and translation invariant in $`C`$. In particular

```math
2\int a(1-s(a))\,d\mu(a)\le D.
```

Keep only radii with $`s(a)\ge1-\tau`$ in the surviving process. The excluded types have original mean length per unit at most $`D/\tau`$.

Write $`\mu_g`$ for the restriction of $`\mu`$ to the kept types and $`\mu'=s\mu_g`$. Use the notation

```math
c'=2\int a\,d\mu'(a)\ge c-h-D-D/\tau>0,\qquad
R=\int d\mu_g,\qquad q=\mu_g/R,\qquad
\alpha=\frac1R\int d\mu'\in[1-\tau,1].
```

The probability $`\pi_*`$ that the surviving process is nonempty satisfies

```math
\pi_*\le1-h+D, \tag{2}
```

since the probability of at least one whole-line core is at least $`h-d`$.

On the nonempty event the remaining centers are almost surely unbounded in both directions. A finite extremal center would have a translation-invariant subprobability distribution on the line. Number them consecutively in increasing order, with left and right endpoints also strictly increasing by the deletion of contained intervals. For a function $`F`$ of this configuration rooted at one center, using only relative positions and radii, define

```math
\mathcal E F=\frac1R\,\mathbb E\sum_{C_i\in[0,1)}
F\big((C_{i+j}-C_i,a_{i+j})_{j\in\mathbb Z}\big).
```

Thus $`\mathcal E1=\alpha`$ and the law of $`a_0`$ under this finite measure is $`\mu'/R`$. Re-rooting at the next center preserves $`\mathcal E`$. For bounded tests this follows by replacing the window by $`[0,M)`$ for positive integers $`M`$, dividing also by $`M`$ by stationarity, and observing that advancing the indices changes at most two summands at the ends. This also proves the assertion for nonnegative tests by truncation.

For any stationary assignment of relative intervals $`J_i`$ to the centers, the mean count of $`C_i+J_i`$ covering zero equals $`\mathbb E\sum_{C_i\in[0,1)}|J_i|`$. Indeed insert the length-one integral of $`1_{\{C_i-t\in[0,1)\}}`$ in the first sum and translate by $`-t`$ under the expectation.

## 2. A comparison for successive gaps

In a rooted configuration put

```math
x_n=R(C_n-C_0-a_0-a_n),\qquad n\ge1.
```

Then

```math
\mathcal E x_n=n\pi_*-c',\qquad
\mathcal E (x_n)_-\le D, \tag{3}
```

where $`x_-=\max(-x,0)`$. In fact consecutive centers partition the line into intervals on the nonempty event, so $`\mathcal E R(C_1-C_0)=\pi_*`$. Re-rooting gives the general distance formula and $`\mathcal E R(a_0+a_n)=c'`$. The negative part divided by $`R`$ equals the length of intersection of cores $`0`$ and $`n`$, at most the intersection length for cores $`0`$ and $`1`$ by the endpoint order. At zero the number of adjacent intersections is exactly the excess count in the remaining process, since all intervals covering zero are consecutive. Its expectation is at most $`d`$.

Denote the measure of $`(x_n,a_0,a_n)`$ under $`\mathcal E`$ by $`\Lambda_n`$. The key bound is

```math
\sum_{n\ge1}\Lambda_n\le dx\,q(da)\,q(da'). \tag{4}
```

Indeed this sum counts pairs of surviving centers with first center in $`[0,1)`$ and second farther right, divided by $`R`$. Use the product upper bound for the original centers restricted to the kept types, drop the ordering and change the second center to $`x`$. This change contributes another factor $`1/R`$, giving (4).

For $`k\ge1`$ set $`L_k=\sum_{n=1}^k\Lambda_n`$, of mass $`k\alpha`$. Both radius marginals are $`k\mu'/R`$. Write $`\beta_k=L_k(x<0)`$. By (3) and (4),

```math
\beta_k\le\sqrt{2kD}. \tag{5}
```

Indeed $`\int x_-\,dL_k\le kD`$, while the least such moment of mass $`\beta_k`$ at density at most one on the negative axis is $`\beta_k^2/2`$.

Compare $`L_k`$ with $`B_k=1_{[0,k]}(x)\,dx\,q(da)\,q(da')`$. On $`[0,k]`$ the discrepancy $`L_k-B_k`$ is nonpositive by (4), and beyond $`k`$ it is nonnegative. It follows that

```math
\begin{aligned}
  J_k&=\int_{x\ge0}|x-k|\,d|L_k-B_k|\\
  &=\int x_+\,dL_k-k(k\alpha-\beta_k)+k^2/2\\
  &\le \frac{k(k+1)}2\pi_*-kc'+kD-k(k\alpha-\beta_k)+k^2/2\\
  &\le -\frac{k(k-1)}2h-k(c-1/2)
    +k^2\tau+k\beta_k+\frac{k(k+5)}2D+kD/\tau.
\end{aligned} \tag{6}
```

Here we used (3), then (2), the lower bound for $`c'`$ and $`\alpha\ge1-\tau`$.

## 3. Choosing the core radii

First choose $`\lambda`$ for $`b=99/100`$, possible since $`m_+\ge1`$. Then $`c=m-b\ge0.51`$ and $`c-h=m_+-b\ge0.01`$. By [the core union estimate](line.md#2-counting-the-union-of-the-cores),

```math
d\le10^{-9}+(1-b)^2/2<0.000051.
```

Take $`D=0.000051`$ and $`\tau=0.01`$, which satisfy (1). Then $`\beta_2<0.015`$, so

```math
0\le J_2\le-h-0.02+0.04+0.030+7D+200D<0.061-h.
```

In particular $`h<0.061`$.

Now $`m_+=m-h>1`$, so we can take a finite $`\lambda`$ with $`b=1`$. Use this new family from here on. We have $`c\ge1/2`$, $`c-h>0.439`$, and (1) holds with

```math
D=10^{-9},\qquad \tau=10^{-5}.
```

For $`1\le k\le19`$ we conclude from (5) and (6) that

```math
\beta_k\le(k+5)\tau,\qquad
J_k\le(2k^2+16k)\tau. \tag{7}
```

Indeed $`(k+5)^2\ge20k`$.

## 4. Testing two blocks of centers

For $`t>0`$ and any complex $`F`$ of modulus at most one depending on just the first or just the last radius, or constant, write $`q(F)`$ for its integral against $`q`$. The gap comparison gives

```math
\left|\int e^{itx}F\,dL_k-q(F)\int_0^k e^{itx}\,dx\right|
  \le E_k:=k\tau+2\beta_k+tJ_k. \tag{8}
```

To see this subtract $`e^{itk}`$ in both integrals. This costs at most $`k\tau`$ by the endpoint marginals and $`\mu'/R\le q`$. On the negative axis the remaining factor is bounded by two, and on the nonnegative axis by $`t|x-k|`$.

Put $`E_0=0`$ and $`\sigma(t)=\sin(t/2)/(t/2)`$. Subtracting (8) at successive indices yields

```math
\left|\mathcal E e^{it(x_n-n+1/2)}F-\sigma(t)q(F)\right|
  \le E_n+E_{n-1}. \tag{9}
```

The right side controls the phase difference of a left endpoint and an earlier right endpoint after subtracting the index difference.

Define

```math
\begin{aligned}
  y(a)&=t(Ra-1/4),\qquad Z(t)=\int\cos(2y(a))\,dq(a),\\
  U_k&=\exp\big(it(R C_k-k)+iy(a_k)\big),\\
  V_j&=\exp\big(it(R C_j-j)-iy(a_j)\big).
\end{aligned}
```

For $`k<j`$, re-root at $`k`$ and put $`n=j-k`$. Then $`\overline U_k V_j`$ is the phase in (9). To obtain $`\overline U_k U_j`$ multiply by $`\exp(2iy(a_j))`$, and to obtain $`\overline V_k V_j`$ multiply by $`\exp(2iy(a_k))`$. Thus the real parts of the three expectations differ from $`\sigma(t),\sigma(t)Z(t),\sigma(t)Z(t)`$ respectively by at most $`E_n+E_{n-1}`$.

Take $`L=10`$ and write $`\sigma=\sigma(t)\ne0`$. Expanding the square gives

```math
\begin{aligned}
  0&\le\frac12\mathcal E
    \left|\sum_{k=0}^{L-1}U_k-\operatorname{sgn}(\sigma)\sum_{j=L}^{2L-1} V_j\right|^2\\
  &\le L+L(L-1)\sigma Z(t)-L^2|\sigma|+A(t),\\
  A(t)&=\sum_{n=1}^{2L-1}(2L-n)(E_n+E_{n-1}).
\end{aligned} \tag{10}
```

Indeed diagonal terms give $`L\alpha\le L`$. Pairs within the blocks carry combined weight $`2(L-n)_+`$ at lag $`n`$, and cross pairs carry weight $`\min(n,2L-n)`$.

Apply (10) at $`t_0=6\pi/5`$ and $`2t_0`$. We have

```math
\sigma(t_0)>1/2,\qquad \sigma(2t_0)<-3/20.
```

These follow from $`\sin^2(3\pi/5)=(5+\sqrt5)/8`$, $`\sin^2(6\pi/5)=(5-\sqrt5)/8`$ and $`\pi<22/7`$. The two error sums satisfy

```math
A(t_0)<4,\qquad A(2t_0)<7.5.
```

Indeed $`t_0<4`$ and by (7) one can replace $`E_k`$ for $`k\ge1`$ by

```math
10^{-5}\big(3k+10+t(2k^2+16k)\big).
```

The resulting sums at $`4,8`$ are $`3.6214`$ and $`7.1326`$.

At the first frequency (10) now forces $`Z(t_0)>4/5`$, since $`Z(t_0)\le4/5`$ would give

```math
0\le 10+90\sigma(t_0)Z(t_0)-100\sigma(t_0)+A(t_0)
  <14-28\sigma(t_0)<0.
```

At the second it forces $`Z(2t_0)<1/5`$, since otherwise the upper bound would be less than $`17.5-118|\sigma(2t_0)|<0`$. But the double-angle identity and nonnegative variance under $`q`$ give

```math
Z(2t_0)\ge2Z(t_0)^2-1>7/25.
```

This contradiction proves the line theorem.
