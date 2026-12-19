# Extending a curve by complementary minors

[Main results and proof index](README.md)

Let $`\mu>2`$, $`0<\beta\le1`$, $`\eta=1-\beta`$ and $`E=\mu-2\beta`$. Fix

```math
0\le\eta<\xi<t_0\le t\le t_1,\qquad
3E^2>2\mu\xi+\xi^2. \tag{1}
```

The interval lengths will be $`N^{t+o(1)}`$. Use the coefficient relations of [the progression argument](../slope-patch/README.md#2-the-coefficient-problem). Thus

```math
va+wb=c(z_0+sx),\quad |a|,|b|,c\le N^{\beta+o(1)},\quad c>0,\quad
v,w=N^{\mu+o(1)},\quad g=(v,w)=N^{o(1)}.
```

All variables here are integers of polynomial magnitude. Put $`W=w/g`$ and use the ordinate

```math
y=ga/c,\qquad cy\equiv c L(x)\pmod W,\qquad
L(X)\equiv(v/g)^{-1}(z_0+sX)\pmod W \tag{2}
```

with integral linear $`L`$. This is a congruence on numerators and needs no hypothesis on $`(c,W)`$.

Suppose at least $`N^{t-\eta-o(1)}`$ distinct arguments $`|x|\le N^{t+o(1)}`$ have points $`(x,y)`$ on an irreducible curve $`F(X,Y)=0`$ over the rationals. Take its defining polynomial primitive integral of polynomial height, total degree $`q`$, degree $`e\ge1`$ in $`Y`$, both bounded independently of $`N`$.

**Claim.** There is a fixed $`\delta>0`$ such that *every* relation (2) of the stated heights with $`|x|\le N^{t+\delta+o(1)}`$ has $`F(x,y)=0`$. The same $`\delta`$ works for all fixed $`t\in[t_0,t_1]`$ and the stated degree bounds. Only finitely many such $`t`$ are needed.

## 1. Evaluation and multiplication

For integers $`H\ge K\ge e`$ with $`H-K\ge q-e`$, use the polynomial space with monomials

```math
X^i Y^j,\qquad i,j\ge0,\quad i+j\le H,\quad j\le K.
```

Write $`n,I,J`$ for the number of monomials and the sums of $`i`$ and $`j`$. Use $`r,I',J'`$ for the corresponding quantities in the smaller space with parameters $`H-q,K-e`$. Set $`m=n-r`$. All these integers will be fixed before $`N`$ increases. Let $`D_F`$ be the $`n`$ by $`r`$ coefficient matrix of multiplication by $`F`$ from the smaller space to the larger. Its maximal minors have gcd one, since multiplication by the reduction of a primitive polynomial is injective over every prime field.

Apply [the regular prime selection](../slope-patch/curve.md#2-a-prime-with-many-regular-points) at exponent $`\pi=t-\xi>0`$. The argument requires only $`\pi<t-\eta`$ for selection. We get a prime $`p=N^{\pi+o(1)}`$ coprime to $`W`$ and at least $`N^{\xi-\eta-o(1)}`$ points with $`(x,y)`$ in a common residue class, $`p\nmid c`$ and $`F_Y(x,y)`$ a unit at $`p`$.

On these points use evaluation rows

```math
\big(c^K x^i y^j\big)_{i,j}.
```

The rational kernel is exactly the span of $`D_F`$. Indeed any additional relation would have nonzero resultant with $`F`$ in $`Y`$, of bounded degree in $`X`$, contradicting the number of distinct arguments. The bounds on total and $`Y`$ degrees of a quotient by $`F`$ are precisely the two smaller bounds by additivity of degrees. Choose $`m`$ independent rows and call the resulting integer matrix $`A`$.

## 2. The same integer at two places

For every set $`S`$ of $`m`$ columns we have

```math
\det A_S=\pm h\det (D_F)_{S^c}
```

with a common nonzero integer $`h`$. To see this, adjoin any $`m`$ columns $`C`$ to the left of $`D_F`$ to make a basis, and write

```math
h=\frac{\det(AC)}{\det[C,D_F]}.
```

Both determinants change by the same factor under a change of the quotient basis. Taking coordinate columns gives the minor identities, also when both determinants vanish. The gcd-one property makes $`h`$ integral. Every minor of $`A`$ is divisible by $`p^{\binom m2}`$ by [the regular-branch expansion](../slope-patch/curve.md#3-a-second-determinant). That expansion applies to arbitrary polynomial columns after division by the row units $`c^K`$. Consequently $`p^{\binom m2}\mid h`$.

Put

```math
d=\operatorname{content}\big(F(X,L(X)+WY)\big),\qquad
F_*(X,Y)=F(X,L(X)+WY)/d,
```

where content means the positive gcd of the integer coefficients. For the substitution $`Y\mapsto L(X)+WY`$ on the two spaces write $`S_0,S_1`$ for the matrices acting on coefficient columns. They have determinants $`W^J,W^{J'}`$ by triangularity and satisfy

```math
S_0D_F=dD_{F_*}S_1.
```

The matrix $`A S_0^{-1}`$ is integral since its rows are evaluations at $`y_*=(y-L(x))/W`$ with $`c y_*`$ integral by (2). Its kernel matrix is $`D_{F_*}`$. Using $`S_0 C`$ for the quotient basis in the determinant formula above gives the corresponding integer

```math
h_* = h d^r W^{J'-J}.
```

Since $`p\nmid W`$, we conclude

```math
|h|d^r\ge W^{J-J'}p^{\binom m2}. \tag{3}
```

The same content $`d`$ gives the useful divisibility

```math
d\mid c^e F(x,y) \tag{4}
```

for every relation (2), by evaluating $`F_*`$ at $`(x,y_*)`$ and clearing denominators.

## 3. The real bound

Set $`T=N^t`$, $`F_T(X,Y)=F(TX,Y)`$ and use the maximum coefficient norm. Under $`X\mapsto TX`$ the determinants of the substitutions are $`T^I,T^{I'}`$, and the content factor in the matrix identity is now one, since we use $`F_T`$ without any normalization. The evaluation matrix with columns scaled by $`T^{-i}`$ has complementary-minor scalar $`h T^{I'-I}`$ against $`D_{F_T}`$ by the same calculation. Its entries are bounded by $`N^{K\beta+o(1)}`$ since $`|x|/T\le N^{o(1)}`$. Consequently

```math
|h|T^{I'-I}\|F_T\|^r\ll N^{mK\beta+o(1)}.
```

Indeed the largest absolute maximal minor of $`D_{F_T}`$ is at least a positive constant times $`\|F_T\|^r`$. On the compact unit sphere of real polynomials with the two degree bounds, the multiplication matrix has full column rank everywhere. Take the minimum there and use homogeneity.

Combine with (3) to obtain

```math
\frac{N^{e\beta}\|F_T\|}{d}
  \le N^{-\Delta/r+o(1)},\qquad
\Delta=\mu(J-J')+\pi\binom m2
  -\beta(mK+er)-t(I-I'). \tag{5}
```

If $`\Delta/r`$ is bounded below by a fixed positive number, take $`\delta>0`$ with $`q\delta<\Delta/r`$. For the larger interval the absolute value of $`c^eF(x,y)/d`$ is then $`o(1)`$ by evaluating at $`(x/T,y)`$ and using $`|cy|,c\le N^{\beta+o(1)}`$. By (4) this is an integer, proving the claim.

## 4. Choosing the spaces

Put $`R=q/e\ge1`$, and let $`K`$ increase with $`H/K\to 1+u`$ for fixed $`u\ge0`$, still taking $`H-K\ge q-e`$. Elementary summation gives

```math
\begin{aligned}
  r/K^2&\to u+1/2, & m/K&\to e(u+R),\\
  (I-I')/K^2&\to e\big(R(u+1/2)+u^2/2\big),
  &(J-J')/K^2&\to e(u+R/2).
\end{aligned}
```

For instance the removed region consists of $`q`$ diagonals of total degree at the upper boundary and $`e`$ rows at the upper $`Y`$ boundary, with a bounded overlap. With $`Z=u+R`$ the limit of $`\Delta/(e K^2)`$ is

```math
E Z-\frac{(t-e\pi) Z^2}{2}
  -\frac{E R+\beta}2+\frac{t(R^2-R)}2.
```

Here $`t-e\pi\le\xi`$ and $`t\ge\xi`$. A lower bound is therefore

```math
E Z-\frac{\xi Z^2}{2}
  -\frac{E R+\beta}2+\frac{\xi(R^2-R)}2.
```

Take $`Z=\max(R,E/\xi)`$. If $`R\le E/\xi`$, completing the square in $`R`$ gives a lower bound of

```math
\frac{3E^2-2\mu\xi-\xi^2}{8\xi}>0.
```

Otherwise the expression is $`((E-\xi)R-\beta)/2`$, increasing since (1) implies $`E>\xi`$ using $`\mu\ge E`$. At $`R=E/\xi`$ it has the preceding lower bound as well.

We can now fix sufficiently large $`H,K`$ for each of the finitely many degree pairs so that $`\Delta/r`$ is uniformly positive. The limits used above are uniform for $`t`$ in the bounded interval, as the expression in (5) is affine in $`t`$. This completes the extension proof.
