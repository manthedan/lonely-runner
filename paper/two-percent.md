# A two-percent gain in the Lonely Runner problem

*Revised 16 December 2026. AI-generated manuscript with a Lean 4 formalization.*

**Abstract.** For $`n\ge2`$ distinct positive integer speeds, the times when all $`n`$ runners are at distance strictly greater than $`0.51/n`$ from a stationary observer have measure greater than $`10^{-6}`$ in a unit period. The proof rules out a small positive uncovered measure uniformly over an interval of radii. We compare expansions of intervals around rational points with translations by units modulo prime powers. Dividing a family of speeds by a prime gives additional restrictions on divisibility. A multiplicative moment then bounds the geometric mean of the pairwise greatest common divisors. The [Lean proof](../docs/verification.md) includes the finite numerical certificates.

## 1. Statement and strategy

Write $`\|x\|`$ for distance to the nearest integer. Give the circle $`\mathbb R/\mathbb Z`$ normalized length, denoted by $`|\cdot|`$. Let $`V`$ be a set of $`n\ge2`$ distinct positive integers. The stationary observer is excluded from $`n`$. Put

```math
D(r)=|\{t:\|vt\|>r\text{ for all }v\in V\}|,\qquad
M(V)=\max_t\min_{v\in V}\|vt\|.
```

**Theorem.** Every such set satisfies

```math
\boxed{D(51/(100n))>10^{-6}},\qquad \boxed{M(V)>51/(100n)}.
```

The improvement relative to the elementary bound $`1/(2n)`$ is a factor of $`1.02`$. The full Lonely Runner Conjecture asks for $`M(V)\ge 1/(n+1)`$. The theorem leaves a gap to that target.

Hu and Jing [1] proved the existence of a positive absolute improvement over the elementary bound. Uyar [2] gave explicit constants and a formalization. We use their method of dilating excess multiplicities and several of Uyar's Lean lemmas on arcs, multiplicities and intersections. The [source guide](../docs/provenance.md) identifies the dependencies.

Ren [3, studies G1 and G3] reports the thresholds $`0.504/n`$ for every $`n\ge2`$ and $`0.508/n`$ for $`n\ge\exp(\exp(1000))`$, with good-time measure above $`10^{-18}`$ in both cases. The theorem here gives $`0.51/n`$ with measure above $`10^{-6}`$ uniformly. This comparison concerns the stated bounds. We make no claim of priority.

For $`U\subseteq V`$ let $`X_U(t,r)`$ count the speeds $`v\in U`$ with $`\|vt\|\le r`$. Take a real number $`N`$ and write

```math
d=1/(2N),\qquad \mu=n/N=1+\eta,\qquad 0\le\eta\le0.02,\qquad D=D(d).
```

Abbreviate $`X_U(t,d)`$ to $`X_U(t)`$ and put

```math
D_U=\int (X_U(t)-1)_+\,dt,\qquad z_+=\max(z,0).
```

Thus $`D_U`$ is excess multiplicity. The uncovered length for $`U`$ at radius $`d`$ is $`1-|U|/N+D_U`$, so $`D_V=\eta+D`$.

For any integer $`j\ge1`$ and $`s\ge1`$ with $`sd\le1/2`$ we have

```math
\int(X_U(t,sd)-j)_+\,dt\ge s\int(X_U(t,d)-j)_+\,dt. \tag{1}
```

Indeed, insert the speeds in increasing order. For a newly inserted speed $`v`$, the increment is the measure of the subset of its intervals on which there are at least $`j`$ earlier hits. Dilate this subset about each interval center by $`s`$. An earlier speed $`u`$ changes phase by at most $`u(s-1)d/v\le(s-1)d`$, so its hit persists. Dilated intervals belonging to $`v`$ have disjoint interiors. Summing the increments proves (1).

We will rule out

```math
0<D\le10^{-6}
```

for the entire range of $`\mu`$. This suffices. At $`\mu=1`$, $`D>0`$ because the intervals have total length one and overlap around zero. For $`U=V`$ and $`j=1`$, equation (1) gives $`D(sd)\ge1-s+sD(d)`$. If $`D(d)>10^{-6}`$, then $`D(sd)>0`$ for $`1\le s\le1+10^{-6}`$. Increase $`\mu`$ from 1 to 1.02 in 20,000 increments of $`10^{-6}`$. At each step positivity forces the measure to exceed $`10^{-6}`$ again. The formal proof starts the induction using Uyar's Fourier inequality.

Assume henceforth that $`0<D\le10^{-6}`$. Then $`D_V\le0.020001`$. We derive three consequences.

* Most speeds have controlled spread about a common real scale. The arrangement of adjacent interval ends also constrains the greatest common divisor of each pair.
* A single integer divides nearly all speeds. After division, few of the remaining speeds are multiples of any specified prime.
* At a large real scale the geometric constraints force a large average logarithmic greatest common divisor. An upper bound for a multiplicative moment rules this out. At smaller scales direct counts finish the proof.

## 2. Two grids for a pair of speeds

For $`v,u\in V`$ write

```math
g=\gcd(v,u),\quad b=v/g,\quad a=u/g,\quad \ell=gab,\quad
r_v=d/v,\quad x=\ell r_v=ad,\quad y=\ell r_u=bd,
```

and put $`A=x+y`$, $`B=|y-x|`$. A speed $`v`$ supplies the intervals of radius $`r_v`$ about $`k/v`$. Their center differences from the intervals of $`u`$ are integer multiples of $`1/\ell`$. With one period of $`v`$-centers and all lifts of $`u`$-centers there are exactly $`g`$ representations of each difference $`j/\ell`$. Indeed $`bi-ak=j`$ fixes $`k`$ modulo $`b`$.

**A size bound.** For $`u<v`$, a pair intersects in measure at least $`1/(2N^2)`$. Divide out $`g`$ by invariance under integer multiplication on the circle. If $`b<N`$, the common center gives at least $`1/(Nb)`$. If $`b\ge N`$, condition on $`bt`$ modulo one. The values of $`at`$ are uniform on a translated $`b`$-grid, of which at least $`\lfloor b/N\rfloor\ge b/(2N)`$ points hit the bad arc. For any fixed speed $`v`$, the sum of its intersections with other speeds is at most $`D_V`$, since it integrates $`X_V-1`$ on the arc set of $`v`$. Hence $`(n-1)/(2N^2)\le n/N-1+10^{-6}`$. As $`n\le1.02N`$, this gives $`1.02N-1\le0.040002N^2`$, which is impossible for $`1.9\le N\le24`$ by convexity. Thus $`N\ge24`$.

### The basic quadratic

