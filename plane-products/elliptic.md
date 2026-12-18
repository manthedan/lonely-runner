# Comparing ranks by varying an elliptic curve

[Main results and proof index](README.md)

Let $`q=p^a`$ and $`M=p^b`$ with $`p`$ prime, $`a\ge1`$ and $`b\ge0`$. Let $`L_i(X,Y)=m_iX+n_iY`$ be integral linear forms, each nonzero modulo $`p`$. We need no separation between the forms in this chapter. Write $`G=\mathbb Z/q\mathbb Z`$. For each $`i`$ prescribe integers $`0\le h_i(r)\le M`$ on $`G`$ and put $`H_i=\sum_{r\in G}h_i(r)`$. For a finite list of nonnegative real numbers $`w`$ put

```math
s=\sum_i w_i,\qquad b_*=\max\{s/2,\max_i w_i\},
  \qquad \Phi(w)=(1-b_*)_+(1-s+b_*)_+.
```

An empty maximum in the list is zero. For $`f`$ in a finite dimensional algebra $`A`$ over a field, write $`\operatorname{rk}_A(f)`$ for the rank of multiplication by $`f`$.

**Lemma.** In the algebra $`A=\mathbb F_p[X,Y]/(X^{qM},Y^{qM})`$ one has

```math
\operatorname{rk}_A\left(\prod_i L_i^{H_i}\right)
\ \le\ \sum_{z\in G^2} M^2\,
\Phi\left(\left(\frac{h_i(L_i z)}M\right)_i\right). \tag{1}
```

The two sides involve different kinds of addition. On the left the forms have coefficients in characteristic $`p`$. On the right their arguments are taken modulo $`p^a`$. We put a cyclic group of order $`p^a`$ inside a one-dimensional formal group in characteristic $`p`$, and vary it so that its points coalesce at zero. We use the power $`M`$ to keep track of the prescribed weights at each point.

## 1. A cyclic group specializing to one point

We use a complete discrete valuation ring $`R`$ of characteristic $`p`$, with maximal ideal $`\mathfrak m`$, fraction field $`K`$ and residue field $`k`$. We choose it together with a commutative one-dimensional formal group law

```math
F(X,Y)=X+Y+\text{terms of degree at least two}
  \quad\text{in }R[[X,Y]]
```

and distinct $`t_r\in\mathfrak m`$, $`r\in G`$, such that $`t_0=0`$ and $`F(t_r,t_s)=t_{r+s}`$. Write $`+_F,-_F,[m]_F`$ for this addition, subtraction and multiplication by an integer.

Here are details of existence. Start with $`k=\overline{\mathbb F}_p`$ and $`k[[u]]`$. Choose an elliptic curve with good reduction, ordinary on the generic fiber and supersingular on the special fiber. For odd $`p`$ use

```math
y^2=x(x-1)(x-\lambda),\qquad \lambda=\lambda_0+u,
```

where $`\lambda_0`$ is a root of $`\sum_{j=0}^{d}\binom{d}{j}^2 T^j`$ with $`d=(p-1)/2`$. The polynomial is nonconstant and has values $`1,\binom{2d}{d}`$ at $`0,1`$, both nonzero in $`k`$. Thus the discriminant is a unit and the special fiber is supersingular by [Silverman, *The Arithmetic of Elliptic Curves*, V.4.1](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=165). The generic $`j`$-invariant $`256(1-\lambda+\lambda^2)^3/(\lambda^2(1-\lambda)^2)`$ is transcendental, so that fiber is ordinary by [V.3.1](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=162). At $`p=2`$ take $`y^2+u x y+y=x^3`$. The special cubic is nonsingular. Inversion sends $`(x,y)`$ to $`(x,y+ux+1)`$, so there is a nonzero geometric point of order two on the generic fiber and none on the special fiber.

By the same torsion theorem V.3.1, over an algebraic closure of the fraction field there is a point $`P`$ of exact order $`q`$. Take a finite extension over which it is defined and use its complete valuation ring for $`R`$. Each $`[r]P`$ reduces to the identity since the special fiber has no nonzero geometric $`p`$-power torsion. Reduction is a homomorphism for this good model. Its kernel is described by the elliptic formal group with parameter $`-x/y`$ at the identity, as in [Silverman, IV §§1–3](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=133) and [VII §§2–3](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=204). Use this group law for $`F`$ and the parameters of $`[r]P`$ for $`t_r`$. All power series used on these points converge since their parameters lie in $`\mathfrak m`$.

