# Intermediate rational arcs with a remainder

[Main results and proof index](README.md)

Use the [planar comparison](plane.md#2-parameters-and-fourier-formula), in the range $`Q_0<\ell(u)\le Q`$. We estimate all terms of (1) containing at least one remainder.

## 1. Repetitions

Take a dyadic band

```math
U/2<\ell(u)\le U,\qquad Q_0<U\le Q
```

also enforcing the lower cutoff $`Q_0`$. Since $`Q^2/(YJ)\to0`$ there is one reduced fraction with

```math
u=\gamma/q+w/(YJ),\qquad q\le U,\quad |w|\le U/q,\quad (\gamma,q)=1.
```

Here $`q\max(1,|w|)=\ell(u)>U/2`$. Each frequency interval of length $`1/J`$ is visited by $`h u`$, $`|h|\le6Y`$, at most

```math
O(1+Y/U) \tag{18}
```

times. Indeed all such $`h`$ visiting a fixed interval have the same residue modulo $`q`$ since the second frequency offsets are at most $`6U/(qJ)`$ and $`U/J=o(1)`$. In that residue class the bound $`O(1+Y/q)`$ suffices if $`|w|\le1`$. Otherwise count using the step $`q |w|/(YJ)`$ in the offsets, giving $`O(1+Y/(q|w|))`$.

## 2. Estimates with at least one remainder

Use now the normalization of [Rational arcs](center.md) with $`\mathcal G_i=(K/\sqrt J)P_i`$, where the functions entering $`P_i`$ are either $`G_{i,x}`$ or $`R_{i,x}`$. Make the change of variable of §1 with factor $`IY/K`$. Split as there by $`d_i=\gcd(h_i,q)`$ and put $`s_i=q/d_i`$. Write the three normalized averages as $`V_i(\theta,\gamma,w)`$ as in that chapter. At least one of them uses a remainder. Our energy sequences $`A_i(s)`$ below are new. The functions $`A_0`$ and $`A`$ of the progression argument are separate.

Use the nonnegative admissible $`Z_i`$ of [the clipping argument](tail.md#2-clipping-and-smoothing), so that at either choice the norm $`W_i`$ satisfies $`W_i^2\le Z_i`$. At a remainder we also have $`W_i\le Z_i/\sqrt L`$. Define

```math
A_i(s)^2=\frac1J\sum_C\sup_{C^+}Z_i,
```

summing over mesh intervals of width $`1/J`$ meeting any circle interval of radius $`6U/(sJ)`$ around a primitive residue of denominator $`s`$. By the argument of (14),

```math
A_i(s)\le H^{o(1)},\qquad
\sum_{s\le S} A_i(s)^2\le H^{o(1)}(1+U S/J)\quad(S\le U).
```

We claim, at fixed $`q,d_i`$, with $`T=\min(Y,U)`$,

```math
\begin{aligned}
  \|V_i\|_2&\le(IY)^{-1/2} H^{\rho+o(1)} A_i(s_i),\\
  |V_i|&\le H^{o(1)}(T d_i)^{-1/2} A_i(s_i),\\
  |V_i|&\le H^{o(1)}\frac{a}{T} A_i(s_i)^2
    \quad\text{at a remainder},\qquad a=\sqrt{J/L}.
\end{aligned} \tag{20}
```

The norm uses Lebesgue measure on $`\theta,w`$ and counting measure on $`\gamma`$ in the chosen band. For the first bound, Parseval in $`\theta`$ at the nonzero frequencies $`h x`$ costs a subpower factor. The squared norm is at most

```math
\frac{H^{o(1)}}{I J Y^2}
\sum_{h}\sum_\gamma\int Z_i(h\gamma/q+(h/Y)w/J)\,dw.
```

For a fixed $`h`$, each reduced primitive center occurs at most $`d_i`$ times. Their neighborhoods in the energy definition are disjoint even after fixed mesh enlargements. The change to the frequency variable costs $`O(J H^{2\rho})`$, so the sum and integral at this $`h`$ cost $`O(d_i J H^{2\rho} A_i(s_i)^2)`$. There are $`O(Y/d_i)`$ choices of $`h`$.

For the pointwise bounds, each individual $`\mathcal G_i`$ at a given $`h`$ is bounded by $`O(K W_i(h u)/\sqrt J)`$ by Cauchy in $`x`$. By (18) the sum of $`Z_i(h u)`$ costs $`O((Y/T)J A_i(s_i)^2)`$. Cauchy on the $`O(Y/d_i)`$ terms now gives the second bound of (20), and $`W_i\le Z_i/\sqrt L`$ gives the last one directly.

## 3. Summation

As in [the original summation](center.md#3-larger-denominators), require $`e_0=\gcd(d_1,d_2,d_3)\mid kB`$ by short-angle orthogonality, since the full short circle is used. Split $`D_i/2<d_i\le D_i`$ dyadically with $`D_1\ge D_2\ge D_3`$ after permutation, and put $`P=U^2/J`$. For each $`i`$ the sum over the band obeys

```math
\sum_{q,d_1,d_2,d_3} A_i(q/d_i)^2
  \le H^{o(1)}(D_i+P).
```

Indeed a fixed $`s_i`$ gives at most $`D_i`$ choices of $`q`$ and then $`H^{o(1)}`$ divisor choices, with $`s_i\le 2U/D_i`$.

Use $`\theta_*=\Delta/10`$. If $`D_1\le U H^{-\theta_*}/a`$, apply the last estimate of (20) at a remainder and the norm bounds at the other two positions. The cost including $`IY/K`$ is at most

```math
H^{2\rho+o(1)}\frac aT(D_1+P)
  \le H^{2\rho+\xi+o(1)}
  \left(H^{-\theta_*}+\frac U{\sqrt{JL}}\right)
  =O(H^{-2c})
```

since $`U/T\le H^{\xi+o(1)}`$ and $`U/\sqrt{JL}\ll H^{\xi-\Delta/4+o(1)}`$.

If $`D_1>U H^{-\theta_*}/a`$, use the second estimate of (20) at the first position and the norms at the others. For $`D_3\le U^{9/10}`$, Cauchy–Schwarz on $`A_2,A_3`$ yields cost at most

```math
\begin{aligned}
  H^{2\rho+o(1)}
    \sqrt{\frac{(D_2+P)(D_3+P)}{T D_1}}
  &\ll H^{2\rho+\xi/2+o(1)}
    \left(U^{-1/20}+\sqrt{U/J}+
    H^{\theta_*/2}\sqrt a\,U/J\right)\\
  &= O(H^{-2c}).
\end{aligned}
```

Indeed $`U\ge H^{3/8}`$, $`U/J\le H^{\xi-\Delta}`$ and $`\sqrt a\,U/J\ll H^{\xi-5\Delta/8+o(1)}`$. When $`D_3>U^{9/10}`$ we have $`e_0\ge d_1d_2d_3/q^2\gg U^{7/10}`$. By divisibility of $`kB`$ this leaves $`U^{3/10}H^{o(1)}`$ choices of $`q`$. Hence the cost by the individual energy bound is

```math
H^{2\rho+o(1)} U^{3/10}/\sqrt{T D_1}
  \ll H^{2\rho+\xi/2+o(1)} U^{-13/20}=O(H^{-2c}).
```

These errors suffice after all the subpower summations.
