# Several high-density subgroups at once

This is the remaining local estimate for the [weighted theorem](README.md). We use the notation and the [interval and row lemmas](dense.md).

Let $`L`$ be finite abelian with all prime factors equal to three or congruent to two modulo three. Let $`A\subset L`$ be sum-free, and put $`x(H)=3|A\cap H|/|H|-1`$. Let $`P`$ be a set of **at least two** prime divisors of $`|L|`$ congruent to two modulo three. Suppose $`x(pL)>0`$ for each $`p\in P`$. Write $`m_p`$ for the interval order of $`A\cap pL`$ and $`r_p`$ for the largest prime factor of $`m_p`$.

**Lemma 4.** Suppose $`r_p\le p`$, the primes $`r_p`$ are distinct, and for any distinct $`p,q\in P`$ we have $`r_p\ne q`$. Then

```math
x(L)+\sum_{p\in P} x(pL)/p\le0. \tag{1}
```

Write $`\lambda=|A|/|L|`$, $`\rho_b=(b+1)/(3b)`$ for interval orders $`b`$, and use $`\delta_b`$ for the missing amount in (1) of [Lemma 1](dense.md) for that order. Thus $`x(pL)=(1-3\delta_{m_p})/m_p`$ and $`x(pL)/p\le1/r_p^2`$.

## 1. Two different prime factors

Choose $`p,q`$ with $`r=r_p`$ largest and $`s=r_q`$ second largest. Set $`D=m_p`$, $`E=m_q`$, so $`r>s`$, $`r\ge5`$, $`p\nmid E`$, $`q\ne r`$. Write $`\pi_D:pL\to C_D`$ and $`\pi_E:qL\to C_E`$ for the corresponding maps, and $`T_D,T_E`$ for the inverse images of the intervals.

Choose $`x`$ uniformly in $`L`$, and conditionally choose a uniform decomposition $`x=y+z`$ with $`y\in pL,z\in qL`$. Equivalently choose $`y,z`$ independently and uniformly in those subgroups. For each $`x`$ the conditional probability of $`z\in T_E`$ is $`\rho_E`$, since $`p\nmid E`$ and $`z`$ ranges over a coset of $`pqL`$. With $`\pi_E(z)`$ fixed as well, $`\pi_D(y)`$ ranges uniformly over a coset of a subgroup of order divisible by $`r`$. Indeed restricting to $`pqL`$ loses an index dividing $`q`$ in the cyclic image, and further restricting by $`\pi_E`$ loses an index dividing $`E`$. A coset of the order-$`r`$ subgroup meets $`I_D`$ in at least $`\lfloor r/3\rfloor`$ members, and for $`D=r`$ we have the full fraction $`\rho_D`$. Thus the conditional probability of $`y\in T_D,z\in T_E`$ is at least $`\rho_E b`$, where

```math
b=\begin{cases}\rho_D&D=r,\\
  (r-2)/(3r)&D>r.\end{cases}
```

If $`x\in A`$, such a pair must miss $`A`$ in at least one coordinate. For fixed $`y\in T_D\setminus A`$, the probability of $`x\in A`$ is at most $`\rho_E`$ by the row bound on cosets of $`qL`$. Similarly use $`\rho_D`$ for missing $`z`$. This gives

```math
\lambda\rho_E b\le
  \rho_E\frac{\delta_D}{D}+\rho_D\frac{\delta_E}{E},
  \qquad
3\lambda\le \frac1b\left(\frac1D+\frac{D+1}{D(E+1)}\right). \tag{2}
```

We first dispose of $`E>2`$. The right side before replacing the two deficits by $`1/3`$, with the terms $`x(pL)/p`$ and $`x(qL)/q`$ added, is increasing in both deficits. Indeed the slopes after dividing the first inequality by $`\rho_E b`$ and multiplying by three are $`3/(Db)`$ and $`3\rho_D/(E\rho_E b)`$, larger than $`3/(pD)`$ and $`3/(qE)`$ respectively. Thus **the second bound in (2) also bounds $`3\lambda+x(pL)/p+x(qL)/q`$**.

