# Fourier coefficients at distinct centers

[Main results and proof index](README.md)

For real $`x`$ put $`e(x)=\exp(2\pi i x)`$. Say an integer or a real number is polynomial if its absolute value is $`N^{O(1)}`$ along the sequence in use. A positive quantity is superpolynomial if it exceeds every fixed power of $`N`$ eventually. A rational is of polynomial height if its numerator and positive denominator in lowest terms are polynomial. In arguments by contradiction we pass to subsequences where each of finitely many positive parameters in question is polynomial or superpolynomial. A negligible error in this chapter is $`O_D(N^{-D})`$ for every fixed $`D`$.

## 1. Pair and torus integrals

Take distinct positive integers $`v=ga,w=gb`$ with $`(a,b)=1`$, $`A=\max(a,b)`$ and $`a,b\asymp A`$. Give their hits

```math
N(vt-m)\in I,\qquad N(wt-n)\in J
```

a weight $`\psi((m,v),(n,w))`$ of absolute value at most one. The intervals $`I,J`$ lie in a fixed bounded range. We assume the weight vanishes at equal centers $`m/v=n/w`$ modulo one. Use integral frequencies $`f`$ with $`|f|/v`$ polynomial. Write $`C(f)`$ for the integral of the weighted pair indicator against $`e(ft)`$ on the circle.

Take any integers $`u_v,u_w`$ and replace $`vt,wt`$ by $`v(t+u_v z),w(t+u_w z)`$ respectively with $`t,z`$ independent uniform on the circle. Keep the same intervals, numerator weights and test $`e(ft)`$. Write $`C'(f)`$ for this integral.

**Comparison.** Suppose $`f\ne0`$, and whenever

```math
f=\lambda v+\mu w \tag{1}
```

for rationals of polynomial height we have

```math
\lambda v u_v+\mu w u_w=0. \tag{2}
```

We require this implication on every subsequence for all sufficiently large indices there. Then $`C(f)-C'(f)`$ is negligible.

For $`u_v=u_w\ne0`$ the second integral vanishes, by the change $`t\mapsto t-u_v z`$. If both integers are zero we have equality. When $`u_v\ne u_w`$, there is exactly one real pair $`(\lambda,\mu)`$ satisfying (1) and (2). In this case $`C'(f)=0`$ unless $`s=\lambda v`$ and $`t'=\mu w`$ are integers. Otherwise, with $`m,n`$ independent uniform residues modulo $`v,w`$, respectively, it equals

```math
\frac1{N^2}
\mathbb E_{m,n}\big[\psi((m,v),(n,w))e(\lambda m+\mu n)\big]
\int_I e(\lambda x/N)\,dx\int_J e(\mu y/N)\,dy. \tag{3}
```

Indeed the map $`(t,z)\mapsto(t+u_v z,t+u_w z)`$ preserves Haar measure. A character survives averaging on its kernel precisely for integral $`s,t'`$ as above, and is then $`e(s(t+u_v z)+t'(t+u_w z))`$. Integrate on the two coordinates separately.

If (3) is at least an inverse polynomial in absolute value, $`\lambda,\mu`$ have polynomial height. The integrals bound their magnitudes since an interval integral at nonzero frequency $`\lambda/N`$ is $`O(N/|\lambda|)`$. The expectation is a discrete Fourier coefficient of a function bounded by one and invariant under independent multiplication of the two residues by units. By Parseval its absolute value is at most

```math
(\varphi(D_1)\varphi(D_2))^{-1/2}, \tag{4}
```

where $`D_1,D_2`$ are their respective reduced denominators. Indeed the unit orbit has precisely this product number of characters before taking the inverse square root. Use $`\varphi(D)\ge\sqrt{D/2}`$.

## 2. Displacements and a common character

Write $`L=gab`$ and choose integers $`\alpha,\eta`$ with $`a\eta-b\alpha=1`$. For displacement $`d=an-bm`$ modulo $`L`$, all pairs are given once by

```math
m=\alpha d+a k,\qquad n=\eta d+b k,\quad k\bmod g.
```

Put $`q=g/(f,g)`$, $`\theta=f\alpha/v`$ and

```math
V(d)=\mathbb E_{k\bmod g}\psi((m,v),(n,w))e(f k/g).
```

Both $`V(d)`$ and $`e(\theta d)`$ have period $`L`$. With $`R=A/N`$ and

```math
F(s)=\int_I e(f x/(Nv))\,1_J((b x-Ns)/a)\,dx,
```

we obtain

```math
C(f)=\frac1{Na}\sum_{d\in\mathbb Z\setminus\{0\}}
V(d)e(\theta d)F(d). \tag{5}
```

