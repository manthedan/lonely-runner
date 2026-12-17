# Why one and four hits cannot account for almost every time

[Main results and proof index](README.md)

Let $`N\ge20`$ and $`V\subset\mathbb Z_{>0}`$ with $`|V|\le N`$. At each center $`k/v`$ on the unit circle choose at most one of the available intervals. The length at speed $`v`$ is $`d_v=2/(Nv)`$. All choices are fixed before sampling uniform $`t`$. Write $`Z_T`$ for the selected count at $`t`$ on $`T\subseteq V`$, $`Z=Z_V`$, and

```math
a=2-\mathbb EZ,\qquad e=\Pr(Z\notin\{1,4\}),\qquad \delta=a+e.
```

The total length removed from the raw list is $`2|V|/N-\mathbb EZ\le a`$.
**Lemma.** Always $`\delta>10^{-12}`$.

The proof is independent of the rational comparison. We give the limiting contradiction as well as finite constants. Assume $`\delta\to0`$ for the limiting argument, or $`\delta\le10^{-12}`$ for the finite one. The inequalities in fact apply to any predetermined subcollection with at most one interval per center.

### Why compare two nearby times?

If the count at both times is one or four, its change cannot be one or two in absolute value. Thus the loss of a single interval must usually be accompanied by another change. We choose the shift so that departures have mean close to $`1/15`$ and show that the accompanying changes would be too rare. First we need that only a small part of the mean is due to arbitrarily fast speeds.

### The same-time deficit

For an ordered speed pair $`v\le w`$ write $`g=(v,w)`$, $`\ell=vw/g`$, $`H=w/g`$. The differences of the two grids run through $`j/\ell\bmod1`$ with multiplicity $`g`$ by the image and kernel of the difference homomorphism. Let $`P_{vw}`$ be the contribution of distinct selected intervals to $`\mathbb E(Z)_2`$ for this ordered pair, with $`(b)_2=b(b-1)`$. Here $`P_{vv}=0`$. Distinct selected intervals have distinct centers. Put $`A=\ell d_v=2H/N`$, $`D=\ell d_w\le A`$. Let $`f`$ be the real overlap kernel for lengths $`A,D`$. Then

```math
P_{vw}\le\frac g\ell\sum_{j\ne0}f(j),\qquad
\Delta_{vw}:=\frac4{N^2}-P_{vw}
\ \ge\ \frac{2g}{\ell}\int_{(A-D)/2}^{(A+D)/2}\{x\}\,dx.
```

Indeed the sum uses real lifts with all integer translates, and nonzero translates of coincident centers have zero overlap. On the positive axis $`f(t)`$ is the integral of $`\mathbf1_{t<x}`$ over the displayed interval. Integrating in $`t`$ weights each $`x`$ by $`x`$, summing over positive integers weights it by $`\lfloor x\rfloor`$ almost everywhere, and $`\int_{\mathbb R}f=AD`$. The fractional-part integral over any interval of length $`D`$ is at least $`(\lfloor D\rfloor+\{D\}^2)/2\ge D\min(1,D)/4`$, by splitting off full periods and placing the remainder at zero.

Thus all deficits are nonnegative. For $`H\le LN`$ they satisfy

```math
\Delta_{vw}\ge\frac{2}{N^2}\min(v/w,1/(2L)).
\tag{1}
```

Use symmetry for the other ordering. The integer inequality $`(b)_2\ge4b-4-2\mathbf1_{b\notin\{1,4\}}`$ gives

```math
\sum_{v,w}\Delta_{vw}
  =4|V|^2/N^2-\mathbb E(Z)_2\le4a+2e\le4\delta.
\tag{2}
```

In particular, for fixed $`L`$ and fixed positive lower bound on the speed ratio, the number of pairs of height $`\le LN`$ is $`o(N^2)`$ in the qualitative argument.

### A dyadic tail estimate

Choose $`q>1`$ by continuity so that

```math
G(x)=N^{-1}\sum_v\min(1,v/(qx)),\qquad G(1)=1/30.
```

At $`q=1`$ the value is $`|V|/N\ge1-a/2`$ and it tends to zero as $`q\to\infty`$. For $`x\ge1`$ set

```math
T=\{v\in V:v>qx\},\quad m=|T|/N,\quad
M=G(x)-m=\frac1{Nqx}\sum_{v\notin T}v,\quad h=\frac2{Nqx}.
```

In sums over complements the ambient set is $`V`$. Let $`F=Z_T`$, $`J=\mathbf1_{Z_{V\setminus T}\notin\{1,4\}}`$, $`E=\mathbf1_{Z\notin\{1,4\}}`$. Denote convolution with the uniform probability density on $`[-h,h]`$ by $`K`$. Then $`F\ge J-E`$, and $`J=1`$ wherever $`F=1`$ and $`E=0`$. The slow count can change only across its interval endpoints. Translating $`J`$ by $`y`$ hence costs at most $`2|y|\sum_{v\notin T}v`$ in $`L^1`$, so $`\|J-KJ\|_1\le2M`$. Consequently

```math
\begin{aligned}
  \int F\,KF
  &\ge\int\mathbf1_{F=1}(KJ-KE)\\
  &\ge\Pr(F=1)-2e-2M\\
  &\ge 2m-a-4m^2-2e-2M.
\end{aligned}
```

The last line uses $`\Pr(F=1)\ge\mathbb EF-\mathbb E(F)_2`$ and the same-time pair bound.

