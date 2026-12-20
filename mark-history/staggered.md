# A comparison for all points

[Main statements](README.md) · [Remote history](remote.md)

## 1. One finite coordinate given

Fix a prime $`p`$. In the ordinary process let $`T_p`$ give all positions $`(s,\lambda_p)`$, with $`\lambda_p\in\mathbb Z_p`$ the $`p`$-adic coordinate of $`\lambda`$. This includes exact times. We show

```math
h(X\mid T_p)\le h_p(X_p). \tag{9}
```

Here the left side uses real unit shifts, and the right side uses simultaneous real and $`p`$-adic translations on the enlarged process. This applies to the full list without any recurrence assumption. By [zero pole entropy](../prime-pole/README.md#3-a-covering-selection) it gives zero relative entropy in a minimizing law.

Use the ordinary process after the common independent Haar translation. This does not change the left side. Indeed adjoining the translating value to the observed field leaves conditional rates unchanged by [the information formula](../prime-entropy/entropy.md#2-information-and-replicas). Adjoining it to both the observed and the full fields therefore does not change relative entropy, and we can undo the shift between the enlarged fields.

Take a fixed modulus $`m`$ relatively prime to $`p`$ and finite partition of the extra marks. Use these colors on all ordinary points, recording $`\lambda\bmod m`$ and the partition cell. In each real unit block take the ordered word of colors in increasing real time, almost surely without ties by the pair law. Its one-step entropy is finite by finite intensity. The color words together with $`T_p`$ give these finite observations at their actual positions. Exhausting $`m`$ by divisibility and increasing the partitions suffice for the left side by [conditional approximation](../prime-entropy/entropy.md#1-rates). Write $`h_*`$ for the rate of one such word process given $`T_p`$.

## 2. Staggered observation blocks

In $`X_p`$ take $`W`$ to be this word on $`D=[0,1)\times K`$. For $`k\ge2`$ put $`n=p^k`$ and

```math
F_k=\{j/n:0\le j<kn\}\subset L_p.
```

These are Følner sets since every fixed translation eventually lies in $`n^{-1}\mathbb Z`$ and loses only a bounded total length at the ends. The observations $`W_{F_k}`$ are words on the corresponding translates of $`D`$. On a coset $`i/n+\mathbb Z_p`$ for $`0\le i<n`$ they cover the real interval $`[i/n,k+i/n)`$ by disjoint unit blocks. In particular every such coset is observed over $`[1,k)`$.

Give the positions $`(s,\lambda_p)`$ of the enlarged slice $`\lambda_p\in n^{-1}\mathbb Z_p`$ over the entire line as side information. This identifies the point of each letter, and thus gives the exact interleaving of the colors in $`[1,k)`$. Under multiplication by $`n`$ the slice has the law of the ordinary process with the common Haar translation. Its colors change only by a known permutation since $`(m,n)=1`$, and the side information becomes precisely the ordinary $`T_p`$. Consequently

```math
H(W_{F_k})\ge n(k-1)h_*.
```

Indeed we may first condition on the side information, then read the $`n(k-1)`$ aligned consecutive words after multiplication and apply the [conditional infimum formula](../prime-entropy/entropy.md#1-rates). Dividing by $`kn`$ and taking rates proves $`h_p(X_p)\ge h_*`$. The exhaustion in §1 proves (9).

## 3. In chronological order without any times

In fact if $`h_p(X_p)=0`$ one may take a sequence in chronological order with **all times removed**, and measure relative entropy per point. Assume $`c=\alpha(E)>0`$ for the full mark space $`E`$. The Palm probability on ordered sequences $`U=(\lambda_i,x_i)_{i\in\mathbb Z}`$ is defined by summing over points in $`[0,1)`$ as index zero, taking expectation and dividing by $`c`$. The first and second moment bounds give infinitely many points on each side almost surely. The sequence law is stationary by index shifts. Indeed average a bounded test over roots in $`[0,L)`$ for integer $`L`$ and divide by $`cL`$. By stationarity this gives exactly its Palm expectation. Changing to successor roots affects only two boundary terms before division.

We claim that for the index shift,

```math
h_{\mathrm{index}}(U\mid(\lambda_{i,p})_{i\in\mathbb Z})
  =0. \tag{10}
```

It suffices as before to use the ordinary process after the independent Haar shift. This shift is also independent of the original Palm sequence since the choice of roots ignores the labels.

Use the same $`W,F_k,n`$ as in §2 and multiply by $`n`$ to express all observations on the ordinary process. Call the resulting array $`A_k`$, undoing the fixed permutation of colors. Its ordinary entropy is $`o(kn)`$. It gives a list in order for each residue $`i\bmod n`$ over the interval $`[i,kn+i)`$. We use roots in $`[n,n+1)`$ as index zero to form the Palm sequence.

Let $`J_k=\lfloor ckn/2\rfloor`$. With Palm probability tending to one, the root and its next $`J_k-1`$ points lie in $`[n,kn)`$ and there are at most $`(2c+1)n`$ points in $`[0,n+1)`$. Indeed the required lower count on $`[n+1,kn)`$ and upper count on $`[0,n+1)`$ hold with ordinary probability tending to one by the product pair law. The bias by the number of roots in $`[n,n+1)`$ preserves this by Cauchy–Schwarz and its bounded second moment. We may also require that the root count there be at most a fixed $`R`$, at additional loss in Palm probability tending to zero as $`R\to\infty`$.

On this good event record for each residue how many letters of its array list occur before the chosen root. These $`n`$ counts have sum at most $`(2c+1)n`$, so cost $`O_c(n)`$ by the elementary count of weak compositions. The array and these counts recover the colors at indexes $`0,\ldots,J_k-1`$ given only the ordered $`p`$-adic coordinates. For each step take the next unused letter of the specified residue after skipping the recorded prefix.

The good event weighted cost of the array itself is at most $`(R/c)H(A_k)`$, with entropy on the right computed in the ordinary law. Indeed the conditional entropy under the good event is bounded by cross entropy against that ordinary distribution, and after multiplying by the good-event probability the latter sum uses weights at most $`R/c`$ times the ordinary probabilities.
Pay one binary indicator for success and the full $`J_k`$ letters on failure. Dividing by $`J_k`$, sending $`k\to\infty`$ and then $`R\to\infty`$ proves zero conditional rate at every fixed color partition. Exhausting the colors proves (10). The same argument needs only the residues modulo $`p^k`$ through the displayed word of length $`J_k`$ itself.

It follows from [remote recovery](remote.md#1-the-channel-argument) that given the whole ordered $`p`$-adic sequence, independent disclosure at any positive rate of the remaining coordinates on an arbitrarily remote past of indices suffices to determine all of $`U`$. Here the disclosed indices are known. This leaves open the entropy carried by the $`p`$-adic sequence itself.
