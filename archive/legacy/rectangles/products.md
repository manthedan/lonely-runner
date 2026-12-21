# A rectangle bound and three multipliers

[Main results and proof index](README.md)

Work with limiting exponents $`\beta=1/3`$, $`0\le t\le1/8`$, and put $`z=1/3-2t`$, $`\alpha=R/Y\asymp_*P^{z-1}`$. Assume a set of $`\lesssim R`$ bins satisfies (3) with limiting loss $`\Delta=0`$. Use enlarged neighborhoods $`B`$ of the bin centers of radius $`P^{o(1)}/Y`$, and a sum $`f`$ as in (3) majorizing $`1_B`$. All integrals use Haar probability on the circle.

## 1. Counting rectangles

For a common range of primes $`p,r\asymp_* P`$ define

```math
Q_{pr}=\sum_{i\bmod p,\, j\bmod r}\int
f(w)f(w+i/p)f(w+j/r)f(w+i/p+j/r)\,dw.
```

We have

```math
\sum_{p,r}Q_{pr}\lesssim P^4\alpha^3 P^{-z}. \tag{8}
```

Indeed for a smooth real test $`b`$ consider

```math
\sum_p\sum_{i\bmod p}\int b(w)b(w+i/p)\,dw
  =\sum_n |\widehat b(n)|^2\sum_{p\mid n}p.
```

At zero the multiplier is $`\lesssim P^2`$, and on nonzero frequencies of polynomial size it is $`\lesssim P`$ by the divisor bound. Use this with $`b(w)=f(w)f(w+j/r)`$, summing over $`r,j`$. The Fourier tails are negligible by the derivative bounds on the bumps, cutting at a sufficiently large fixed power. At zero the sum of the squared means of $`b`$ is

```math
\sum_{r,j}\left|\int f(w) f(w+j/r)\,dw\right|^2
  \lesssim P^2\sum_n |\widehat f(n)|^4 + P\alpha^2.
```

This follows by the same multiplier on the correlation of $`f`$ with itself, which has supremum $`\lesssim\alpha`$ by the bound for $`\int f^2`$. For the contribution of the nonzero frequencies use the multiplier on $`f^2`$ to obtain

```math
\sum_{r,j}\int |b(w)|^2\,dw\lesssim P^2\alpha^2+P\alpha,
```

since $`\int f^4\lesssim\alpha`$ too. Combining and using (3) gives (8), as $`P\alpha\asymp_*P^z`$.

## 2. A product of two fibers

Let $`\mathcal I`$ be a list of $`\asymp_*P^{2+c}`$ ordered triples of distinct primes $`(p,r,s)`$ with each $`(p,r)`$ and each $`(p,s)`$ used $`\lesssim P^c`$ times. For each triple suppose that there is a measurable set $`V`$ of measure $`\gtrsim\alpha^2 P^{-F}`$ for some fixed $`F\ge0`$ such that

```math
p v,r v,s v\in B\qquad(v\in V).
```

Use the following conditions on fibers. Define

```math
N_l(x)=\#\{w\in B:l w=x\bmod1\}.
```

At each $`v\in V`$, require $`N_l(l l' v)\lesssim P^z`$ for $`(l,l')`$ equal to $`(p,r),(r,p),(p,s),(s,p)`$.

**Lemma 4.** Under these conditions $`3F\ge z`$.

First note $`|V|\lesssim\alpha^2`$. Indeed for fixed $`x=pr v`$ the $`pr`$ preimages are indexed by the pair $`pv,rv`$ of their images by the two primes. These range independently over the $`r`$ and $`p`$ preimages of $`x`$, by coprimality. At most $`\lesssim P^{2z}`$ preimages can belong to $`V`$ by the fiber bounds.

For $`l=p,r,s`$ count preimages in $`V`$ under multiplication by $`l`$. Each count is $`\lesssim P^z`$. For instance for $`s v`$ count the possible $`p v`$ using $`N_s(s p v)`$ and use coprimality. Dyadically group the three counts at a point $`v\in V`$, retaining a set of measure $`\gtrsim |V|`$. Retain common scales for the measures and counts over $`\gtrsim P^{2+c}`$ triples, by logarithmic pigeonholing. Use exponents on a subsequence, writing

```math
|V|\asymp_*\alpha^2 P^{-F_0},\qquad
\#\text{ preimages at }l v\asymp_*P^{z-b_l}
```

on the retained set $`V_0`$, with preimages counted in $`V`$. Here $`0\le F_0\le F`$, $`b_l\ge0`$. The image of $`V_0`$ under $`l`$ has measure at most

```math
\lesssim\alpha P^{-F_0+b_l},
```

by integrating these counts. Also $`b_l\le F_0`$ since the image lies in $`B`$ of measure $`\lesssim\alpha`$, and $`|V_0|\gtrsim |V|`$.

For fixed $`x=pr v`$ put the indicator of $`V_0`$ into the rectangular array of preimages described above. Let $`m(x)`$ be the number of entries equal to one and $`i(x),j(x)`$ the numbers of their distinct $`p v,r v`$ coordinates. Thus $`i,j\lesssim P^z`$, and by the image bounds

```math
\int m\gtrsim P^{2z-F_0},\quad
\int i\lesssim P^{z-F_0+b_p},\quad
\int j\lesssim P^{z-F_0+b_r}.
```

Count rectangles of ones with ordered rows and columns, allowing equal rows or columns. There are at least $`m^4/(i j)^2`$ at $`x`$, interpreted as zero if $`m=0`$. Indeed count pairs of ones in one row by Cauchy and apply Cauchy again over ordered column pairs. The integral of this count is at least

```math
\frac{(\int m)^4}{(\int(i j)^{2/3})^3}
\gtrsim P^{4z-F_0-\tfrac32(b_p+b_r)}. \tag{9}
```

We used Hölder, then bounded $`(ij)^{2/3}`$ by $`\lesssim P^{z/3}(ij)^{1/2}`$ and used Cauchy.

Divide (9) by $`p r`$ to integrate with respect to $`v`$, counting a rectangle from its first corner via translations $`i'/p,j'/r`$. On multiplying by $`s`$ the translations are permuted in their respective groups. All four new corners belong to $`B`$. At $`w=s v`$ the first corner can come from at most $`\lesssim P^{z-b_s}`$ choices of $`v`$, giving a factor $`\lesssim P^{z-b_s}/s`$ when changing variables. Hence

```math
Q_{pr}\gtrsim P^2\alpha^3
P^{-F_0-\tfrac32(b_p+b_r)+b_s}.
```

Interchanging $`r,s`$ gives the corresponding bound on $`Q_{ps}`$. There are $`\gtrsim P^2`$ pairs of each kind by the multiplicity assumptions. Comparing both bounds with (8) and averaging the resulting exponents gives

```math
z\le F_0+\tfrac32 b_p+\tfrac14(b_r+b_s)\le3F_0\le3F,
```

proving Lemma 4.