Indeed at the first center use $`t=(m+x/N)/v`$. Only displacements $`|d|\ll R`$ occur, with the nearest signed representative unique for large $`N`$. The summand at zero vanishes by assumption. The function $`F`$ has bounded support in $`[-O(R),O(R)]`$, bounded height and bounded total variation independent of $`f`$, the last by integrating the variation of the translated interval indicators.

We have the uniform bound

```math
|V(d)|\le 8^{\omega(q)}/q. \tag{6}
```

Here $`\omega`$ counts distinct prime divisors. To see this, regard $`V`$ as integration of $`\psi`$ against the product of the complex measures on the local valuation pairs induced by uniform $`k`$, with local character factors. Each has total variation norm at most one. At $`p^e\Vert q`$ with $`e>0`$ condition on $`k\bmod p^{e-1}`$. Each of the two local valuations is constant on this class except possibly on a single next digit, and this exception is possible for at most one class per valuation. This follows by dividing the linear form by the $`p`$-part of its slope if possible, with an identically fixed valuation otherwise. The average character on a class is zero. Subtracting the typical point mass gives norm at most $`4/p`$ there, with at most two exceptional classes. This proves (6).

It follows from (5) and (6) that if $`C(f)`$ is at least an inverse polynomial in absolute value, then $`q`$ is polynomial. The same follows from a significant $`C'(f)`$ when the slopes differ, since $`f/g=\lambda a+\mu b`$ and (3)–(4) apply. Work henceforth on a subsequence with one of these lower bounds, ignoring the trivial zero-slope pair. If $`A`$ is polynomial, then $`f/v`$ has polynomial height since its denominator divides $`qa`$. Using $`(\lambda,\mu)=(f/v,0)`$ and $`(0,f/w)`$ forces $`u_v=u_w=0`$. We may therefore assume $`A`$ is superpolynomial and $`q`$ polynomial.

## 3. A short periodic approximation

We show that $`V`$ is approximated by a sum

```math
V_0(d)=\sum_i c_i 1_{\{d\equiv r_i\bmod m_i\}},
  \qquad m_i\mid L,\qquad m_i\le A^{1/10},
  \qquad \sum_i|c_i|\le A^{o(1)}, \tag{7}
```

with

```math
\frac1R\sum_{0<|d|\le C R}|V(d)-V_0(d)|
  +\mathbb E_{d\bmod L}|V(d)-V_0(d)|\ll_C A^{-1/100} \tag{8}
```

for every fixed $`C>0`$. The estimates here are in powers of $`A`$, so every polynomial in $`N`$ is absorbed in $`A^{o(1)}`$. The integer $`g`$ need not be bounded in terms of $`A`$.

Put $`z=(d,ab)`$, $`d=z t`$. Discard $`z>A^{1/50}`$. Both costs in (8) are $`\ll_C\sum_{z\mid ab,\ z>A^{1/50}}1/z\le A^{-1/50+o(1)}`$ since $`|V|\le1`$ and $`ab\le A^2`$. This uses the exclusion of zero in the short sum. For the other terms prescribe $`z`$ and $`t\bmod q`$, requiring $`(t,ab/z)=1`$.

We describe the local valuation measures from §2 for fixed such data. At $`p\mid g`$ put $`h=\nu_p(g)`$, $`e=\nu_p(q)`$ and $`r=\nu_p(ab)`$. Interchange the two roles, changing the sign of $`d`$ if necessary, to have $`p\nmid b`$, so $`p^r\Vert a`$. Use $`n`$ as the uniform variable modulo $`p^h`$, with $`m=(an-d)/b`$ modulo $`p^{h+r}`$. The local character depends only on $`n,d`$ modulo $`p^e`$. If $`p^r\nmid d`$ the first valuation is prescribed already and this law is fixed. Otherwise the remaining variable valuations are those of

```math
n,\qquad n-\xi,\qquad \xi=(a/p^r)^{-1}d/p^r
\pmod{p^h},
```

capped at $`h`$, with $`r`$ added to the second. The value of $`\xi\bmod p^e`$ is fixed. Its valuation capped at $`h`$ is that of $`t`$ capped at $`h`$. The measure depends on nothing else. When the valuation is less than $`e`$, changing $`\xi`$ by a multiple of $`p^e`$ does not change either valuation outside the class of $`\xi`$ modulo $`p^e`$. On the class, $`n`$ has fixed valuation and translation restores the second valuation. When the valuation is at least $`e`$ one can multiply $`n,\xi`$ simultaneously by any unit on the zero class modulo $`p^e`$, where the character is constant, leaving the other classes unchanged.