* For $`r=5`$ we have $`s=2`$, $`E\ge8`$, and there are no further primes in $`P`$. If $`D=5`$ the bound is $`3/6+3/9`$. Otherwise $`D\ge20`$ and the bound is at most $`5(1/20+21/180)<1`$.
* For $`r=11`$ we have $`E\ge5`$. The bound is at most $`3/12+3/6=3/4`$ for $`D=11`$, and at most $`(11/3)(1/44+45/264)<3/4`$ for $`D\ge44`$. There is at most one further term, of size at most $`1/4`$.
* For $`r\ge17`$ with $`s=2`$ or $`5`$, $`E\ge5`$ and there is again at most one further term of size at most $`1/4`$. The bound is at most $`3/18+3/6`$ for $`D=r`$, and at most $`(17/5)(1/68+69/408)`$ for $`D>r`$.
* For $`s\ge11`$ we have $`r\ge17,E\ge11`$. The bound is at most $`3/18+3/12`$ for $`D=r`$, and at most $`(17/5)(1/68+69/816)`$ otherwise. All remaining terms together are bounded by $`1/4+\sum_{j\ge5}1/j^2<1/2`$.

Here $`D>r`$ implies $`D\ge4r`$ since $`D/r\equiv1\bmod3`$. This proves (1) except for $`E=2`$, which forces $`P=\{p,q\}`$.

## 2. An interval expansion estimate

We need the following elementary consequence of Kneser. Let $`l\ge5`$ be coprime to three, let $`I`$ be an interval in $`C_l`$ of length $`h=\lfloor l/3\rfloor`$ or $`\lceil l/3\rceil`$, and let $`X\subseteq I`$, $`Y\subseteq C_l`$ with $`Y`$ nonempty. Then

```math
|X+Y|\ge\frac{|X|}{h}\min(l,|Y|+h-1). \tag{3}
```

The claim is immediate for empty $`X`$ or full sumset. Otherwise let the period have order $`j`$, and let $`X,Y`$ meet $`u,v`$ period cosets. We have

```math
|X+Y|\ge j(u+v-1),\qquad |X|\le u\lceil hj/l\rceil.
```

For $`j\le l/2`$ we claim $`\lceil hj/l\rceil(j+h-1)\le jh`$. This is equality for $`j=1`$. Otherwise $`h\ge\lfloor 2j/3\rfloor`$ and $`\lceil hj/l\rceil\le\lceil(j+1)/3\rceil`$. If $`j=3a+2`$ the claim follows from $`h\ge2a+1`$, using $`(2a+1)^2\ge(a+1)(3a+1)`$. If $`j=3a+1`$ it follows from $`h\ge2a+1`$ using $`2a(2a+1)\ge3a(a+1)`$. In the remaining case $`h=2a`$ we have $`\lceil hj/l\rceil\le a`$ and the claim follows directly. Thus $`ju\ge(|X|/h)(j+h-1)`$. Adding $`j(v-1)`$ and using $`|Y|\le jv`$ proves (3).

## 3. An interval of order two

Assume $`E=2`$. Write $`B=\ker\pi_E\le qL`$, so $`|L/B|`$ is twice a power of $`q`$. Since $`p\ge5`$ and $`p\ne q`$, the coordinates

```math
v\in L/pL,\qquad w\in L/B
```

are independent under uniform sampling on $`L`$. Each cell is a coset of $`T=pL\cap B`$. The support of $`A\cap qL`$ is in a single row $`w=w_0`$. The image $`\pi_D(T)`$ has order $`l`$ divisible by $`r`$, so $`l\ge5`$. This follows from the same index argument as in Section 1.

Partition each cell further into $`l`$ equal labels by cosets of the kernel of $`\pi_D`$ on $`T`$. After choosing origins these labels are in $`C_l`$ and add up to a fixed translate in any sum of two cells.