For distinct selected centers the real overlap kernel for lengths $`d_v,d_w`$ convolved with the density on $`[-h,h]`$ is even and nonincreasing on the positive axis. Its derivative there is the difference of the original kernel at $`t+h`$ and $`t-h`$ divided by $`2h`$, which is nonpositive. Its integral remains $`d_vd_w`$, and its support lies in $`[-2h,2h]`$ since $`d_v,d_w<h`$. Calling the convolved kernel $`f_h`$, the nonzero grid sum satisfies $`g\sum_{j\ne0} f_h(j/\ell)\le g\ell\int f_h=4/N^2`$ by monotonicity on each half-line. The diagonal of individual intervals costs at most $`\sum_{v\in T} v d_v^2/(2h)\le m`$. This proves

```math
\int F\,KF\le m+4m^2,\qquad
(1-8m)m\le 2M+a+2e.
```

Since $`m\le1/30`$, we have $`m\le3M+3\delta`$. Each speed $`\le qx`$ contributes exactly half its current summand to $`G(x)-G(2x)`$, including equality at the endpoint. Thus $`G(x)-G(2x)\ge M/2\ge(G(x)-3\delta)/8`$, and

```math
G(2^k)\le(7/8)^k/30+3\delta. \tag{3}
```

### The one prescribed shift

Now take $`s=2/(Nq)`$ and $`T=\{v\in V:\epsilon\le v/q\le R\}`$ with $`0<\epsilon<1<R=2^k`$. Count individual intervals containing $`t`$ only as departures $`B`$ and those containing $`t+s`$ only as arrivals $`C`$. Subscripts denote restrictions by speed. Each event for a fixed interval is a translated interval in $`t`$ of length $`d'_v=\min(s,d_v)`$, up to null endpoints. Thus

```math
z=\sum_v v d'_v=1/15,\qquad
\mathbb EB_{V\setminus T}=\mathbb EC_{V\setminus T}\le b:=2\epsilon+2G(R),
  \qquad \mathbb EB_T\ge z-a-b.
```

If both totals lie in $`\{1,4\}`$ and no change occurs outside $`T`$, then $`B_T-C_T\in\{0,\pm3\}`$, so $`B_T\le (B_T)_2/2+B_TC_T`$. For $`B_T\ge3`$ the first term suffices, and for $`B_T=1,2`$ the difference forces $`C_T\ge1`$. For any nonnegative $`B_T`$, $`B_T-(B_T)_2/2\le1`$, so adding one on the exceptional outcomes suffices. By translation invariance and a union bound,

```math
z-a-b\le\tfrac12\mathbb E(B_T)_2+\mathbb EB_TC_T+2b+2e.
\tag{4}
```

Fix $`L\ge1`$. For $`H>LN`$ use all raw centers for either product. The overlap kernel of any two of the translated intervals has integral $`d'_vd'_w`$ and variation at most $`2\min(d'_v,d'_w)`$. The mesh sum differs from $`\ell`$ times the integral by at most this variation, by summing the oscillations over the mesh cells. This holds for every translation, including near coincidences. The bound per ordered pair is

```math
vw d'_vd'_w+2g\min(d'_v,d'_w)\le vw d'_vd'_w+\frac4{NH}.
```

Thus the combined contribution to (4) is at most $`3z^2/2+6/L`$.

For $`H\le LN`$ the departure pair contributes at most $`4/N^2`$ by inclusion in the same-time hits at distinct centers. For the mixed product the very same interval cannot both leave and arrive, so the center difference is nonzero. Put $`d=\max(d_v,d_w)`$ and $`r=\min(v,w)/q=s/d`$. The difference has a lift of magnitude at most $`s+d<1/2`$. At most $`2(s+d)vw`$ pairs of raw centers qualify, each costing at most $`\min(d_v,d_w)`$. This bounds the mixed term by $`8(1+r)/N^2`$, including equal speeds at distinct centers. Since $`r\le R`$ and the speed ratio is at least $`\epsilon/R`$, (1)–(2) make the combined low-height contribution $`o(1)`$ for fixed $`\epsilon,R,L`$.

Let $`N\to\infty`$, then $`L\to\infty`$, then $`\epsilon\downarrow0`$ and $`k\to\infty`$ in (3)–(4). This forces $`1/15=z\le3z^2/2=1/150`$, a contradiction.

**Finite constants.** Charge $`(10+8r)/N^2`$ for each low-height pair against (1) using ratio $`\ge r/R`$. By (2) the combined charge is at most

```math
2\delta\max\{R(10/\epsilon+8),\ 2L(10+8R)\}.
```

With $`\epsilon=1/500`$, $`R=2^{16}`$, $`L=1000`$, $`\delta\le10^{-12}`$, this is $`<0.0021`$ and (3) gives $`b<0.012`$. In (4) the left side exceeds $`0.054`$ and the right side is below $`1/150+6/1000+0.0021+0.024+2\cdot10^{-12}<0.039`$. Hence $`\delta>10^{-12}`$ also by this proof.

The [finite checks](check.py) use rational arithmetic for these comparisons. The argument uses an average over shifts in the tail estimate and the fixed shift $`s`$ in (4). The two estimates have different hypotheses. In particular, many centers from one very fast speed can be exactly a fixed shift apart. The upper cutoff $`v\le Rq`$ is essential in our fixed-shift bound.
