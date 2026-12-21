# A lift to the integer lattice

[Theorem](README.md) · [Prime averaging](bands.md) · [Sieve for planes](../plane-sieve/README.md)

We prove (7) in [the band argument](bands.md#2-reduction-to-a-bound-for-the-lifts). Throughout, $`P\le2M\le 2CH`$ and $`P\le p<2P`$. We may take $`P`$ sufficiently large since for bounded $`P`$ the result follows from $`E_p\ll1`$ and $`\int E_p\ll\mu`$. Choose $`0<\kappa<1/1000`$ sufficiently small in terms of $`\epsilon,\eta`$ that uniformly

```math
W=NP/M=P/\mu\ge P^{2+110\kappa},\qquad L_2\ge P^{110\kappa}.
```

This is possible by (1) of the [statement](README.md#1-statement).

## 1. Coordinates and congruences

For $`u'\in[0,1)^2`$ define

```math
T(j,n)=(j_1/L_1,j_2/L_2,(M/P)(j\cdot u'-n)).
```

Choose a unimodular integer matrix $`U`$ and $`A_1\ge A_2\ge A_3>0`$ so that, for all real $`x`$,

```math
|TUx|\asymp\max_i |x_i|/A_i,\qquad A_1A_2A_3\asymp W. \tag{8}
```

Indeed take a shortest vector of $`T\mathbb Z^3`$, which is primitive in the lattice, then a basis constructed the same way in the projection perpendicular to it. Lift those vectors with components along the first of at most half its length in modulus. The shortest nonzero projected length is at least $`\sqrt3/2`$ times the first length by minimality. This gives a basis with the norm comparison by induction, ordering the lengths and taking their reciprocals. The product estimate follows by determinants. One can break ties measurably, for example by a fixed enumeration.

Write $`(j,n)=Ux`$ and put, for $`1\le v\le2`$,

```math
f_v(x)=v^{-1}b(j)\widehat\psi\!\left(\frac{M}{Pv}(n-j\cdot u')\right),
  \qquad \widehat\psi(y)=\int_{\mathbb R}\psi(t)e(-ty)\,dt.
```

Extend $`b`$ by zero outside the box. These weights vanish off primitive $`x`$ since $`j`$ must be primitive.

We index the lifts with a minus sign here. This permutes the uniform residue pairs in the band argument. For $`a\in\mathbb F_p^2`$ one-dimensional Poisson summation gives

```math
S((u'-a)/p)-d_p
  =\frac{1}{W}\sum_x f_{p/P}(x)
  \left(p1_{\{U^t(-a,1)\cdot x=0\bmod p\}}-1\right). \tag{9}
```

In fact summing $`\psi(m/M)e(m j\cdot (u'-a)/p)`$ over $`m`$ gives the sum of $`M\widehat\psi((M/p)(n-j\cdot u'))`$ over $`n\equiv j\cdot a\bmod p`$. The unrestricted sum with prefactor $`M/p`$ gives the harmonics in $`d_p`$. The directions of $`U^t(-a,1)`$ for fixed $`p`$ are distinct.

## 2. Applying the plane estimate

When $`A_3\ge P^{-\kappa}`$, we claim

```math
\sum_p E_p\ll
P^{6\kappa/1000}\left(P^{-\kappa/8}
  +1_{\{A_2 A_3<P^{1+5\kappa}\}}+
  P^{4\kappa}1_{\{A_3<P^\kappa\}}\right). \tag{10}
```

To apply [Theorem 2 on planes](../plane-sieve/README.md#1-results) to (9), truncate at $`|x_i|\le T_0 A_i`$ with $`T_0=P^{\kappa/1000}`$. In view of (8), $`f_v(x)`$ and its first derivative in $`v`$ are bounded by $`O_D((1+\max_i |x_i|/A_i)^{-D})`$ for every fixed $`D`$.

The count up to radii $`t A_i`$, $`t\ge1`$, is $`O(Wt^3 P^{2\kappa})`$ by (8) and $`A_1\ge1`$. Summing dyadically, the tails in (9) are $`O(P^{-10})`$ even with the factor $`p`$ by choosing $`D`$ large enough.

On the truncated box write

```math
f_{p/P}=f_1+\int_1^2 1_{\{w\le p/P\}}\partial_w f_w\,dw.
```

The function $`\Psi(z)`$ in the [Taylor bound](bands.md#2-reduction-to-a-bound-for-the-lifts) is comparable to the convex function $`|z|^2/(1+|z|)`$. It obeys $`\Psi(Kz)\le K^2\Psi(z)`$ for $`K\ge1`$. Thus by Jensen's inequality we can bound the sum for the expression in (9) by a constant times that for $`f_1`$ plus the integral of the sums for $`\partial_w f_w`$, dropping the cutoff in the nonnegative bound. This removes the prime dependence of the coefficients. The tails above cost $`O(P^{-9})`$ in total.

The product of the enlarged sides is $`\asymp T_0^3 W`$ and at least $`P^{2+100\kappa}`$. Its use as normalizing factor and the bounded sizes of the coefficients cost $`O(T_0^6)`$ in the estimate for $`\Psi`$. Both exceptions in the plane theorem for the enlarged sides imply the corresponding exceptions for the original sides. The sum over the lifts with weights $`p^{-2}`$ uses only a subset of the directions. This proves (10).

## 3. Exceptional shapes

For $`0<r\le P^\kappa`$,

```math
\Pr(A_3\le r)\ll r^3\mu/P. \tag{11}
```

Indeed there is a nonzero dual vector of length $`O(r)`$, by taking the linear functional returning the third coordinate in the basis (8). Its form in the original coordinates gives integers $`q,h_i`$ with

```math
|q|\ll r M/P,\qquad |q u_i'-h_i|\ll r/L_i.
```

Here $`q=0`$ would force both $`h_i=0`$ since $`L_2\ge P^{110\kappa}`$. Sum the probabilities over nonzero $`q`$.

There is also the bound

```math
\Pr(A_2 A_3<P^{1+5\kappa})\ll
\mu\left(\frac{P^{2+15\kappa}}{W}+\frac{P^{1+10\kappa}}{L_2}\right). \tag{12}
```

In this event $`A_1\gg W/P^{1+5\kappa}`$. The first basis vector gives a nonzero $`(j,n)`$ with

```math
|j_i|\ll X L_i,\qquad |j\cdot u'-n|\ll P^{1+5\kappa}/N,
  \qquad X=\mu P^{5\kappa}.
```

Hence $`j\ne0`$. There are $`O(X^2 N+X L_1)`$ choices for $`j`$, and $`j\cdot u'`$ modulo one is uniform for each. This gives (12).

We can now integrate the square of $`\sum_p E_p`$.

* On $`A_3<P^{-\kappa}`$ the trivial bound $`O(P)`$ for the sum and (11) give $`O(\mu P^{1-3\kappa})`$.
* On $`P^{-\kappa}\le A_3<P^\kappa`$ the sum is $`O(P^{5\kappa})`$ by (10). Its square contributes $`O(\mu P^{13\kappa-1})`$ by (11).
* On $`A_3\ge P^\kappa`$ with $`A_2 A_3<P^{1+5\kappa}`$, the sum is $`O(P^{6\kappa/1000})`$. By (12) its square contributes $`O(\mu P^{1-90\kappa})`$.
* Elsewhere the sum is $`O(P^{-\kappa/10})`$. Its integral is $`O(P\mu)`$, so its square contributes $`O(\mu P^{1-\kappa/10})`$.

This proves (7) with $`c=\kappa/40`$.
