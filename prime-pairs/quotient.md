# Quotient recovery under a single opposite cap

[Main results and proof index](README.md)

Use the hypotheses of [the one-prime theorem](../high-primes/main.md) with **only** its opposite divisor estimates at $`x,y`$ on $`c`$. We retain the primitive choice, polynomial bounds, speed and coefficient comparisons and $`w\le1/h`$. Write $`\alpha`$ for the limiting exponent of the height, $`\mu>5/2`$ for that of $`M/G`$, and $`L=2\alpha+1-\mu`$. Call weight $`N^{2-o(1)}`$ large. No result from that theorem assuming the other two caps will be used.

Let $`X=x/G`$, $`Y=y/G`$, $`Z=z/G`$. The one cap permits the gcd and square deletions on $`c`$ of [the one-prime theorem §2](../high-primes/main.md). Thus $`(c,xy)`$ and the largest square divisor of $`c`$ are subpower. Also

```math
(b,X)\mid cZ,\quad (a,Y)\mid cZ,\quad
(b,c)\mid x,\quad (a,c)\mid y,
```

so each displayed gcd is subpower. We do not assume $`(a,b)`$ is small. A label, coefficient or divisor is specified on a family if given the parameters it takes only subpower many values. We use diagonal subsequences as in [iteration §2](../prime-cells/iteration.md).

## 1. A general path fact at an anchor

We use [the weighted path calculation](../high-primes/main.md) at a single anchor. Its assumptions are exactly those listed for the **unprimed** version in [the full-exponent proof §1](zero.md). Here is the scope needed. In a component $`x,G`$ the two end positions $`y,z`$ are drawn from sets of size at most $`N`$, with $`G`$ dividing all labels, $`[M/G]=\mu`$ and all speeds at most $`M N^{o(1)}`$. A slow anchor requires both endpoints fast. There is a relation

```math
aX+bY+cZ=0,\qquad |a|\le N^{h'+o(1)},\quad |b|,|c|=N^{h'+o(1)}
```

of exponent $`0<h'\le1`$. The gcds $`(X,Y),(X,Z),(b,c),(b,XZ),(c,XY)`$ are subpower. We need the two opposite divisor bounds at $`x,y`$ and $`x,z`$ in this auxiliary graph. Parallel edges are allowed with all weights counted. Then (2) of the weighted path calculation holds, including the first-crossing consequences. This uses only that calculation, its last-step aggregate supplied by the elementary height check of [iteration §1](../prime-cells/iteration.md).

## 2. Quotients

Assume we have a large family in which $`c`$ has no prime factor of exponent at least $`\mu-1-\alpha`$ in the limit. More precisely retain a fixed positive gap below this bound on the exponent of its largest prime factor. For any assigned $`d\mid c`$ write $`\tau=[d]`$ and take $`d>0`$. Remove the part of $`d`$ supported on primes of $`x`$. This part is subpower since its squarefree kernel divides $`(c,x)`$ and $`|c|/\operatorname{rad}(|c|)`$ is subpower by the square deletion. The old and new $`d`$ are specified by each other together with $`x`$. Work with the trimmed $`d`$, still of exponent $`\tau`$.

At $`x,G`$ form a cell $`W`$ by recording the residue of $`Y/d`$ modulo $`X`$ and its real half-open bin of width $`N^{-\tau} X`$. Bins begin at integer multiples of this width.

**Quotient lemma.** On a further large family, $`x,G,W`$ specify $`y,d`$.

It suffices to specify $`d`$, since $`Y`$ then belongs to a known residue class and an interval of length $`N^{o(1)}X`$. Take a divisor $`F\mid d`$ specified by $`x,G,W`$ with maximal exponent on a further large family. It is chosen by the diagonal convention, so the exponent remains maximal on all subsequent large restrictions including subsequences. Fix $`F`$ per cell. Write $`r=d/F`$ and $`h'=[r]`$. Suppose $`h'>0`$.

At each $`x,G,W`$ with remaining weight $`m`$, pair edges there with product weight divided by $`m`$. The total is large and each marginal is unchanged. No positive-exponent divisor of the second residual $`r_2`$ can be specified by the first edge on a large family. Otherwise choose a most productive first-edge list per cell, which covers at least as much second-edge weight there as the average defining this pairing. Multiplication by $`F`$ contradicts maximality. Likewise in reverse. Thus $`(r_1,r_2)`$ can be assumed subpower after negligible deletions by listing divisors of the first residual.

The cell gives

```math
r_2Y_1\equiv r_1Y_2\pmod X,\qquad |r_2Y_1-r_1Y_2|\le N^{h'+o(1)}X.
```

Indeed divide the cleared congruence by the unit $`F`$, and use $`d_1d_2/F`$ times the real bin width. This supplies an integer coefficient on $`X`$. The gcd hypotheses of §1 hold, using $`(r_i,XY_i)=N^{o(1)}`$ from the original deletions. At fixed $`x,y_1`$ the opposite coefficient $`r_1`$ satisfies the divisor cap since $`r_1\mid c_1`$ and the first marginal did not increase. The other cap follows in reverse.

At $`d_*=1`$ in the auxiliary graph of §1 no positive-exponent own factors can be specified at either vertex, by the first-edge observation. Hence the positive-residual first crossing gives $`\mu\le1+2h'`$. Now apply the same path calculation for any assigned $`m_1\mid r_1`$ of exponent $`t<h'`$. Given the first edge, $`F`$ and $`r_1`$ are known since $`F`$ was fixed per cell. Thus $`m_1`$ has only subpower many possible values by the divisor count, even for an assignment that depends on the pair. The left parameters $`x,y_1,m_1`$ are therefore specified by the first edge. The left residual exponent therefore remains $`h'`$. The right residual exponent is at most $`h'-t`$. If $`2h'-t>1`$, the length-two bound gives

```math
2h'-t\le1+(4h'-2t-\mu)_+,\qquad t\le 2h'+1-\mu.
```

Thus every divisor of $`r_1`$ has exponent at most $`L'=2h'+1-\mu`$ or at least $`2h'-1`$. The gap holds for all subsequently chosen divisors, by the same subsequence convention.

There must be a prime of exponent at least $`2h'-1`$. Otherwise every prime has exponent at most $`L'`$. Multiplying them successively cannot cross the gap since $`2L'<2h'-1`$ by $`h'\le1`$ and $`\mu>5/2`$. For a precise crossing take the first product above the midpoint of the gap and pass to exponents for it and its predecessor. The complementary divisor to this large prime has exponent at most $`1-h'<2h'-1`$ since $`h'\ge(\mu-1)/2>3/4`$. Its exponent is therefore at most $`L'`$. This prime has exponent at least

```math
h'-L'=\mu-1-h'\ge\mu-1-\alpha.
```

It divides $`c_1`$, contrary to our restriction. Hence $`h'=0`$, proving the quotient lemma.
