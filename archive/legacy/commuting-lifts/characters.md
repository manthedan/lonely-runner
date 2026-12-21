# Characters of the affine action

## 1. A complete sum

Write $`e_d(y)=e^{2\pi i y/d}`$, $`U_d=(\mathbb Z/d)^\times`$. For an integer $`a`$ the set

```math
T_a(d)=\{t\bmod d:1+a t\in U_d\},\qquad t\circ s=t+s+a ts
```

is a finite abelian group, with inverse $`-t/(1+a t)`$. Put

```math
D=\prod_{p^e\parallel d}p^{\lfloor e/2\rfloor},\qquad \kappa=d/D.
```

Since $`D\mid\kappa`$, the subgroup $`t=\kappa s`$ has ordinary addition in $`s\bmod D`$. For a character $`\chi`$ of $`T_a(d)`$ write $`\chi(\kappa s)=e_D(Bs)`$.

**Lemma.** With an absolute $`C`$, for every integer $`r`$ we have

```math
\left|\sum_{n,n+a\in U_d}\chi(\bar n)e_d(r n)\right|
  \le C^{\omega(d)}\sqrt{d\,(r,d)\,(r a^2+4B,D)}. \tag{1}
```

Here $`\bar n`$ is the inverse modulo $`d`$, and the final gcd is $`1`$ when $`D=1`$.

Use CRT and fix $`p^e\parallel d`$. Write $`k=\lfloor e/2\rfloor`$ and $`d'=d/p^e`$. In the factor modulo $`p^e`$ the additive frequency becomes $`r\overline{d'}`$, and the character parameter on $`t=p^{e-k}s`$ is $`B\overline{d'}\bmod p^k`$. Indeed on the global subgroup $`\kappa s`$ the local coordinate is $`p^{e-k}(d'/(D/p^k))s`$. Both factors in the last gcd thus change by the same unit. This reduces (1) to a prime power.

For $`p^e\mid r`$ use the length of the sum. If $`p^\nu\parallel r`$ with $`0<\nu<e`$, sum first over lifts of $`\bar n`$ from modulus $`p^{e-\nu}`$. Since the two unit restrictions are fixed on such a fiber, the sum vanishes unless $`\chi`$ factors through $`T_a(p^{e-\nu})`$. In that case one obtains $`p^\nu`$ times the sum with exponent $`e'=e-\nu`$ and frequency $`r'=r/p^\nu`$. Write $`k'=\lfloor e'/2\rfloor`$. The new parameter $`B'`$ satisfies $`B=p^\nu B'\bmod p^k`$ by reduction of the subgroup, since $`k'\ge k-\nu`$. Hence

```math
(r'a^2+4B',p^{k'})\le (ra^2+4B,p^k).
```

The result for a unit frequency implies (1).

## 2. Unit frequency

