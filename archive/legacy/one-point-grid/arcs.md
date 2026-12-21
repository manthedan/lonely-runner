# Deleting a frequency at a diagonal frame

[Main results and proof index](README.md)

## 1. Passing to arcs on a circle

Use the density $`f`$ of the main result. In the limiting grid observation consider a real unimodular frame and the candidates from its nonzero integral columns with physical coordinates $`(x,z)`$ satisfying $`x>0`$ and $`|z|\le1`$. For almost every frame we have the following alternative.
* The sum of $`f(x)`$ over all candidates is at least two.
* The sum of $`f(x)`$ over candidates on some one rational line is at least one.

Indeed [the covering inequality](../line-blocking/README.md#3-application-to-a-tight-grid) applies with step one and integral labels. In the limit a hit occurs almost surely, and given the ordinary observation either a rational line is certain or the sum of the line probabilities is at least two. By [the one-column law](../grid-lines/pairs.md#1-horizontal-profiles) and (1) of the main result, the conditional mean of each bit is $`f(x)`$, including at imprimitive columns. Now use the union bound on each line. Neither resulting alternative depends on the ordinary levels. Real frames can be used locally with any specified basis, since the alternatives are invariant under changes of integral basis.

Fix $`0<s_0<s_1<1/2`$, take independent $`s,t`$ uniform in $`[s_0,s_1]`$ and $`[0,1]`$, and take $`u`$ independent uniform in $`(0,\epsilon)`$ where $`0<\epsilon<s_0/2`$. Use the frame

```math
\begin{pmatrix}1&u\\0&1\end{pmatrix}
\begin{pmatrix}s&0\\t/s&1/s\end{pmatrix}.
```

This law is absolutely continuous in real Haar measure since the parameters are smooth coordinates on the positive bottom-right chart. Column $`(m,n)`$ has $`z=(mt+n)/s`$, $`x=ms+uz`$. The candidates are exactly $`m\ge1`$ with $`|mt+n|\le s`$.

The vector of candidate weights converges in mean $`\ell^1`$ as $`\epsilon\downarrow0`$ to that with $`u=0`$. For a fixed column, on its candidate range the derivative in $`s`$ of $`x`$ is $`m-uz/s\ge m/2`$. The range is an interval at fixed $`t,u`$. Thus approximation of $`f`$ by continuous functions in local $`L^1`$ proves convergence for this column. For the tail with $`m>T`$, the possible $`t`$ at each $`m,n`$ have total length at most $`2/m`$, and $`-m-1\le n\le1`$. On the candidate range $`x\asymp m`$ with constants depending only on $`s_0,s_1`$. Integrating in $`s`$ first with the same derivative bound, then in $`t`$, gives the upper bound

```math
O_{s_0,s_1}\left(\int_{x>s_0T/2} f(x)
\sum_{m\asymp x}\frac1m\,dx\right)
```

for the mean tail, uniformly also at $`u=0`$. This tends to zero.

For nonnegative $`\ell^1`$ vectors the alternative above is closed. Both the total and the supremum of line sums are continuous, and a positive supremum is attained. We may therefore set $`u=0`$ in the alternative, for example by taking a subsequence converging almost surely on a common probability space with $`u/\epsilon`$ fixed. Exhaust the range $`0<s<1/2`$.

For almost every such $`s`$, put $`w_m=f(ms)`$, with $`\sum_m w_m<\infty`$. Write

```math
E_m=\{t\bmod1:\|mt\|\le s\}.
```

At a given $`t`$ each active $`m`$ has a unique nearest integer to $`mt`$. Its quotient by $`m`$ modulo one is the center of the active component of $`E_m`$. Two candidates lie on the same rational line exactly when these centers agree. Indeed their real centers differ by at most $`2s<1`$, so equality modulo one suffices.

Thus at almost every $`t`$ either the total active weight is at least two or some one center has active weight at least one.

## 2. The gap argument

Work at such an $`s`$. Take any sublist of the weights with total less than two. At a center $`c`$ the set of times with active weight at least one there, using this sublist, is either empty, the singleton $`c`$, or a closed arc centered at $`c`$. Indeed its available labels satisfy $`mc=0\bmod1`$, and their component arcs are nested by increasing $`m`$. If the running sum of the corresponding weights first reaches one at $`m=K`$, the radius is $`s/K`$. If the sum reaches one only in the infinite limit the radius is zero.

There are only finitely many such nonempty sets, since each must involve a label in a finite prefix whose omitted weight is less than one. Also they are pairwise disjoint. At distinct centers the supporting label sets of weight at least one must intersect, since the sublist has total less than two. But the different components of any shared label are disjoint. Equivalently at an intersection time the two centers would require two disjoint units of active weight.

If the full total were less than two, these disjoint closed sets would cover almost all the circle, hence all of it by closedness. This is impossible by connectedness since every arc has radius less than $`1/2`$. We have proved $`S(s)\ge2`$.

Now take $`s<1/3`$. For any integer $`d\ge1`$ put

```math
I_d=(s/d,(1-s)/d).
```

This interval misses $`E_d`$. A component of $`E_m`$ containing $`I_d`$ must be centered at zero in the real lift, and must have $`m\le ds/(1-s)`$. Indeed a center $`n/m`$ with $`n\ge1`$ would require

```math
\frac{d(n-s)}{s}\le m\le\frac{d(n+s)}{1-s},
```

which forces $`n(1-2s)\le s`$, impossible. A negative center cannot reach any positive point.

Suppose that after deleting one label $`j`$ the remaining weights have total less than two. On $`I_j`$ only these remaining labels are active, so their finitely many disjoint closed sets of center weight at least one cover this interval. Hence one such arc contains the entire interval. By the preceding calculation its center is zero and the first index $`K`$ at which the remaining prefix weight reaches one satisfies

```math
K\le js/(1-s)<j.
```

Consider $`I_K`$ instead. The zero center from the remaining labels cannot have weight one there. Indeed its arc has radius $`s/K`$ and $`I_K`$ is outside this arc modulo one. Nor can any other center from those labels have weight one. Such a center would have to use some remaining label $`m\le K`$ since the remaining tail beyond $`K`$ has weight less than one. But $`0<mt<1-s`$ for those $`m`$ and $`t\in I_K`$, so any hit of such a label is centered at zero.

It follows that $`E_j`$ must cover almost all of $`I_K`$, hence the entire interval. One of its components contains $`I_K`$ by connectedness, forcing $`j\le Ks/(1-s)<K`$. This contradiction proves the last inequality in (3).