Let $`\phi(t)=\{t\}(1-\{t\})`$ and $`d_s(t)=s\phi(t)-\phi(st)`$ for integers $`s\ge2`$. Summing an arithmetic progression gives

```math
\sum_{j\ge1}(t-j)_+=\tfrac12(t^2-t+\phi(t)),\qquad
\sum_{j\in\mathbb Z}(t-|j|)_+=t^2+\phi(t)\qquad(t\ge0).
```

Consequently

```math
\sum_{s\nmid j}(st-|j|)_+=s(s-1)t^2-d_s(t).
```

For $`t\ge0`$ we have $`0\le d_s(t)\le s(s-1)t^2`$. The upper bound follows from the sum. For the lower bound write $`s\{t\}=k+z`$ with $`k`$ integral and $`0\le z<1`$. Then

```math
s(s-1)d_s(t)=((s-1)z-k)^2+sk(s-1-k)\ge0.
```

Also $`d_2(t)=2\|t\|^2`$. For $`A\ge B\ge0`$, monotonicity of the positive-part sum gives $`\phi(B)-\phi(A)+(A-B)\le A^2-B^2`$. Since $`\phi`$ is 1-Lipschitz,

```math
d_s(B)-d_s(A)\le s(A^2-B^2).
```

For $`A=x+y`$, $`B=|y-x|`$ as above, define

```math
R_s(x,y)=\frac{d_s(B)-d_s(A)}{s(s-1)4xy}.
```

The two estimates imply

```math
R_s(x,y)\le\min\left(\frac1{s-1},\frac{(y-x)^2}{4xy}\right). \tag{2}
```

### Dilation and translation

Let $`P_s`$ be the intersection measure of the two speeds at radius $`sd`$ for $`s=1,2,3`$. The real overlap of two intervals with radii $`sr_v,sr_u`$ and displacement $`z`$ is

```math
H_s(z)=(s(r_v+r_u)-|z|)_+-(s|r_v-r_u|-|z|)_+.
```

Summing over center differences gives

```math
P_s=g\sum_{j\in\mathbb Z} H_s(j/\ell)
  =4s^2d^2+\frac{\phi(sA)-\phi(sB)}{ab}.
```

Thus, for $`s=2,3`$,

```math
\frac{P_s-sP_1}{s-1}=\frac{s}{N^2}\left(1+R_s(x,y)\right)
  \le \frac{s}{N^2}(1+\epsilon_s(v,u)), \tag{3}
```

where

```math
\epsilon_2(v,u)=\left(\frac{\|B\|^2-\|A\|^2}{4xy}\right)_+,
  \qquad \epsilon_3(v,u)=\min\left(\frac12,\frac{(v-u)^2}{4vu}\right).
```

Both satisfy the upper bound in (2), with $`(y-x)^2/(4xy)=(v-u)^2/(4vu)`$.

For a prime power $`Q=p^h`$, $`h\ge1`$, let $`T_Q`$ average translations $`t\mapsto t+j/Q`$ over $`0\le j<Q`$ with $`p\nmid j`$. Write $`f_v(t)=\mathbf1_{\|vt\|\le d}`$. Whenever $`Q\nmid v`$ and $`Q\nmid u`$,

```math
\langle f_v,T_Q f_u\rangle\le\frac1{N^2}\left(1+
  \min\left(\frac1{p-1},\frac{(v-u)^2}{4vu}\right)\right). \tag{4}
```

To see this, $`\ell=\operatorname{lcm}(v,u)`$ has $`p`$-adic valuation less than $`h`$. Put $`k=h-\nu_p(\ell)`$, $`L=p^{k-1}`$. Multiplication by $`\ell`$ sends the unit shifts modulo one uniformly onto the unit shifts with denominator $`pL`$. Thus the average is

```math
\frac{g}{(p-1)L}\sum_{p\nmid j} H_1\left(\frac j{\ell pL}\right)
  =4d^2(1+R_p(Lx,Ly)).
```

This follows by subtracting the two grid sums at denominators $`\ell pL`$ and $`\ell L`$. Equation (2) proves (4). The formal proof obtains the same formula by integrating a floor count on the translated grids.

## 3. How interval ends constrain the speeds

Let $`S`$ be any nonempty subset of $`V`$. Write $`m`$ for its arithmetic mean and define

```math
\alpha=1-|S|/N,\qquad C=\alpha+2D_S,\qquad
P=\frac1N\sum_{v\in S}(1-m/v)_+,\quad
J=\frac1N\sum_{v\in S}(1-v/m)_+.
```

The mean identity also gives $`J=N^{-1}\sum_{v\in S}(v/m-1)_+`$. Write $`w_v=\min(1,v/m)`$ and

```math
K=2C+\frac{1-\alpha}{2}(J-P)-\alpha(1-\alpha-J).
```

Our two estimates are

```math
\frac1N\sum_{v\in S,\ v>m}
  \left(\alpha+\frac{1-\alpha}{2}(1-m/v)\right)\le C, \tag{5}
```

```math
\frac1{N^2}\sum_{v,u\in S}w_vw_u\,\delta(A(v,u))\le K, \qquad
A(v,u)=\frac{v+u}{2N\gcd(v,u)}, \tag{6}
```

with the following nonnegative function

```math
\delta(A)=
\begin{cases}\max(1-A,2(A-1))&3/4\le A\le5/4,\\[0pt]
  0.498&A\ge16,\\[0pt]
  4/9&\text{otherwise}.
\end{cases}
```

All double sums in the proof count ordered pairs, including the diagonal unless otherwise indicated.

### Two triangular functions

Put $`F_k(z)=(1-k|z-1|)_+`$ and $`Q_k^*(A)=\sum_{j\ge1}F_k(j/A)`$ for $`A>0`$. We use

```math
Q_1^*(A)=A-\|A\|^2/A,\qquad
Q_2^*(A)\le\min\{A(1-\delta(A)), A-\|A\|\}. \tag{7}
```

For the first identity, write $`A F_1(j/A)=(2A-j)_+-2(A-j)_+`$ and apply Section 2. For the second, the three knots at $`A/2,A,3A/2`$ give

```math
A Q_2^*(A)=A^2/2+\phi(3A/2)-2\phi(A)+\phi(A/2).
```

On the consecutive intervals cut by $`0,2/3,1,4/3,8/3,3`$, the expression on the right is respectively

```math
0,\quad 3A-2,\quad 2-A,\quad 2A-2,\quad 5A-10.
```

For $`A\ge3`$ it is at most $`A^2/2+1/2`$. These formulas give the first upper bound in (7) by direct comparison. For the second, use $`\|A\|\le A`$ up to $`2/3`$, $`\|A\|\le|1-A|`$ up to $`4/3`$, and $`\|A\|\le1/2`$ thereafter.

