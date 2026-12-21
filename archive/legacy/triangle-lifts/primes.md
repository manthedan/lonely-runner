# Prime dilations force a short rational approximation

## 1. Statement

Take

```math
N^\delta\le H\le N^{1-\delta},\qquad
d=H^2 N^{o(1)},\qquad
P=N^{p+o(1)},\qquad M=H/P,\qquad V=N/H
```

with $`0<\delta<.1`$, $`0<p<\delta/1000`$ fixed. Write $`\lesssim`$ for subpower losses. Let

```math
\begin{aligned}
  F(\theta)&=\frac1N\sum_{u\in(Nh/2,Nh]} f_u e(u\theta),\\
  \mathscr B(\theta)&=\sum_{\pi\in[P,2P]} a_\pi\sum_n\psi(\pi n/H)F(\pi n\theta),\\
  \mathcal L_d A(x)&=\frac1d\sum_{j\bmod d}|A((x+j)/d)|.
\end{aligned}
```

Use arbitrary subpower weights $`|f_u|,|a_\pi|\lesssim1`$, $`h^{\pm1}\lesssim1`$, smooth tests $`\psi`$ supported in a fixed compact subset of $`(0,\infty)`$ with all fixed derivatives bounded up to subpowers, and primes $`\pi`$ coprime to $`d`$.

Suppose $`d=A_0 B_0`$ where $`(A_0,B_0)=1`$ and $`A_0,B_0=H N^{o(1)}`$. For any $`x`$ put

```math
\mathcal C_{A_0,B_0}\mathscr B(x)=\sup_{|b|,|b'|\le1}
  \left|\frac1d\sum_{j\bmod d} b(j\bmod A_0)b'(j\bmod B_0)
\mathscr B((x+j)/d)\right|.
```

This is a cut norm on the two coordinates, bounded by $`\mathcal L_d \mathscr B(x)`$.

**Theorem.** Uniformly in $`x`$ we have $`\mathcal C_{A_0,B_0}\mathscr B(x)\ll N^{-c}`$ for some $`c>0`$ depending on $`\delta,p`$.

The product modulus gives a strong uniform bound on the shorter multiplier sum by itself. Combining this with its integrated square leaves very few possible cells for the dilated points.

## 2. Uniform and averaged lift bounds

First separate the weight into a bounded prime weight and a smooth multiplier test $`\phi(n/M)`$. For

```math
G(\theta)=\sum_m\phi(m/M) F(m\theta)
```

write $`\mathbf G(y)=(G((y+j)/d))_{j\bmod d}`$ with normalized $`\ell^2`$ norm. We have

```math
\sup_y\|\mathbf G(y)\|\lesssim1/P,\qquad
  \sup_y\|\mathbf G'(y)\|\lesssim V/P^2,\qquad
\int_0^1\|\mathbf G(y)\|^2\,dy\lesssim1/(PV). \tag{1}
```

For the first bound, orthogonality in $`j`$ groups the terms by the residue of $`m u\bmod d`$. Each residue allows at most $`\lesssim 1+M N/d\lesssim V/P`$ products, each of subpower multiplicity. Cauchy in these classes gives squared norm $`\lesssim(V/P)(M/N)\lesssim P^{-2}`$. A derivative costs $`\lesssim V/P`$ because its factor is $`2\pi i m u/d`$. For the integral, ordinary Parseval uses only the divisor multiplicity.

For clarity, separation is harmless in a contradiction sequence. Expand $`\psi(zt)`$ in a Fourier series after multiplying by fixed smooth cutoffs on a rectangle in $`z=\pi/P,t=n/M`$. Use cutoffs equal to one on the required ranges and restore the compact ranges by outer cutoffs. The coefficients have rapid decay up to subpowers. Each mode without its coefficient gives $`\mathcal L_d \mathscr B(x)\lesssim1`$ by the first bound of (1), the triangle inequality and the permutation of lifts under each $`\pi`$. This estimate uses only suprema of the tests.

Suppose $`\mathcal C_{A_0,B_0} \mathscr B(x)\gtrsim1`$ for some $`x`$ along a sequence. The preceding bounds let us retain a separated term with subpower mode indices and the same lower bound up to subpowers. Indeed modes beyond a sufficiently large subpower have negligible total contribution by any fixed sufficiently high order of decay. Thus the selected $`\phi`$ has subpower derivative bounds. For the dilation by $`\pi`$, the lift index changes by $`j\mapsto\pi j+\lfloor\pi x\rfloor`$. This permutes each of the two coordinates separately, preserving the class of test products in $`\mathcal C_{A_0,B_0}`$. The triangle inequality gives $`\sum_\pi\mathcal C_{A_0,B_0} G(\pi x)\gtrsim1`$ and (1) then gives

```math
\mathcal C_{A_0,B_0} G(\pi x)\gtrsim1/P \tag{2}
```

for $`\gtrsim P`$ distinct primes at fixed subpower thresholds.

## 3. A common cell

The points $`y=\pi x\bmod1`$ in (2) lie in subpower many intervals of length at most $`P/V`$. Indeed by (1), each such point retains $`\|\mathbf G\|\gtrsim1/P`$ on an interval of radius $`\gtrsim P/V`$, choosing a sufficiently small subpower factor. A maximal separated selection therefore has subpower size by the integral bound there. Consequently $`\gtrsim P`$ primes put $`\pi x`$ in a single interval of length $`O(P/V)`$.