At $`e=1`$ and $`p\nmid a`$, the map $`t\mapsto 1+a t`$ identifies the group with $`U_p`$. Thus the character factor is a multiplicative character of $`(n+a)/n`$. For nontrivial character use the prime-field mixed Weil bound as in [Cochrane–Granville, (1.4)](https://arxiv.org/pdf/2604.02614#page=2) with linear additive phase, giving $`2\sqrt p`$. For trivial character the sum omits at most two points from a complete nonconstant linear sum. When $`p\mid a`$, the group has ordinary addition and the phase is $`rn+c/n`$ over $`U_p`$. The classical Weil bound for Kloosterman sums gives $`2\sqrt p`$ if $`c`$ is nonzero modulo $`p`$, and the value is $`-1`$ if $`c=0`$.

For $`e\ge2`$ use

```math
\overline{n+\Delta}\circ(\bar n)^{-1}
  =-\Delta/((n+\Delta)(n+a)), \tag{2}
```

where the outer inverse is in the group. At $`e=2k`$, summing over $`\Delta=p^k z`$ at a fixed $`n\bmod p^k`$ gives zero unless

```math
r n(n+a)-B=0\bmod p^k. \tag{3}
```

This follows by orthogonality from (2) and the definition of $`B`$. The number of roots is at most $`C\sqrt{(ra^2+4B,p^k)}`$. Indeed complete the square by taking $`(2r n+r a)^2=r(ra^2+4B)\bmod p^k`$. For any square congruence $`y^2=c\bmod p^k`$, if $`c=0\bmod p^k`$ the solutions are multiples of $`p^{\lceil k/2\rceil}`$. Otherwise $`p^{2i}\parallel c`$ is necessary for some $`i`$ with $`2i<k`$, and after division by $`p^{2i}`$ there are at most four unit square roots modulo $`p^{k-2i}`$. Thus there are at most four classes of $`y`$ modulo $`p^{k-i}`$ and the loss on returning to $`n`$ is bounded, also at $`p=2`$. Multiplication by $`p^k`$ gives (1). For $`e=2k+1`$ and $`p=2`$ sum over $`\Delta=2^{k+1}z`$ instead, leaving the same equation and a bounded additional factor.

Finally take $`e=2k+1`$ and $`p`$ odd, $`k\ge1`$. On the subgroup $`p^k\mid t`$ the map $`t\mapsto L(t)=t-a t^2/2`$ is an isomorphism to ordinary addition, by $`3k\ge e`$ and the unit linear factor in $`L(t)-L(t')`$ after dividing by $`t-t'`$. Write $`\chi(t)=e_{p^e}(C_0 L(t))`$ there, so $`C_0=B\bmod p^k`$. For fixed $`n\bmod p^k`$ and $`\Delta=p^k z`$ the change of phase by (2) is

```math
p^k z\left(r-\frac{C_0}{n(n+a)}\right)
  +p^{2k}z^2\frac{C_0(2n+a)}{2n^2(n+a)^2}\pmod {p^e}.
```

The sum over $`z\bmod p^{k+1}`$ vanishes unless (3) holds. This forces $`C_0`$ to be a unit. If $`p\nmid 2n+a`$ the quadratic Gauss bound gives $`p^{k+1/2}`$ per surviving class, which suffices by the root estimate. If $`p\mid 2n+a`$ the linear coefficient in parentheses must be zero modulo $`p^{k+1}`$. Each such class gives $`p`$ roots of $`r n(n+a)=C_0\bmod p^{k+1}`$ by its vanishing derivative. The number of such classes is therefore

```math
\ll p^{-1}\sqrt{(ra^2+4C_0,p^{k+1})}
  \le p^{-1/2}\sqrt{(ra^2+4B,p^k)}.
```

Multiplying by $`p^{k+1}`$ proves the desired bound. This completes the lemma.

## 3. Simultaneous decomposition

Use normalized $`\ell^2`$ on $`\mathbb Z/d`$, with inner product conjugate linear in the first position. For each $`a,\ell\in\mathbb Z`$ put

```math
(U^{a,\ell}_t b)(j)=b(j+t(a j+\ell)).
```

The operators form a unitary representation of $`T_a(d)`$. Suppose $`b`$ has norm at most one and its additive Fourier support lies in $`U_d`$.

There are nonnegative $`\omega_{j_0,\xi}`$ for $`0\le j_0<\kappa`$, $`\xi\in U_D`$, with sum at most one, **independent of $`a,\ell`$**, giving

```math
\begin{aligned}
  &\left|\sum_{n,n+a\in U_d}e_d(rn)\langle b,U^{a,\ell}_{\bar n}b\rangle\right|\\
  &\qquad\le C^{\omega(d)}\sqrt{d\,(r,d)}
    \sum_{j_0,\xi}\omega_{j_0,\xi}
    \sqrt{(r a^2+4\xi(a j_0+\ell),D)}.
\end{aligned} \tag{4}
```

For $`D=1`$ take a single trivial frequency. In fact decompose on $`j=j_0+\kappa z`$ in the additive modes $`e_D(\xi z)`$ and use the squared norms of these orthogonal components as weights. Only unit frequencies occur by the original support. For $`t=\kappa s`$ the action on such a component is the scalar $`e_D(\xi(a j_0+\ell)s)`$. For each fixed $`a,\ell`$ decompose further by the characters of the full commuting family within each common eigenspace for that subgroup. The total squared projection onto each value of $`B`$ is the sum of the indicated weights with $`\xi(a j_0+\ell)=B\bmod D`$. This gives (4) by (1).

## 4. Average over a lattice

Take an integer box in unimodular coordinates

```math
(a,\ell)=t_1(u,v)+t_2(u',v'),\qquad |t_i|\le L_i,\qquad L_1\ge L_2\ge1.
```

For any $`r,j`$ and any $`\xi`$ coprime to $`D`$, we have

```math
\sum_{(a,\ell)\ {\mathrm{in\ box}}}\sqrt{(r a^2+4\xi(a j+\ell),D)}
  \le C^{\omega(d)}\tau(d)L_2\big(\sqrt D+L_1\sqrt{(r,D)}\big), \tag{5}
```

with an absolute constant factor understood on the right.

Indeed for fixed $`t_2`$ let $`P(t_1)`$ denote the polynomial in the gcd. For $`c\mid D`$, the gcd $`g`$ of $`c`$ with all coefficients is at most $`4(r,c)`$. For primes outside $`u`$ use the leading coefficient $`r u^2`$. For odd primes dividing $`u`$ the linear coefficient $`2r u u't_2+4\xi(u j+v)`$ is a unit, since $`(u,v)=1`$. At $`2\parallel u`$ the leading coefficient suffices, and at $`4\mid u`$ the linear coefficient has valuation two when $`D`$ is even.

Modulo each prime power $`p^k\parallel c/g`$ the polynomial $`P/g`$ has at least one unit coefficient. If the leading coefficient is a unit, completing the square as in §2 puts the roots in a bounded number of classes of modulus at least $`p^{k/2}`$, allowing a bounded factor at $`2`$. Otherwise either the linear coefficient is a unit and any root modulo $`p`$ lifts uniquely, or there is no root. Combining by CRT, the number of $`t_1`$ with $`c\mid P(t_1)`$ is at most

```math
\ll C^{\omega(d)}(1+L_1\sqrt{(r,c)/c}).
```

Sum with weight $`\sqrt c`$ over $`c\mid D`$, then sum over $`t_2`$. This proves (5).