### Credits at adjacent endpoints

Cut the circle at a point missed by all intervals, which exists because $`D>0`$. Delete intervals of $`S`$ properly contained in others. Write $`R_0`$ for the sum of their lengths. Among the survivors the cyclic orders of centers and of both endpoints agree, since a reversal on the periodic lift would force containment. For successive intervals let $`h`$ be the forward center distance minus the sum of the two radii. The sum of positive gaps is $`\alpha+D_S`$, and the signed sum is $`\alpha+R_0`$. Consequently $`\sum|h|=C-R_0`$.

Give each surviving endpoint at speed $`v`$ the credit

```math
r_v F_k\left(1+\frac h{r_v+r_u}\right)
```

using its neighbor $`u`$. A deleted endpoint gets zero. The losses of the two endpoints at a gap, relative to their radii, sum to at most $`k|h|`$. The total loss including deleted ends is at most $`kC`$, and still at most $`kC`$ after multiplying by any weights in $`[0,1]`$ on the endpoints.

For fixed $`v,u`$, a contributing gap has normalized center distance $`j/A`$ with $`j\ge1`$. The count of representations in Section 2 gives an upper bound $`2r_vg Q_k^*(A)`$ on the credit of speed $`v`$ against $`u`$, counting both directions. For $`k=1`$ this is at most $`(1+u/v)/(2N^2)`$. Sum over $`u\in S`$ and subtract from the initial mass $`1/N`$ of speed $`v`$. Summing these lower bounds on the losses for $`v>m`$ proves (5).

For $`k=2`$ multiply by $`w_v`$. By (7), summing credits and subtracting the initial masses gives

```math
\sum_{v,u\in S}\frac{w_v(1+u/v)}{2N^2}\delta(A)
  \le 2C+\frac{1-\alpha}{2N}\sum_{v\in S}w_v(m/v-1)-\frac\alpha N\sum_{v\in S}w_v=K.
```

The average of the coefficients for $`(v,u)`$ and $`(u,v)`$ is at least $`\sqrt{w_vw_u}/N^2\ge w_vw_u/N^2`$ by the arithmetic-geometric mean inequality. This proves (6).

## 4. Expanding a set of faster speeds

Let $`F`$ be an upper segment of $`V`$ and let $`U=V\setminus F`$ be nonempty. Put $`\gamma=|F|/N`$. Let $`A_s`$ denote the union of the intervals of $`F`$ with radii multiplied by $`s`$, and let $`B_U`$ be the original union for $`U`$. We only need $`s=2`$ from now on. For clarity we keep $`s`$ in the estimates that also hold for $`s=3`$. Write

```math
E_s(F)=\frac1{N^2}\sum_{v,u\in F}\epsilon_s(v,u).
```

We first obtain

```math
\frac{|A_s\setminus A_1|}{s-1}\ge
  \gamma-D_F-\tfrac s2(\gamma^2+E_s(F)). \tag{8}
```

Indeed, $`\sum_{j\ge1}(r-j)_+=\binom r2`$ for integers $`r\ge0`$. After integration, the sum over $`j`$ in (1) gives the unordered pair intersections. Every term grows at least linearly, so the excess at $`j=1`$ can grow beyond its linear contribution by at most the sum of $`P_s-sP_1`$ over unordered pairs in $`F`$. Apply (3) and use $`|A_s|=s\gamma-\int (X_F(t,sd)-1)_+\,dt`$ to get (8).

### An upper bound by reflection

For $`v\in F`$, $`u\in U`$ use the notation of Section 2, so $`x<y`$. For $`q=1,2`$ put

```math
T_{q,x}(z)=\begin{cases}
  (1+z/x)_+ & z\le0,\\[0pt]
  (1-z/(qx))_+ & z>0,
\end{cases}\quad
Q_q(x,y)=\sum_{j\in\mathbb Z} T_{q,x}(j-A),\quad
\delta_q(x,y)=\frac{A-Q_q(x,y)}{y}.
```

Then

```math
0\le\delta_2(x,y)\le\delta_1(x,y),\qquad
\epsilon_2(v,u)\le 1/3+\delta_2(x,y). \tag{9}
```

The first comparison follows from $`T_{1,x}\le T_{2,x}`$ and $`T_{2,x}(j-A)\le F_1(j/A)`$ since $`2x\le A`$. For the second, if $`y\le3x`$, equation (2) gives $`\epsilon_2\le1/3`$. Otherwise $`2x\le A/2`$, so the narrower comparison $`T_{2,x}(j-A)\le F_2(j/A)`$ holds. Thus $`A-Q_2\ge\|A\|`$ by (7). Since $`B=A-2x`$,

```math
\epsilon_2\le\frac{(\|A\|+2x)^2-\|A\|^2}{4xy}
  =\frac{x}{y}+\frac{\|A\|}{y}\le\frac13+\delta_2.
```

Define $`\Delta_q(F,U)=N^{-2}\sum_{v\in F,u\in U}\delta_q(x,y)`$. We claim

```math
\frac{|A_s\setminus A_1|}{s-1}
  \le\frac{D}{s-1}+|A_1\cap B_U|
  +\frac1{2N^2}\sum_{v\in F,u\in U}(1+u/v)-\frac12\Delta_{s-1}(F,U). \tag{10}
```

Here is the reflection argument. Work on the periodic lift to the line. Since $`|A_1|\le1-D<1`$, all components of $`A_1`$ are bounded. Apart from finitely many endpoints, choose for each new point $`t`$ a dilated interval containing it, in a measurable periodic fashion. There are only finitely many intervals per period. The new points outside $`B_U`$ cost at most $`D`$ in unnormalized length. Consider a remaining point to the right of its chosen original interval with center $`c`$ and radius $`r_v`$, where the original interval lies in a component $`[a_0,b_0]`$ of $`A_1`$. Since $`t`$ is a new point, $`t>b_0`$. With $`q=s-1`$ put

```math
t'=b_0-(t-b_0)/q.
```

Then $`0<t-b_0\le q r_v`$, so $`t'\in[(a_0+b_0)/2,b_0]`$. Use the analogous reflection on the left. The two half-components have disjoint interiors and the reflections for each side of each component are injective, with absolute derivative $`1/q`$. They commute with translation by one. Thus all points with $`t'\in B_U`$ cost at most $`q|A_1\cap B_U|`$ in unnormalized length, with no factor for multiplicity of the fast hits.

