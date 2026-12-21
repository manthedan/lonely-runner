# One polynomial for varying moduli

[Main results and proof index](README.md)

[Statements](README.md#1-incidences) · [Choosing rows](rows.md)

Let $`P\to\infty`$, again allowing factors $`P^{o(1)}`$ in $`\lesssim,\gtrsim,\asymp_*`$.

## 1. An integer polynomial

Fix $`0\le\omega<1`$ and $`C>0`$. For an even integer $`r`$ depending only on $`\omega,C`$, take nonsingular integral two by two matrices $`B_i`$ with entries bounded by $`P^C`$, $`1\le i\le r`$. We construct a nonzero integer polynomial in $`r`$ pairs of variables of the form

```math
F(U)=\sum_{\substack{A\subset\{1,\ldots,r\}\\ |A|=r/2}} b_A
\prod_{i\in A}u_i\prod_{i\notin A} v_i,
  \qquad U_i=(u_i,v_i)^\top. \tag{2}
```

Fix $`\gamma`$ with $`\omega/2<\gamma<1/2`$, and let $`m=\lceil\gamma r\rceil`$. We require

```math
|b_A|\le P,\qquad
F(B_1 X_1,\ldots,B_r X_r)=0\quad
\text{if at least } r-m+1\text{ of the }X_i
\text{ are the same vector}. \tag{3}
```

To obtain the identities, fix $`e=(1,0)^\top`$. For each set $`S`$ of size $`s<m`$ set $`X_i=e`$ for $`i\in S`$ and $`X_i=X`$ for $`i\notin S`$. Require every coefficient of the resulting binary form in $`X`$ to vanish. This gives all the identities in (3). Indeed whenever $`X,e`$ are independent, arbitrary exceptional vectors are linear combinations of them. Multilinearity then gives the identity, and continuity extends it to all $`X`$.

There are $`H=\binom r{r/2}`$ unknowns and at most

```math
L=\sum_{s<m}(r-s+1)\binom rs
```

homogeneous linear equations on them. The ratio $`L/H`$ tends to zero exponentially as $`r`$ grows, by the binomial tail bound at $`\gamma<1/2`$. Take $`r`$ so large that

```math
H>(Cr+2)L,\qquad 1+r\omega/2<m. \tag{4}
```

The entries of the system are integers of magnitude $`O_r(P^{Cr})`$. Evaluate all its left sides on coefficient vectors in $`\{0,\dots,\lfloor P\rfloor\}^H`$. For large $`P`$ there are at most $`P^{(Cr+2)L}`$ outputs. Two distinct vectors give the same output, and their difference proves (3).

## 2. Evaluation

Suppose that an integer $`q\asymp_*P`$, integer vectors $`x_i`$, an integer vector $`y`$, and integers $`a_i`$ satisfy

```math
x_i\equiv a_i y\pmod q \qquad (1\le i\le r).
```

By writing $`x_i=a_i y+q w_i`$ and expanding, (3) implies

```math
q^m\mid F(B_1 x_1,\ldots,B_r x_r). \tag{5}
```

In particular the polynomial is the same for every permitted choice of $`q`$ and $`y`$.

Suppose further that $`B_i x_i=p_i U_i`$, where $`U_i`$ is integral and $`p_i`$ is a positive integer with $`(p_i,q)\lesssim1`$. The product of the $`p_i`$ can remove only a subpower factor of $`q^m`$, since

```math
(q^m,\prod_i p_i)\le \prod_i(q,p_i)^m.
```

If $`F(U)\ne0`$, (5) now forces $`|F(U)|\gtrsim P^m`$. But if for some fixed $`\sigma`$ we have

```math
|u_i|\lesssim P^\sigma,\qquad |v_i|\lesssim P^{\omega-\sigma}
  \qquad(1\le i\le r), \tag{6}
```

then the balanced choice of the monomials in (2) gives

```math
|F(U)|\lesssim P^{1+r\omega/2}.
```

This contradicts (4). Hence $`F(U)=0`$ for all such inputs.

## 3. Real coordinates

For a finite list of nonzero vectors $`U_i`$ in row $`i`$, take a real linear isomorphism $`H_i`$ of the plane for which the second coordinate of $`H_iU_i`$ is always nonzero. Write $`c_i`$ for the first coordinate divided by the second. By separate homogeneity, the previous conclusion implies

```math
F\big(H_1^{-1}(c_1,1)^\top,\ldots,
H_r^{-1}(c_r,1)^\top\big)=0.
```

The polynomial on the left has total degree at most $`r`$ and is still nonzero. Indeed if it vanished identically, separate homogeneity would make $`F`$ zero on the dense open set where each transformed second coordinate is nonzero. Thus these tuples cannot occur for the rows of [Lemma 1](rows.md#1-rows-and-columns).
