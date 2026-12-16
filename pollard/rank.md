# A grid rank bound for abelian p-groups

This is the common input to the [capped convolution theorem](README.md) and the [bounds for several projections](projections.md). We first give an elementary proof in the cyclic case. A formal group then gives the same rank bound without any cyclicity assumption.

## 1. Statement

Let $`G`$ be a finite abelian $`p`$-group, with nonempty subsets $`A,B`$ of sizes $`a,b`$. A pair $`(s,t)\in A\times B`$ survives if for each $`1\le j\le d`$,

```math
L_j(s,t)=u_js+v_jt\notin H_j
```

where $`H_j\subseteq G`$. Write $`r(z)`$ for the number of surviving pairs with $`L_0(s,t)=u_0s+v_0t=z`$. All coefficients are integers prime to $`p`$. Use their reductions modulo $`p`$ to define

```math
R=\mathbf F_p[x,y]/(x^a,y^b),\qquad
P=\prod_{j=1}^d (u_jx+v_jy)^{|H_j|},\qquad \ell=u_0x+v_0y.
```

**Rank lemma.** For every positive integer $`k`$,

```math
\sum_z \min(k,r(z))
\ \ge\ \dim_{\mathbf F_p}\operatorname{span}
\{P x^i \ell^h:0\le i<k,\ h\ge0\}. \tag{1}
```

In particular, taking $`k=a`$ gives a lower bound for the number of surviving pairs by the rank of multiplication by $`P`$ on $`R`$. Indeed $`r(z)\le a`$ because $`v_0`$ is a unit, and the displayed span is $`PR`$ since $`x,\ell`$ generate $`R`$ and $`x^a=0`$.

## 2. Proof in the cyclic case

Take $`G=\mathbb Z/p^e\mathbb Z`$ with $`e\ge1`$ and $`\zeta`$ a primitive $`p^e`$th root of unity. Use nonnegative representatives of the coefficients. Work in the grid algebra

```math
\mathbb Z[\zeta][X,Y]\bigg/
  \left(\prod_{s\in A}(X-\zeta^s),\prod_{t\in B}(Y-\zeta^t)\right).
```

This has free rectangular monomial basis by monic division. Set

```math
\mathcal P=\prod_{j=1}^d\prod_{w\in H_j}
(X^{u_j}Y^{v_j}-\zeta^w),
  \qquad \mathcal L=X^{u_0}Y^{v_0}-1.
```

Consider columns $`\mathcal P(X-1)^i\mathcal L^h`$ in this basis, for $`0\le i<k`$ and $`h\ge0`$. After extension to $`\mathbb C`$, evaluation on the grid identifies the algebra with the functions on $`A\times B`$ by interpolation. The columns vanish off the surviving pairs. On surviving pairs at output $`z`$ the value of $`\mathcal L`$ is constant, so the rank there is at most $`\min(k,r(z))`$. The sum of these ranks bounds the total rank from above.