For the points with $`t'\notin B_U`$, choose any slower interval covering $`t`$. In coordinates scaled by $`\ell`$ about $`c`$, write $`\ell(t-c)=x+w`$, $`0<w\le qx`$, and denote the slower center by $`j`$. Its left endpoint must exceed the reflected point, and the latter is at least $`x-w/q`$ since $`b_0\ge c+r_v`$. Thus

```math
x-w/q<j-y\le x+w.
```

These conditions allow at most the fraction $`T_{q,x}(j-A)`$ of the $`w`$-interval. Summing over the two directions and all lifts, and dividing the lengths by $`q`$, gives at most

```math
2r_vg Q_q(x,y)=\frac{1+u/v-\delta_q(x,y)}{2N^2}
```

for each ordered pair of speeds. This proves (10).

The identity $`|A_1\cap B_U|=D_V-D_F-D_U`$ combines with (8) and (10) at $`s=2`$ to give

```math
\frac1{N^2}\sum_{v\in F,u\in U}(1-u/v)+\Delta_1(F,U)
  \le 2\eta(1+\gamma)+4D-2D_U+2E_2(F). \tag{11}
```

Here $`|U|/N=1+\eta-\gamma`$. Equation (11) holds also for the empty upper segment.

## 5. Extracting a large set with small spread

Starting with $`V`$, delete a fastest speed whenever it exceeds $`R=5/2`$ times the current mean. Call the retained set $`S`$ and put $`H=V\setminus S`$. Use the notation of Section 3 for $`S`$. In particular $`m`$ is its mean. Set

```math
a=\alpha,\quad h=|H|/N=a+\eta,\quad u=1-a,\quad
k=\frac1{|H|}\sum_{v\in H}m/v.
```

Use $`k=0`$ if $`H`$ is empty. The successive means decrease, so every $`v\in H`$ exceeds $`Rm`$ and $`0\le k\le0.4`$. These properties hold after any intermediate deletion as well.

### Controlling the number of deletions

Define

```math
e_H(k)=1-\left(\frac{(Rk-0.172)_+}{0.828}\right)^2,\qquad
e(k)=1-\frac{775}{228}(k-0.172)_+.
```

Then

```math
E_2(H)\le h^2e_H(k),\qquad
  \frac1N\sum_{v\in H}\epsilon_2(v,w)\le h e(k)
  \quad(w\in S,\ w\ge m). \tag{12}
```

Indeed $`f(z)=(1-z)^2/(4z)`$ is decreasing and convex on $`(0,1]`$ with $`f(0.172)<1`$. We can bound $`\min(1,f(z))`$ by 1 up to 0.172 and then by the chord from $`(0.172,1)`$ to $`(1,0)`$. For $`v,v'\in H`$ the ratio $`\min(v,v')/\max(v,v')`$ is at least $`\min(Rm/v,Rm/v')`$. Put $`t_v=(Rm/v-0.172)_+/0.828\in[0,1]`$. The chord saves at least $`\min(t_v,t_{v'})\ge t_v t_{v'}`$. Average and use convexity of the positive part. For the second bound use $`w/v\ge m/v`$, and take the chord from $`(0.172,1)`$ to $`(0.4,0.225)`$ for $`m/v\ge0.172`$.

Put $`s_0=2D_S`$, $`r=a+0.02`$ and

```math
T(a,k)=0.040004+0.04r+2e_H(k)r^2-(1-k)r(1-a).
```

Applying (11) to $`H`$ with complement $`S`$ gives

```math
s_0+\Delta_1(H,S)\le 2\eta(1+h)+4D+2e_H(k)h^2-(1-k)hu\le T(a,k). \tag{13}
```

The last inequality increases $`\eta`$ to $`0.02`$ at fixed $`a,k`$, so $`h`$ increases to $`r`$. The expression is increasing because $`u\le1.02`$ and $`h,\eta\ge0`$. This applies to every intermediate step.

We claim

```math
-0.02\le a<0.057. \tag{14}
```

The lower bound follows from $`h\ge0`$. A first crossing of $`0.057`$ would have $`a\in[0.057,0.099]`$ because each deletion increases $`a`$ by $`1/N\le1/24`$. Yet $`T(a,k)<0`$ throughout that interval. To see this, $`T`$ is convex in $`a`$. At either endpoint use

```math
e_H(k)\le1+t^2-2t(Rk-0.172)/0.828
```

with $`t=0.85`$. The resulting affine expressions are strictly negative at both $`k=0`$ and $`k=0.4`$. This contradicts (13). On the interval in (14) the function $`T`$ is nondecreasing in $`k`$, since its derivative is at least $`r(1-a)-10r^2/0.828\ge0`$.

### Testing every upper segment

For $`v>m`$ in $`S`$ write $`z_v=1-m/v`$ and $`j_v=v/m-1=z_v/(1-z_v)`$. Thus $`P,J`$ are the sums of $`z_v,j_v`$ over these speeds, divided by $`N`$. At termination $`v\le 5m/2`$, so $`j_v\le3/2`$.

Choose any upper segment $`B'`$ of $`S`$ consisting of speeds above $`m`$. Write $`b'=|B'|/N`$, $`P'`$ and $`J'`$ for its contributions to $`P`$ and $`J`$. Take $`F=H\cup B'`$, so $`\gamma=h+b'`$. The first term in (11) is

```math
(u-b')(P'+(1-k)h)+J'(b'-P'+kh).
```

Indeed the sum of $`v/m`$ on $`S\setminus B'`$ divided by $`N`$ is $`u-b'-J'`$, and the corresponding sum of $`m/v`$ on $`F`$ is $`b'-P'+kh`$. By (2) the internal contribution satisfies

```math
2E_2(B')\le (b'+J')(b'-P')-(b')^2=b'(J'-P')-J'P'.
```

For one mixed orientation we have both estimates

```math
\frac1{N^2}\sum_{v\in H,w\in B'}\epsilon_2(v,w)
  \le h b'e(k),\qquad
  \frac1{N^2}\sum_{v\in H,w\in B'}\epsilon_2(v,w)
  \le\frac{h b'}3+T(a,k)-s_0.
```

The first uses (12), the second uses (9) and (13).

Discard $`\Delta_1(F,V\setminus F)`$ and the benefit from $`D_{V\setminus F}`$ in (11). The internal expression $`b'(J'-P')-J'P'`$ cancels exactly. Bound the constant term by $`T=T(a,k)`$ as in (13), and use $`2\eta\le0.04`$, $`h\le r`$ on the coefficient of $`b'`$. This gives

```math
uP'+hkJ'\le B+\lambda b' \tag{15}
```

for each of the two choices

```math
(\lambda,B)=(0.04+r(1-k+4e(k)),T),\qquad
(\lambda,B)=(0.04+r(1-k+4/3),5T-4s_0).
```

