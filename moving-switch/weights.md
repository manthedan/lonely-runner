# Weights at the moving cutoff

[Main results and proof index](README.md)

Use [the retained band](preparation.md). First, for $`Z\ge1`$,

```math
\sum_{\substack{n\le Z\\n\ {\mathrm{rough}}}}1/n
  \ll 1+\frac{\log Z}{\log Y}.
```

This follows by Mertens' estimate. For $`Z\ge Y`$,

```math
\#\{n: Z/2<n\le Z,\ n\ {\mathrm{rough}}\}
  \ll \frac{Z}{\log Y}. \tag{8}
```

To see this weight by $`\log n=\sum_{p^k\mid n}\log p`$, summing over primes and positive powers. At each complementary rough $`m=n/p^k`$ the prime power sum is $`O(Z/m)`$ by Chebyshev's bound. Divide by $`\log(Z/2)`$ and use the reciprocal estimate. This proves (8) even when $`\log Z/\log R`$ is unbounded. Intervals below $`Y`$ contain no rough integer above one.

## 1. The state

We specify the substitutions in [Fractional switch, State §§1 and 3](../fractional-switch/state.md#1-the-two-displacements). There the signed common factor is our signed $`J/c_*`$, the cutoff is now $`Y`$, and the variables $`L_i,C_{0,i}`$ there are $`M_i,E_i`$ here. The scale factor $`\log N`$ in the state measure is replaced by $`L`$. Use

```math
\begin{gathered}
X=x/g,\quad Y_1=y/g,\qquad X Q_0-Y_1 P_0=1,\\
n_x=P_0 J+Xl,\qquad n_y=Q_0 J+Y_1l,\qquad
v=N(xt-n_x)W/J.
\end{gathered}
```

At fixed $`x,y`$ take

```math
\begin{gathered}
s=(S,l_0,D,v),\qquad l_0\equiv (D M_i V)^{-1}l\bmod g,\\
i=(z_i,a_i,b_i,c_i,B_i),\qquad
d\sigma=\frac{dv}{g S D L}.
\end{gathered}
```

Sum over $`l_0\bmod g`$ and the discrete parameters, with $`|v|\le T/\lambda`$. The state measure has mass $`O_A(\ell^2)`$ at each pair since $`D\le R^{2A}`$ is rough and $`S\le R^{\delta/10}`$.

At a state let $`\mathcal V_i(s)`$ denote the signed $`V`$ giving a selected contribution for $`i`$. Each one fixes the input time modulo one. By the same Jacobian as in the cited calculation, the input measure $`N^2\,dt`$ at extension $`i`$ has density $`w_i/M_i`$ against $`\sigma`$, where

```math
w_i=\frac{L}{W/(S D M_i)}
\sum_{V\in\mathcal V_i(s)}\frac{|S D M_i V|}{W}.
```

For each fixed $`M`$ the sum over $`i`$ with $`M_i=M`$ of these $`w_i`$ is $`O(\ell^2)`$. Indeed at fixed $`M`$ each $`V`$ yields at most one selected input, and $`\lambda W/(S D M)\le |V|\le 2T W/(S D M)`$ with $`|V|>1`$. Apply (8), using $`L/\log Y=\ell^2`$. Also, at the given state all $`M_i`$ occupy a multiplicative range of ratio $`O(R^2)`$ by (5) and $`|V|\asymp W/(S D M_i)`$. Their distinct reciprocal sum is $`O(\ell^2)`$ by (8), since this range has $`O(L)`$ dyadic intervals and $`M_i>1`$.

Therefore for $`F_B=\sum_{i:B_i=B}w_i/M_i`$ we have

```math
\sum_B F_B\ll\ell^4,\qquad
\sum_{x,y}\int\sum_B F_B^2\,d\sigma
  \gg N^2 L^{-j-4\kappa}. \tag{9}
```

For the second estimate the integral of the sum of the $`F_B`$ over all pairs is $`\gg N^2/\ell`$ by the choice of band. Apply Cauchy using (6) and the state mass bound, absorbing $`\ell^4`$ into $`L^\kappa`$.

## 2. Agreement and transfer

Use ordered pairs $`i,i'`$ at the same state and the same $`B`$. Let $`A_{ii'}`$ count $`q\in\mathcal Q`$ not dividing any of

```math
S,x,y,z_i,z_{i'},a_i,a_{i'},b_i,b_{i'},c_i,c_{i'}
```

for which $`a_i/b_i=a_{i'}/b_{i'}\bmod q`$. Keep

```math
a_i b_{i'}\ne a_{i'} b_i,\qquad
(M_{i'},z_i)=1,\qquad A_{ii'}\ge h/2.
```

Then

```math
\sum_{x,y}\int \sum_{B,i,i'}
  \frac{w_i w_{i'} A_{ii'}}{M_i M_{i'}}\,d\sigma
  \gg h N^2 L^{-j-4\kappa}. \tag{10}
```

As in [the agreement bound](../fractional-switch/state.md#4-new-congruences), each individual extension loses $`o(1)`$ in reciprocal prime weight since all entries have polynomial size in $`N`$ and the test primes exceed any fixed power of $`\log N`$. Therefore before restrictions the contribution at a given state and $`B`$ is at least $`(h-o(1))F_B^2`$ by Cauchy over $`q`$ possible residues. The last restriction costs at most $`hF_B^2/2`$.

For the other two restrictions we avoid bounding the full divisor count by a small power of $`R`$. At fixed $`i`$, equal slope implies that $`c_{i'}`$ divides the same nonzero polynomially bounded integer $`a_0 x+b_0 y`$, using the primitive slope $`(a_0,b_0)`$ and primitivity of each normal. Thus $`M_{i'}>1`$ contains a prime above $`Y`$ dividing that integer. In the other excluded case it contains such a prime of $`z_i`$. For any one of these $`O(\log N)`$ primes $`p`$, the sum of $`1/M`$ over all polynomially bounded rough multiples $`M`$ of $`p`$ is $`O((\log N)/p)`$ by the harmonic sum. Hence by §1 the two restrictions, even weighted by $`A_{ii'}`$, cost

```math
\ll \ell^6\,(\log N)^2\,\#\mathcal Q/Y
```

per state, summing also over $`B`$. This decays faster than any negative power of $`\log N`$. This proves (10).

Apply [the fractional switch](../fractional-switch/switch.md) with

```math
J'=\frac{S D M_i M_{i'} r}{B},\qquad
\lambda W/4<J'<\lambda W/2,
```

using primes $`r`$ coprime to all four labels. By (5) and the geometric mean, $`r`$ is in a fixed ratio interval at scale $`W B/(S D M_i M_{i'})`$ between $`R^{\delta/2}`$ and $`R^{2A+3}`$. Thus $`r>Y`$ and there are

```math
\gg W B/(S D M_i M_{i'} L)
```

choices by the prime number theorem, allowing for the $`O(\log N)`$ excluded primes.

For clarity, the finite argument of the cited chapter uses the integral displacement $`B J'`$ with lift class $`D M_i M_{i'} r l_0\bmod g`$. Both extension numerators are integral since $`M_i`$ and $`M_{i'}`$ each occur beside $`D`$ in the new multiplier and the remaining factors of the coefficients are coprime to the respective original multipliers. The latter follows by (5) since these factors divide $`[c_*]u_c`$, with $`u_c\mid x`$. Choose the lift so the numerator at $`x`$ is divisible by $`B`$, using $`(x,B)=1`$. Both extension numerators are then divisible by $`B`$ since $`(B,c_i c_{i'})=1`$, by primitivity and $`B\mid b_i,b_{i'}`$. Divide all numerators by $`B`$, allowing a fractional one at $`y`$, and keep $`v`$ fixed. The errors decrease at $`x,z_i,z_{i'}`$ and the centers are distinct by the determinant test. Formula (16) there holds with $`M_{i'}`$ replacing $`L_j`$, since $`M_{i'}`$ is coprime to $`x`$ by (5) and to $`z_i`$ by construction. Thus $`x,z_i`$ retain their ranks.

By (4), as in [the inherited prime calculation](../fractional-switch/switch.md#2-the-hits-and-the-extra-prime-factors),

```math
\omega(D'_{z_i z_{i'}})\ge h-3H^{9/10}+A_{ii'}
  \ge 7h/5. \tag{11}
```

Give the output $`t'`$ weight $`w_i w_{i'}/B`$ for each transfer. At fixed discrete parameters $`N^2\,dt'=(J'/W)dv/(g W)`$. Summing over $`r`$ in (10) yields

```math
\int\sum_{\mathrm{outputs}}\frac{w_i w_{i'} A_{ii'}}{B}\,dt'
  \gg h L^{-j-4\kappa}. \tag{12}
```
