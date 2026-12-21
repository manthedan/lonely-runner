# The logarithm of the defect

[Main results and proof index](README.md)

Use the [incidence law](setup.md#2-conditioning-on-an-incidence) and [the short list](scores.md#4-the-flux-across-a-fixed-level). We show these conclusions are incompatible. The interval width in the argument is chosen so that a count of typical prime factors suffices.

## 1. Two labels

Draw $`x`$ from $`\nu`$ conditioned on $`E`$ and draw two labels $`v,w`$ independently from $`\omega_x`$. Write $`n_v=x/c_v`$, $`n_w=x/c_w`$. With probability $`1-o(1)`$,

```math
\log(b_v/b_w)
  =\sum_{p\in\mathcal P}
(1_{p\mid n_v}-1_{p\mid n_w})\log p
  + O(e^{-3l/4}\log N). \tag{9}
```

Indeed $`c_v b_v`$ and $`c_w b_w`$ differ by a factor at most two. At any prime the valuation of $`c_w/c_v`$ equals the difference of the two spare valuations. For each draw the squared-prime exceptions on $`\mathcal P`$ have probability $`o(1)`$ by [domination (2)](setup.md#2-conditioning-on-an-incidence) and the Haar law of $`n`$ under the original incidence measure. The primes below $`N^{e^{-l}}`$ contribute on average $`O(e^{-l}\log N)`$ to each spare logarithm by $`\sum_{p\le Z}\log p/(p-1)=O(\log Z)`$ and thus satisfy the stated error with high probability. Finally $`c_w/(c_w,c_v)`$ divides $`n_v`$. For a fixed $`v`$, the chance that any of the at most $`N`$ such integers greater than $`N^3`$ divides a uniform $`n_v`$ is at most $`N^{-2}`$. Use (2) again. The reverse direction is identical. These bounds prove (9).

We have

```math
e^{-l/100}\log N\le\log B\le\log b_v\le2\log N
```

with probability $`1-o(1)`$, the last bound because $`\omega_x(b_v>N^2)\le N^{-1}/g`$. Fix $`x,w`$. Equation (9) and the list for $`v`$ place $`\log b_v`$ in at most $`e^{\alpha l}`$ intervals of radius $`W=e^{-l/2}\log N`$, except with probability $`o(1)`$ averaged over $`x,w`$. Meanwhile $`\omega_x`$ gives any one of these intervals mass at most

```math
\frac1g\sup_{e^{-l/100}\log N\le u\le 2\log N}
\Pr_k\big(\exists d\mid k:\ |\log d-u|\le 2W\big), \tag{10}
```

when counting only labels in the indicated logarithmic range. Indeed intersect the interval with the range, enlarge around any point of intersection, and recall that the chosen $`b_v`$ divides $`k`$.

## 2. Divisor windows

We bound (10) by $`O_g(e^{-c l})`$ for some absolute $`c>0`$. First the total logarithm of the prime powers of $`k`$ at primes at most $`e^W`$ has exponential moment at scale $`1/W`$ bounded by an absolute constant. The logarithm of this moment is

```math
\sum_{p\le e^W}\log\frac{1-1/p}{1-p^{-1+1/W}}
  \ll \sum_{p\le e^W}\frac{\log p}{pW}\ll1.
```

Thus we can discard total contribution greater than $`l^2W`$ at cost $`O(e^{-l^2})`$. The primes in $`(e^W,N^3]`$ occur independently with probabilities $`1/p`$, with sum of probabilities $`l/2+O(1)`$. Discard repetitions at cost $`O(e^{-W})`$ and counts greater than $`.6 l`$ at cost $`O(e^{-c l})`$ by the Bernoulli exponential moment. Larger primes cannot occur in the window.

Conditional on having exactly $`r\le .6 l`$ of these primes and no repeated factor in that range, their list in random order has law of $`r`$ independent draws weighted by $`1/p`$, conditioned on distinctness. This follows directly from the geometric valuations. Distinctness costs a bounded factor since $`r^2 e^{-W}=o(1)`$. A successful subset of these draws must have one log at least $`e^{-l/100}\log N/(2l)`$ for large $`l`$. Freeze all other draws. For the designated draw the allowable log interval has length at most $`(4+l^2)W`$. Its reciprocal-prime mass above the specified threshold is

```math
O\!\left(\frac{(5+l^2) W}{e^{-l/100}\log N/(2l)}\right)
  =O(l^3 e^{-.49l}).
```

Indeed a log interval of length one starting at $`s\ge1`$ has reciprocal-prime mass $`O(1/s)`$ by the elementary prime counting bound. A union bound over $`r2^r`$ choices works since $`.6\log2<.49`$. This proves the estimate, decreasing $`c`$ if necessary.

Now choose $`0<\alpha<c`$. Even after summing (10) over the list, the resulting upper bound tends to zero. This contradicts the probability tending to one in §1, proving [the theorem](README.md#1-the-flat-projection-theorem).