Consequently the measure can be written as a constant measure of norm at most one plus

```math
\sum_{j=e+1}^h \mu_{p,j}1_{\{p^j\mid t\}},
  \qquad \|\mu_{p,j}\|_{\mathrm{TV}}\le 4/p^j. \tag{9}
```

Indeed, if $`\xi\not\equiv0\bmod p^e`$ take all increments zero. Otherwise go from shift valuation $`j-1`$ to $`j`$ in succession. Couple using the same $`n`$. The second valuation can change only where $`n`$ equals one of the two shifts modulo $`p^j`$, of probability at most $`2/p^j`$. At primes dividing $`ab`$ but not $`g`$ the local data are fixed by $`z`$.

Multiply (9) over primes and integrate against $`\psi`$. The result on the prescribed data is a sum over $`l\mid g`$ of coefficients of absolute value $`\le4^{\omega(l)}/l`$ times $`1_{\{l\mid t\}}`$. Discard $`l>A^{1/50}`$, at total cost for each $`z,t\bmod q`$ bounded in (8) by

```math
O_C\left(\sum_{l>A^{1/50}}4^{\omega(l)}/l^2\right)
  \ll_C A^{-1/50+o(1)}.
```

Here $`zl\mid L`$ and nonzero short multiples of $`zl`$ cost $`O_C(1/(zl))`$. There are $`A^{o(1)}`$ choices of the prescribed data.

Finally expand $`(t,ab/z)=1`$ by Möbius inversion over $`b'\mid ab/z`$. Terms with $`b'>A^{1/50}`$ cost $`\ll_C A^{-1/50+o(1)}`$ by the same multiples estimate and
$`\sum_{l\le A^{1/50}}4^{\omega(l)}/l\le A^{o(1)}`$. The remaining congruences require a single class of $`d`$ modulo $`z\operatorname{lcm}(q,l,b')`$, or are empty. This modulus divides $`L`$ and is $`\le q A^{3/50}`$. Summation of absolute coefficients gives (7)–(8).

## 4. At most one relevant frequency

Expand each residue indicator in (7) into characters. Their coefficients have absolute sum one, and all frequencies have denominator $`\le A^{1/10}`$ dividing $`L`$. Among **all** rationals $`\xi`$ modulo one with these denominator conditions at most one satisfies

```math
\|\theta+\xi\|\le A^{-1/2},
```

by the separation of distinct fractions. On the other characters, the geometric series bound and summation by parts in (5) cost
$`O(A^{1/2+o(1)}/(Na))`$, which is negligible. The errors (8) are also negligible. If there is no such $`\xi`$ then $`C(f)`$ is negligible.

If $`\xi`$ exists put $`\Delta=\theta+\xi`$ reduced modulo one to $`[-1/2,1/2)`$. The coefficient of $`\xi`$ in $`V_0`$, possibly zero, is
$`\mathbb E_{d\bmod L}V(d)e(-\xi d)`$ up to the error in (8). In its remaining short sum we may replace the discrete sum by the integral with error $`O(1+|\Delta| R)`$ before the prefactor $`1/(Na)`$, by total variation. This includes the omission of zero. Consequently up to negligible error,

```math
C(f)=\mathbb E_{d\bmod L}[V(d)e(-\xi d)]\,
  \frac1{Na}\int_{\mathbb R} e(\Delta s)F(s)\,ds.
```

Set $`l=L\Delta\in\mathbb Z`$. This is exactly (3) with

```math
\lambda=(f+l)/v,\qquad \mu=-l/w. \tag{10}
```

Indeed the expectation has phase $`fm/v-\Delta d`$ since $`\theta=f\alpha/v`$, and $`d/L=n/w-m/v`$ modulo one. In the integral change from $`s`$ to $`y=(bx-Ns)/a`$.

When $`C(f)`$ is significant the resulting (3) must be significant, so (10) has polynomial height by (4). Conditions (1)–(2) now force distinct slopes and identify this term with $`C'(f)`$. Conversely, if $`C'(f)`$ is significant, take its polynomial-height rationals from §1. Write $`l=-\mu w`$ and $`\Delta=l/L`$. Then

```math
|\Delta|=|\mu|/a\le A^{-1/2},\qquad
\Delta-\theta=-\lambda\alpha-\mu\eta.
```

The last identity follows from $`a\eta-b\alpha=1`$. This difference has denominator polynomial and dividing $`L`$, so it gives precisely the character selected above. Hence the scalar integral equals the torus integral up to negligible error also in this case. This proves the comparison.
