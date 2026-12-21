# Mixed pairs counted from the low partner

[Statement and proof map](README.md)

Keep the common notation of gain55.md and the low-speed argument in [the low chapter](low.md). Use the ordinary ordered row $`R(x,y)`$ of (3) with $`r=1`$ and the indicated profile. The high speed is primary. With the sums over regular high and regular low speeds we have, for all sufficiently large $`N`$,

```math
\begin{aligned}
  N^{-2}\sum_{\mathrm{high,low}} R_{\mathrm{aux}}
  &\le 0.45h\ell+0.03\ell+0.012,\\
  N^{-2}\sum_{\mathrm{high,low}} R_{\mathrm{main}}
  &\le 0.45h\ell+0.03\ell+0.0074.
\end{aligned} \tag{M1}
```

The strict constants absorb the limiting errors. These estimates concern the mixed pairs before the high-graph corrections are applied.

## 1. A bound per low integer

Write $`u,w`$ for the high and low integers after division by $`G`$. Put $`g=\gcd(u,w)`$, $`x=w/(gN)`$ and $`y=u/(gN)`$. Define

```math
H(x,y)=(R(x,y)-0.45)_+,\qquad
I_g(x)=\int_{4/(3g)}^\infty H(x,y)\,dy.
```

We have $`0<x\le4/(3g)<y`$. For these two profiles $`m_F\le0.636`$ in (36), so $`R(x,y)\le(1+0.636x)/y`$ and $`H=0`$ at $`y\ge5`$. For $`g\ge7`$, $`x\le4/21`$. A positive summand in $`R`$ requires $`y<2j<y+3x`$. If $`y\ge2`$ then $`j\ge2`$ would give $`y>4-3x`$, again making $`H=0`$. Hence at $`g\ge7`$ the support of $`H`$ has

```math
2-3x<y<2.
```


For $`g\le6`$ write

```math
\psi_{210}(v)=\prod_{\substack{p\mid v\\p\mid210}}(1-1/p),\qquad
B_w(t)=\sum_{\substack{g\mid w\\1\le g\le6}}\psi_{210}(w/g) I_g(t/g).
```

Once $`w`$ and $`g`$ are fixed, $`u/g`$ must be prime to $`w/g`$. We can therefore bound the high sum over all integers $`u/g`$ coprime to $`\gcd(210,w/g)`$, of density $`\psi_{210}(w/g)`$. The resulting normalized grid bound is $`B_w(w/N)`$ up to an upper-sum discretization, made explicit below. Charge $`0.03`$ to each selected low integer and sum the remaining positive excess over all possible low integers. Since $`g`$ and $`gp`$ for these $`g,p`$ divide $`P=12600=60\cdot210`$, the coefficients in $`B_w`$ depend only on $`\gcd(w,P)`$. Thus the limiting cost beyond $`0.03\ell`$ is at most

```math
\frac1P\sum_{w\bmod P}\int_0^{4/3} (B_w(t)-0.03)_+\,dt. \tag{M2}
```

For a direct justification with no uniformity issue at $`x=0`$, replace each integral in (M2) by the upper cell calculation below. Every fixed cell in $`y`$ contains its length times $`N\psi_{210}(w/g)`$ admissible integers $`u/g`$ up to $`O(210)`$. Each fixed cell in $`t`$ receives its length times $`N/P`$ lows per residue class, up to $`O(1)`$. The accumulated normalized errors tend to zero for any fixed mesh. Refining the mesh gives (M2) by boundedness and continuity away from the axes.

For $`g\ge7`$ we can discard every selection constraint except coprimality of $`u/g,w/g`$. As in the proof of (L2) the limiting contribution for any fixed $`g`$ is at most

```math
0.608\int_0^{4/(3g)} I_g(x)\,dx \tag{M3}
```

since $`1/\zeta(2)<0.608`$. This summation is legitimate over all $`g`$. Indeed there are at most $`4N/(3g)`$ candidates for $`w/g`$ and at most $`4N/g+1`$ candidates for $`u/g`$ by the support restriction. Since $`g\le4N/3`$ and $`H`$ is bounded there, the normalized contribution from $`g>B`$ is $`O(1/B+(\log N)/N)`$, so one may truncate before taking the limit.

## 2. Integration and the infinite tail

