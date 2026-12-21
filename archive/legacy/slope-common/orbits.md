# Two widely separated divisor classes

[Main results and proof index](README.md)

Use the [local setup](../slope-radial/local.md), writing $`X=M/N`$. We need only $`\|B\|=o(1)`$, $`\|a\|\ll M`$, the no-bounded-relation condition and progression sparsity. We use the original election and work on one linear factor at level one. Write $`b=aB`$, $`b_0=\gcd(b_1,\ldots,b_d)>0`$, $`\gamma_w=(w,b_0)`$ and

```math
r(w,v)=\frac{\gamma_w}{(\gamma_w,\gamma_v)}.
```

We may require $`b_0\ll X`$ after the basic cuts, since (1) there gives $`b_0/\gamma_w\ll L_w\ll U_w`$ and $`U_w\gamma_w=w/N`$.

**Claim.** In the [linear witness reduction](../slope-radial/README.md#2-proof-of-the-comparable-case) we may drop pairs for which $`r(w,v)\ge X^\kappa`$ or $`r(v,w)\ge X^\kappa`$ for any fixed $`\kappa>0`$. This omits a vanishing normalized mass on every event of a nonzero linear lattice point in the prescribed fixed window, with no translation and with both errors in any fixed bounded interval after narrowing. Subsequent subdivisions of the pairs may be arbitrary.

Take a fixed narrowing prime $`q`$ and fixed $`K>0`$. Use radius $`K/(qN)`$ in phase. Let $`J(t)`$ indicate that a nonzero linear point lies in the fixed compact window after multiplication of the last real coordinate by $`q`$. All constants in estimates at fixed $`q`$ may depend on $`q,K`$. Write $`I_v`$ for the indicator of a winning hit with this radius. It suffices to handle $`r(w,v)\ge X^\kappa`$ by symmetry.

## 1. A projected variance

For any positive integer $`s`$ let $`P_s`$ denote the orthogonal projection averaging over shifts by $`j/s`$. Let $`V`$ be any sublist on which $`s/(s,v)=r`$ has a common value, and write $`F=\sum_{v\in V} I_v`$. For $`1\ll r\ll X`$ we have

```math
\|P_s F-\mathbb E F\|_2^2\ll_q r^{-1/200}. \tag{1}
```

First, in the [projected center description](../period-two/cyclic.md#1-a-projected-center), write $`v/s=a_v/r`$, with $`(a_v,r)=1`$. At a projected center $`z`$, a contributing speed has $`a_v z`$ integral, so the denominator of $`z`$ is prime to $`r`$. Its required congruence on $`y\bmod s`$ reads $`y\equiv-z\bmod r`$ independently of the contributing speed. At each such $`y`$ the profile is at most one by the original election. Thus in $`\|P_s F\|_2^2`$ the same-center contribution is at most $`\mathbb EF/r`$.

For the remaining contribution use $`\|P_s F\|_2^2=\int F P_s F`$ and [the projected product calculation](../period-two/cyclic.md#2-unshifted-products-with-a-projected-label). Here are the quantitative details. Put $`h=\max(v,w)/(v,w)`$ for $`v,w\in V`$. In the notation of that calculation $`Q=r`$, since the two reduced labels $`v/(v,w),w/(v,w)`$ are both prime to $`r`$. Also $`R'=hr/N`$ there, up to the fixed radius factor $`K/q`$.

Pairs with $`h<N/\sqrt r`$ cost $`O_q(r^{-2/5})`$ in the main term and distinct-center term by [the weighted gcd graph bound](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure) and the uniform per-pair bound $`O_q(N^{-2})`$. In particular we use only the single comparable range, where (3) of that bound with $`y=0`$ and $`T_0=N^2/r`$ gives the count, splitting into boundedly many dyadic ranges if necessary.

For the others group $`R<hr/N\le2R`$ dyadically, so $`R\gg\sqrt r`$. Use [the estimate (P3)](../period-grid/power.md#1-reduced-prime-factors) with threshold $`R^{1/2000}`$, doubling the auxiliary power there. Each group has $`h\le2RN`$, so except on $`O(N^2R^{-5})`$ pairs the arithmetic weight of the original reduced product is at most $`R^{1/2000}`$. The projected reduced product adds a factor $`r`$, which has weight $`r^{o(1)}=R^{o(1)}`$. Thus the projected calculation cited above gives absolute error $`O_q(N^{-2}R^{-1/50})`$ off these exceptions. Indeed the variation and progression estimates there are unchanged up to fixed constants at radius $`K/(qN)`$, and the large-height part requires no bound on label size. Summing geometrically from $`R\gg\sqrt r`$ proves (1).

## 2. The other list

For each $`s\mid b_0`$ let $`H_s(t)`$ count the winning hits with $`\gamma_w=s`$, restricted to numerators $`n`$ with $`(n,s)\le X^{o(1)}`$, using a specified cutoff tending to infinity sufficiently slowly in the exponent. This restriction can omit a vanishing normalized mass. For a uniform numerator modulo $`w`$ the expected logarithm of $`(n,s)`$ is at most

```math
\sum_{p\mid s}\frac{\log p}{p-1}
  =o(\log X)
```

uniformly in $`s\ll X`$, by splitting at $`\log X`$ and using the elementary prime sum below that point. Apply Markov and the [marked pair estimate](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) after sparse deletion as in the local cuts. This is just one aggregate omission at each fixed $`q`$.

On the shifts by multiples of $`1/s`$, let $`\widehat H_s(t,\chi)`$ denote the Fourier coefficients with normalized counting measure. For $`\chi`$ of order $`l`$,

```math
|\widehat H_s(t,\chi)|\le l^{-1}X^{o(1)}P_s H_s(t).
\tag{2}
```

Indeed for each speed present, its numerator changes by $`(w/s)j`$, $`j\bmod s`$, with the error fixed. Outside primes of $`s`$ all gcd valuations stay fixed. Prescribe the exact valuations of $`(n,w)`$ at those primes. For $`p^e\parallel s`$, each nonempty prescription at valuation $`h`$ has the form of one cylinder in $`j`$ of depth at most $`\min(e,h)`$, possibly with a single next-digit subcylinder removed. This follows by solving the divisibility by $`p^h`$ first, then excluding divisibility by $`p^{h+1}`$ if $`h<\nu_p(w)`$. The coefficient at local order $`p^i`$ has magnitude at most $`2p^{\min(e,h)-i}`$ times the mean, by summing the cylinder and the excluded subcylinder separately. Multiply over primes, using $`2^{\omega(s)}=X^{o(1)}`$ and the bound on $`(n,s)`$, then sum the nonnegative prescriptions and hits. This proves (2).

For $`r\mid s`$ with $`r\ge X^\kappa`$ take $`F=F_{s,r}`$ from §1 on the full list with this order. Both $`\|F\|_2`$ and $`\|H_s\|_2`$ are $`O_q(1)`$ by the pair bound and the election at each center. The total squared norm of the $`H_s`$ coefficients of orders $`l>X^{\kappa/2}`$ is at most $`O_q(X^{-\kappa/2+o(1)})`$ by (2), since each order has at most $`l`$ characters and $`\tau(s)=X^{o(1)}`$.

For each order $`l\mid s`$ with $`l\le X^{\kappa/2}`$ the corresponding part of $`F-\mathbb E F`$ is bounded in squared norm by

```math
\|P_{s/l} F-\mathbb E F\|_2^2\ll_q X^{-\kappa/400}
```

by (1), since at $`s/l`$ all projected labels have order $`r/(r,l)\ge X^{\kappa/2}`$. The bound includes the order one part. The witness $`J`$ is unchanged under all these shifts since $`s\mid b_0`$. Average $`\mathbb E[J H_s(F-\mathbb E F)]`$ over the shifts, split the Fourier coefficients at $`X^{\kappa/2}`$ and apply Cauchy–Schwarz to each part. The result is $`O_q(X^{-\kappa/800+o(1)})`$.

Summing over the $`X^{o(1)}`$ choices of $`s,r`$ is harmless. For fixed $`s`$ the lists indexed by $`r`$ are disjoint, so their means sum to at most $`2K/q`$. Thus

```math
q^2\sum_{s,r}\mathbb E[J H_s F_{s,r}]
  \le 2K q\,\mathbb E\left[J\sum_{w\in W_N} I_w\right]
  +o_q(1)\ll_K 1/q+o_q(1).
```

The last estimate follows from the [conditional first moment](../progressions/external.md) and Siegel's formula, using a closed rectangular enlargement of the fixed compact box with null boundary in the point incidence law. Its ordinary probability of any nonzero point is $`O(1/q)`$ in the limit. This proves the claim on taking $`N`$ to infinity first and then the prime averages.
