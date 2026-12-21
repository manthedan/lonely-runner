# A local operator on the adèles

[Results](README.md) · [Pointwise randomness](marks.md)

## 1. A criterion

Let

```math
G=\mathbb R\times\mathbb A_f
```

with its additive Haar measure, normalized at the finite adèles by giving $`K=\widehat{\mathbb Z}`$ mass one. Simultaneous dilation by $`q\in\mathbb Q_{>0}`$ preserves this measure. We use the [invariant function lemma](../prime-entropy/white.md#1-invariant-functions) with all primes and modulus one. Every bounded measurable function on $`G`$ invariant almost everywhere by all such $`q`$ is constant almost everywhere on each of the two real half-spaces.

Let $`W`$ be a standard Borel space with a sigma finite measure and an action $`D_q`$ of the positive rationals preserving it. Let

```math
T:L^2(G)\longrightarrow L^2(G\times W)
```

be bounded, intertwining translations on $`G`$ with translations on the first coordinate, and satisfying

```math
T(f(q\,\cdot))(y,w)=(Tf)(qy,D_q w).
```

Take complex scalars, with inner products linear in the first variable. Suppose there is a dilation invariant nonnegative locally finite measure $`\rho`$ on $`G`$ such that

```math
|\langle Tf,g\otimes u\rangle|
  \le \|u\|_\infty\int_G\int_G |f(y+h)g(y)|\,dy\,d\rho(h) \tag{1}
```

for bounded compactly supported Borel tests $`f,g`$ and $`u\in L^2(W)\cap L^\infty(W)`$.

**Locality lemma.** There exists a $`D_q`$-invariant $`v\in L^2(W)`$ such that

```math
(Tf)(y,w)=f(y)v(w).
```

If $`\rho\{0\}=0`$ then $`T=0`$.

A locally finite invariant $`\rho`$ gives the real-zero hyperplane mass only at the origin. In fact $`n!\,d^{-1}K`$ for fixed $`d\ge1`$ an integer decreases to $`\{0\}`$, and dilation preserves the mass on $`\{0\}\times d^{-1}K`$. Exhaust in $`d`$.


## 2. The multiplier and real scaling of its averages

Use Fourier transform in $`G`$ with self-dual measure, with the [finite pairing](../prime-entropy/white.md#2-a-conditional-mean) and the ordinary pairing at infinity. Translation symmetry gives

```math
\widehat{Tf}(\xi)=M(\xi)\widehat f(\xi),
  \qquad M(\xi)\in L^2(W),\quad
\|M(\xi)\|_2\le\|T\|\quad\text{a.e.}
```

Indeed the Fourier side operator intertwines multiplication by the same measurable indicators, by the character identity and the monotone class theorem. One may take countably many characters separating points. Apply it to indicators of increasing sets of finite measure, giving consistent values for $`M`$. Testing on subsets gives the norm bound. Dilation gives

```math
M(q\xi)=V_q M(\xi),\qquad (V_q u)(w)=u(D_q w). \tag{2}
```

For $`a>0`$ write $`R_a`$ for multiplication by $`a`$ in the real variable alone. We prove for any bounded box $`Q=I\times d^{-1}K`$ with $`I`$ an interval on a single real half-line and $`d\ge1`$ an integer, and any $`\psi\in L^1(Q)`$,

```math
\left\|\int_Q\psi(\xi)M(R_a\xi)\,d\xi\right\|_2
  =\left\|\int_Q\psi(\xi)M(\xi)\,d\xi\right\|_2. \tag{3}
```

For each fixed multiplier $`b`$ consisting of a positive real number, nonzero local field elements at finitely many finite places, and one elsewhere, the scalar function

```math
\langle M(b\xi),M(\xi)\rangle
```

is invariant by rational dilations by (2). It is constant almost everywhere on each real half-space. In particular it is unchanged by $`R_a`$ for almost every $`\xi`$.

Take independent uniform $`\xi,\eta`$ in $`Q`$ of positive volume. Use $`\eta^{(n)}`$ equal to $`\eta`$ in the real coordinate and at the first $`n`$ primes, and $`\xi`$ elsewhere. The pair consisting of $`\xi`$ and the multiplier taking $`\xi`$ to $`\eta^{(n)}`$ on these places has an absolutely continuous law relative to Haar measure on $`G`$ times the product of the corresponding local multiplicative Haar measures. Indeed conditional on $`\xi`$ the finitely many changed coordinates have densities and the denominators are nonzero almost surely. Fubini therefore gives

```math
\langle M(R_a\eta^{(n)}),M(R_a\xi)\rangle
  =\langle M(\eta^{(n)}),M(\xi)\rangle
  \quad\text{a.s.}
```

For any square integrable Hilbert-valued function $`H`$ on $`Q`$, $`H(\eta^{(n)})\to H(\eta)`$ in mean square. Approximate by functions of the real coordinate and finitely many finite coordinates and use the uniform marginals. This proves the same Gram identity for the independent pair. Integrating yields (3).


## 3. Shrinking in real time

Suppose first $`\rho\{0\}=0`$. For bounded compactly supported $`f,g`$ let

```math
f_a(y)=\sqrt a\,f(R_a y),\quad g_a(y)=\sqrt a\,g(R_a y).
```

For a suitable constant $`C`$ and compact open $`L\subset\mathbb A_f`$, (1) gives

```math
|\langle Tf_a,g_a\otimes u\rangle|
  \le\|u\|_\infty\|f\|_2\|g\|_2
\rho([-C/a,C/a]\times L).
```

The last factor tends to zero as $`a\to\infty`$ by §1. By Plancherel the left side is

```math
\left|\left\langle
\int_G \widehat f(\xi)\overline{\widehat g(\xi)}
M(R_a\xi)\,d\xi,\ u\right\rangle\right|.
```

The same convergence to zero holds on replacing $`\widehat f\,\overline{\widehat g}`$ by any fixed $`\psi\in L^1(G)`$, uniformly over $`u`$ with both norms bounded by any fixed constant. Indeed each $`\psi`$ is a product of two square integrable functions. Approximate these factors by transforms of bounded compactly supported functions, using the uniform $`L^2(W)`$ bound on $`M`$ for the error in $`L^1(G)`$.

Take $`\psi`$ supported in $`Q`$ and set $`H_a=\int\psi(\xi)M(R_a\xi)\,d\xi`$. For $`L_0>0`$ clip each value of $`M(\xi)`$ in $`W`$ at modulus $`L_0`$, retaining the argument. The $`L^2(W)`$ norm of the clipping error is constant on each real half-space by (2), since $`V_q`$ is given by a measure preserving map. These two constants tend to zero as $`L_0`$ increases. Thus $`H_a`$ is approximated in $`L^2(W)`$ uniformly in $`a`$ by vectors bounded by $`L_0\|\psi\|_1`$ in $`L^\infty(W)`$ and by $`\|T\|\|\psi\|_1`$ in $`L^2(W)`$. Use these vectors for $`u`$ and then send $`L_0`$ to infinity. We obtain $`\|H_a\|_2\to0`$. By (3) $`H_1=0`$. All boxes and weights are available, giving $`M=0`$.


## 4. The diagonal

Now allow an atom at zero. For each $`u\in L^2(W)\cap L^\infty(W)`$, translation invariance and (1) give a complex measure $`\rho_u`$ satisfying

```math
\langle Tf,g\otimes u\rangle
  =\int_G\int_G f(y+h)\overline{g(y)}\,dy\,d\rho_u(h),
  \qquad |\rho_u|\le\|u\|_\infty\rho. \tag{4}
```

Indeed on rectangular steps in $`(y,z)`$ define a functional by the left side with test $`\overline{g(y)}f(z)`$. Refining to disjoint rectangles makes its bound the $`L^1`$ bound against $`dy\,d\rho(z-y)`$, since (1) applies to each rectangle. Extend by density on compact boxes and exhaust. The resulting measure is invariant by simultaneous translation. After changing to $`h=z-y`$, uniqueness of Haar measure on the first variable gives the claimed form, for example by fixing each bounded displacement set.

Take $`f=g`$ equal to an indicator of a shrinking neighborhood of zero normalized in $`L^2`$. The inner integral is one at zero, bounded in modulus by one and eventually zero at each other $`h`$. Thus $`|\rho_u\{0\}|\le\|T\|\|u\|_2`$. This conjugate linear functional is $`\langle v,u\rangle`$ for some $`v\in L^2(W)`$. Dilation in (4) and uniqueness fix its value under $`u\mapsto V_q u`$, so $`v`$ is invariant. Subtract $`f\mapsto f\otimes v`$ from $`T`$. The bound (1) holds for the difference with the atom of $`\rho`$ removed by (4). Apply §3, proving the lemma.
