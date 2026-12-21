# A rank bound at every Frobenius power

[Main results and proof index](README.md)

Let $`p`$ be prime, $`K`$ a field of characteristic $`p`$, $`Q=p^v`$ with $`v\ge1`$, and let $`L_1,\ldots,L_k`$ be nonzero pairwise nonproportional linear forms in $`X,Y`$. We take $`k\ge1`$, integers $`0\le H_i\le Q`$ and

```math
F=\prod_i L_i^{H_i},\qquad H=\sum_i H_i,\qquad H_*=\max_i H_i.
```

For $`x\in\mathbb R`$ put $`x_+=\max(x,0)`$.

**Proposition.** The rank of multiplication by $`F`$ on $`K[X,Y]/(X^Q,Y^Q)`$ is at least

```math
(Q-H/2)_+^2-
  \max\left\{(H_*-H/2)_+^2,\ \frac{(k-2)_+^2 Q^2}{4p^2}\right\}.
\tag{1}
```

We use [the graded calculation in the prime plane](../line-blocking/finite.md), with a descent in the case of a vanishing Wronskian. The error in the balanced case is quadratic in $`k/p`$, uniformly in $`v`$.

## 1. The least relation

We may extend to an algebraic closure since this preserves ranks. Suppose $`R`$ is any nonzero homogeneous polynomial of degree $`e`$ with

```math
RF\in (X^Q,Y^Q).
```

Write $`D=Q-H/2-e`$. We claim

```math
D\le\max\left\{(H_*-H/2)_+,\ \frac{(k-2)_+Q}{2p}\right\}.
\tag{2}
```

For induction we include $`Q=1`$. There $`D>0`$ forces $`e=0,H=1`$, since a nonzero constant is outside the ideal. The first term suffices.

For $`Q\ge p`$ suppose $`D>0`$, so $`Q\le e+H<2Q`$. Choose coordinates with $`(RF)(1,0)\ne0`$, possible over the algebraic closure and preserving the ideal since $`Q`$ is a power of the characteristic. Thus

```math
f(T)=(RF)(T,1)=T^Q g(T)+h(T),\qquad
\deg g=e+H-Q,\quad\deg h\le\deg g.
```

If $`g f'-g'f=g h'-g'h`$ is nonzero, it has degree at most $`2\deg g-2`$ and is divisible by the product of $`L_i(T,1)^{H_i-1}`$ over $`H_i>0`$. Therefore

```math
H-k\le2(e+H-Q)-2.
```

This gives $`D\le(k-2)/2`$, proving (2) in this case.

Otherwise divide $`g,h`$ by their monic gcd $`d`$. The two coprime parts have vanishing Wronskian, so each nonzero part divides its own derivative and has zero derivative. Both parts are $`p`$-th powers, including a possible zero part. Write $`g=dG^p`$, $`h=dJ^p`$. Then

```math
f=d A^p,\qquad A=T^{Q/p}G+J,\qquad \deg J\le\deg G.
```

On homogenizing in the respective degrees, $`RF=d A^p`$ and $`A\in (X^{Q/p},Y^{Q/p})`$. We use the same letters for the homogenized polynomials.

Set

```math
H_i'=\min\left(\left\lceil H_i/p\right\rceil,\operatorname{ord}_{L_i}A\right),
  \quad H'=\sum_i H_i',\qquad
R'=A\Big/\prod_i L_i^{H_i'}.
```

We have $`0\le H_i'\le Q/p`$ and $`\deg d\ge\sum_i(H_i-pH_i')_+`$ by the individual multiplicities in $`RF=d A^p`$. With $`D'=Q/p-H'/2-\deg R'`$ this gives

```math
D=pD'+(H-pH')/2-\deg d
  \le pD'-\tfrac12\sum_i |H_i-pH_i'|. \tag{3}
```

Apply the inductive bound to $`D'`$. Its second term, multiplied by $`p`$, already has the desired size. For the first term use

```math
p(H_i'-H'/2)-\tfrac12\sum_j |H_j-pH_j'|
  \le H_i-H/2
```

for each $`i`$, since the linear expression has coefficients $`1/2`$ and $`-1/2`$. This proves (2).

## 2. Summing the ranks

The case $`H\ge2Q`$ is immediate. Take $`H<2Q`$ and let $`m`$ be the smallest degree of a relation as above. If $`m=0`$ then (2) makes the right side of (1) nonpositive. Otherwise $`F`$ is nonzero in the quotient, so $`t=2Q-2-H\ge0`$ and $`m\le Q`$.

In degree $`e`$ let $`r_e`$ denote the rank. Pairing complementary degrees by the coefficient of $`X^{Q-1}Y^{Q-1}`$ is perfect and gives

```math
r_{t-e}=r_e\quad(0\le e\le t),\qquad
r_e=e+1\quad(0\le e<m).
```

Consequently $`m-1\le t`$ and $`m=r_{t-m+1}\le t-m+2`$, so $`m\le Q-H/2`$.

The homogeneous relations form the ideal $`(X^Q,Y^Q):F`$ in the polynomial ring. From degree $`m`$ onward its dimension increases by at least one at every step. Multiply the whole current relation space by $`X`$, and additionally multiply an element of least $`X`$-adic order by $`Y`$ to obtain one more independent relation. Thus from degree $`m`$ onward the ranks cannot increase. Since $`r_{t-m+1}=m`$, they are at least $`m`$ between $`m-1`$ and $`t-m+1`$ inclusive. Summing gives

```math
\operatorname{rank} F\ \ge\ m(2Q-H-m)
  =(Q-H/2)^2-(Q-H/2-m)^2.
```

Use (2) with $`e=m`$ to obtain (1).