Use $`Q=1536`$ and mesh $`1/(gQ)`$ in $`x,y`$. Cover $`0\le x\le4/(3g)`$ and $`4/(3g)\le y\le5`$ for $`g\le6`$, and the same $`x`$ range with $`2-4/g\le y\le2`$ for $`7\le g\le20`$. For an argument rectangle $`[x,X]\times[y,Y]`$, skip $`2j\le y`$ and $`2j>3X+Y`$. The upper profile value in (3) is largest at $`(x,Y)`$ and the subtracted profile value smallest at $`(X,Y)`$, using zero for the latter if $`Y\ge2j`$. The linear lower bound is smallest at $`(x,y)`$ since $`2j>y`$. At $`x=0`$ use one for the upper profile and zero for the linear lower bound. Divide the sum of the positive parts by $`y`$. The [integer calculation](mixed_low.cpp) rounds upward in millionths, bisecting the second variable until the mesh is reached or the whole interval gives zero excess. For $`g\le6`$ the $`t=gx`$ bins agree, so we compute the upper bounds of (M2) directly in these bins with the exact multiplicities of the 72 divisor classes. The two finite parts, rounded up in millionths, give

```math
\begin{array}{c|rr}
  &\mathrm{auxiliary}&\mathrm{main}\\ \hline
  (M2) &10555&6041\\
  (M3),\ 7\le g\le20&959&818
\end{array}
```


For $`g\ge21`$ write $`X=4/63`$, $`c_*=0.45`$ and $`a=1-c_*(2-X)`$. Only $`j=1`$ can contribute on the support. At $`y=2-x-xt`$, $`0\le t\le2`$, use $`F(t)\ge0.4t`$ by the profile knots. At $`y=2-x+xt`$, $`0\le t\le1`$, use the linear term in (3). These two cases give

```math
H(x,2-x-xt)\le \frac{(a-(0.4-c_*X)t)_+}{2-3X},
  \qquad
H(x,2-x+xt)\le \frac{(a-t)_+}{2-3X}.
```

Integrating the two triangles and using $`\sum_{g>20}g^{-2}\le1/20`$, the remaining sum of (M3) is at most

```math
0.608\frac8{9\cdot20}
  \frac{a^2}{2(2-3X)}
  \left(\frac1{0.4-c_*X}+1\right)<0.000456.
```

Adding the three contributions proves (M1). The [tail and cutoff checks](check_low.py) use rational arithmetic.

## 3. Consequences at $`\eta=0.068`$

Take $`\mu=1.068`$, $`A_0=0.069068`$, $`R_0=0.0684272`$ and $`c=1-2b\ge0.837`$. Perform the two tests of (L3) using the [even-pair refinement](even.md) of the auxiliary estimate and the main bound of (M1). This gives

```math
\begin{aligned}
  0.626h\ell-0.045\ell-0.0127
  &\le A_0(\mu-\ell)+\eta+0.000005-C_L^+,\\
  0.5504h\ell-0.03\ell-0.0074
  &\le h(R_0+0.4746 z)+0.136006-cz-C_L.
\end{aligned} \tag{M4}
```

In particular, for $`\ell>0`$,

```math
z\ge\mu-\ell-
  \frac{ A_0(\mu-\ell)+\eta+0.045\ell+0.012705}{0.626\ell}. \tag{M5}
```

The right side is concave in $`\ell`$, so we can use its minimum at the endpoints of a rectangle.

In fact $`\ell<0.47`$ for all sufficiently large lists of our sequence. For $`0.47\le\ell\le0.6`$ use (M4) and for $`0.6\le\ell\le1.068`$ use (L3). At $`\ell\le0.5`$ we may omit both internal low charges. On the parts starting at $`0.5`$ and $`0.6`$ use $`C_L^+\ge D_*/2-o(1)`$ and $`C_L\ge D_*-o(1)`$, where $`D_*=4\ell/15-41/324`$.

Replace $`c`$ by $`0.837`$ to weaken each second test. Express the two tests as nonpositivity of the left side minus the right side, up to $`o(1)`$. The first difference decreases with $`z`$ and the second increases, since its derivative is at least $`0.837+R_0-0.5504\mu>0`$. Interpolate $`z`$ linearly through

```math
(0.47,0.108),\quad (0.5,0.106),\quad (0.6,0.083),\quad (1.068,0.006).
```

Each difference along its segment is concave in $`\ell`$, as the interpolating slope lies in $`(-1,0)`$. Both are polynomials, so we may evaluate them also where the interpolated value would give $`h<0`$. Their endpoint values all exceed $`0.0003`$, as checked in [the replay](replay.out). At or below the interpolated $`z`$ the first test fails, and at or above it the second fails.