Among these primes two differ by $`1\le q\lesssim1`$, yielding $`x=a/q+z`$ with $`|z|\ll P/V`$. Two also differ by $`b\gtrsim P`$. Since $`q b |z|\lesssim P^2/V`$ is small by a power, the inequality $`\|b x\|\ll P/V`$ forces $`b a/q`$ integral and $`|b z|\ll P/V`$. Hence $`|z|\lesssim1/V`$. Taking any one of these primes in (2), we have a point

```math
y=c/q+z',\qquad q\lesssim1,\qquad |z'|\lesssim P/V,
  \qquad \mathcal C_{A_0,B_0} G(y)\gtrsim1/P. \tag{3}
```

## 4. Absorbing the rational denominator

Fix bounded factors $`b_1,b_2`$ of modulus at most one witnessing (3), writing $`b_j^*=b_1(j\bmod A_0)b_2(j\bmod B_0)`$. Split the labels and multipliers by the exact divisors

```math
g=(u,dq),\qquad k=(m,dq).
```

There are subpower many choices. On any one piece the first bound of (1) improves to $`\lesssim1/(P\sqrt{g k})`$ by using only $`O((Nh/g)(M/k))`$ pairs in Cauchy, with the same maximal multiplicity as before. Thus we may fix $`g k\lesssim1`$ retaining magnitude $`\gtrsim1/P`$ in this linear form.

Write $`u=g v`$, $`m=k n`$, $`M'=M/k`$,

```math
Q=dq/(dq,g k),\qquad J=g k/(dq,g k).
```

Here $`(J,Q)=1`$ by cancellation. The supports force $`(v,dq/g)=(n,dq/k)=1`$, so both are units modulo $`Q`$. The extra restriction on $`n`$ has the form $`(n,E)=1`$ with $`E\lesssim1`$ since $`dq/k\mid g Q`$.

Factor $`Q=A B`$ by assigning each full prime power to $`A`$ if its prime divides $`A_0`$, and to $`B`$ otherwise. In particular

```math
(A,B)=1,\qquad A\mid q A_0,\qquad B\mid q B_0,\qquad
A,B=H N^{o(1)}.
```

The size assertion follows from the two upper bounds and $`Q=H^2 N^{o(1)}`$. Use $`e_L(z)=e(z/L)`$. For units $`r\bmod Q`$ the rational additive test is

```math
\begin{aligned}
  T(r)&=\frac H d\sum_{j\bmod d} b_j^* e_Q((c+j q)J r)\\
  &=H T_A(r\bmod A) T_B(r\bmod B),\\
  T_A(t)&=\frac1{A_0}\sum_{j\bmod A_0}
    b_1(j)e_A((c+j q)J\overline B\,t).
\end{aligned} \tag{4}
```

Use $`B,B_0,b_2,\overline A`$ for $`T_B`$. Indeed $`A\mid q A_0`$ ensures that the first additive factor depends only on the first lift coordinate. The corresponding statement holds for the other factor, including at primes newly introduced by $`q`$. Thus the Chinese remainder theorem gives (4) even when $`q`$ shares primes with $`d`$.

Expand $`T_A=\sum_{\chi\bmod A}X_\chi\chi`$ on the unit group, and $`T_B=\sum_{\rho\bmod B}Y_\rho\rho`$. The coefficients satisfy

```math
\sum_\chi |X_\chi|^2\lesssim A^{-1},\qquad
|X_{\chi_0}|\lesssim A^{-1}, \tag{5}
```

and the same bounds with $`B,Y`$ for the other side. Here $`\chi_0`$ is the principal character. Indeed the frequency map $`j\mapsto(c+j q)J\overline B\bmod A`$ has multiplicity $`A_0(A,q)/A\lesssim1`$. Use normalized multiplicative Parseval, then additive Parseval over all $`t\bmod A`$, to get the square bound. For the principal mean, each frequency $`r`$ costs at most $`(r,A)`$ in the sum over units by the Ramanujan sum identity, and $`\sum_{r\bmod A}(r,A)\le A\tau(A)`$. Dividing by $`A_0\varphi(A)`$ gives (5).

## 5. Contradiction by the row estimate

The retained linear form becomes

```math
\frac1{N H}\sum_{v,n}
f_{g v}\phi(n/M') T(v n) e(g k n v z'/d), \tag{6}
```

with the restrictions above. The real phase in the compact variables $`v/(Nh/g)`$ and $`n/M'`$ has subpower derivatives since $`N h M |z'|/d\lesssim1`$. Separate it by a smooth Fourier series as in §2.

The terms before their coefficients have magnitude $`\lesssim1/P`$ at arbitrary modes. Indeed in the original average over $`j`$ the phase depending on the lift index is $`e_d(j m u)`$, so the first bound of (1) applies directly after any bounded changes of the two separate weights. Thus we can retain a single separated term of size $`\gtrsim1/P`$ with subpower derivative bounds.

Expand (4). The separated form is

```math
M'\sum_{\chi,\rho}
X_\chi Y_\rho F_{\chi,\rho}\lambda_{\chi,\rho}
```

with the matrices in [Rows](rows.md) at length $`M'`$. Absorb all restrictions on $`v`$ into its weight, which has the allowed support and magnitude. The restrictions on $`n`$ are the unit condition modulo $`Q`$ and the extra coprimality in §4.

The pair of principal characters costs $`\lesssim M'/Q`$ by (5). The rest have total magnitude

```math
\lesssim M' (A B)^{-1/2} N^{-\delta/100}
```

by (5) and [Rows (5)](rows.md#4-entrywise-multiplier). Since $`M'/\sqrt Q\lesssim1/P`$, this contradicts the lower bound and proves the theorem.
