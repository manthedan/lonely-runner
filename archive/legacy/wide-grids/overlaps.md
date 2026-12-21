# Absolute errors for primitive grids

[Main results and proof index](README.md)

For a bounded real interval $`I`$ and integer $`q\ge1`$ write

```math
A_q(I;x)=\sum_{\substack{a\in\mathbb Z\\(a,q)=1}}
1_I(x-a/q).
```

All translates are counted. The mean on the circle is $`\phi(q)|I|`$, with $`\phi`$ Euler's totient. For two intervals define

```math
E(q,I;r,J)=
  \int_0^1 A_q(I;x) A_r(J;x)\,dx
  -1_{q=r}\phi(q)|I\cap J|-\phi(q)\phi(r)|I||J|.
```

The second term removes pairs using exactly the same rational number on the line. Different integer translates of one center still contribute to the first term after this subtraction.

For finitely many $`q`$ take finite lists of intervals $`I_{qi}\subseteq[-s_{qi},s_{qi}]`$ with weights $`a_{qi}\ge0`$ and assume $`\sum_i a_{qi}\le w`$ for every $`q`$. Write $`H=\sum_{q,i}a_{qi}\phi(q)s_{qi}`$. For every $`0<\epsilon<1`$ we prove

```math
\sum_{q,r,i,j}a_{qi}a_{rj}|E(q,I_{qi};r,I_{rj})|
  \ll_\epsilon w^{1-\epsilon}H^{1+\epsilon}. \tag{1}
```

In particular all individual errors can have arbitrary signs in a weighted sum. The lengths and the numbers of intervals per denominator are unrestricted.

## 1. Bilinear estimates with several radii

Discard terms with zero weight or zero radius. Suppose $`H>0`$. For a pair of terms at denominators $`q,r`$ put

```math
m_{qi}=\phi(q)s_{qi},\qquad L=\operatorname{lcm}(q,r),\qquad
D=L\max(s_{qi},s_{rj}).
```

Let $`\mathcal P`$ be the primes occurring in $`q,r`$ to different exponents. For $`t>1`$ write

```math
L_t=\sum_{p\in\mathcal P,\ p>t}1/p,\qquad
\omega_t=\#\{p\in\mathcal P:p\le t\}.
```

For $`y\ge1`$ we claim

```math
\sum_{\substack{q,r,i,j\\D\le y}} a_{qi}a_{rj}m_{qi}m_{rj}
  \ll_\epsilon y^{1-\epsilon}w^{1-\epsilon}H^{1+\epsilon}. \tag{2}
```

With the additional restriction $`L_t>1/z`$ for $`z>1`$, the bound admits the extra factor $`\exp(-Ct/z)`$ for any fixed $`C>1`$. With the additional restriction $`\omega_t>\nu\log t`$ for fixed $`\nu>0`$, it admits the extra factor $`t^{-C}`$. The implied constants may depend also on $`C,\nu`$ as applicable.

