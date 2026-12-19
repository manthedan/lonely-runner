# Lowering the degree of the curve

[Main results and proof index](README.md)

Use (3) and (4) in [the interval argument](README.md#3-choosing-an-interval-and-two-degrees). The smallest interval contains at least $`N^{t-\eta-o(1)}`$ distinct integer arguments $`0\le x\le N^t`$ with $`z=z_0+sx`$, $`y=a/c`$. Here $`t>\eta`$ and all input integers have polynomial magnitude.

## 1. Mixed monomials

Take fixed positive integers $`K\le H`$ and the columns

```math
x^i a^j c^{K-j},\qquad
i,j\ge0,\quad i+j\le H,\quad j\le K.
```

Write $`n`$ for the number of columns, $`I`$ for the sum of their exponents $`i`$, and $`J`$ for the sum of their exponents $`j`$. Every $`n`$-row determinant has magnitude at most $`N^{\beta K n+t I+o(1)}`$. It is divisible by

```math
(w/(v,w))^J. \tag{6}
```

Indeed replace $`a`$ by $`va-(z_0+sx)c`$. This is a triangular column operation of determinant $`v^J`$ since lowering $`j`$ by $`l`$ raises the $`x`$ degree by at most $`l`$. The new entries have factors $`w^j`$ by (3), proving (6).

We choose $`H,K`$ so that $`\beta K n+t I<\mu J`$. To see this is possible, let $`K`$ tend to infinity with $`H/K\to\lambda\ge1`$. Then

```math
n/K^2\to\lambda-1/2,\qquad
I/K^3\to\lambda^2/2-\lambda/2+1/6,\qquad
J/K^3\to\lambda/2-1/3.
```

These follow by summing each fixed-$`j`$ row of the monomials. The limit of $`(\beta K n+t I)/J`$ is

```math
2\beta+t/3+t(\lambda-2/3)
  +\frac{3\beta+t}{9(\lambda-2/3)}.
```

At $`\lambda=2/3+\sqrt{(3\beta+t)/(9t)}>1`$ this is

```math
2\beta+t/3+\tfrac23\sqrt{t(3\beta+t)}<\mu
```

by the middle inequality of (4), since $`\mu-2\beta>t/3`$. Fix a sufficiently large finite choice before taking $`N`$ to infinity.

Thus the columns have deficient rank. Dividing each row by $`c^K`$ gives a nonzero polynomial relation in $`x,y`$ of bounded degree and polynomial height by fixed-order minors. Factor over the rationals and retain one irreducible factor $`F`$ vanishing on a fixed positive fraction of the points. We can take integral coefficients of polynomial magnitude by [the integer factor bound](../polynomial-lifts/digits.md#3-application-by-rows). Since the arguments $`x`$ are distinct we have $`\deg_y F\ge1`$. We may discard the points where $`F_y=\partial F/\partial y`$ vanishes. Indeed the resultant in $`y`$ of $`F`$ and $`F_y`$ is a nonzero polynomial in $`x`$ of bounded degree. This uses irreducibility in characteristic zero and gives only boundedly many exceptional arguments.

## 2. A prime with many regular points

By (4) choose a constant $`0<\pi<t-\eta`$ with

```math
(2D+1)\beta+D^2t<D\mu+D(2D+1)\pi. \tag{7}
```

Choose a prime $`p=N^{\pi+o(1)}`$ prime to $`w`$ for which a fixed positive fraction of the retained points have $`p\nmid c`$ and $`F_y(x,y)`$ a unit at $`p`$. Indeed each point loses boundedly many primes $`\ge N^\pi`$, by the polynomial bounds on $`w,c`$ and the numerator of the nonzero derivative. A sufficiently large fixed number of disjoint dyadic prime intervals above $`N^\pi`$ supplies enough candidates by Bertrand's postulate.

Some residue class of $`(x,y)`$ modulo $`p`$ contains at least $`N^{t-\eta-\pi-o(1)}`$ of these points. For each residue of $`x`$, the polynomial $`F(x,Y)`$ modulo $`p`$ cannot vanish identically if there is a regular point there. Hence there are boundedly many possible residues of $`y`$ at each $`x`$ residue.

## 3. A second determinant

On the selected residue class use the $`m=2D+1`$ columns

```math
(cx^i)_{0\le i\le D},\qquad (ax^i)_{0\le i<D}.
```

Every square determinant gains $`(w/(v,w))^D`$ by (6) with $`K=1,H=D`$. Independently it is divisible by $`p^{m(m-1)/2}`$.

Here is the latter divisibility in detail. Work in the rationals with denominator prime to $`p`$. After dividing each row by its unit $`c`$ the entries are polynomial functions of $`x,y`$. Choose one point $`(x_*,y_*)`$ in the class. Construct a polynomial $`f(T)`$ of degree less than $`m`$ with $`f(0)=y_*`$ and

```math
F(x_*+T,f(T))\equiv0\pmod {T^m}.
```

Starting with the constant term, at degree $`j\ge1`$ the new coefficient enters multiplied by $`F_y(x_*,y_*)`$, a unit. This gives the polynomial by recursion. For every point of our class, $`T=x-x_*`$ is divisible by $`p`$, so $`F(x,f(T))`$ vanishes modulo $`p^m`$. Also $`F(x,y)=0`$. The difference factors by $`f(T)-y`$, and the other factor is congruent to $`F_y(x_*,y_*)`$ modulo $`p`$. Thus $`y\equiv f(T)\bmod p^m`$.

Each column vector is therefore a linear combination of the columns of powers $`T^j`$, $`0\le j<m`$, plus a vector divisible by $`p^m`$. In the determinant expansion the powers used must be distinct, and each power contributes $`p^j`$. Allowing any number of remainder vectors of cost $`p^m`$ leaves at least $`m(m-1)/2`$ powers of $`p`$. This proves the divisibility for the integer determinant.

Since $`p\nmid w`$, (7) now makes every such determinant zero. A nonzero relation $`y Q(x)=P(x)`$ follows by the independence of $`1,x,\ldots,x^D`$, with $`\deg P\le D,\deg Q<D`$, $`Q\ne0`$ and coefficients of polynomial size. The relation holds on the entire retained curve. Indeed, otherwise its resultant with $`F`$ in $`y`$ is a nonzero polynomial of bounded degree in $`x`$, whereas it vanishes at every point of the selected residue class, whose number tends to infinity. Irreducibility forces divisibility by $`F`$ over $`\mathbb Q(x)`$.

Cancel common factors in $`P,Q`$, excluding at most boundedly many arguments. A constant denominator is impossible since then every reduced denominator of $`a/c`$ would divide the same nonzero polynomial-size integer. The $`c`$ are distinct and $`(a,c)\le N^{o(1)}`$, so this would give at most $`N^{o(1)}`$ arguments. This proves (5) of [the interval argument](README.md#3-choosing-an-interval-and-two-degrees).