* In cell $`(0,w)`$ the template $`T_D`$ consists of an interval of $`h_w`$ labels, where $`h_w`$ is either the floor or the ceiling of $`l\rho_D`$. Indeed the labels form a coset of the order-$`l`$ subgroup in $`C_D`$. Thus $`h_w`$ is a floor or ceiling of $`l/3`$, and its mean is $`l\rho_D`$. Let $`d_w`$ be the sum over these labels of one minus the density of $`A`$ there. Its mean is $`l\delta_D/D`$.
* In cell $`(v,w_0)`$ let $`Y_v`$ be the labels occupied by $`A`$, and $`k_v=l-|Y_v|`$. The mean of $`k_v`$ is at most $`l\delta_2`$, since $`A\cap qL`$ fills the fraction $`1-\delta_2`$ of this row.

Consider output cell $`(v,w+w_0)`$. Suppose $`k=k_v<l`$. For $`0<t<1`$ let $`X_t`$ be the labels of $`(0,w)`$ with density greater than $`t`$. Every label in the translate of $`X_t+Y_v`$ has output density at most $`1-t`$, by translating with a point of $`A`$ from the second input. The fraction of labels with output density greater than $`1-t`$ is therefore at most $`1-|X_t+Y_v|/l`$. Integrate (3) to bound the cell density by

```math
1-\left(1-\frac{d_w}{h_w}\right)
  \frac{\min(l,l-k+h_w-1)}{l}.
```

Average over $`w`$. For $`k<l`$ the average of $`(k+1-h_w)_+`$ is $`(k+1-l\rho_D)_+`$ since the $`h_w`$ are equal or consecutive integers. The coefficient $`\min(l,l-k+h-1)/(lh)`$ of $`d_w`$ decreases with $`h`$. Write

```math
h_*=\lfloor l\rho_D\rfloor,\qquad
\phi=\frac{l\delta_D}{D h_*},\qquad \alpha=\rho_D.
```

Using $`h_*`$ in that coefficient and then $`h_*\le l\alpha`$ in its numerator, and also applying Lemma 2 in the coset of $`pL`$, gives the bound

```math
F_v:=\Pr(x\in A\mid v)
  \le\min\left(\alpha,\ \phi+(1-\phi)\frac{(k+1-l\alpha)_+}{l}\right).
\tag{4}
```

For $`k=l`$ we only use $`F_v\le\alpha`$.

If $`D\ne5`$ we have $`\phi\le1/12`$. Indeed $`D=r\ge11`$ gives $`l=D`$ and $`\phi\le 1/(D+1)`$. Otherwise $`D\ge20`$ and $`l/h_*\le5`$. In (4) drop the factor $`1-\phi`$. The line through $`(0,\phi)`$ and the intersection of the increasing branch with the cap gives

```math
F_v\le\phi+\frac{\alpha-\phi}{2\alpha-1/l-\phi}\frac{k}{l}
  \le \phi+\frac57\frac{k}{l}.
```

The bound covers $`k=l`$ too. The last coefficient estimate uses $`\alpha\ge1/3`$ and $`l\ge5`$. Therefore

```math
3\lambda+x(pL)/p+x(qL)/q
  \le 1/4+(5/7)\,3\delta_2+1/55+(1-3\delta_2)/4 < 1.
```

Here $`pD\ge55`$ since $`D\ge11`$.

If $`D=5`$, then $`l=5`$, $`\alpha=2/5`$, $`\phi=\delta_D/2\le1/6`$. For $`k=0,1`$ use $`F_v\le\phi`$, for $`k=2`$ use $`F_v\le\phi+(1-\phi)/5`$, and for $`k\ge3`$ use the cap. Hence

```math
F_v\le\phi+k\max\left\{\frac{1-\phi}{10},
  \frac{2/5-\phi}{3}\right\}.
```

The left side of (1) plus one is at most

```math
3\phi+15\delta_2\max\left\{\frac{1-\phi}{10},
  \frac{2/5-\phi}{3}\right\}
  +\frac{1-6\phi}{25}+\frac{1-3\delta_2}{4}.
```

This is separately convex in $`\phi,\delta_2`$, so check the four corners of $`[0,1/6]\times[0,1/3]`$. The maximum is $`11/12`$. This completes the proof of Lemma 4.
