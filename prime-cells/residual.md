# Pairing after fixing an arbitrary factor of the cofactor

[Main results and proof index](README.md)

We refine [the auxiliary determinant argument](determinants.md), using its notation.

**Proposition 3.** Suppose a divisor $`s'\mid s_c`$ has exponent $`g'>0`$ on a large family. Then

```math
\gamma_a+2\gamma_b\le L+g',\qquad
2\gamma_a+\gamma_b\le L+g'.
```

In particular if $`\gamma_a+2\gamma_b>L`$ by a fixed margin, no positive limiting exponent smaller than that gap is possible for a divisor of $`s_c`$. If $`s_c`$ has divisors of arbitrarily small fixed positive limiting exponents on further large families, then $`\gamma_a+2\gamma_b\le L`$.

## 1. The exceptional case at a general divisor

We record the following consequence of [the small-height lemma](small.md). In the initial one-prime family put $`n=|c|/s'`$. The prime $`p_b`$ cannot be specified by $`x,y,n`$ on a large family with $`g'>0`$.

Put $`X=x/G`$. Write $`n=n_0 n_1`$ with $`n_1`$ the full part of $`n`$ supported on primes of $`X`$, so $`(n_0,X)=1`$. Then

```math
n_1\mid (c,X)\frac{|c|}{\operatorname{rad}(|c|)},
```

where $`\operatorname{rad}(|c|)`$ is the product of the distinct prime factors. Indeed $`\operatorname{rad}(n_1)\mid(c,X)`$ and $`n_1/\operatorname{rad}(n_1)`$ divides the indicated quotient. The quotient divides the largest square divisor of $`|c|`$. Thus $`n_1=N^{o(1)}`$ by [the initial gcd and square deletions](../high-primes/main.md#2-restrictions-and-two-counting-rules). The large prime $`p_c`$ cannot divide $`X`$ and remains in $`n_0`$. Multiplying $`s'`$ by $`n_1`$ therefore still gives a divisor of $`s_c`$ of exponent $`g'`$. Also $`x,y,n_0`$ specify $`n`$ by subpower many choices of the removed part, while $`[n_0]=\alpha-g'`$. Write $`n`$ for $`n_0`$ and $`s'`$ for the enlarged complement.

If $`p_b`$ were specified, use [the weighted path calculation](../high-primes/main.md#3-a-weighted-path-calculation) with $`d=n`$, prescribing $`p_b`$ on the left. As in §3 of the iteration it gives $`S=0`$ because $`p_l\le\gamma_b<1/2`$, $`p_r\le g'`$. It follows that $`b`$ is specified by $`x,y,n`$, and $`s'=|c|/n`$ is specified by $`x,z`$. On a further large family fix $`b,G`$ per $`x,y,n`$ and $`s'`$ per $`x,z`$, including across different $`y`$. Use common dyadic speed bands in all three roles. Form pairs at $`x,y,n`$ with weights $`n w_1 w_2`$. Cauchy works as before since $`\sum 1/n\le N^{2+o(1)}`$ over the settings. With fixed signs the relation is

```math
\frac{a_1-a_2}{n} X+s'_1 Z_1-s'_2 Z_2=0.
```

The coefficient of $`X`$ is integral by the removal above. The cap at $`x,z_1`$ on $`s'_2`$ follows from the cap at $`x,y`$ on $`n s'_2`$ and the total cap at $`x,z_1`$. The zero difference and gcd deletions and the small-height lemma apply exactly as in §3 of the iteration with $`g'`$ in place of $`g`$. This proves the consequence.

## 2. A refined pairing

Assume $`\gamma_a+2\gamma_b>L+g'`$. Set $`u=\gamma_a`$, $`v=\gamma_b`$. By [Proposition 2](determinants.md) on $`g=\gamma_c\ge g'>0`$,

```math
u+2v\le L+g\le 2L<2\alpha-1.
```

Set $`\beta'=\alpha-v+g'\le\alpha-v+g\le1`$ by cofactor comparison. We can choose $`0<\ell<g'`$ with

```math
2\beta'+1-\mu<\tau=u+\ell<2\beta'-1-g'.
```

Indeed $`u+g'>2\beta'+1-\mu`$ by the assumed violation and $`u<2\beta'-1-g'`$ by the preceding strict inequality. Also $`\mu>2+g'`$.

Return to $`n=|c|/s'`$ and remove its full part supported on primes of $`A X`$, where $`A=s_a`$. This part divides $`(c,AX)|c|/\operatorname{rad}(|c|)`$ by §1 and is again subpower since $`(A,c)`$ is subpower. Multiply $`s'`$ by that removed part. We still have $`p_c\mid n`$ because that large prime divided the old $`n`$ and is coprime to $`AX`$. We can list $`p_c`$ among the divisors of $`n`$. The full cofactor assignments $`A=s_a`$ and $`B=s_b`$ from [the iteration](iteration.md) are therefore specified by $`x,y,n`$. On a further large family fix them and $`G`$ at each such setting. The consequence of §1 applies to this new divisor as well.

Now use the proof of [Proposition 2](determinants.md) with groups $`x,y,n`$, weights $`n w_1 w_2`$, and equation

```math
A r_i X+B q_i Y+n s'_i Z_i=0.
```

We have $`k=(r_1 q_2-r_2 q_1)/n\in\mathbb Z`$ by $`(n,AX)=1`$. In the averaging over candidate primes $`d`$ additionally discard edges with $`d\mid n`$ together with those with $`d\mid z_i`$. Each edge still excludes only boundedly many candidate primes, and $`d\mid r_1 q_2-r_2 q_1`$ then implies $`d\mid k`$. The cost of $`k=0`$ is now at most $`N^{2-g'+o(1)}`$ at each prime since $`s'_1 z_1=s'_2 z_2`$. After selecting one eligible auxiliary prime per pair, the repeated-prime deletion $`q_1=q_2`$ uses §1 above. Opposite caps use $`n d_2\mid c_2`$. All subsequent arguments of §§2–4 of Proposition 2 apply with $`g',\beta'`$ replacing $`g,\beta`$, giving the contradiction. The second inequality follows by swapping $`x,y`$.
