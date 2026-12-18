# An entropy estimate for one range of reduced ratios

[Main results and proof index](README.md)

For positive rationals $`x,y`$ write $`x/y=a/b`$ in lowest terms and $`h(x,y)=\max(a,b)`$. Let $`\mathcal A`$ be a set of $`M`$ positive rationals, $`U\ge2`$ a real number, and put

```math
K_U(x,y)=\frac1U\mathbf1_{U/2<h(x,y)\le U}
  \qquad (x,y\in\mathcal A).
```

Define $`\beta(z)=\sqrt{z\log\log z/\log z}`$ for large $`z`$.

**Lemma 1.** If $`R\to\infty`$, $`M\le U e^R`$ and $`\log U\le R^3`$, then

```math
\|K_U\|_{2\to2}
  \le \exp((2\sqrt2+o(1))\beta(R)). \tag{1}
```

The error is uniform. The important parameter is $`\log(M/U)`$ even when $`\log U`$ is much larger.

## 1. Mutual information

Use natural logarithms for entropy $`\mathsf H`$, and write $`\mathsf I(A;B)`$ for mutual information. Suppose $`\lambda=\|K_U\|\ge1`$. Since the matrix is symmetric with nonnegative entries, it has a nonnegative unit eigenvector $`v`$ for $`\lambda`$, by the variational principle. Take a random pair $`(A,B)`$ of labels with law

```math
\Pr(A=x,B=y)=v_x v_y K_U(x,y)/\lambda.
```

Both marginals are $`v^2`$. Hence

```math
\mathsf H(A,B)-\tfrac12(\mathsf H(A)+\mathsf H(B))=\log(\lambda U),
  \qquad
\mathsf I(A;B)=\mathsf H(A)-\log(\lambda U)\le R. \tag{2}
```

The first identity uses the constant value $`1/U`$ at each edge.

Reveal the valuations of both labels one prime at a time, in any order, through the finite set of primes involved. At each step take the conditional law of $`X=v_p(A),Y=v_p(B)`$ given both pasts. Write, for this conditional law,

```math
\begin{aligned}
  I_p&=\mathsf I(X;Y),\qquad D_p=\mathbb E|X-Y|,\\
  L_p&=\tfrac12\big(\mathsf H(X\mid Y)+\mathsf H(Y\mid X)
    -(\log p)D_p\big).
\end{aligned}
```

The outer expectations in the next display are over the pasts. We have

```math
\sum_p\mathbb E I_p\le R,\qquad
\log\lambda\le\sum_p\mathbb E L_p. \tag{3}
```

Indeed the joint entropy decomposes exactly, and the sum of the conditional marginal entropies for either label is at most its own entropy since the other past is also revealed. Further $`\sum_p |v_p(A)-v_p(B)|\log p=\log(ab)\le2\log U`$ for the reduced ratio $`a/b=A/B`$. These facts give both inequalities by (2). At $`p>U`$ one has $`X=Y`$, hence $`L_p=0`$.

## 2. A single prime

Fix a conditional law and denote its two marginals by $`x_i,y_i`$. Take $`k`$ maximizing $`x_i+y_i`$ and write

```math
q=1-\tfrac12(x_k+y_k).
```

If $`0<z<1`$, relative entropy with reference weights $`\sqrt{x_i y_j}\,z^{|i-j|}`$ gives

```math
\tfrac12(\mathsf H(X\mid Y)+\mathsf H(Y\mid X))+D_p\log z
  \le\log\sum_{i,j}\sqrt{x_i y_j}\,z^{|i-j|}. \tag{4}
```

This follows also by taking the logarithm after averaging the ratio of reference weight to joint mass over its support.

The diagonal sum is at most one. At each distance $`j_0\ge1`$, the sum of $`\sqrt{x_i y_j}`$ over $`|i-j|=j_0`$ is at most