For one radius $`s_q`$ per denominator, unit weights and $`y>1`$, these are [Koukoulopoulos, Maynard and Yang, Propositions 7.1–7.3](https://arxiv.org/pdf/2404.14628v2#page=10). Take $`\psi(q)=qs_q`$ and a cutoff containing the list. Values off the list can be made arbitrarily small. In their notation $`D=\max(r\psi(q),q\psi(r))/(q,r)`$, $`\Psi=2\sum_q\phi(q)s_q`$ in the limit, and the primes in $`\mathcal P`$ divide $`qr/(q,r)^2`$. We use these three estimates directly since the interval theorem there assumes $`\psi\le1/2`$.

For every $`q`$ now put $`\bar s_q=\sum_i a_{qi}s_{qi}/w`$. Order its terms by **increasing** radius. Subdivide $`(0,1)`$ into consecutive intervals of lengths $`a_{qi}s_{qi}/(w\bar s_q)`$ in that order, ignoring endpoints. At parameter $`u`$ the selected term has

```math
s_{qi}\ge u\bar s_q,
```

since the total weight through that term is at most $`w`$. Use independent uniform parameters $`u,v`$ for the two positions even when $`q=r`$. The sum in (2) equals $`w^2`$ times the averaged sum of $`\phi(q)\bar s_q\phi(r)\bar s_r`$ on pairs satisfying the tests with the selected radii. Such pairs satisfy

```math
L\max(\bar s_q,\bar s_r)\le y/\min(u,v).
```

This threshold is strictly above one and the other tests use only $`q,r`$. Apply the one-radius estimates at $`\bar s_q`$ with total mass $`H/w`$, then integrate $`\min(u,v)^{-1+\epsilon}`$ on the unit square. The integral is finite, proving all three assertions.

## 2. Displacements on the entire line

Let $`a\bmod q`$ and $`b\bmod r`$ be independent uniform primitive residues. Put $`C=L(b/r-a/q)\bmod L`$ and $`\rho(c)=L\Pr(C=c\bmod L)`$. Write $`\mathcal E`$ for the other primes dividing $`L`$, which therefore have equal positive exponents in the two moduli. The Chinese remainder theorem gives

```math
\rho(c)=\prod_{p\in\mathcal P}\frac{1_{p\nmid c}}{1-1/p}
\prod_{p\in\mathcal E}\left(u_p+(v_p-u_p)1_{p\mid c}\right),
  \quad u_p=1-\frac1{(p-1)^2},\quad v_p=\frac p{p-1}. \tag{3}
```

For $`p\in\mathcal P`$, a uniform unit at the larger power is translated by a multiple of $`p`$. For $`p\in\mathcal E`$, the difference of two independent uniform units has $`p-1`$ admissible first residues modulo $`p`$ for a difference divisible by $`p`$ and $`p-2`$ otherwise. Higher digits are uniform.

Expand the second product as $`\sum_{d\mid c}\eta_d`$ on squarefree products of primes of $`\mathcal E`$. The coefficients are nonnegative even at two, and

```math
\sum_d\eta_d/d=1,\qquad
\sum_{d\le X}\eta_d\ll (1+\log X)^3\qquad(X\ge1). \tag{4}
```

The first identity is normalization. For the second the sum is at most $`\prod_{p\le X}v_p`$ since $`u_p\le1`$. For $`X\ge2`$ the sum of $`1/p`$ up to $`X`$ is at most $`e\log\zeta(1+1/\log X)\le e\log(1+\log X)`$ by the Euler product and integral comparison. The further terms in $`\log v_p`$ are absolutely summable.

In particular summing (4) on dyadic intervals above $`R\ge1`$ gives $`\sum_{d>R}\eta_d/d\ll (1+\log R)^3/R`$.

Take $`I=I_{qi}`$ and $`J=I_{rj}`$, with enclosing radii $`s=s_{qi}`$ and $`s'=s_{rj}`$. Put $`W(h)=|I\cap(h+J)|`$. Unfolding gives

```math
\int_0^1 A_q(I;x)A_r(J;x)\,dx
  =\frac{\phi(q)\phi(r)}{L}\sum_{c\in\mathbb Z}\rho(c)W(c/L).
\tag{5}
```

Indeed fix one lift of the first numerator, sum over all lifts of the second and integrate on the line. The displacements use the entire congruence class of $`C`$. The term $`c=0`$ occurs only for $`q=r`$ and contributes precisely $`\phi(q)|I\cap J|`$ then.

The function $`W`$ is supported on $`[-2D/L,2D/L]`$, is bounded by $`2\min(s,s')`$, has total variation at most $`4\min(s,s')`$ and integral $`|I||J|`$. Riemann summation with step $`d/L`$ and omission of zero give

```math
\sum_{\substack{c\ne0\\d\mid c}} W(c/L)
  =L|I||J|/d+O(\min(s,s')). \tag{6}
```

The same sum is at most $`8Lss'/d`$ by support and counting nonzero multiples. Thus discarding all exclusions $`p\nmid c`$ in (3) and applying (4) gives for $`t\ge2`$

```math
|E(q,I;r,J)|
  \ll m_{qi}m_{rj}\prod_{p\in\mathcal P}v_p
  \ll m_{qi}m_{rj}(1+\log t)^3 e^{2L_t}. \tag{7}
```

Here we used $`-\log(1-1/p)\le 2/p`$.

For $`D>1/2`$ and $`t\ge \max(2,2D)`$ we have a more precise estimate. No prime above $`t`$ divides a nonzero displacement in the support. Expand the exclusions for primes at most $`t`$ by inclusion-exclusion on divisors $`b`$ of $`\prod_{p\in\mathcal P,\ p\le t}p`$. Use only $`\eta_d`$ with $`d\le2D`$ by support. As $`(b,d)=1`$, apply (6) at $`bd`$. The main term in (5) after omitting $`c=0`$ is

```math
\phi(q)\phi(r)|I||J|
\prod_{p\in\mathcal P,\ p>t}v_p
\sum_{d\le2D}\eta_d/d,
```

by cancellation of the small-prime product. For the errors use (4) and the product bound in (7). As $`\min(s,s')/(Lss')=1/D`$, the tail after (4) gives

```math
\frac{|E(q,I;r,J)|}{m_{qi}m_{rj}}
  \ll (e^{2L_t}-1)
  +e^{2L_t}\frac{2^{\omega_t}(1+\log(2D))^3(1+\log t)^3}{D}.
\tag{8}
```

## 3. Summing all errors

For $`D\le1/2`$ the nonzero sum in (5) vanishes, and (2) with $`y=1`$ pays for the product of the means. For the remaining pairs take dyadic blocks $`y/2<D\le y`$ with $`y=1,2,4,\ldots`$, and set $`t=4y^2`$. Measure all costs on the left of (1) in units of $`w^{1-\epsilon}H^{1+\epsilon}`$.

When $`L_t\le1/y`$ and $`\omega_t\le(\epsilon/10)\log t`$, (8) bounds each error by $`O_\epsilon(y^{-1+\epsilon/2}m_{qi}m_{rj})`$. By (2) the cost is $`O_\epsilon(y^{-\epsilon/2})`$. With $`L_t\le1/y`$ but larger $`\omega_t`$, use (7) and the last version of (2) with $`C=2`$. The cost is

```math
O_\epsilon((1+\log y)^3 y^{1-\epsilon} y^{-4}).
```

For $`1/y<L_t\le1`$ take $`z=2y`$ and use (7) and the second version of (2) with $`C=2`$. This gives the same estimate with $`y^{-4}`$ replaced by $`e^{-4y}`$.

Finally, if $`j_0\le L_t<j_0+1`$ for an integer $`j_0\ge1`$, put $`t'=te^{j_0/4}`$. Since $`t`$ is integral, the reciprocal sum over all integers in $`(t,t']`$ is at most $`j_0/4`$. Thus $`L_{t'}\ge3j_0/4`$. Use (7) at $`t`$, and the second version of (2) with parameters $`t',z=2,C=2`$. The cost uses $`e^{2(j_0+1)-4y^2e^{j_0/4}}`$ in place of $`y^{-4}`$, summable in $`j_0`$ with exponential decay in $`y`$. Summing over $`y`$ proves (1).
