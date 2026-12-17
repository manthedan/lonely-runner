# Low orders in a cyclic orbit

[Main results and proof index](README.md)

Let $`V`$ consist of $`n\le N`$ distinct speeds, and put $`M=2n/N`$. Mark $`j/v`$ with a weight in $`[0,1]`$ depending only on $`\gcd(j,v)`$. Require the total of the marks at each actual center to be at most one. For instance we may assign each center to its least speed in a larger list. Use the sum $`C(t)`$ of marked interval indicators of radii $`1/(Nv)`$, and put $`\mu=\int C`$.

Let $`s\le N^{C_0}`$ be a positive integer. Suppose

```math
Y< q_v=s/\gcd(s,v)\le N^{1/20}\qquad(v\in V).
```

Write $`L=\log Y`$, $`R=1+\log\log N`$, $`b=\log(2B)`$ with $`B\ge1`$, and suppose $`(R+b)/L\to0`$. We prove the uniform estimate

```math
\boxed{\displaystyle
  \sum_{\substack{k\in\mathbb Z,\ k\ne0\\s/\gcd(k,s)\le B}}
  |\widehat C(k)|^2
  \ll_{C_0} M\sqrt{\frac{R+b}{L}}.} \tag{1}
```

Thus with $`t=(x+y)/s`$, the sum of the energies at characters of $`y\bmod s`$ of order at most $`B`$ in $`C(t)-\mu`$, integrated over $`x`$, is small. This is just (1) by orthogonality on the circle, or by projecting onto each order first.

## 1. A random divisor

Independently at each prime $`p\mid s`$ take $`E_p`$ uniform on the integers $`0,\ldots,k_p-1`$ with

```math
k_p=\left\lceil4b/\log p\right\rceil,\qquad
D=\prod_{p\mid s} p^{\min(E_p,\nu_p(s))},\qquad U=s/D.
```

For each $`a\mid s`$ with $`a\le B`$,

```math
\Pr(a\nmid D)\le\sum_{p\mid a}\nu_p(a)/k_p\le(\log a)/(4b)\le1/4.
```

Averaging $`C(t)`$ along the shifts by multiples of $`1/U`$ keeps exactly the Fourier coefficients with $`U\mid k`$, or equivalently $`s/\gcd(s,k)\mid D`$. Thus it suffices to bound the expected variance of this average by the right side of (1).

Write $`v/U=A_v/d_v`$ in lowest terms. With $`e_p=\nu_p(q_v)`$ we have $`\nu_p(d_v)=(e_p-E_p)_+`$. For a divisor $`d`$ of $`U`$ define a score

```math
S(d)=\log d+b\sum_{p\mid s}
\big(\mathbf1_{\{E_p=0,\ p\mid d\}}+\mathbf1_{\{p^2\mid d\}}\big).
```

For each $`v`$ we have, for an absolute constant $`c>0`$,

```math
\Pr(S(d_v)<c L)\ll b/L. \tag{2}
```

Here are details. A prime with $`e_p\log p\ge8b`$ contributes at least $`(e_p\log p)/2`$ deterministically, since $`E_p\log p<4b`$. If these primes have total logarithmic weight at least $`L/2`$ we are done. At every remaining prime with $`e_p\ge1`$ we have $`k_p\le12 b/\log p`$. For $`e_p=1`$ use the event $`E_p=0`$. For $`e_p\ge2`$ use $`E_p\le(e_p-2)/2`$. In either case the event contributes at least $`b`$, with probability at least $`\min(1,e_p/(3k_p))\ge e_p\log p/(36b)`$. Their independent count has mean at least $`L/(72b)`$ and variance at most the mean. Chebyshev proves (2), for instance with $`c=1/144`$.

## 2. A weight bound at every center

For fixed $`D`$ average over the lifts $`t=(x+y)/U`$, $`0\le y<U`$, first keeping just rows with $`S(d_v)\ge cL`$. Each row projects to the centers $`j/A_v`$ with radii $`d_v/(N A_v)`$ in $`x`$, and has congruence test

```math
A_v y\equiv-j\pmod{d_v}.
```

At this test its mark is evaluated at the integer $`(A_v y+j)/d_v`$. As in [the projection argument](../tight-divisor/proof.md#2-two-estimates-on-a-fiber), at a center $`z=a/q`$ in lowest terms all tests have the form $`q y\equiv-a\bmod d_v`$ with $`q`$ a unit modulo $`d_v`$. For any $`y`$ all tests satisfied at $`z`$ have the same actual center $`(z+y)/U`$, so their marks sum to at most one.

At $`z`$ let $`W`$ be the sum of the averaged marks before restricting to their intervals. Put $`J=\gcd(q y+a,U)`$. A satisfied test requires $`d_v\mid J`$ and hence $`S(J)\ge cL`$. For every prime power $`p^i\mid U`$, the chance it divides $`J`$ is at most $`p^{-i}`$. This includes primes dividing $`q`$, at which it is zero. Thus

```math
W\le\Pr_y(S(J)\ge cL)
  \le w_D:=\frac1{cL}\sum_{p\mid s}
  \left(\frac{\log p}{p-1}+
  \frac{b\mathbf1_{\{E_p=0\}}}p+\frac b{p^2}\right).
```

Since $`1/k_p\le\log p/(4b)`$ and $`\sum_{p\mid s}(\log p)/p\ll_{C_0} R`$ by splitting at $`\log N`$, we get

```math
\mathbb E_D w_D\ll_{C_0}(R+b)/L. \tag{3}
```

The averaged marks of a fixed label at $`a/q`$ are identical at all reduced numerators. To see this, for $`a'/q`$ choose a unit $`\lambda`$ modulo $`U A_v`$ with $`\lambda a\equiv a'\bmod q`$ using the Chinese remainder theorem, and take $`y'=\lambda y+(\lambda a-a')/q`$ modulo $`U`$. This bijection sends the actual numerator to $`\lambda`$ times the old one modulo $`v=U A_v/d_v`$, preserving its gcd with $`v`$. The radii are at most $`1/(2q)`$ since $`q\mid A_v`$ and $`d_v\le N^{1/20}`$.

Apply [the weighted variance bound](../fixed-height/scales.md) with maximum weight $`w_D`$ and mean at most $`M`$. This bounds the variance by

```math
O(w_D M+\sqrt{w_D}M^{3/2}).
```

The expectation of this bound is sufficient by (3) and Jensen.

## 3. The omitted labels

For fixed $`D`$ let $`M_D`$ be twice the number of rows omitted by (2) divided by $`N`$. Their unprojected marked count has second moment at most $`M_D+M_D^2`$. Indeed at each common center its squared contribution is at most its contribution. Between distinct centers the total for each ordered pair of labels is at most $`4/N^2`$ by [the elementary displacement bound](../short-relations/moments.md#1-two-nearby-times). Alternatively the weighted variance bound with weight one suffices. Averaging over the shifts cannot increase the second moment. By (2), $`\mathbb E_D M_D\ll M b/L`$. Combining the two parts using $`\operatorname{Var}(X+Y)\le2\operatorname{Var}(X)+2\operatorname{Var}(Y)`$ proves (1).