```math
\sqrt{2(1-x_k)}+\sqrt{2(1-y_k)}
  +2\sqrt{(1-x_k)(1-y_k)}
  \le 2\sqrt{2q}+2q.
```

Indeed separate pairs with $`i=k`$ or $`j=k`$ and use Cauchy–Schwarz on each of the two remaining shifts. Putting $`z=p^{-1/2}`$ in (4) gives

```math
L_p\le\frac{2\sqrt{2q}+2q}{\sqrt p-1}. \tag{5}
```

For $`p\ge 31`$ and $`L_p\ge0`$, putting $`z=e/\sqrt p`$ instead yields

```math
D_p\ll\sqrt{q/p}. \tag{6}
```

Hereafter consider positive $`L_p`$ only. If $`p q\ge (\log R)^2`$ then $`D_p/q=O(1/\log R)`$. Uniformly in such cases, as $`R`$ grows,

```math
\begin{aligned}
  I_p &\gg q,\\
  I_p &\ge (1-o(1))q\log(e/q) \quad\text{if }q\le(\log\log R)^{-1/2}.
\end{aligned} \tag{7}
```

For details, the probabilities $`1-x_k,1-y_k`$ differ by at most $`D_p`$, since $`\Pr(X\ne Y)\le D_p`$. For any subset $`J`$ of the possible indices one has

```math
I_p\ge h(\Pr(X\in J))-h(D_p),\qquad
h(t)=-t\log t-(1-t)\log(1-t),
```

when $`D_p\le1/2`$. Indeed the bit of membership of $`X`$ is predicted from $`Y`$ with error at most $`D_p`$, so its entropy given $`Y`$ is at most $`h(D_p)`$.
For $`q\le1/2`$ use $`J=\{k\}`$ and $`1-x_k=(1+O(1/\log R))q`$, noting that $`h(D_p)=o(q\log(e/q))`$. For $`q>1/2`$, no $`x_i`$ exceeds $`1/2+D_p`$ by maximality and $`|x_i-y_i|\le D_p`$. Collect atoms of $`X`$ to get a set of probability between $`1/5`$ and $`4/5`$ for large $`R`$. These arguments prove (7).

## 3. Summing over primes

Put $`V=R\log R`$. By (5) and the prime number theorem the primes $`p\le V`$ cost $`O(\sqrt V/\log V)=o(\beta(R))`$. For the other primes through $`U`$ split their conditional laws as follows.

* Where $`p q<(\log R)^2`$, (5) gives total cost $`O((\log R)\sum_{p\le U}p^{-1})=O((\log R)^2)`$ by $`\log U\le R^3`$.
* In the remaining cases use (7). On $`q>V/p`$, we have $`\sqrt{q/p}\le q/\sqrt V`$, so the total cost by (3) is $`O(R/\sqrt V)`$. On $`q>(\log\log R)^{-1/2}`$ it is at most $`O((\log\log R)^{1/4}R/\sqrt V)`$. Both are $`o(\beta(R))`$.
* In the cases left, (5) is at most $`(2\sqrt2+o(1))\sqrt{q/p}`$ and (7) gives $`I_p\ge(1-o(1))q(1+\log(p/V))`$.

Thus Cauchy–Schwarz in the last cases, over both the primes and the pasts, gives

```math
\log\lambda\le o(\beta(R))
  +(2\sqrt2+o(1))\sqrt{R\sum_{p>V}
  \frac1{p(1+\log(p/V))}}.
```

The prime sum is asymptotic to

```math
\int_0^\infty \frac{du}{(1+u)(\log V+u)}
  =\frac{\log\log V}{\log V-1}\sim\frac{\log\log R}{\log R}.
```

Indeed use partial summation with the prime number theorem to replace the prime counting function by $`\int_2^x dt/\log t`$, and substitute $`u=\log(t/V)`$. The boundary term at $`V`$ is $`O(1/\log V)`$ and the relative error in the integral against the negative derivative of the weight is uniformly $`o(1)`$. This proves (1).