The factor four comes from counting both orientations and the factor two in (11).

### A finite certificate for the spread

Let $`b`$ be the number of speeds above $`m`$ in $`S`$ divided by $`N`$. Equations (5) and (15) give

```math
ab+uP/2\le a+s_0,\qquad uP\le B+\lambda b. \tag{16}
```

Use (15) on the upper segment selected by $`u z_v>\lambda`$. It gives $`N^{-1}\sum(uz_v-\lambda)_+\le B`$. Multiply each summand by $`j_v\le3/2`$, use $`z_vj_v=j_v-z_v`$ and discard the positive-part truncation on the left. Hence

```math
u(J-P)\le\lambda J+1.5B. \tag{17}
```

All these tests remain valid when $`\lambda`$ or $`B`$ increases.

For $`0\le x\le a`$, use $`x`$ in place of $`a`$ in the term $`ab`$ of (16). Multiply the two inequalities there by $`2\lambda,2x`$ respectively and add $`(2x+\lambda)`$ times (17). This gives

```math
(2x+\lambda)(1-a-\lambda)J
  \le 2\lambda(a+s_0)+(5x+1.5\lambda)B. \tag{18}
```

We claim

```math
J<0.15,\qquad a+J<0.158. \tag{19}
```

For $`a\le0`$ use the first choice, $`T\le0.040004-0.52r`$ and $`\lambda\le0.04+5r`$. The bound on $`T`$ follows from $`1-k\ge0.6`$, $`r\le0.02`$ and $`u\ge1`$. Using $`b\le u`$ in (16) gives $`uP\le2(s_0+a^2)`$. Thus $`(u-\lambda)J\le3.5T+2a^2<0.15(u-\lambda)`$ on $`0\le r\le0.02`$, by substitution.

Here is a reproducible rational test for $`a\ge0`$. Divide $`[0,0.4]`$ into 32 equal closed strips $`[k_0,k_1]`$ for $`k`$. Test a closed interval $`[x,y]\subseteq[0,0.057]`$ for $`a`$. Put $`\bar T=T(a,k_1)`$ and evaluate the two coefficients $`\lambda_i`$ at $`y,k_0`$. These changes only relax the tests. For the first choice use $`s_0\le\bar T`$ in (18). For the second drop the nonpositive net term in $`s_0`$. A proposed bound $`J<f-ga`$ follows if either of the quadratics

```math
2\lambda_i a+C_i\bar T-(2x+\lambda_i)(1-a-\lambda_i)(f-ga)
```

is strictly negative throughout $`[x,y]`$, with $`C_1=5x+3.5\lambda_1`$, $`C_2=25x+7.5\lambda_2`$. Here $`1-a-\lambda_i>0`$.

For any quadratic $`p`$ the three inequalities $`p(x)<0`$, $`p(y)<0`$, $`4p((x+y)/2)<p(x)+p(y)`$ imply strict negativity throughout the interval by the Bernstein basis. Accept $`[x,y]`$ if $`\bar T`$ passes this test, or if both proposed bounds $`(f,g)=(0.15,0),(0.158,1)`$ pass with some choice of $`i`$ for each. Start with $`[0,0.057]`$ and bisect on failure. Seven bisections along any path suffice. [AuditCell.lean](../DoubleGap/AuditCell.lean) and [AuditCert.lean](../DoubleGap/AuditCert.lean) verify this calculation, including the implication for all real points in the rectangles.

Finally, using $`s_0\le T`$ and (17) for the first choice,

```math
K\le a+a^2+0.15(a+\lambda_1/2)+2.75T<0.094. \tag{20}
```

Here $`\lambda_1=0.04+rL_1`$, $`L_1=1-k+4e(k)`$ and $`a+\lambda_1/2\ge0`$. To check the strict bound, substitute $`a=r-0.02`$, use $`r^2\le0.08r`$ and collect terms. The constant is $`0.090411`$, and the coefficient of $`r`$ is at most

```math
1.22+0.075L_1-2.805(1-k)+0.08(1+5.5e_H(k)+2.75(1-k))\le0.
```

Use the earlier affine upper bound on $`e_H(k)`$ at $`t=0.56`$ and check the endpoints and the break point $`0.172`$.

## 6. A common divisor and the small primes

There is a positive integer $`G`$ such that for every prime $`p`$

```math
\#\{v\in V:G\nmid v\}\le0.042N,\qquad
\#\{v\in V:pG\mid v\}\le a_p N, \tag{21}
```

where $`a_2=0.1001`$, $`a_3=0.108`$, $`a_5=0.156`$ and $`a_p=1/p+0.041`$ for $`p\ge7`$.

### Translation and division

Fix $`Q=p^h`$, $`h\ge1`$. Let $`A=\{v\in V:Q\mid v\}`$, $`W=V\setminus A`$ and write $`q=|A|/N`$, $`a=|W|/N`$ locally. Let $`Y=\sum_{v\in W}c_v f_v`$ for any weights in $`[0,1]`$. For a unit shift $`z=j/Q`$, $`X_A`$ is invariant. If $`X_W(t+z)=0`$, then $`Y(t)`$ is at most $`(X_V(t)-1)_+`$ plus the indicator of $`X_V(t+z)=0`$. If $`X_W(t+z)\ge1`$, then $`Y(t)\le Y(t)X_W(t+z)`$. Integration and averaging give

```math
\int Y\le \langle Y,T_Q X_W\rangle+D_V+D. \tag{22}
```

Taking all weights equal to one and using (4) gives $`a(1-pa/(p-1))\le0.020002`$. Since $`0.021-2(0.021)^2>0.020002`$, symmetry and concavity imply either $`a\le0.021`$ or $`a\ge1-1/p-0.021`$. In the latter case $`q\le 1/p+0.041`$.

We need an additional inequality

```math
q(1-1/p-q)\le p D_V+D. \tag{23}
```

Let $`B`$ be the union for $`A`$ and let $`B'`$ be the union for $`A/p`$, both at phase radius $`d`$. We have $`\mathbf1_B(t)=\mathbf1_{B'}(pt)`$ and $`|B|=|B'|=q-D_A`$. If $`w\in W`$, translation by $`1/p^{\nu_p(w)+1}`$ preserves $`B`$ and cycles the $`p`$ possible arcs for the phase $`wt`$ under $`\|pwt\|\le d`$. Consequently

```math
\int_{B'} f_w=\int_B\mathbf1_{\|pwt\|\le d}
  =p\int_B\mathbf1_{\|wt\|\le d/p}\le p\int_B f_w.
```

On $`B`$ the integral of $`X_W`$ is at most $`D_V-D_A`$. As all but at most $`D`$ of $`B'\setminus B`$ is covered by $`W`$, this gives

