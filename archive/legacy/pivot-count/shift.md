# Recovering a large divisor

[Main results and proof index](README.md)

## 1. A short list from the input

Continue with [a repeated direction](directions.md) on (11). Let $`r_*`$ be the largest prime dividing $`A_{ij}A_{ji}`$, in the remaining case with $`\log\log r_*>8(H+1)`$ for the band of the larger of $`p_i,p_j`$. Take the integer $`h`$ with $`h-1<\log\log r_*\le h`$. Then

```math
h\ge H_*,\qquad \log p_i,\log p_j\le e^{h/8}.
```

Exchange indices if necessary to have $`r_*\mid A_{ij}`$, with no ordering now imposed on $`p_i,p_j`$. Put

```math
M=[A_{ij}]_{\log\log r\ge h/2},\qquad k=(2h)^\rho.
```

By (11) on the next dyadic scale, $`A_{ij}`$ and $`A_{ji}`$ each have at most $`k`$ prime factors with multiplicities.

Every prime $`r\mid M`$ is at most $`u_j\le\exp(L^{1/1000})`$. Thus $`r`$ divides neither $`f_i`$ nor $`f_j`$ by (5) and the choice of $`p_i,p_j`$, and neither $`k_i`$ nor $`k_j`$. Also $`\nu_r(z_j)=\nu_r(G_j)`$ as in [the factor count](directions.md#1-counting-factors). Using (10) for both extensions now gives

```math
\nu_r(z_i)=\nu_r(G_i)\le\min(\nu_r(x),\nu_r(y)).
```

In particular, at input $`i`$ we have

```math
M\mid n_{z_i},\qquad
M\mid D_M:=\prod_{r\mid M}r^{\nu_r(z_i)},\qquad
D_M\mid x,y,z_i, \tag{13}
```

where the first divisibility uses (12).

Let $`F_i^+`$ and $`F_j^+`$ be the parts of $`f_i,f_j`$ above $`L^2`$. They are divisors of $`S`$ by (5), hence divisors of $`|J_i|\le 2T N^A`$. Their prime factors exceed $`N^{\kappa(1-\delta)}`$. This gives boundedly many possibilities for both together at fixed $`J_i`$.

For the other parts,

```math
\log(f_i/F_i^+),\log(f_j/F_j^+)\le e^{h/4}
```

for large $`N`$. Indeed, below $`\exp(\exp h_0)`$ the sum of the prime exponents is at most $`\exp(H_*^{1/2})`$ by [the input (4)](../last-prime/input.md#1-ordinary-time) and $`\sum e_r+1\le\prod(e_r+1)`$ for integer exponents. Each such prime has logarithm at most $`e^{h_0}`$. Above that cutoff up to the selected prime, there are only $`O(h)`$ factors with logarithm at most $`e^{h/8}`$. This follows by summing the geometric sequence of upper bounds in the input (3), with squares excluded. Indeed $`\log\log r_*\le(\log L)/1000<B`$.

We have $`\log(A_{ij}/M)\le k e^{h/2}`$. By (10) it follows that

```math
\left|\log M-\log(A_{ji} F_i^+/F_j^+)\right|\le e^{.6h}. \tag{14}
```

At fixed $`x,y,z_i`$ we have $`u_i`$ fixed and hence at most $`(1+\omega(u_i))^{\lceil k\rceil}=\exp(o(h))`$ possibilities for $`A_{ji}`$ by (2). Consequently the possible $`\log M`$ lie in $`\exp(o(h))`$ intervals of length $`2e^{.6h}`$ prescribed by $`x,y,z_i,J_i,h`$ alone.

Let $`\mathcal M_h`$ consist of all positive integers having at most $`k`$ prime factors counted with multiplicities, all with log-log in $`[h/2,h]`$, one with log-log above $`h-1`$. We have

```math
\sum_{M\in\mathcal M_h}\frac1M\le\exp(o(h)),\qquad
\sum_{\substack{M\in\mathcal M_h\\\log M\in I}}\frac1M
  \le\exp(-.4h+o(h)) \tag{15}
```

for a union $`I`$ of intervals as above. For the first bound the prime reciprocal sum is $`O(h)`$, and ordered choices cost at most $`(1+O(h))^{\lceil k\rceil}`$. For the second, factor off one prime of logarithm exceeding $`e^{h-1}`$. After fixing all the other factors, its logarithm belongs to a translate of $`I`$. The reciprocal sum on each unit interval of logarithms in this range is $`O(e^{-h})`$ by the prime number theorem. This proves (15).

## 2. Paying the reciprocal cost

By the marginal bound in (9) we need only bound the measure of inputs $`i`$ allowing some $`M\in\mathcal M_h`$ as above. We use (13) and the union of intervals deduced from (14), dropping the second input entirely. We show that the $`\nu_s`$-cost is $`O(\exp(-c h))`$ at each integer $`h`$.

Bound the event by summing over $`M`$ and $`x,y,z_i`$. At fixed such labels and $`M`$, translate the input time uniformly by $`j/D_M`$ for $`0\le j<D_M`$ integral. By (13), all three errors, differences of centers and $`J_i`$ stay fixed. Require both new numerators at $`x,z_i`$ to be units at every prime $`r\mid M`$. For $`z_i`$ and for any $`x`$ at the same level at $`r`$, at most one class of $`j\bmod r`$ per label is forbidden. For $`x`$ at a higher level the numerator there was a unit already, since the $`z_i`$ hit was divisible at $`r`$ and we excluded two divisible hits. Thus at least half the shifts qualify for large $`h`$, by the number and size of the prime factors of $`M`$.

At a qualifying shifted time $`t''`$, both $`x,z_i`$ still have ranks at most $`K`$ in the increasing lists of multiples of their respective reduced center denominators. Indeed at the input all smaller such multiples gave hits and $`R_s\le K`$. Under the shift each denominator can only increase by divisibility. The numerator gcds are unchanged outside the primes dividing $`M`$ because the shifts of the numerators are multiples of $`x/D_M`$ and $`z_i/D_M`$, respectively. At the other primes they become units. Conversely, at fixed $`t''`$ the proportion of inverse shifts giving $`M\mid n_{z_i}`$ is at most $`1/M`$, since $`z_i/D_M`$ is a unit modulo $`M`$ and $`M\mid D_M`$.

By averaging the translations, we therefore pay at most $`2/M`$ against $`s^{-2}dt''`$ for each choice. At any $`t''`$ choose $`x,z_i`$ first, at cost at most $`K^2`$ times the number of ordered distinct-center pairs. Two bounds pay for $`y`$.

* If $`R_s(t'')\le e^{h/10}`$, choose any of these hits for $`y`$ before summing over $`M`$. The displacement at $`x,y`$ still gives $`J_i`$, so the second bound of (15) applies. The total cost here is $`O(\exp(-.3h+o(h)))`$ by $`\mathcal E_s(1)\ll1`$.
* Otherwise fix $`M`$ before choosing $`y`$. At most $`K`$ choices for $`y`$ admit an inverse shift. Indeed, if one such shift exists, at that one input time every hit at $`t''`$ on a multiple of $`D_M`$ is still a hit. Here $`D_M`$ depends only on $`z_i,M`$, and the input has at most $`K`$ hits. Thus the first bound of (15) and the tail from (4) bound the total by $`O(\exp(-.01h+o(h)))`$.

This proves the required bound. Summing over $`h\ge H_*`$ and including (11) and the [smaller primes](directions.md#3-the-smaller-primes), the paired mass of repeated directions is $`O(H_*^{-c})`$ for some fixed $`c>0`$.

## 3. Conclusion

We may now discard repeated directions along with (7), keeping (8) and (9) with the same $`o(1)`$ convention. Use the [earlier prime comparison](../last-prime/finish.md) with the block $`\mathcal P_{h_0}`$. Its one quantitative requirement on deletions is met since

```math
\log|\mathcal P_{h_0}|\le e^{2h_0}=(\log H_*)^{o(1)}.
```

Thus the number of primes times the total deletion cost tends to zero. The comparison uses only the retained input tests, the density bound and the distinctness of the four output centers, all now in force. It gives the same contradiction between the color lower bound and the upper tail of the number of agreements in this block, proving Theorem 2.