## 2. One multiplication on the whole grid

Put $`D(T)=\prod_{r\in G}(T-t_r)`$ and form the finite $`R`$-algebra

```math
B=R[X,Y]/(D(X)^M,D(Y)^M)
```

of rank $`(qM)^2`$ as an $`R`$-module. Indeed the two relations are monic in separate variables. Power series in $`R[[X,Y]]`$ can be evaluated in $`B`$, which is complete for the $`\mathfrak m`$-adic topology. Both $`X,Y`$ are nilpotent modulo $`\mathfrak m`$. Use the element

```math
Q=\prod_i\prod_{r\in G}
\big([m_i]_F X+_F[n_i]_F Y-_F t_r\big)^{h_i(r)}.
```

Multiplication by $`Q`$ over $`K`$ has rank at least that of its reduction over $`k`$, by taking minors in the free module. The reduced algebra is $`A`$ with scalars extended to $`k`$, which does not change ranks of matrices over $`\mathbb F_p`$. The lowest possible degree of the reduced product is $`\sum_i H_i`$ and its component there is $`\prod_i L_i^{H_i}`$. Thus the reduced multiplication has rank at least the left side of (1). Indeed in each homogeneous degree choose inputs with independent images under the homogeneous multiplier, up to its rank in that degree. Their images under the full reduced multiplier are jointly independent by considering the smallest degree in a proposed relation.

## 3. The local ranks

Over $`K`$, the Chinese remainder theorem gives one summand per $`z=(c,d)\in G^2`$, with algebra

```math
K[\xi,\eta]/(\xi^M,\eta^M),\qquad
X=t_c+\xi,\quad Y=t_d+\eta.
```

The formal readings in §2 agree with substitution here. One can first evaluate with the same nilpotent variables over $`R`$ and then extend scalars. Change local coordinates to $`\xi' = X-_F t_c,\ \eta'=Y-_F t_d`$. These have zero constant terms and invertible linear parts, since the inverse change uses formal translation by $`t_c,t_d`$. In these coordinates the factor indexed by $`i,r`$ is a unit unless $`r=L_i z`$. At that value it is

```math
[m_i]_F \xi'+_F[n_i]_F\eta',
```

with nonzero linear part $`m_i\xi'+n_i\eta'`$. More generally every invertible formal coordinate change fixing the origin preserves the truncating ideal in this calculation. The $`M`$-th power of a series with zero constant belongs to $`(\xi^M,\eta^M)`$ by Frobenius, and we can apply this to the inverse change as well.

Abbreviate $`e_i=h_i(L_i z)`$, $`h=\sum_i e_i`$ and $`e=\max_i e_i`$. The product up to a unit has order at least $`h`$. For $`h\ge2M-1`$ the multiplication is zero. Otherwise the following two estimates give the local bound.

* For $`e\le h/2`$ split inputs into total degrees below $`l=\lfloor M-h/2\rfloor`$ and degrees at least $`l`$. The latter have images in degrees at least $`l+h`$. Hence the rank is at most

```math
\#\{\xi^a\eta^b:a+b<l\}
  +\#\{\xi^a\eta^b:a+b\ge l+h\}
  =\left\lfloor (M-h/2)^2\right\rfloor,
```

where $`0\le a,b<M`$ in both counts. The equality follows by reflecting the second triangle in the center of the square of exponents.
* For $`e>h/2`$ make the corresponding factor itself the first coordinate $`U`$, adjoining any complementary linear coordinate $`V`$. This is invertible by the linear part criterion above. The product is now $`U^e`$ times an element of order at least $`h-e`$. When $`e=M`$ the result is zero. Otherwise its rank equals the rank of multiplication by that remaining element modulo $`(U^{M-e},V^M)`$, since multiplication by $`U^e`$ embeds this smaller quotient as an ideal of the original one. In the smaller quotient every degree from $`M-e`$ through $`M-e+(h-e)-1`$ has dimension $`M-e`$, as $`h-e\le e`$. Split the input at degree $`M-e`$. The low inputs contribute at most their number, and the higher inputs have images above the indicated range. This gives the bound

```math
(M-e)M-(M-e)(h-e)=(M-e)(M-h+e).
```

Both bounds are at most $`M^2\Phi((e_i/M)_i)`$. They include $`M=1`$, for which the local rank is just the indicator of avoidance. Summing over the grid and applying §2 proves (1).