```math
|B'\cap B|\ge q-pD_V-D+(p-1)D_A.
```

For the reverse bound consider $`b=v/p`$ for each $`v\in A`$. Intersect the intervals of $`b`$ with those of all $`w\in A`$. For each $`w`$, nonzero center differences contribute at most $`4d^2=1/N^2`$ by the decreasing integral comparison of $`H_1`$ in Section 2 on each side of zero. Indeed their sum is at most $`\gcd(b,w)\operatorname{lcm}(b,w)\int_{\mathbb R}H_1(z)\,dz`$. At a center of $`b`$ the concentric overlaps fit in the interval of $`v`$ there, except possibly when some $`w<v`$ shares that center. There are $`b`$ centers, giving a total base length $`2d/p`$. When an earlier speed shares a center the entire interval of $`v`$ lies in the earlier union. Any extension of the overlap costs at most $`p-1`$ times that interval's length. Summing these extensions over $`v`$ costs at most $`(p-1)D_A`$ by insertion in increasing order. Thus

```math
|B'\cap B|\le q^2+q/p+(p-1)D_A.
```

The two inequalities give (23).

### The exceptional sets can be combined

For each prime choose $`k_p`$ maximal such that $`p^{k_p}`$ divides all but at most $`0.021N`$ speeds. Only finitely many $`k_p`$ are positive. Set $`G=\prod_p p^{k_p}`$. List the nontrivial powers $`Q_i=p_i^{k_{p_i}}`$ in any order. Divide the speeds into classes $`B_i`$ according to the first power that fails to divide them, with the multiples of $`G`$ in a final class.

At each covered time assign the point to the latest class with a hit. For the nonfinal classes write $`Y_i`$ for the assignment indicators, $`b_i=|B_i|/N`$, $`b=\sum b_i`$ and $`b'=\sum\int Y_i`$. Discarded hits cost at most $`D_V`$, so $`b-D_V\le b'\le b`$. Write $`W_i=\{v\in V:Q_i\nmid v\}`$. By (4) there is a unit shift $`z_i`$ of denominator $`Q_i`$ for which

```math
\int X_{W_i}(t)X_{B_i}(t+z_i)\,dt\le 0.042b_i.
```

For $`j>i`$, both $`Y_j(t)`$ and $`Y_j(t+z_j)`$ are invariant under translation by $`z_i`$ because they depend only on hits in class $`j`$ and later classes. Therefore $`Y_i(t+z_i)-Y_i(t)`$ are pairwise orthogonal. Each squared norm is at most $`2\int Y_i`$. On the hole set all $`Y_i(t)`$ vanish, so Cauchy–Schwarz gives

```math
\int_{X_V=0}\sum_i Y_i(t+z_i)\,dt\le\sqrt{2Db'}\le b'/200+100D.
```

On the set where a multiple of $`Q_i`$ hits, the integral of $`Y_i(t+z_i)`$ equals that of $`Y_i(t)`$ by invariance. Such an assignment requires two hits, so the cost summed over $`i`$ is at most $`D_V`$ by disjointness. On the remainder of the covered set use the chosen cross integral. It follows that

```math
b'\le D_V+0.042b+b'/200+100D.
```

Together with $`b\le b'+D_V`$, $`D_V\le0.020001`$ and $`D\le10^{-6}`$ this gives $`b<0.042`$.

### The additional bound at two

At $`Q=p^{k_p+1}`$ we have $`a>0.021`$ by maximality, so $`q\le 1/p+0.041`$. For $`p=3,5`$ use (23) to get $`q\le0.108,0.156`$ respectively. In each case the concave quadratic exceeds $`0.020001p+10^{-6}`$ at both ends of the excluded interval. For $`p=2`$ the same test gives $`q\le0.1001`$ or $`0.3999\le q\le0.541`$. We exclude the latter range, which would imply $`0.45\le a\le0.625`$.

Take $`U=W\cap S`$ and put

```math
t=|U|/N,\qquad l=N^{-1}\sum_{v\in U}(1-v/m)_+,\qquad
r=N^{-1}\sum_{v\in U}(v/m-1)_+.
```

By (19), $`l,r\le0.15`$ and $`a-t+l\le\eta+\alpha+J\le0.178`$. In (22) take $`c_v=w_v`$ on $`U`$ and zero elsewhere, so $`\int Y=t-l`$.

Write $`w(x)=\min(1,x)`$, $`L(x)=(1-x)_+`$, $`R(x)=(x-1)_+`$ and $`f(x,y)=\min(1,(x-y)^2/(4xy))`$. For $`0<x,y\le2.5`$ we use the symmetric estimate

```math
(w(x)+w(y))f(x,y)\le P(x,y)+P(y,x),
  \qquad
P(x,y)=1.48L(x)w(y)+0.3R(x)+0.21L(x)R(y).
```

Here are details for $`x\le y`$. If $`y\le1`$, then $`(x+y)f(x,y)\le1.48(y-x)`$ by using the cap for $`x\le0.19y`$ and $`y^2-x^2\le5.92xy`$ otherwise. Also $`y-x\le(1-x)y+(1-y)x`$. If $`1\le x`$, use $`2f(x,y)\le(y-1)^2/(2y)\le0.3(y-1)`$. If $`x\le1\le y`$, the desired bound is

```math
(1+x)f(x,y)\le1.48(1-x)+0.3(y-1)+0.21(1-x)(y-1).
```

For $`x\le0.172y`$ use $`f\le1`$, substitute $`x=0.172y`$ in the difference between the right side and $`1+x`$, and check the two endpoints in $`y`$ by concavity. Otherwise use

```math
(1+x)\frac{(x-y)^2}{4xy}
  =\frac{(y-1)^2}{2y}+(1-x)\left(\frac y{4x}-\frac{x+2}{4y}+\frac12\right).
```

The bracket is at most $`1.911-0.5/y\le1.48+0.21(y-1)`$, the latter inequality following by completing the square.

Apply this to $`x=v/m,y=w/m`$ for the internal pairs of $`U`$ in (4). For $`U`$ against $`W\setminus U`$ use $`1+f\le2`$. Summing and applying (22) gives

```math
t-l\le(t-l)(2a-t+1.48l)+0.30rt+0.21lr+0.020002.
```

But $`t-l\ge a-0.178`$, $`1-2a+t-1.48l\ge0.75-a`$, and

```math
(a-0.178)(0.75-a)>0.045a+0.21(0.15)^2+0.020002
```

by concavity on $`[0.45,0.625]`$. This contradicts the preceding inequality. Every multiple of $`pG`$ is counted by $`q`$ for $`Q=p^{k_p+1}`$, proving (21).

