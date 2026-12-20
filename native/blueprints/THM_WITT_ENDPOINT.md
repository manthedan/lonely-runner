# THM_WITT_ENDPOINT

[THM_WITT_ENDPOINT](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [THM_WITT_STAR].** For any prime $`p\ge5`$, take a finite list of integral rows on the two-dimensional torus, none zero modulo $`p^2`$. Suppose all heavy rows $`pw`$ give one projective direction $`w\bmod p`$, and the light rows nonzero modulo $`p`$ number at most $`2p-1`$, with at most $`p-1`$ per projective direction. Some point with denominator dividing $`p^2`$ clears all rows at $`(p+1)/(2p^2)`$. For $`p=3`$ see [Star](THM_WITT_STAR.md) Step 12.

Suppose otherwise. Use Star Steps 1–3. The heavy direction is $`x`$ and the light factors are $`L_r=rX+Y`$, $`0\le r<p`$, each with positive multiplicity $`\mu_r`$, $`\sum\mu_r=2p-1`$. In

```math
F=\prod_r L_r^{\mu_r},\qquad Z_r=[X^{p-1}Y^{p-1}]F/L_r
```

the quantities $`\mu_r Z_r`$ are all the same nonzero $`h`$ in $`\mathbb F_p`$. Quotients in coefficient expressions are taken before extraction.

**Step 2 [1].** Use low digits $`a,b`$ with $`a\ne0\bmod p`$ and high digits $`X,Y`$. Put $`R=(p-1)/2`$ and $`C(z)=\lfloor(z+R)/p\rfloor`$. Each light row of slope $`r`$ has form

```math
\lambda(r,1)+p(\alpha,\epsilon),\qquad p\nmid\lambda.
```

Its forbidden line has equation $`L_r(X,Y)+f=0`$ with $`f=(C(\lambda(ar+b))+\alpha a+\epsilon b)/\lambda`$ over the field.

Two lines of one slope cannot coincide at any permitted digits. Deleting one copy would give a product vanishing on the high plane of degree $`2p-2`$ with nonzero coefficient $`Z_r`$ at $`X^{p-1}Y^{p-1}`$, impossible by reduction modulo $`X^p-X,Y^p-Y`$.

**Step 3 [2].** Vary $`a`$ at fixed $`z=ar+b`$. For two rows of the same slope the difference in $`f`$ has form $`A a+B(z)`$ with $`B(0)=0`$. Thus $`A\ne0`$ and $`B(z)=0`$ for all $`z`$. In particular $`C(\lambda z)/\lambda-C(\lambda' z)/\lambda'`$ is linear in $`z`$ modulo $`p`$. By Star Steps 5–6 the coefficient of degree $`p-2`$ in this difference is $`-(\lambda^{-2}-(\lambda')^{-2})/24`$. Indeed the nonperiodic parts $`Q(z)`$ cancel there. Hence after changing signs each slope has one leading multiplier $`\lambda_r`$ and one common $`\epsilon_r`$.

The product of all forbidden equations vanishes identically. As in [Plane](THM_WITT_PLANE.md) Step 3 its homogeneous component of degree $`2p-2`$ has zero coefficient at $`X^{p-1}Y^{p-1}`$. Thus the sum over slopes of the mean of $`f`$ within each slope is zero, by $`\mu_r Z_r=h`$. Star Step 6 now gives common $`\lambda_r^2`$. We may set every $`\lambda_r=1`$ by signs and a common scalar change. Write $`\alpha_r`$ for the mean of the upper first entries within direction $`r`$, $`e_r=\epsilon_r`$. Then

```math
f_r=C(ar+b)+a\alpha_r+b e_r,\qquad \sum_r f_r=0,\qquad\sum_r e_r=-1,
```

where the last identity follows by increasing $`b`$ by one, as in Star Step 7.

**Step 4 [3, OBJ_WITT_SECOND].** Define a symmetric matrix, linear in $`\mu`$, by

```math
A_{rs}=(\mu_s-\mu_r)/(s-r)\quad(r\ne s),\qquad
A_{rr}=-\sum_{s\ne r} A_{rs}.
```

The coefficient at $`X^{p-2}Y^{p-1}`$ in the product of affine equations is zero. Indeed reduction drops degree by at least $`p-1>2`$. For distinct row indices of slopes $`r,s`$ the coefficient used after deleting them is

```math
U_{rs}=[X^{p-1}Y^{p-1}]XF/(L_r L_s).
```

For $`r\ne s`$, $`(s-r)U_{rs}=Z_r-Z_s`$, so $`\mu_r\mu_s U_{rs}=h A_{rs}`$. For each fixed row the sum of $`U_{rs}`$ over all other indices is zero, since this is the coefficient of the same top monomial in $`X\partial_Y(F/L_r)`$ and the derivative would contribute a factor $`p`$. Thus the within-slope sum over ordered pairs is $`h A_{rr}`$ too.

**Step 5 [4].** Multiply the zero coefficient by $`2/h`$ to count ordered pairs. Replacing individual $`f`$ by the slope means $`f_r`$ changes this quadratic expression only by a constant times $`a^2`$, since the deviations within each slope are centered multiples of $`a`$. Consequently, writing $`C_r=C(ar+b)`$ and $`\mathbf C=(C_r)_r`$, we have

```math
\mathbf C^t A(\mu)\mathbf C
\in\mathcal L=\operatorname{span}\{aC_r,bC_r,\ a^2,ab,b^2:0\le r<p\}
```

as functions of all integer $`a,b`$ with $`p\nmid a`$, valued in $`\mathbb F_p`$.

**Step 6 [5].** The vectors satisfying this membership condition form a translation-invariant linear subspace in the slope variable. Indeed replacing $`b`$ by $`b+aj`$ permutes $`C_r`$ cyclically up to fixed multiples of $`a`$ from lifting $`r+j`$, which contribute terms in $`\mathcal L`$. All translates of $`\mu`$ span the whole space since $`\sum\mu_r=-1`$ in the field. In the group ring $`\mathbb F_p[T]/((T-1)^p)`$ the polynomial with coefficients $`\mu_r`$ is a unit by its value at one. Hence the condition holds for the vector supported at zero with value one. Use its matrix $`A`$ from now on. We have

```math
(A\mathbf C)_r=(C_r-C_0)/r\quad (r\ne0)
```

and for some fixed vectors $`u,v`$ and quadratic form $`P`$,

```math
\tfrac12\mathbf C^t A\mathbf C+a\,u^t\mathbf C+b\,v^t\mathbf C+P(a,b)=0.
```

**Step 7 [6].** Take distinct $`r,s\in\{1,\ldots,p-1\}`$, $`c=r-s`$, $`ac\equiv1\bmod p`$, $`b=R-ar`$. In two steps of $`b`$ the increments of $`\mathbf C`$ are successive unit vectors at $`r,s`$. Therefore the second difference of the quadratic term is

```math
(C_s-C_0)/s-(C_r-C_0)/r+\tfrac1{2s}-\tfrac1{2r},
```

using $`A_{rs}=0`$. The remaining terms give $`a(u_s-u_r)+b(v_s-v_r)+2v_s+q`$ for a constant $`q`$. With $`t`$ the representative of $`r/c`$ in $`\{2,\ldots,p-1\}`$ we have

```math
C_r=0,\quad C_s=(1-ac)/p,\quad C_0=(t-ar)/p.
```

Multiplying by $`c`$ gives

```math
\frac{c(r-ct)/p+c^2/2}{rs}
  +\beta_s-\beta_r+c(w_s+w_r)=0,
  \quad
\beta_r=u_r-rv_r,\qquad w_r=(v_r+q)/2.
```

Here and below divide numerators divisible by $`p`$ before reduction.

**Step 8 [7].** For units use the multiplicative lifts $`\langle r\rangle=r^p\bmod p^2`$ and $`E_r=(r-\langle r\rangle)/p`$. Replacing $`r,s,c`$ in the fraction by $`\langle r\rangle,\langle s\rangle,\langle r\rangle-\langle s\rangle`$ changes it by $`E_r/r-E_s/s`$, absorbable in $`\beta`$. The lifted ratio is

```math
\frac{\langle r\rangle}{\langle r\rangle-\langle s\rangle}
\equiv \frac{t^p}{t^p-(t-1)^p}\pmod{p^2}.
```

Set $`q_p(t)=(t^{p-1}-1)/p\bmod p`$. Subtracting $`t`$ from this ratio and dividing by $`p`$ gives $`t(t-1)(q_p(t-1)-q_p(t))`$. Hence the new fraction in Step 7 equals

```math
\frac{1}{2t(t-1)}+q_p(t-1)-q_p(t).
```

**Step 9 [8].** Average over simultaneous nonzero field dilations of $`r,s`$. This fixes $`t`$ and cancels the difference of $`\beta`$ values. In the final term the average of $`\lambda w_{\lambda r}`$ is a constant divided by $`r`$. Since $`c(1/r+1/s)=(2t-1)/(t(t-1))`$, some constant $`K`$ satisfies

```math
q_p(t)-q_p(t-1)=\frac{1/2-K(2t-1)}{t(t-1)}
  \qquad (2\le t<p).
```

For $`p\ge7`$ summing the formula and using $`q_p(1)=0`$ gives

```math
q_p(4)-2q_p(2)=K/12-1/8,\quad
q_p(6)-q_p(2)-q_p(3)=K/10-1/6.
```

The quotient is additive under multiplication modulo $`p`$ by expansion. Thus $`K=3/2`$ and $`K=5/3`$, a contradiction.

**Step 10 [1–3, five].** For $`p=5`$ use the following exact finite check. For $`\mu_r\in\{1,2,3,4\}`$ summing to nine, compute

```math
Z_r=\prod_t(t-r)^{\mu_t-1}-1.
```

Indeed $`F=(Y^p-YX^{p-1})G`$ where $`G=\prod_t L_t^{\mu_t-1}`$ has degree $`p-1`$. Dehomogenize at $`X=1`$ and divide the first factor by $`Y+r`$, obtaining $`\sum_{j=0}^{p-1}(-r)^jY^{p-1-j}-1`$. Extracting degree $`p-1`$ in the product with $`G`$ gives the formula. The equal nonzero $`\mu_rZ_r`$ test leaves just the five permutations of $`(1,2,2,2,2)`$. Translate the slopes so the singleton is at zero.

**Step 11 [10].** By an upper-digit change $`(X,Y)\mapsto(X,Y)+H(a,b)`$ with an arbitrary linear map $`H`$, kill both upper entries of the singleton at zero and one row at one. Thus $`e_0=e_1=0`$ and $`e_4=-1-e_2-e_3`$. The upper first entries are $`\{0\}`$ at zero, a two-element set containing zero at one, and any two-element set at each of $`2,3,4`$. Distinctness follows from Step 2.

**Step 12 [11, checks].** For each of the resulting $`25\cdot4\cdot10^3=100000`$ choices, the [oracle](../oracle.py) finds $`a\in\{1,2\}`$ and $`0\le b,X<5`$ for which

```math
\{rX+C(ar+b)+a\alpha+be_r:0\le r<5,\ \alpha\text{ in the set at }r\}
```

has fewer than five elements. Taking $`-Y`$ in the complement contradicts failure. The oracle also checks 1,272 instances of the lift identity in Step 8 across primes through 23 and all constants in the recurrence of Step 9 at the six primes $`7\le p\le23`$.
