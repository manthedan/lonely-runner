# A cap from two displacements

[Main results and proof index](README.md)

We prove the exceptional triple estimate used in [the progression argument](README.md). Use the [limiting counts and moment identities](../rank-cutoff/counts.md#1-two-times) with no classes yet selected. The total count at one endpoint is $`X`$, with $`3/2\le M=\mathbb E X\le2`$. Write

```math
c=19/3,\qquad \alpha=73/144,\qquad
B_c(x)=x(x-1)\min(c,(x-2)_+).
```

## 1. Two prices on the endpoint count

For integers $`x\ge1`$ put

```math
P(x)=\frac{52(1-x)+19x(x-1)}3,\qquad
\psi_1(x)=2\,1_{\{x=2\}},\qquad
\psi_2(x)=\frac83\,1_{\{x\notin\{1,4\}\}}.
```

Then

```math
P(x)+\psi_1(x)+\psi_2(x)\le B_c(x).
```

Indeed for $`1\le x\le8`$ the difference $`B_c(x)-P(x)`$ is $`(x-1)(x-4)(3x-13)/3`$, giving equality through five and a larger difference at six through eight. From nine on the difference is $`52(x-1)/3`$.

Use a displacement of mass $`s\in(0,1)`$. At the two times let $`A`$ count common intervals, $`B`$ departures and $`C`$ arrivals. Then $`x=A+B`$ and $`y=A+C`$ are both positive and have the law of $`X`$. Write $`u=B+C`$. We claim the pointwise bounds

```math
\begin{aligned}
  \frac{\psi_1(x)+\psi_1(y)}2&\ge
    \frac{5-A}{2}u-u^2-BC,\\
  \frac{\psi_2(x)+\psi_2(y)}2&\ge
    \frac23u(3-u)-\frac43 BC.
\end{aligned}
```

Both right sides are nonpositive for $`u=0`$ or $`u\ge3`$. For $`u=2`$ the first is $`1-A-BC\le0`$ because $`A=0`$ would force $`B=C=1`$. For $`u=1`$ we have $`A\ge1`$, and the first right side is positive only for $`A=1,2`$. Then one of $`x,y`$ is two and the right side is at most one. Finally the second right side at $`u=1,2`$ is positive only if $`BC=0`$. The endpoints then differ by one or two, so at least one lies outside $`\{1,4\}`$, giving the needed $`4/3`$.

The three means are $`M-s,s,s`$ and the second factorial moments are the corresponding products. Thus $`\mathbb E u^2=2s+4s^2`$, $`\mathbb E Au=2s(M-s)`$ and $`\mathbb E BC=s^2`$. Taking expectations gives

```math
\mathbb E\psi_1(X)\ge (3-M)s-4s^2,\qquad
\mathbb E\psi_2(X)\ge (8/3)s-4s^2.
```

Use $`s=1/8`$ in the first bound and $`s=1/3`$ in the second. This is legitimate because the one-time law is the same at both displacements. Since $`\mathbb E[X(X-1)]=M^2`$, writing $`\Delta=2-M`$ gives

```math
\begin{aligned}
  \mathbb E B_c(X)
  &\ge \frac{52(1-M)+19M^2}3+\frac{3-M}8-\frac1{16}+\frac49\\
  &=8-6(M-1)\Delta+\alpha-\frac{15}8\Delta+\frac13\Delta^2.
\end{aligned} \tag{1}
```

## 2. The exceptional weight

Write $`r=r_L+r_H`$ for twice the limiting structural proportion, with $`r_L,r_H`$ from horizontal dimensions at most $`127`$ and at least $`128`$ respectively. Thus $`5/9<r<1`$. In the successive fixed finite approximations let $`P_*`$ be the lower limit of the expected weight of low-dimensional exceptional triples, assigning each ordered triple of distinct hits the weight $`\min(1,c/(n-2))`$ at total count $`n\ge3`$. We use the fresh elections, centered uniform-time counts and rank tests of [the capped cubic estimate](../rank-cutoff/counts.md#3-a-capped-cubic). Its proof applies unchanged to this positive real cap. The sum over all ordered triples is $`B_c(n)`$, the total completion weight for any ordered pair is at most $`c`$, and the bound by one on each weight and the Fatou passage are unchanged. In particular the version there retaining the actual exceptional weight gives

```math
\mathbb E B_c(X)
  \le 8-6(M-1)\Delta-3\Delta r + P_*+e r_H^2,
  \qquad e=607/100000.
```

By (1),

```math
P_*+e r_H^2\ \ge\
\alpha+(3r-15/8)\Delta+\tfrac13\Delta^2
\ >\ \alpha r.
```

For the last inequality subtract $`\alpha r`$ and interpolate in $`r`$. The difference is nonnegative at $`r=1`$ and strictly positive at $`r=5/9`$, where it is at least $`4\alpha/9-5/48`$ since $`0\le\Delta\le1/2`$. This proves

```math
P_*>\alpha r-e r_H^2\ge\alpha r_L.
```

Only the constants and moment identities in the capped cubic estimate are used. In particular the integer and continuous parameter checks for positive selected mass are unnecessary for this calculation.
