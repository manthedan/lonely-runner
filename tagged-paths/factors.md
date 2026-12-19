# Smooth and rough parts

[Main results and proof index](README.md)

## 1. Combining many small factors

Take the [setup of Theorem 1](README.md#1-setup). Partition $`b_s`$ into a bounded number of factors $`B_i`$ with exponents at most $`\beta`$, and similarly $`c_s`$ into $`C_j`$ of exponent at most $`\gamma`$, allowing an arbitrarily small fixed enlargement of both bounds with sum still below $`\nu`$. For example greedily group individual prime factors with repetitions up to the enlarged cutoff. Each completed group except possibly the last has exponent at least the amount of the enlargement. Pad by ones to a fixed number of groups, at least one on either side.

Apply Theorem 2 with $`B=B_i,\ C=C_j`$. We have $`S\le[B_i]+[C_j]<\nu`$, so $`S=0`$. Thus $`B_i`$ is specified by $`x,y,|c|/C_j`$ and $`C_j`$ by $`x,z,|b|/B_i`$. The residuals themselves have only subpower many possibilities. Do this successively for all the finitely many pairs of groups.

We recall [the intersection rule](../high-primes/main.md#2-restrictions-and-two-counting-rules). If $`d,e\mid c`$ and a quantity $`R`$ is specified by both $`x,y,d`$ and $`x,y,e`$, it is specified by $`x,y,(d,e)`$ on a further large family. For completeness let $`h=(d,e)`$, with the three exponents $`[d],[e],[h]`$ fixed. At given $`x,y,h`$ let $`n_d(R)`$ count candidate values of $`d`$ divisible by $`h`$ whose lists contain $`R`$, and similarly for $`e`$. Then

```math
\sum_R n_d(R)\le N^{[d]-[h]+o(1)},\qquad
\sum_R n_e(R)\le N^{[e]-[h]+o(1)}.
```

Each candidate pair with gcd exactly $`h`$ costs weight at most $`N^{[h]-[d]-[e]+o(1)}`$ by the opposite bound on the lcm. Thus with $`n_d(R)<N^{[d]-[h]-\epsilon}`$ the sum costs at most $`N^{-[h]-\epsilon+o(1)}`$ at the setting by summing over $`n_e(R)`$. There are at most $`N^{2+[h]+o(1)}`$ settings. Removing these low counts with $`\epsilon`$ tending slowly to zero therefore proves the rule. This uses only the one opposite bound and allows parallel edges.

Iterating with $`R=B_i`$ gives specification by $`x,y`$ and

```math
\gcd_j(|c|/C_j)=c_r\cdot c_s/\operatorname{lcm}_j C_j.
```

The factor after $`c_r`$ is subpower on a further large restriction. Indeed the lcm contains every prime of $`c_s`$. For any fixed $`\epsilon>0`$ the weight where $`n^2\mid c`$ for some $`n>N^\epsilon`$ is at most $`N^{2-\epsilon+o(1)}`$ by summing the opposite bound. Send $`\epsilon`$ slowly to zero. At each prime an exponent $`m`$ has $`m-1\le2\lfloor m/2\rfloor`$, so $`c_s`$ divided by its radical is subpower. We can now list the extra factor at subpower cost. Multiplying the finitely many lists gives specification of $`b_s`$ by $`x,y,c_r`$. Interchanging endpoints proves Theorem 1.

## 2. Two large-prime estimates

**Corollary 3.** At the cutoffs of Theorem 1,

```math
[c_s]>0\quad\Longrightarrow\quad [b_r]\ge\nu,
  \qquad
[b_s]>0\quad\Longrightarrow\quad [c_r]\ge\nu. \tag{4}
```

Write $`p_b,p_c`$ for the largest prime factors of $`|b|,|c|`$. In particular,

```math
[p_b]+[p_c]\ge\nu. \tag{5}
```

Here and below take common bands as needed to speak of the limiting exponents. A fixed violation margin is impossible on any large family, hence has a power saving in total weight along the sequence.

For $`\nu>1/2`$ the [earlier two-cap theorem](../one-anchor/README.md#2-statements) already gives both prime exponents at least $`\mu-1-\alpha\ge\nu`$, stronger than these consequences. Assume $`\nu\le1/2`$ and $`[c_s]>0`$. Choose a block $`C_j`$ from §1 with positive exponent $`\rho<\nu`$. Set $`d=|c|/C_j`$. On a further large family $`b_s`$ is specified by $`x,y,c_r`$ and hence by $`x,y,d`$, since $`c_r\mid d`$. But [the short omitted part bound](../prime-threshold/prediction.md#1-a-short-part-cannot-be-omitted) applies to $`0<\rho<\min(\nu,1/2)`$. It says that every divisor of $`|b|`$ specified by $`x,y,d`$ has exponent at most $`\alpha-\nu`$. This proves (4) in the first direction and symmetry gives the other.

If (5) failed, choose $`\beta>[p_b]`$, $`\gamma>[p_c]`$ with $`\beta+\gamma<\nu`$. Both smooth parts are then the full coefficients in absolute value, contradicting (4).

## 3. All three roles

Take the [ordinary hypotheses](../prime-threshold/README.md#1-counting-distinct-coefficients) with a primitive relation, all three coefficients of exponent $`\alpha`$, all three opposite bounds, one relation per triple and weights $`w\le1/\max(|a|,|b|,|c|)`$. As there, $`G`$ is now the triple gcd, all pair gcds are $`G N^{o(1)}`$, the two largest speeds agree up to subpower factors, and $`\mu=[\max(x,y,z)/G]\ge2+\nu`$. Dyadic restriction on the largest speed gives a common $`M`$. The [usual gcd deletions](../high-primes/main.md#2-restrictions-and-two-counting-rules) give the anchored hypotheses at all three labels. Indeed the opposite bounds allow discarding $`c`$ with $`(c,xy)>N^\epsilon`$ by summing over the divisors of $`xy`$ for fixed $`x,y`$, and similarly in the other positions. Primitivity gives $`(b,c)\mid x`$. Send $`\epsilon`$ to zero slowly.

Take one cutoff exponent $`\beta<\nu/2`$, positive, for all three coefficients. Write $`p_i`$ for the largest prime factor in position $`i`$. For $`\{i,j,k\}=\{a,b,c\}`$ we have

```math
\begin{gathered}
[p_i]+[p_j]\ge\nu,\\
[k_s]>0\quad\Longrightarrow\quad
\min([i_r],[j_r])\ge\nu,\qquad [i_r]+[j_r]\ge\alpha.
\end{gathered}\tag{6}
```

In particular at least two of the three prime exponents are at least $`\nu/2`$. If all three smooth parts have positive exponents, the product of the rough parts has exponent at least $`\max(3\nu,3\alpha/2)`$.

Only the last inequality in (6) remains after applying Corollary 3. Suppose $`k=c`$ and $`[c_s]>0`$. On a further large family Theorem 1 specifies $`a_s,b_s`$ by $`x,y,c_r`$, with $`[c_r]<\alpha`$. By [Rule 1](../high-primes/main.md#2-restrictions-and-two-counting-rules) this forces $`[a_s]+[b_s]\le\alpha`$. The rule uses the determinant spacing of the two residual coefficients modulo $`c_r`$, the bound $`w\le N^{-\alpha+o(1)}`$ and the subpower count of possible $`z\mid ax+by`$ once $`a,b`$ are known. It needs no larger threshold on $`\mu`$. Subtract from $`2\alpha`$ for the claim.