## 7. The logarithmic greatest common divisor

Keep the speeds of $`S`$ divisible by $`G`$ and form the set $`T=\{v/G:v\in S,\ G\mid v\}`$. Define

```math
M=m/G,\quad \xi=M/N,\quad w(x)=\min(1,x/M),\quad
s=\frac1N\sum_{x\in T} w(x).
```

Here $`M`$ is a scale, distinct from the function $`M(V)`$ of Section 1. Equations (19) and (21) yield

```math
1.02\ge s\ge 1-\alpha-J-0.042\ge0.8,\qquad
x\le 5M/2\quad(x\in T),\qquad
  \frac1N\sum_{x\in T}(1-w(x))\le0.15.
```

At most $`a_p N`$ elements of $`T`$ are divisible by a prime $`p`$. The quantity $`A`$ is unchanged on dividing both speeds by $`G`$, so (6) and (20) give

```math
\frac1{N^2}\sum_{x,y\in T}w(x)w(y)\delta(A(x,y))\le0.094. \tag{24}
```

### A lower bound for shared prime factors

Suppose $`\xi\ge210`$, so $`L=\log\xi\ge5.25`$. Set $`X=\lfloor5M/2\rfloor`$. For primes $`p\le X`$ and $`1\le j\le X`$ write

```math
q_{p,j}=\frac1N\sum_{x\in T,\ p^j\mid x}w(x)\le a_p,\qquad
H=\sum_{p,j}q_{p,j}^2\log p.
```

Expanding each prime exponent as a sum of indicators gives

```math
H=\frac1{N^2}\sum_{x,y\in T}w(x)w(y)\log\gcd(x,y).
```

For $`g=\gcd(x,y)`$ put $`t=(x+y)/(2M)`$, $`a=w(x)`$, $`b=w(y)`$. Then $`g=\xi t/A`$. For $`0<A<16`$ we have $`\log A\le2.01L\delta(A)`$. In $`[3/4,5/4]`$ use $`\log A\le A-1`$, and elsewhere use $`\log A\le4`$ and $`\delta(A)\ge4/9`$. Also

```math
ab\log t\ge ab(1-1/t)\ge ab-(a+b)/2
```

because $`2t\ge a+b`$ and $`4ab\le(a+b)^2`$. Thus

```math
ab\log g\ge Lab(1-2.01\delta(A))+ab-(a+b)/2.
```

This also holds for $`A\ge16`$, since $`2.01\cdot0.498>1`$ and $`ab\le(a+b)/2`$. Summing and using (24) gives

```math
\frac Hs\ge\left(s-\frac{2.01\cdot0.094}{s}\right)L-0.15
  \ge0.563L-0.15. \tag{25}
```

### A multiplicative moment with selected powers omitted

Write $`u_{p,j}=q_{p,j}`$ except that $`u_{p,1}=0`$ for $`p\le19`$. On positive integers define

```math
F(l)=\prod_{p,j:\ p^j\mid l} p^{4.5u_{p,j}},\qquad
H'=\sum_{p,j}u_{p,j}^2\log p,
```

with the same finite index set. Averaging $`\log F(x)`$ with the probability weights $`w(x)/(sN)`$ on $`T`$ gives $`4.5H'/s`$. Set $`c_{p,j}=F(p^j)-F(p^{j-1})\ge0`$ and $`B_p=1+\sum_{j=1}^X c_{p,j}/p^j`$. Then

```math
\sum_{1\le l\le X} F(l)\le X\prod_{p\le X} B_p. \tag{26}
```

Indeed the local factor of $`F(l)`$ at $`p`$ is $`1+\sum_{j:p^j\mid l}c_{p,j}`$. After expanding, each choice of distinct prime powers of product $`d'`$ contributes on $`\lfloor X/d'\rfloor\le X/d'`$ integers.

Write $`A_p=(1-1/p)/(1-p^{-1+4.5a_p})`$. Summing the geometric series gives $`B_p=(1-1/p)\sum_{j\ge0}F(p^j)/p^j\le A_p`$. For $`p\le19`$ omission of the first power improves this to $`B_p\le1+(A_p-1)/p`$. The price of that omission in $`4.5(H-H')/s`$ is at most $`4.5a_p^2\log p/0.8`$ for each such prime.

Put $`C_p=(1+(A_p-1)/p)p^{4.5a_p^2/0.8}`$ for $`p\le19`$ and $`C_p=A_p`$ otherwise. We use the finite bounds

```math
\prod_{p\le2000} C_p\le83<e^{4.45},\qquad
\sum_{p\le j}a_p^2\le
\begin{cases}
  0.0461&j=6,\\[0pt]
  0.112&j=16,\\[0pt]
  0.394&j=700.
\end{cases} \tag{27}
```

Here $`p`$ always runs over primes. To reproduce the calculation, sieve up to 2000 by the primes through 43. Put $`U=10^6`$, $`c=\lceil Ua_p\rceil`$, $`h=\lfloor(2U-9c)/20000\rfloor`$ and $`e=1+\lfloor4500c^2/(8U^2)\rfloor`$. Use $`c/U`$ in the squared sums. Replace $`p^{-1+4.5a_p}`$ by $`t/U`$, where $`t`$ is the least integer with $`p^h t^{100}\ge U^{100}`$. For the extra factor when $`p\le19`$, replace $`p^{4.5a_p^2/0.8}`$ by $`w/U`$ with $`w`$ the least integer satisfying $`w^{100}\ge p^e U^{100}`$. All replacements are upper bounds. [AuditSieve.lean](../DoubleGap/AuditSieve.lean) and [AuditPrimes.lean](../DoubleGap/AuditPrimes.lean) check the arithmetic and the transfer to (27).

For $`p>2000`$ we have $`1-4.5a_p\ge0.81`$. Using $`1-e^{-z}\le z`$ and completing the square gives

```math
\frac{c_{p,j}}{p^j}\le 4.5q_{p,j}\log p\cdot p^{-0.81j}
  \le (0.3q_{p,j}^2+16.875p^{-1.62j})\log p.
```

The sum of the second terms is at most $`0.81`$. Indeed, $`\log x\le x^{0.12}/(0.12e)\le3.09x^{0.12}`$ for $`x\ge1`$. For $`x>2000`$ convexity gives

```math
\frac{\log x}{x^{1.62}-1}\le3.12x^{-1.5}
  \le1.04\big((x-6)^{-0.5}-x^{-0.5}\big).
```

Sum the geometric series over $`j`$ and telescope over each of the two residue classes $`\pm1`$ modulo six. Each contributes at most $`1.04/\sqrt{1994}<0.024`$ before multiplication by $`16.875`$. Thus

