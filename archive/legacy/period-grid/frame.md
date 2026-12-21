# Projections onto rational frequencies in the shift variable

[Main results and proof index](README.md)

For a positive integer $`H`$ write $`\mathbb E_m`$ for the uniform average on $`0\le m<H`$ and $`\|f\|_2`$ for the corresponding norm. Let $`\mathcal R_B`$ be all reduced fractions modulo one of denominator at most $`B`$ including zero. Write

```math
\mathcal E_B(f)=\sum_{\alpha\in\mathcal R_B}
|\mathbb E_m f(m)e(-m\alpha)|^2,\qquad e(x)=\exp(2\pi i x).
```

## 1. Weighted concentration on a progression

Suppose $`H\le N`$, $`1\le B\le H^{1/20}`$, $`H\ge (\log N)^{10}`$ and $`1\le s\le N^C`$. For each prime dividing $`s`$ specify a compatible tower of single residues modulo its powers, denoted by $`m\equiv c_p\bmod p^j`$. At a given $`m`$ let

```math
L_s(m)=\sum_{p^j\mid s,\ j\ge1}\log p\,
\mathbf1_{m\equiv c_p\bmod p^j}.
```

For $`Y>1`$ and any $`f`$ supported where $`L_s(m)\ge \log Y`$,

```math
\boxed{\displaystyle
  \mathcal E_B(f)\ll_C
  \left(\frac{\log(2B)+\log\log N}{\log Y}
  +\frac{B^2\log N}{H^{1/4}}\right)\|f\|_2^2.} \tag{1}
```

By duality it suffices to bound the restricted second moment of

```math
g(m)=\sum_{\alpha\in\mathcal R_B}z_\alpha e(m\alpha),\qquad
\sum |z_\alpha|^2=1.
```

In general for any subset of its frequencies the unrestricted mean square of the partial sum is at most $`(1+O(B^4/H))`$ times its coefficient energy, by frequency spacing at least $`1/B^2`$, the geometric sum bound and Cauchy–Schwarz.

At most $`O_C(\log N)`$ prime powers have to be considered. The union of single residues for powers above $`H^{1/4}`$ has measure $`O_C((\log N) H^{-1/4})`$, so costs the second error term by $`|g|\ll B`$.

At a power $`a=p^j\le H^{1/4}`$ split into the frequencies with denominator divisible by $`p^{\lceil j/2\rceil}`$ and all others. At this residue the first part has second moment, with the indicator included, bounded by twice its unrestricted coefficient energy. In the second part expand the indicator as an average of $`a`$ characters. For a pair of frequencies $`\alpha,\alpha'`$ at most one character cancels the difference $`\alpha-\alpha'`$ modulo one. The noncancelling terms cost $`O(a B^4/H)`$ in total, by spacing at least $`1/(a B^2)`$. Cancellation requires $`\alpha,\alpha'`$ to agree after multiplication by $`p^{\lfloor (j-1)/2\rfloor}`$. Hence a class of cancelling pairs has at most $`p^{\lfloor(j-1)/2\rfloor}`$ frequencies, and their total contribution including $`1/a`$ is at most $`p^{-\lfloor j/2\rfloor-1}`$ by Cauchy–Schwarz.

Combine the two parts using $`|u+v|^2\le2|u|^2+2|v|^2`$. Summing with weights $`\log p`$ costs

```math
O\left(\log(2B)+\sum_{p\mid s}\frac{\log p}p+
  \frac{B^4\log s}{H^{3/4}}\right).
```

Indeed any first-part frequency of denominator $`b`$ is charged at most $`2\nu_p(b)`$ times at $`p`$. The prime sum is $`O_C(\log\log N)`$ by the dyadic prime bound below $`\log N`$ and $`\log s\ll_C\log N`$ above it. Divide by $`\log Y`$ off the discarded residues to prove (1).

## 2. The exact alignment term

Keep the hypotheses on $`H,B`$ from §1. Suppose a set of $`n\le N`$ distinct speeds has prescribed rational approximations $`r_v`$ as in [the translated pair calculation](../common-periods/returns.md). All speeds are at most $`N^{C_0}`$ and the approximations, when present, satisfy $`q_v=\operatorname{den}(v r_v)\le N^{1/20}`$. Let $`\vartheta`$ be the angle being used. At each hit at $`t+m\vartheta`$ use the real center $`n/v`$ of the interval. Keep only the least speed at each center, or any assignment with at most one retained hit there and marks in $`[0,1]`$. Assign each retained hit with an approximation to the bin

```math
(r,z)=(r_v,n/v-m r_v).
```

The squared projection energy of each bin, summed over bins, is precisely the same-bin contribution to that of the sum. This uses real lifts. A pair in the same bin satisfies the exact alignment identity of the translated pair calculation.

Fix $`t`$ and a bin with $`r=r_0/s`$ in lowest terms, $`s>0`$. Write $`f(m)`$ for its marks, zero when absent. There is at most one hit in the bin at any $`m`$ by the assignment at actual centers. At each hit

```math
s z + m r_0=n s/v,\qquad
s/v=q_v/a_v,\quad a_v=v/\gcd(s,v).
```

Hence the reduced denominator of $`s z`$ is prime to $`q_v`$, and $`m r_0\equiv -s z\bmod q_v`$. For every prime shared with a $`q_v`$ this defines one tower of residues, since $`r_0`$ is a unit there. Choose arbitrary towers at unused primes. As $`s\le v q_v`$, (1) applies to the portion $`q_v>Y`$.

Suppose also that $`H=\lfloor H^*\rfloor`$ and every speed is far:

```math
|v\vartheta-a/q|>Y/(NH^*)\quad(1\le q\le Y).
```

If $`q_v\le Y`$ in the bin then $`|t+m(\vartheta-r)-z|\le1/(Nv)`$ at a hit, and $`v|\vartheta-r|>Y/(NH^*)`$. Thus all such $`m`$ lie within $`H^*/Y`$ of the same real number, so this part contributes at most $`O(B^2(1/Y+1/H))`$ times its own mean square, by Cauchy–Schwarz. Combining both parts and integrating in $`t`$ gives

```math
\int\sum_{r,z}\mathcal E_B(f_{r,z})\,dt
  \ll_{C_0}\frac{2n}{N}
  \left(\frac{\log(2B)+\log\log N}{\log Y}
  +\frac{B^2\log N}{H^{1/4}}+\frac{B^2}{Y}\right). \tag{2}
```

Indeed the sum of squared marks integrated at each $`m`$ is bounded by the total mass $`2n/N`$ of the $`n`$ speeds. No equality of their sizes is assumed. In particular (2) is $`o(1)`$ whenever $`Y\le H^{1/2}`$, $`\log Y/\log\log N\to\infty`$ and $`\log B=o(\log Y)`$.
