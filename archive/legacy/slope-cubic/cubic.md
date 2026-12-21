# A mixed cubic estimate at the first center

[Main results and proof index](README.md)

## 1. Reduction to the lift sum

Take the comparable lists in [the theorem](README.md#1-statement) and one linear presentation. Write $`X=M/N\to\infty`$, and decrease $`\epsilon`$ so that $`0<\epsilon<1/4`$. Use the [composite center calculation, §§1–2](../slope-palm/composite.md#1-reducing-the-gcd-ranges) with this theorem's size condition. Those two sections use only $`\|a\|\ll M`$, the no-bounded-relation hypothesis, and $`\|B\|=o(1)`$ from the presentation. Let $`q`$ denote the narrowing prime, always fixed in the first limit $`N\to\infty`$. Recall the variables

```math
\begin{gathered}
s=qN(vt-m),\qquad d_0=m w-v n_w,\qquad
|s|\le1,\qquad 1\le |d_0|\le D_0=C_1 X/q,\\
J=(m,v),\quad V=v/J,\quad g=(w,V),\quad A=V/g,\quad
w_1=w/g,\quad d'=d_0/(Jg).
\end{gathered}
```

We fix $`J,g`$ and use first labels $`v`$ divisible by $`Jg`$. In this chapter constants may depend on $`J,g`$, the fixed presentations' bounds, and the test functions and translation distance. They are independent of $`q`$ unless indicated. The integer row and horizontal lattice at the first center are

```math
\begin{aligned}
  b&=aB,\qquad \gamma=(V,b_1,\ldots,b_d),\qquad C_0=V/\gamma,
    \qquad R=V/N\asymp X,\\
  \Lambda&=\{Bj:b j\equiv0\bmod V\},\qquad U=\det\Lambda=R/\gamma.
\end{aligned}
```

As in the cited reduction, we discard $`o(N)`$ anchors so that the shortest length of $`\Lambda`$ tends uniformly to infinity.

In fact after a further omission of $`o(N)`$ anchors we have

```math
\gamma=X^{o(1)},\qquad U=X^{1+o(1)}. \tag{1}
```

To see this, write $`b_0=\gcd(b_1,\ldots,b_d)>0`$. If anchors remain, at any one of them there is a $`Bj\in\Lambda`$ with $`b j=i V\ne0`$ and $`|Bj|\ll U`$. Indeed $`d`$ independent vectors at the successive minima all have length $`O_d(U)`$ by the product bound and the shortest length assumption. Hence $`b_0/\gamma\mid i`$ and $`|i|\ll U`$ by $`\|a\|\ll M`$, so $`b_0\ll R\ll X`$. Extend $`\gamma_v`$ by one on the other labels of $`W`$. Cauchy–Schwarz on prime powers dividing $`b_0`$, with weight $`\log p`$ on each $`p^r`$, gives

```math
\left(\frac1N\sum_v \log\gamma_v\right)^2
  \le (\log b_0)\frac1{N^2}\sum_{v,w}\log(\gamma_v,\gamma_w).
```

The last average is $`o(\log X)`$ since the gcd divides both $`b_0`$ and $`(v,w)`$, and the pair gcds are tight. Markov's inequality gives (1).

Use the [signed test](../slope-palm/anchor.md#2-a-signed-sum) with compactly supported smooth $`\phi,\psi\ge0`$ having nonnegative Fourier transforms and a fixed support bound $`A_0`$. For a unit vector perpendicular to a shortest nonzero dual vector translate $`\phi`$ by distance $`L`$ in the two opposite directions. Write $`F`$ for $`\phi`$ minus the average of those translates and $`F^+`$ for $`\phi`$ plus that average. For $`c\bmod C_0`$ write

```math
f(c)=\sum_{b j/\gamma\equiv c\bmod C_0} F(Bj)
```

and define $`f^+`$ similarly. Then $`|f|\le f^+`$.

Take the function

```math
\mathcal A(w_1)=\frac1R
\sum_{\substack{1\le |d'|\le D_0/(Jg)\\(d',A)=1}}
\sum_{1\le |u|\le A_0 U/q}
\psi(qu/U)
\sum_{\substack{r\bmod V,\ (r,V)=1\\ r d'\equiv w_1\bmod A}}
f(u r)
```

from [the lifted sum](../slope-palm/composite.md#3-averaging-the-lifted-sum). We prove uniformly on retained anchors

```math
\frac1N\sum_{\substack{w\in W\\(w,V)=g}}
|q\mathcal A(w/g)|\ll q^{-1/3}+o_q(1), \tag{2}
```

where $`o_q(1)`$ tends to zero with $`N`$ at each fixed $`q`$.

## 2. Frequencies and heights

Use the Fourier expansion of $`f`$ on $`\Lambda`$ with prefactor $`1/U`$ and character $`\chi_\xi(c)=\exp(2\pi i\eta_\xi c/C_0)`$ for $`\xi\in\Lambda^*`$. The same expansion applies to $`f^+`$. Use a basis of $`\Lambda^*`$ over $`\mathbb Z`$ starting with the shortest vector in the test and with lengths at most fixed multiples of the respective successive minima. For completeness this follows by induction. A shortest vector is primitive. Project the lattice perpendicular to it and use the induction basis there. The $`l`$th projected minimum is at most the $`(l+1)`$st original minimum. Lift the projected vectors by reducing their longitudinal parts modulo the shortest vector. The result is the required basis.

Write $`T_l`$ for the reciprocal successive minima, in decreasing order. As in [the signed Fourier expansion](../slope-palm/ratio.md#1-fourier-expansion), we have $`T_d\to\infty`$, $`\prod T_l\asymp_d U`$, and the coordinates of $`|\xi|\le Z`$ satisfy

```math
|x_l|\le L_l=C_d Z T_l,\qquad V_b=\prod L_l\asymp_d Z^d U
\tag{3}
```

for $`Z\ge1`$, by Cramer's rule. The Fourier coefficients of $`F`$ vanish on the whole first axis including zero. Both transforms have arbitrary rapid decay with bounds independent of the direction. Use frequencies through $`X^\rho`$, $`0<\rho<\epsilon/(10^5d)`$, with dyadic ranges beginning at $`Z=1`$. Removing the rest costs $`O(X^{-10})`$ in $`f,f^+`$ by (3), and an arbitrarily high power in place of 10 is possible. All moments below tolerate these errors, since there are $`O(X^2)`$ index pairs, boundedly many lifts, and both functions are bounded by the shortest length condition.

For unit $`w_1`$ the restriction on $`r`$ expands by inclusion-exclusion over squarefree $`\ell\mid g`$ with $`(\ell,A)=1`$. At each $`\ell`$, extend to all $`z\bmod A`$ by taking only

```math
r=\ell t,\quad t\bmod V/\ell,\quad
t\equiv z/(\ell d')\bmod A,
```

with $`g/\ell`$ terms. As in (4) of [the lifted sum](../slope-palm/composite.md#3-averaging-the-lifted-sum), the Fourier term vanishes unless $`g\mid\ell\gamma\eta_\xi u`$, and otherwise has frequency

```math
(\ell\gamma\eta_\xi u/g)\overline{\ell d'}
\pmod A.
```

Reduce $`u_i/d_i'=a_i/c_i`$ with $`c_i>0`$, so $`(c_i,A)=1`$ and $`(c_i,C_0)\mid g`$. Any surviving product in a complete residue average over $`z`$ must satisfy

```math
g m_*\sum_i (\pm a_i/c_i)\xi_i=B^{-\top} j,\qquad
m_*=\operatorname{lcm}_i c_i,\quad j\in\mathbb Z^d. \tag{4}
```

Indeed multiply the frequency congruence by $`g`$, reduce the fractions modulo $`A`$, clear by $`m_*`$, multiply by $`g`$ to pass to modulus $`V`$, and cancel $`\gamma`$. The resulting character on $`B\mathbb Z^d/\Lambda`$ is trivial, proving (4). We only use this necessary condition. Different occurrences of the same reduced fraction can have different lifted frequencies.

Group $`u,d'`$ by the dyadic parameter $`H`$ defined by

```math
H\le\max(|a_i|,c_i/\gamma)<2H.
```

Then $`1\le H\ll U/q`$. For $`H<X^{1/4}`$, combine those groups and subdivide instead by the ordinary dyadic height $`h`$ of $`\max(|a_i|,c_i)`$. This gives $`h\ll\gamma X^{1/4}`$. In each of these ordinary bands (4) with four terms forces $`j=0`$, since

```math
|j|\ll\|B\| h^4 X^\rho=o(1)
```

by (1). Thus (5) and the fixed-height argument of [the lifted sum](../slope-palm/composite.md#3-averaging-the-lifted-sum) apply directly to the low part, with $`\mathcal A`$ restricted to these pairs of indices. The restriction only decreases the absolute repetition bounds. For bounded $`h`$ it is eventually vacuous. In detail the fourth moment summed over the frequency bands by Minkowski gives contribution $`O(h^{-\zeta/4})`$ on the $`w`$ list for $`\mathcal A`$ at each such ordinary height, where $`\zeta>0`$ is fixed. For bounded heights this improves to $`o_q(1)`$ by the stronger divisor estimate if $`\gamma\to\infty`$ and the progression argument if $`\gamma`$ stays bounded. This handles the low part of (2), since $`q`$ is fixed first.

## 3. Mixed third moment

For $`H\ge X^{1/4}`$ fix one $`\ell`$ and let $`S_H(z)`$ be this part of $`q\mathcal A`$ using the extended lifts, before applying the inclusion-exclusion sign. Write $`P_H(z)`$ for the analogous expression with $`f^+`$. Thus for all $`z`$,

```math
|S_H(z)|^3\le S_H(z)^2P_H(z).
```

Use this inequality before truncating the Fourier expansions. We claim

```math
\frac1N\sum_{z\bmod A} S_H(z)^2P_H(z)
  \ll H/U+X^{-\nu} \tag{5}
```

for some fixed $`\nu>0`$.

At each reduced ratio there are $`O(U/(qH))`$ repetitions by the separate bounds on $`|u|,|d'|`$. Including the prefactors $`q/R`$ and $`1/U`$, the sum of the absolute coefficients for a given ratio and frequency vector is at most

```math
O_{E}\left(\frac{(1+|\xi|)^{-E}}{X H}\right) \tag{6}
```

for arbitrarily large fixed $`E`$. This uses at most $`g`$ lifts. In particular the zero vector of $`P_H`$ contributes a constant of size $`O(H/U)`$, since the number of ratios is $`O(\gamma H^2)`$. We next give a second-moment bound with no growth loss to handle this term.

## 4. Exact collisions

We count solutions of

```math
t x=t'x',\qquad t=a/c,\quad t'=a'/c',
```

in the box (3), with nonzero vectors and reduced fractions of numerator size at most $`2H`$ and denominator at most $`2\gamma H`$. The count with both vectors off the first axis is

```math
O_d(\gamma H^2 V_b). \tag{7}
```

With arbitrary nonzero vectors the count is at most $`X^{o(1)}`$ times this bound.

Write $`x=l w`$, $`x'=l' w`$ on a common primitive direction $`w`$ with both signs allowed, and put $`K=\max\{k\ge1:k w\text{ is in the box}\}`$. Write $`l/l'=p/r`$ in lowest terms with $`r>0`$, and let $`D=\max(|p|,r)`$. Then $`t'=pt/r`$. For $`\alpha=(p,c)`$ and $`\beta=(r,a)`$ we have

```math
|a'|=|pa|/(\alpha\beta),\qquad
c'=r c/(\alpha\beta).
```

If $`D=|p|`$, use $`|a|\le2H\alpha\beta/D`$, $`\beta\mid a`$, $`\alpha\mid c`$, $`c\le2\gamma H`$. If $`D=r`$, use $`c\le2\gamma H\alpha\beta/D`$ and $`|a|\le2H`$ with the same divisibilities. In both cases the number of choices for $`t`$ is $`O(\gamma H^2\tau(|p|)\tau(r)/D)`$.

There are $`O(K/D)`$ choices of $`l,l'`$ for each such ratio. Summing on dyadic ranges $`D\le K`$ gives $`O_\delta(\gamma H^2 K^{1+\delta})`$ per direction for every fixed $`\delta>0`$ by the elementary divisor bound. Off the first axis, the number of directions with $`K\ge K_0`$ is $`O_d(V_b/K_0^2)`$ by shrinking the two longest sides, since $`K\le L_2`$. This proves (7) with $`\delta=1/2`$ by dyadic summation. For the full box use $`\sum_w K\ll_d V_b`$ and $`K\le X^{O(1)}`$, then take $`\delta`$ arbitrarily small.

For two terms, (4) forces $`j=0`$ since $`H\ll X`$, $`\gamma=X^{o(1)}`$ and $`|j|\ll\|B\| \gamma H^2 X^\rho`$. Apply (7) after absorbing the signs in the fractions. By (6), taking $`Z`$ dyadic for the largest frequency and using $`A/N\asymp X`$, we obtain

```math
\frac1N\sum_{z\bmod A} S_H(z)^2
  \ll X\sum_Z Z^{-E}\frac{\gamma H^2 Z^d U}{X^2 H^2}
  \ll1.
```

This is uniform in $`q`$ and proves the $`O(H/U)`$ bound in (5) for the zero vector of $`P_H`$.

## 5. Three nonzero frequencies

For $`j=0`$ in (4) group the three vectors by the largest frequency scale $`Z`$. The count of exact triple equalities is bounded by the geometric mean of two counts, by Cauchy–Schwarz on the rational vector equal to the sum of the first two terms. One count is the additive energy of the off-axis terms $`t x`$ with multiplicity. The other is the full-box second count of §4.

For the first count the [fourth moment for rational dilations](../slope-palm/fourth.md#1-the-estimate) gives

```math
O_d\left(X^{o(1)} H^{4-\eta}V_b^3\right)
```

for some $`\eta>0`$. Indeed split the ordinary height into dyadic ranges between $`H`$ and $`2\gamma H`$ and use the fourth norm triangle inequality after clearing all denominators on the torus. Enlarge the longest box side by a factor $`X^{o(1)}`$ if necessary to have volume at least $`2\gamma H`$, using $`H\ll U`$ and (1). Thus the exact triple count is at most

```math
X^{o(1)} H^{3-\eta/2} V_b^2.
```

Using (6) and summing $`Z^{-E}Z^{2d}`$ costs a bounded factor. After multiplication by $`A/N\asymp X`$ the contribution to (5) is $`O(X^{o(1)}H^{-\eta/2})`$.

For $`j\ne0`$ use [the three-ratio estimate](aliases.md#1-three-ratios). Its cyclic quotient has order $`C_0`$ since $`\Lambda`$ is the kernel of the map $`B\mathbb Z^d\to\mathbb Z/C_0`$ given by $`b j/\gamma`$, and the dual quotient is its character group. The two signed slots are off the first axis and the remaining one may be on it. The number of tuples is $`O(H^3 X^{2-\epsilon/4})`$, including the whole truncated range. By (6) their contribution to (5) is

```math
\ll X\,\frac{H^3 X^{2-\epsilon/4}}{(XH)^3}
  = X^{-\epsilon/4}.
```

Together with the zero-vector estimate and $`H\ge X^{1/4}`$ this proves (5).

Each residue has only boundedly many representatives $`w/g`$ from the original list since $`A\asymp M`$ for fixed $`J,g`$. By Hölder the contribution of each $`H,\ell`$ to (2) is $`O((H/U)^{1/3}+X^{-\nu/3})`$. Summing over $`H\ll U/q`$ gives $`O(q^{-1/3})+o(1)`$. There are at most $`\tau(g)`$ values of $`\ell`$. The low heights were handled at fixed $`q`$, proving (2).
