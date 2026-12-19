# A finite prime separates real times

[Main results and proof index](README.md)

Use [the process assumptions](README.md#1-the-process). Write $`p`$ for the chosen prime, $`u`$ for the nonzero unit or nonunit $`p`$-adic speed mark, and

```math
\lambda(C)=a_p/u\in\mathbb Q_p
```

for the common value at all roots of the cluster $`C`$. Subtracting a real time shifts the point times. A finite shear by $`b\in\mathbb Q_p`$ translates $`\lambda`$ by $`b`$. Dilation $`D_q`$ multiplies the point time, $`\lambda`$ and all finite coordinates by $`q`$.

## 1. Entropy of a ball

For a $`p`$-adic ball $`B`$ of finite positive Haar measure and $`d\ge1`$ coprime to $`p`$, form a projected process as follows. Retain only clusters with $`\lambda\in B`$. Within them retain only roots with

```math
\ell\in L_n,\qquad
a_{\ne p}\in d^{-1}\!\prod_{r\ne p}\mathbb Z_r,
```

dropping empty clusters. Here $`r`$ ranges over primes and $`\ell`$ denotes the entire speed label, including $`u`$. Keep all coordinates of retained roots and all real times. Denote the resulting factor by $`\mathcal F(B,n,d)`$, and put

```math
h_n=h(\mathcal F(\mathbb Z_p,n,1)).
```

We assume $`h_n<\infty`$ for every $`n`$. Then

```math
\boxed{\qquad h(\mathcal F(B,n,d))=d\,|B|\,h_n .\qquad} \tag{2}
```

Indeed translation of the ball by a finite shear does not affect the entropy, since it is an invertible transformation of marks and commutes with real shifts. Starting from $`\mathbb Z_p`$, the ball $`p^j\mathbb Z_p`$ is obtained by dilation $`D_{p^j}`$ on the projected process. This multiplies times by $`p^j`$ while acting invertibly on the other coordinates. It preserves the outside-$`p`$ test since $`p`$ is a unit at all other primes. Thus the new time-one entropy is $`p^{-j}h_n`$ by [the rational time rule](independence.md#1-entropy-conventions), also for negative $`j`$. This proves (2) at $`d=1`$. Applying $`D_d`$ to the projection for $`B,n,d`$ gives the projection for $`dB,n,1`$ with real times scaled by $`d`$. Since $`|dB|=|B|`$, this gives the formula.

## 2. Independence over zero entropy observations

Partition a ball into its finitely many subballs of a fixed finer radius. The join of the projected factors on those subballs equals the projection on the original ball, since every cluster has one value of $`\lambda`$. All the factors have finite entropy and the rates add by (2). By [Lemma 1](independence.md#2-a-finite-collection-of-factors) they are conditionally independent given the Pinsker factor $`\mathcal P`$.

Any fixed disjoint finite collection of balls can be treated by taking a containing ball and refining it as just described. Taking $`n`$ to infinity and $`d`$ through a divisibility exhaustion outside $`p`$, it follows that the **full** cluster restrictions to the disjoint balls are conditionally independent given $`\mathcal P`$. These projections exhaust the sigma field on the indicated marks. Here and in applications the Pinsker factor can be taken in any larger stationary system containing the indicated process. The entropy computation concerns only the laws on the projected factors.

Write

```math
\Theta(ds,dC)=\mathbb E[X(ds,dC)\mid\mathcal P]
```

for the conditional intensity. This means integration against a conditional law of the process, taken on its standard Borel space. It is finite almost surely on bounded time intervals and finite mark windows. Almost surely for any integer $`k\ge2`$, the conditional expected ordered $`k`$-tuple measure of points with pairwise distinct values of $`\lambda`$ equals

```math
\Theta^{\otimes k}\mathbf1_{\{\lambda_1,\ldots,\lambda_k\ \mathrm{pairwise\ distinct}\}}. \tag{3}
```

First test rectangles supported on disjoint balls in the $`\lambda`$ coordinates, using conditional independence and nonnegative truncation. Then exhaust the region by countably many such rectangles, or use the first resolution separating the values inside an exhausting ball. Countable determining classes and finite-window exhaustion give the simultaneous measure assertion.

## 3. The possible exceptional pairs

In the actual process no two points at different times have the same value of $`\lambda`$, almost surely. Indeed on each finite root window its label and finite coordinate are dominated in intensity by the product of a label measure and Haar measure. The coordinate $`a_p/u`$ with $`u\ne0`$ is atomless under this product by Fubini. An exhaustion therefore gives an atomless $`\lambda`$ projection for the cluster intensity on bounded windows. The exact off-diagonal pair law proves the assertion.

It follows from (3) and simplicity in time that $`\Theta^{\otimes2}`$ gives almost surely no mass to equal times with distinct $`\lambda`$. At **different** times the signed measure

```math
\mathbb E[\Theta(ds,dC)\Theta(dt,dD)]-
  \eta(ds,dC)\eta(dt,dD) \tag{4}
```

is nonnegative. Indeed it vanishes on distinct $`\lambda`$ by (3) and the pair law. On equal $`\lambda`$ the product of the mean measures is zero. We next show that (4) vanishes everywhere off equal times. This step deals with the possibility that two alternative times in the same conditional law might share a value of $`\lambda`$ even though they cannot both occur.
