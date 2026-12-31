# Obstructions to stronger interpretations

> **Open proposal.** These steps were outside the independent reviews. See the [scope of the evidence](../../blueprint.md).

## E1. A single uncovered omission

Follow [the even review §2](../../r4/even/blueprint.md). At $`q=2^m,\ N=q+2m,\ Q=1`$, take the threshold assignment at the even depths. Replace $`2q_m`$ by $`3q_{m-1}`$, retaining $`2q_{m-1}`$. This is possible for large m. Every inserted number is $`t(q+2j),\ 1\le j<m,\ t\in\{2,3\}`$ and $`0<2tj<q`$. None is divisible by q. The exceptional central price in [A7](../beyond/blueprint.md) gives excess tending to $`\log 2`$ in A units, or $`2\log2`$ in W units, by summing over odd F. Taking $`q=2^{m^2}`$ makes it diverge. **One assigned partner per site** from a bounded menu is sufficient for the automatic central bound. Membership of all inserted labels in the union of the menus is insufficient.

## E2. Local minimality can miss a fixed global excess

Use consecutive holes at $`Q=1`$. Let $`T=2^m,\ q=1+\operatorname{lcm}(1,\ldots,Tm),\ N=q+m`$. Double every site except q and insert $`Tq`$ there instead of its double. This is a primitive full race for large m. Every relevant $`m\le F<Tm`$ is a unit at q with $`h=(q-1)/F`$ in W2. For positive singles $`x=(h+z/N)/q\le1/F`$, and the reflection is equally close to zero. Their central length in W units is

```math
\frac{2N}{q m^2}\sum_{m\le F<Tm}\left(\frac mF-\frac1T\right)
  \longrightarrow 2\log 2.
```

No other inserted speed is divisible by q. Nonzero losses on this site and all pairs meeting it are $`O(m/N^2)`$ in physical measure. Off this site, removing the double costs $`O(m/N^2)`$ by W3, as does the nonzero part of the new row. If another hole $`q'>q`$ divides $`Tq`$, its central threshold $`q'/(Tq)<1/2`$ is redundant. Thus outside any fixed neighborhood of zero the actual sets differ from the all-double race by $`o(m^2/N^2)`$ in measure, whereas globally there is a positive excess in that scale.

Using the consecutive formula, the altered race is asymptotically optimal on any fixed arc whose closure avoids zero at $`k=1`$, by [J1](local.md). Its global price is bounded but its excess concentrates at zero. Even without that formula, this constructs two sets with different asymptotic masses and negligible difference on each such arc. Thus equidistribution cannot hold for every list of bounded normalized price. The lower bounds in [K8](compact.md) are compatible with this example.

## E3. Large frequencies can see the arithmetic of the endpoints

For every fixed $`\alpha>0`$, the uniform conclusion in J1 can fail if all $`k\le\exp(m^\alpha)`$ are allowed. Use consecutive omissions and all doubles, $`Q=1`$. Choose $`0<\beta<\min(\alpha,1)/2`$, and take

```math
k=\prod_{p\le m^\beta}p^{\lfloor\log(2m)/\log p\rfloor},\qquad
N>m^{10}k^2.
```

The log of k is at most $`m^\beta\log(2m)`$. There are $`\gg_\beta m`$ odd F in $`[m,6m/5]`$ with all prime factors at most $`m^\beta`$. To verify this, fix j and $`0<a<b<\beta`$ with $`1-\beta<ja<jb<1`$, possible for large j. Take the product P of j primes in $`[m^a,m^b]`$, with repetitions allowed. Multiply by any odd integer between $`m/P`$ and $`6m/(5P)`$. The latter factor is below $`m^\beta`$ and gives $`\gg m/P`$ choices uniformly. The prime reciprocal sum tends to $`\log(b/a)>0`$ by the prime number theorem or Mertens with a vanishing remainder. The number of such ordered representations of each F is bounded by $`(2/a)^j`$ by counting large prime factors. This proves the assertion.

A positive fraction of these F have $`\varphi(F)/F\gg_\beta1`$ by the bounded mean of $`F/\varphi(F)`$, obtained by the divisor expansion with coefficients $`1/\varphi(r)`$ on squarefree r. For each such F, choose depths $`7F/10\le d\le4F/5`$, always at most m. There are $`\gg_\beta m`$ choices with $`(N-d,F)=1`$ by inclusion-exclusion with error $`O(\tau(F))`$. The positive single with $`1/2<z<d/F`$ survives. Its own double clears, and another double would require $`j'F=2(d-e)`$ for $`j'\in\{1,2\}`$, impossible by parity and $`F\ge d`$. These sets have total normalized measure $`\gg_\beta1`$. Every F here divides k. By reciprocity all their images under $`x\mapsto kx`$ lie within $`O(k/(Nm))=o(1)`$ of zero.

Consequently even the bounded assignment can lose a fixed positive mass from a complementary arc of length arbitrarily close to one. The all-double normalized mass is bounded. Since this is also a global near minimizer by [D1](../consecutive/blueprint.md), choose the removed neighborhood small enough that its expected share is below half the protected mass. The complementary arc then disproves the infimum formula for this extended frequency range. The boundary refers to uniformity over k and N, with N permitted arbitrarily large. At very high effective frequencies direct interval integration restores cancellation. This is no classification of each individual frequency.

## E4. A simpler finite diagnostic

Take $`k=\operatorname{lcm}(1,\ldots,2m)`$. Every surviving single of the all-double race has $`F<2m`$, and every pair has $`0<\Delta<m`$. By reciprocity every such time has $`\|kt\|\le k/(N-m)+k/(N(N-m))`$. The replay checks the single-coordinate bound at $`(m,N)=(3,600),(4,12000)`$ and certifies strictly positive protected length. At $`F=1`$ the center is close to one in the positive chart, which explains the corrected integer representative in the test.
