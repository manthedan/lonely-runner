# Placing any finite abelian prime-power group on one formal curve

[Main results and proof index](README.md)

Let $`G`$ be a finite abelian $`p`$-group of order $`q`$. The [rank comparison](elliptic.md) holds without changing its bound when $`G`$ has arbitrarily many generators. The important feature is that the same two local variables suffice. We give a construction including the cyclic case. This also gives a proof of the comparison independent of elliptic curve theory.

**Lemma.** There exist a complete discrete valuation ring $`R`$ of characteristic $`p`$ with maximal ideal $`\mathfrak m`$, a commutative one-dimensional formal group law $`F`$ over $`R`$ and an injection

```math
G\longrightarrow\mathfrak m,\qquad r\mapsto t_r,
  \qquad t_0=0,\qquad F(t_r,t_s)=t_{r+s}. \tag{1}
```

Here a formal group law is a power series $`F(X,Y)`$ satisfying the associative and commutative laws under substitution, with $`F(X,0)=X`$. It starts with $`X+Y`$ and the inverse is obtained recursively. These series converge on $`\mathfrak m`$. We write $`[n]_F`$ for multiplication by the integer $`n`$.

## 1. A formal logarithm

Choose $`d\ge1`$ such that $`G`$ has at most $`d`$ generators and put $`h=d+1`$. Our construction is a special case of [Hazewinkel's functional equation method, §7](https://ir.cwi.nl/pub/9976/9976D.pdf#page=15). We prove the integrality needed here.

Take $`A=\mathbb Z_{(p)}[u]`$ with $`\sigma`$ the endomorphism fixing constants and sending $`u`$ to $`u^p`$. Use the same endomorphism on $`\mathbb Q[u]`$, acting on coefficients of series. There is a unique series $`f`$ with zero constant term satisfying

```math
f(T)=T+\frac{u}{p}(\sigma f)(T^p)
  +\frac1p(\sigma^h f)(T^{p^h}).
```

Indeed only earlier degrees occur on the right. Recursion gives $`f(T)=\sum_{j\ge0}c_j T^{p^j}`$ with $`c_0=1`$ and $`p^j c_j\in A`$. We claim that

```math
F_0(X,Y)=f^{-1}(f(X)+f(Y))
```

has coefficients in $`A`$, where the inverse is for composition.

For series $`B,C`$ of zero constant term over $`A`$ with $`B\equiv C\bmod p`$, we have

```math
B^{p^j}-C^{p^j}\in p^{j+1} A[[X,Y]].
```

This follows by induction using the binomial theorem, including at $`p=2`$. Thus $`(\sigma^r f)(B)-(\sigma^r f)(C)`$ is divisible by $`p`$ over $`A`$ for each $`r\ge0`$. Substitution in the recursion gives, with $`a_1=u`$ and $`a_h=1`$,

```math
\begin{aligned}
  F_0(X,Y)=X+Y+\sum_{r\in\{1,h\}}\frac{a_r}{p}\Big(
  &(\sigma^r f)\big((\sigma^r F_0)(X^{p^r},Y^{p^r})\big)\\
  &-(\sigma^r f)\big(F_0(X,Y)^{p^r}\big)\Big).
\end{aligned}
```

To determine degree $`m\ge2`$ on the left it suffices to replace $`F_0`$ on the right by its truncation below degree $`m`$. By induction this truncation is integral, so the two arguments of $`\sigma^r f`$ agree modulo $`p`$ by Frobenius. The divisibility just proved gives integrality in degree $`m`$. This proves the claim. All formal group identities hold over $`\mathbb Q[u]`$ by construction, hence over $`A`$.

## 2. The map of multiplication by the prime

Reduce $`F_0`$ modulo $`p`$ and regard the resulting $`F`$ over $`R_0=\mathbb F_p[[u]]`$. Before reduction the equation $`f([p]_{F_0} T)=p f(T)`$ gives

```math
[p]_{F_0} T=pT+u(1-p^{p-1})T^p+\cdots.
```

At $`u=0`$ the first nonlinear term of $`f`$ is $`T^{p^h}/p`$, so the one in $`[p]_{F_0}T`$ becomes $`(1-p^{p^h-1})T^{p^h}`$. Therefore $`[p]_F T`$ starts at $`uT^p`$ and its reduction at $`u=0`$ starts at $`T^{p^h}`$.

In fact $`[p]_F T=V(T^p)`$. Indeed differentiate the homomorphism identity for $`[p]_F`$ in the second argument at zero. Its derivative at zero is zero in characteristic $`p`$, while $`\partial_2 F(X,0)`$ has constant term one. It follows that the entire derivative of $`[p]_F`$ vanishes. Write $`F^{(p)}`$ for the series obtained by raising the coefficients of $`F`$ to the $`p`$-th power. The same identity gives

```math
V(F^{(p)}(X,Y))=F(V(X),V(Y))
```

by injectivity of substitution of $`X^p,Y^p`$. Differentiating again,

```math
V'(X)\,\partial_2 F^{(p)}(X,0)
  =u\,\partial_2 F(V(X),0).
```

In particular $`V'`$ is nonzero at every argument in the maximal ideal of the valuation ring of any finite extension of $`\mathbb F_p((u))`$.

## 3. Counting and lifting the points

Work inside a fixed algebraic closure of $`\mathbb F_p((u))`$ with its extended valuation. Each finite extension is complete and discretely valued. For every element $`c`$ of positive valuation, allowing $`c=0`$, the equation

```math
[p]_F X=c
```

has exactly $`p^d`$ distinct solutions of positive valuation, including zero when it is a solution.

Indeed over the complete valuation ring containing $`c`$ in a finite extension, $`V(T)-c`$ has reduction of order $`p^{h-1}=p^d`$ at zero. It is a unit series times a monic polynomial of degree $`p^d`$ with all lower coefficients in the maximal ideal. For clarity, divide first by a unit series lifting the factor after $`T^{p^d}`$ in the reduction. With $`D=p^d`$, the result is $`T^D`$ modulo the uniformizer $`\pi`$. Start with factors $`1,T^D`$. Given a unit and a monic polynomial with these reductions whose product is correct modulo $`\pi^j`$, reduce the error divided by $`\pi^j`$ modulo $`\pi`$ and write it as $`T^D B+C`$, $`\deg C<D`$. Adding $`\pi^j`$ times lifts of $`B,C`$ to the unit and polynomial, respectively, corrects the product modulo $`\pi^{j+1}`$. Completeness gives the stated factorization.

All the polynomial roots are integral and reduce to zero. None is multiple by the derivative calculation for $`V`$. Each has a unique $`p`$-th root in the algebraic closure, proving the assertion.

The kernel of $`[p]_F`$ on these elements is consequently an $`\mathbb F_p`$-space of dimension $`d`$. Choose a basis $`P_1,\ldots,P_d`$. If the exponent of $`G`$ divides $`p^l`$ with $`l\ge1`$, lift each $`P_i`$ to $`Q_i`$ under $`[p^{l-1}]_F`$ by the preceding calculation. They generate a copy of $`(\mathbb Z/p^l\mathbb Z)^d`$. In fact a relation with some coefficient nonzero modulo $`p^l`$ would give a nontrivial relation among the $`P_i`$ by multiplying by $`p^{l-1-j}`$, where $`j<l`$ is the least valuation of its coefficients. All coordinates used lie in one finite extension, so use its valuation ring for $`R`$. The classification of finite abelian groups now gives (1).

## 4. Consequence for the comparison

Use the elements in (1) in [the grid algebra](elliptic.md#2-one-multiplication-on-the-whole-grid). With $`D(T)=\prod_{r\in G}(T-t_r)`$, the algebra modulo $`D(X)^M,D(Y)^M`$ still reduces to the two-variable algebra with truncation $`qM`$ in each coordinate. In the local term at $`(t_c,t_e)`$ the factor with coefficients $`m_i,n_i`$ and index $`r`$ vanishes at the origin of that term exactly when $`r=m_i c+n_i e`$ in $`G`$. Its linear part in translated coordinates is $`m_i X+n_i Y`$ as before. This is all that [the local rank calculation](elliptic.md#3-the-local-ranks) requires, so (1) of the comparison holds for $`q=|G|`$, with the same local function $`\Phi`$.