```math
\log\prod_{p\le X}B_p + 4.5(H-H')/s \le5.26+0.3H.
```

Finally the $`x`$ are distinct integers with $`x\le X`$ and $`w(x)\le1`$. By concavity of the logarithm and (26),

```math
\frac{4.5H'}s\le\log\left(\frac{1}{sN}\sum_{1\le l\le X} F(l)\right)
  \le L+\log(5/(2s))+\log\prod_{p\le X}B_p.
```

Combining this with (25) and $`0.8\le s\le1.02`$ gives

```math
4.194(0.563L-0.15)\le (4.5-0.3s)H/s\le L+1.2+5.26.
```

This fails at $`L=5.25`$ and the left side grows faster. Thus $`\xi<210`$.

## 8. Finite scales

Give a set of ordered pairs mass equal to the sum of $`w(x)w(y)/N^2`$ over that set. Its full mass is $`s^2`$.

### The intermediate range

Suppose $`2\le\xi<210`$. Pairs with $`3/4\le A\le5/4`$ have mass at least $`s^2-9(0.094)/4\ge0.4285`$ by (24). For these pairs

```math
g=\frac{x+y}{2NA}\le10\xi/3.
```

For $`2\le\xi<5`$ take $`(c,b)=(0.625,0.53)`$ and for $`5\le\xi<210`$ take $`(c,b)=(0.25,0.042)`$. If $`g=1`$ then $`(x+y)/(2M)\le5/(4\xi)\le c`$. Thus

```math
w(x)w(y)\le xy/M^2\le c^2\le2b(1-c)\le b(2-w(x)-w(y)).
```

Summing costs at most $`2b\cdot1.02\cdot0.15`$. For $`g>1`$ the two speeds share a prime at most 16 or at most 700 respectively. By (21) and (27) these pairs add at most $`0.112`$ or $`0.394`$. Both totals are less than $`0.4285`$, a contradiction.

### The smallest scales

Suppose $`\xi<2`$. Consider the saving $`(0.4-\delta(A))_+`$ for each pair. A positive saving implies $`3/4\le A\le5/4`$ and hence $`g\le10\xi/3<7`$. Pairs with $`g>1`$ and positive saving share a prime among $`2,3,5`$, so by (27) their contribution to total weighted saving is at most $`0.4\cdot0.0461`$.

For $`g=1`$, fix $`x`$ and count odd $`y`$. To the left of $`2N-x`$ the saving is at most

```math
\left(0.4-\frac{|y-(2N-x)|}{2N}\right)_+.
```

To the right replace $`2N`$ in the denominator by $`N`$. Count equality on just one side. Among $`m`$ distinct odd integers on one side of a point the distances have sum at least $`m(m-1)`$ by spacing. Apply this to the terms with positive savings. Completing squares, the sum over odd $`y`$ for a fixed $`x`$ is bounded by

```math
\max_{m\ge0}\left(0.4m-\frac{m(m-1)}{2N}\right)
  +\max_{m\ge0}\left(0.4m-\frac{m(m-1)}{N}\right)
  =0.12N+0.4+\frac{3}{8N}\le0.138N.
```

Multiplying by $`w(x)`$ and summing costs at most $`0.138s`$ in normalized mass. For even $`y`$, fix $`y`$ instead. Coprimality forces $`x`$ odd, and the frequency of even $`y`$ is at most $`0.1001`$. Thus

```math
\frac1{N^2}\sum_{x,y\in T}w(x)w(y)\delta(A(x,y))
  \ge0.4(s^2-0.0461)-0.138(s+0.1001)>0.094.
```

The last inequality holds at $`s=0.8`$ and the expression increases thereafter. This contradicts (24), exhausting the possible scales. The theorem follows.

## 9. Race formulation and verification

Let $`w`$ be any chosen runner's velocity and let $`V`$ now be the set of the $`n\ge2`$ other velocities. All velocities are distinct signed integers, and all runners start together. For more than $`10^{-6}`$ of a unit period,

```math
|(v-w)t-k|>\frac{51}{100n}
  \qquad(v\in V,\ k\in\mathbb Z).
```

Indeed, the distinct absolute differences $`|v-w|`$ form a set of size at most $`n`$. If there is only one difference, adjoin an unused positive speed. Apply the theorem to this set. Its size is still at most $`n`$, so the resulting threshold is at least the one displayed. Different observers can use different times.

**Simultaneous isolation.** At some time, more than $`(n+1)/10^6`$ runners have this clearance simultaneously. To see this, integrate the number of runners with the stated clearance over a unit period. The integral is the sum of their individual good-time measures, which exceeds $`(n+1)/10^6`$. Therefore the same strict inequality holds for the count at some time.

The two original statements are [uncovered_gap_double and universal_gap_double](../DoubleGap.lean) in the namespace LonelyRunner. [IntegerRace.goodTimes](../IntegerRace.lean) proves the signed-velocity version and [IntegerRace.simultaneous](../IntegerRace.lean) proves the averaging corollary. The file [Verify.lean](../Verify.lean) restates all four using only the underlying distances and sets, and checks their transitive axiom lists. The formalization uses Lean and Mathlib v4.34.0. Its only axioms are propositional extensionality, classical choice and quotient soundness. Finite inequalities are checked inside Lean. The [verification guide](../docs/verification.md) gives the commands and the map from the paper to the formal modules.

**License.** The [MIT license](../LICENSE) covers the project’s code only. This manuscript is excluded.

## References

[1] Xiyu Hu and Yifan Jing, [Near optimal gap in the Lonely Runner Conjecture](https://arxiv.org/abs/2610.23790), 2026.

[2] Ali Uyar, [An Explicit Universal Lonely Runner Gap of $`2^{-117}`$ and a Machine-Checked Proof in Lean 4](https://aliuyar.dev/math/lonely-runner-universal-gap/), 2026. The companion project uses ten modules from the [original Lean repository](https://github.com/aliuyar1234/verified-math-bounds/tree/446dcfe64dc98fa6cf2015844a116bbc12b0162e/161-lonely-runner-gap/lean/LonelyRunner), with three declarations made public. Uyar’s MIT notice accompanies those sources.

[3] Jiaxuan Ren, *Quantitative Bounds and Local Spectra for the Lonely Runner Problem*, December 2026, research report v1.1. See [G1, A uniform lower bound](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/blob/1e0dd558a77ad718ff046ba786ff756b3c0e71a8/papers/paired-gap.tex) and [G3, Endpoint sums](https://github.com/Jiaxuanren030125/lonely-runner-quantitative-bounds/blob/1e0dd558a77ad718ff046ba786ff756b3c0e71a8/papers/large.tex).
