# A large negative coefficient away from order seven

[Main results and proof index](README.md)

Let $`G=\mathbb Z/n`$ with $`7\mid n`$ and prime divisors restricted to

```math
7,\ 13,\ 19,\quad\text{or any prime at least }29.
```

Let $`\lambda=1/\ell`$ if there is a prime factor two modulo three, taking the least such factor $`\ell`$, and let $`\lambda=0`$ otherwise. Put $`\alpha=(1+\lambda)/3`$. Let $`A=-A\subseteq G`$ have no primitive triple, i.e. no $`x,y,x+y\in A`$ with $`\gcd(x,y,n)=1`$.

**Lemma.** If $`\mu A\ge\alpha`$, there is a character $`\chi`$ of order other than seven with

```math
\widehat{1_A}(\chi)<-.14. \tag{1}
```

The same conclusion holds eventually for a sequence with $`\mu A\ge\alpha-o(1)`$. We use normalized counting measure and real Fourier coefficients, the latter by symmetry.

## 1. Densities on seven classes

Put $`L(t)=\min(13t-1,(13t-1)/12)`$. Let $`f_j`$ denote the density of $`A`$ within the class $`j\bmod7`$. By [averaging the other prime digits](../coprime-sparse-seven/rank.md#2-applying-rank-estimates),

```math
L(f_i)+L(f_j)+L(f_{i+j})\le1 \qquad ((i,j)\ne(0,0)\bmod7). \tag{2}
```

Indeed all other prime tests are at least thirteen, and higher digits at seven are untested, where $`13\le2\cdot7`$. Use densities of the indicator in (2) even if we later scale it down. In a sequential argument we can take limits of the seven means, preserving (2).

Put $`c=f_0`$. We claim $`c\le22/39`$ when the mean is at least $`1/3`$. There is a nonzero class of density $`b\ge(7/3-c)/6\ge2/9`$. If $`c\ge1/13`$, then $`2b+c\le15/13`$ by (2) with opposite inputs, giving the claim. The other case is immediate.

In fact every nonzero class has density at least $`1/13`$. Identify opposite nonzero classes. Doubling cycles through the three resulting pairs. Suppose at least one of the three densities is below $`1/13`$. If all three are below that level the mean is too small. Otherwise list the densities in doubling order as $`a,d,b`$, with $`a\ge1/13`$ and $`d<1/13`$. Now (2) gives $`a+6d\le1`$ and, if $`b\ge1/13`$, also $`2b+a\le15/13`$.

* If $`c<1/13`$, then $`a+b+d\le14/13`$. For $`b<1/13`$ use $`a+d\le1`$, and otherwise use $`a+b+d\le(15/13+a+2d)/2`$. Thus the sum of the seven densities is at most $`29/13<7/3`$.
* If $`c\ge1/13`$, then $`2a+c\le15/13`$. For $`b<1/13`$ the sum is at most $`19/13`$. Otherwise it is at most $`c+15/13+a+2/13\le c/2+49/26<7/3`$.

For an order-seven character relabel the pairs by their arguments $`\pm2\pi j/7`$, writing $`x,y,z`$ for the densities at $`j=1,2,3`$. We have $`2x+y,2y+z,2z+x\le15/13`$. In particular all three are at most $`7/13`$ individually and $`2(y+z)\le22/13`$, hence $`2x+c\ge7/3-22/13`$. The elementary bounds $`\cos(2\pi/7)>3/5`$ and $`\cos(4\pi/7)>-1/4`$ give

```math
-7\widehat{1_A}(\chi)\le -c-6x/5+y/2+2z
  \le -\tfrac35(7/3-22/13)+\tfrac52\cdot7/13 < .98.
```

The cosine bounds follow, for instance, from the alternating series through degree six at $`2(22/7)/7`$, and $`\cos(4\pi/7)=-\sin(\pi/14)`$. All these bounds apply to subsequential limits, so order seven is excluded in (1).

## 2. Keeping both positive terms

Set $`F=7/50`$. Suppose for a contradiction that all coefficients are at least $`-F`$. Scale $`1_A`$ down by a constant if needed to get a function $`0\le g\le1`$ of mean $`\beta=\min(\alpha,\mu A)`$. Thus $`\beta=\alpha`$ or $`\beta=\alpha-o(1)`$ and all its coefficients are at least $`-F`$. For each prime $`p\mid n`$ let $`H_p`$ be the multiples of $`p`$, $`c_p`$ the relative mean of $`g`$ there, and

```math
\tau_p=\mathbb E_{x,y\in H_p}g(x)g(y)g(x+y),\qquad
\tau=\mathbb E_{x,y\in G}g(x)g(y)g(x+y).
```

By primitive exclusion and Fourier expansion,

```math
\tau\le\sum_{p\mid n}\frac{\tau_p}{p^2},\qquad
\tau_p\le U(c_p),\qquad U(t)=t^3+t(1-t)/3. \tag{3}
```

Indeed every nonconstant Fourier coefficient on $`H_p`$ has magnitude at most $`1/3`$. For order $`m\ge7`$, project the roots of unity on the argument of the coefficient. The positive contributions are bounded by the sum on a consecutive set of roots, in absolute value at most $`1/\sin(\pi/m)`$ before normalization by $`m`$. Now $`m\sin(\pi/m)\ge\pi-\pi^3/(6\cdot7^2)>3`$. Apply Parseval and $`g^2\le g`$ on $`H_p`$.

Put $`z_p=(c_p-\beta)_+`$. The $`p-1`$ nonidentity characters of the quotient by $`H_p`$ have coefficients summing to $`c_p-\beta`$. These character families are disjoint. For $`u\ge-F`$,

```math
u^3\ge -F u^2+F(u_+)^2+(u_+)^3.
```

Summing this inequality and using the power mean inequality separately on each family gives

```math
\tau\ge\beta^3-F\beta(1-\beta)
  +\sum_{p\mid n}\left(\frac{Fz_p^2}{p-1}
  +\frac{z_p^3}{(p-1)^2}\right). \tag{4}
```

The last term cancels the cubic cost in the local upper bound at every prime.

## 3. The comparison

Write $`o(1)`$ as zero throughout the finite argument. By monotonicity and $`0\le U'\le8/3`$ on $`[0,1]`$,

```math
U(c_p)\le U(1/3+z_p)+8\lambda/9.
```

For $`c_p>1/3+z_p`$ both arguments lie in $`[0,1]`$. Otherwise use monotonicity on the whole positive axis. Subtract the two corrections in (4) from each term of (3). After multiplication by $`p^2`$ the resulting upper bound is

```math
\frac19+\frac49z_p-D_p z_p^2+\frac89\lambda,\qquad
D_p=\frac{Fp^2}{p-1}-\frac23.
```

Indeed the unlisted cubic has coefficient $`1-p^2/(p-1)^2<0`$. The first three terms have the following bounds.

* At seven we have $`z_7\le3/13+o(1)`$ by Section 1. The quadratic is increasing up to $`3/13`$ and its value there divided by $`49`$ is $`2203/573300<.00385`$.
* For $`p\ge13`$ the maximum is $`1/9+4/(81D_p)`$, decreasing with $`p`$. This is below $`.15`$ at thirteen and below $`.135`$ from nineteen onwards.

Summing over primes above seven congruent to one modulo three costs at most

```math
\sum_{\substack{p\ge13\\p\equiv1\bmod3}}p^{-2}
  \le 13^{-2}+19^{-2}+31^{-2}+37^{-2}+43^{-2}+\frac1{6\cdot49}<.0145
```

in reciprocal squares, by comparison with an integral on the progression from $`55`$ with spacing six. The primes two modulo three cost at most $`\lambda^2+\lambda/6`$ by the same comparison starting at $`\ell`$, or zero when absent. Including seven the total is less than $`.042`$ since $`\lambda\le1/29`$. Therefore (3) and (4) give

```math
\begin{aligned}
  \beta^3-F\beta(1-\beta)
  &\le .00385+.15/169+.135(.0145-1/169)\\
  &\quad +.135(\lambda^2+\lambda/6)+.042\cdot8\lambda/9+o(1)\\
  &<.00590+.065\lambda+o(1).
\end{aligned}
```

But the left side is at least

```math
\frac1{27}-\frac{2F}9+\frac{1-F}9\lambda-o(1)
  >.00592+.095\lambda-o(1)
```

by convexity at $`1/3`$. This contradiction proves the lemma.