Reduction by $`\zeta\mapsto1`$ in $`\mathbf F_p`$ is well defined since $`\Phi_{p^e}(1)=p`$. Setting $`X=1+x`$, $`Y=1+y`$ gives $`R`$. The reduced column has no terms below degree $`\sum_j|H_j|+i+h`$ and its part of that degree is $`Px^i\ell^h`$. Select a finite independent family of the latter terms. The corresponding reduced columns are independent, by taking the smallest contributing degree in a putative relation. A nonzero minor lifts, so the original columns are independent over $`\mathbb C`$ as well. This proves (1). For background on the cyclotomic method see [Károlyi, Lemma 5](https://karolyigy.web.elte.hu/preprints/eh.pdf).

## 3. Encoding any finite abelian p-group

We need distinct scalar labels for the elements of $`G`$, all reducing to zero, with addition given by a convergent power series whose linear term is $`X+Y`$. We include the details of the Lubin–Tate construction used here. For background see [Lurie, Lecture 24](https://people.math.harvard.edu/~lurie/205notes/Lecture24-LubinTate.pdf).

Choose $`s,r\ge1`$ so that $`G`$ embeds in $`(\mathbb Z/p^s\mathbb Z)^r`$. Put

```math
q=p^r,\qquad f(X)=pX+X^q.
```

For any prescribed linear form over $`\mathbb Z_p`$ in finitely many variables there is a unique power series $`U`$ with zero constant term and that linear part satisfying

```math
f(U(X_1,\ldots,X_m))=U(f(X_1),\ldots,f(X_m)).
```

Indeed, the degree-one terms already agree. When the identity holds through degree $`j-1`$, $`j\ge2`$, the residual in degree $`j`$ has coefficients divisible by $`p`$, since modulo $`p`$ the identity holds for every series by Frobenius. Adding a homogeneous term of degree $`j`$ changes that residual by $`p-p^j`$ times the added term. This gives existence and uniqueness by induction.

These commuting series are closed under substitution. The one with linear part $`X+Y`$ therefore defines an associative commutative formal group law $`F`$, since the two sides of each identity have the same linear part. The identity is zero and the inverse has linear part $`-X`$. Write $`[u]`$ for multiplication by an integer $`u`$ in this law. Its linear part is $`uX`$. In particular $`[p]=f`$ by uniqueness.

Take a finite extension of $`\mathbb Q_p`$ splitting $`f^{\circ s}`$, with valuation ring $`\mathcal O`$ and maximal ideal $`\mathfrak m`$. All roots are integral by monicity and lie in $`\mathfrak m`$ since the reduction is $`X^{q^s}`$. They are simple, since for $`x\in\mathfrak m`$,

```math
f'(x)=p(1+p^{r-1}x^{q-1})\ne0,
```

and $`f`$ preserves $`\mathfrak m`$. The series converge there. The roots form the kernel of $`[p^s]`$ on this group, of size $`p^{rs}`$, and its subgroup killed by $`p`$ has size $`q=p^r`$. By the structure theorem for finite abelian groups the kernel is isomorphic to $`(\mathbb Z/p^s\mathbb Z)^r`$. We have obtained injective labels $`\xi_g\in\mathfrak m`$ with

```math
\xi_{g+h}=F(\xi_g,\xi_h).
```

## 4. Proof of the rank lemma in general

Use the finite free $`\mathcal O`$-algebra

```math
\mathcal O[X,Y]\bigg/
  \left(\prod_{g\in A}(X-\xi_g),\prod_{g\in B}(Y-\xi_g)\right).
```

Modulo $`\mathfrak m`$ it is $`R`$ extended to the residue field. In particular $`X^a`$ and $`Y^b`$ vanish modulo $`\mathfrak m`$, so all formal series in $`X,Y`$ with coefficients in $`\mathcal O`$ converge in this complete algebra. Define

```math
\mathcal L_j=F([u_j]\,(X),[v_j]\,(Y)),\qquad
\mathcal P=\prod_{j=1}^d\prod_{w\in H_j}(\mathcal L_j-\xi_w).
```

At the grid point for $`(g,h)`$, $`\mathcal L_j`$ takes value $`\xi_{L_j(g,h)}`$. The columns $`\mathcal P X^i\mathcal L_0^h`$ therefore have the same rank upper bound as in Section 2 after passing to the fraction field. Modulo $`\mathfrak m`$ their indicated homogeneous terms are again $`Px^i\ell^h`$, since the linear term of $`\mathcal L_j`$ is $`u_jX+v_jY`$. Independence over $`\mathbf F_p`$ persists after extending the residue field. The same lowest-degree and minor arguments prove (1).

## 5. A finite lower bound on the rank

If the forbidden counts are bounded by $`f_j M`$ for nonnegative integers $`f_j`$ and a common $`p`$-power $`M`$, we may replace the exponents by $`f_j M`$ for the uncapped assertion. Increasing exponents restricts the image of multiplication. Put

```math
r(c,d)=\operatorname{rank}\left[\prod_j(u_jx+v_jy)^{f_j}
  \ \text{acting by multiplication on }\
\mathbb F_p[x,y]/(x^c,y^d)\right]
```

and take this rank to be zero when either dimension is zero. Write $`a/M=A_0+\alpha`$, $`b/M=B_0+\beta`$ with $`A_0,B_0`$ integral and $`0\le\alpha,\beta<1`$. The number of surviving pairs is at least

```math
\begin{aligned}
  M^2\big(& (1-\alpha)(1-\beta)\,r(A_0,B_0)
    +\alpha(1-\beta)\,r(A_0+1,B_0)\\
  & +(1-\alpha)\beta\,r(A_0,B_0+1)
    +\alpha\beta\,r(A_0+1,B_0+1)\big).
\end{aligned}
```

Indeed, split the monomial basis by both exponent residues modulo $`M`$. Frobenius turns the action on each block into the indicated multiplication in the variables $`x^M,y^M`$. This count continues to apply to $`p`$-adic integers in relative measures, with $`M`$ a reciprocal power of $`p`$. Approximate all sets by cylinders in measure. Trim each approximating forbidden set to its prescribed upper bound if necessary, which removes only a quantity tending to zero. The surviving pair measures converge by a union bound, while the bilinear interpolation is continuous at integer grid lines.
