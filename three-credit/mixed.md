# Mixed estimates on lists of reduced ratios

[Main results and proof index](README.md)

## 1. Statement

We extend [Mixed moments in three separated directions](../three-directions/triple.md). Retain all assumptions of its §1 except the polynomial bounds on the speeds, the denominators $`s_i`$ and the reference maxima $`B_i`$. Instead require

```math
v=S a_v/e_v,\qquad a_v,e_v,S\in\mathbb N,\quad
a_v\le N^C,\quad e_v\le J,\quad \log S\ll J,\qquad
2\le J\le\exp((\log\log N)^4), \tag{1}
```

with $`S`$ common, $`C`$ fixed and each $`B_i\ge1`$. The separation conditions are unchanged. In particular the orders $`q=\operatorname{den}(vr_i)`$ on the $`i`$-th list are $`\le Q=R^{o(1)}`$, where $`R=N^\eta`$ and $`\eta\downarrow0`$ so slowly that $`\log N`$, $`J`$ and all divisor counts on any fixed polynomial range are $`R^{o(1)}`$. We may and do assume $`\eta\ge1/\log\log N`$, taking the bound only for sufficiently large $`N`$.

**Lemma.** The conclusions of that chapter, including the shared-center estimate (9) there, hold under (1). They hold also for just two groups and the exterior count, using only estimates involving these groups.

We give the changes to the proof, including the truncations needed when the full speeds can have very many divisors. All tests below use the original election within each indicated list.

## 2. Shared centers

In [the shared-center calculation](../three-directions/triple.md#2-cost-of-shared-centers), for fixed $`w`$ sum only over those divisors $`d`$ of $`w`$ that actually occur as $`\gcd(v,w)`$. There are $`R^{o(1)}`$ possibilities, since $`w/d\mid a_w e_v`$. The number of possible orders $`q\mid s_j`$ in that argument is at most $`Q`$. When $`w>RB_j`$ this yields

```math
\sum_{v\in W_j}\gcd(v,w)\le QB_j R^{o(1)}.
```

Otherwise $`s_j/\gcd(s_j,w)>R`$, and summing over those $`q,d`$ gives

```math
\sum_{v\in W_j,\ v\le Y}\gcd(v,w)
  \le \sum_{q,d}\frac{Yd}{\operatorname{lcm}(d,s_j/q)}
  \le Y R^{-1+o(1)}.
```

Since $`\log(2\max v)\ll J+\log N=R^{o(1)}`$, summing over dyadic ranges proves

```math
\sum_{v\in W_j}\frac{\gcd(v,w)}{\max(v,w)}
  \le R^{-1+o(1)}\quad(w\text{ in another list}). \tag{2}
```

The distinct-center estimate of the same calculation uses only grid spacing and gives the same factorial moment bounds as before.

## 3. Small divisors and positive errors

Write $`\tau`$ for the divisor function. For $`v`$ as in (1), $`A>0`$ fixed and $`\sigma=1/(4\log(3J+3\log N))`$ we have

```math
\sum_{d\mid v}\frac{\tau(d)^A}{d^{1-\sigma}}
  \ll_{A,C}(\log(3J+3\log N))^{O_A(1)}. \tag{3}
```

Indeed the Euler product is at most $`\exp(O_A(\sum_{p\mid v}p^{-1+\sigma}))`$. Up to $`3J+3\log N`$ use $`p^\sigma\ll1`$ and Mertens' estimate. Above this threshold use that the number of prime divisors is $`O_C(J+\log N)`$. Put $`a=1/1000`$, $`T=R^a`$. The sum of $`\tau(d)^A/d`$ over divisors exceeding $`\sqrt T`$ is $`o(1)`$ uniformly, by multiplying (3) by $`T^{-\sigma/2}`$. This follows since $`\log T\ge a\log N/\log\log N`$ and $`\log(3J+3\log N)=O((\log\log N)^4)`$.

For the mask $`r_v(n)`$ at $`n/v`$ take its Möbius expansion and truncation

```math
r_v(n)=\sum_{d\mid(v,n)}\lambda_{v,d},\qquad
|\lambda_{v,d}|\le\tau(d),\qquad
L_v(n)=\sum_{\substack{d\mid(v,n)\\d\le T}}\lambda_{v,d}.
```

We use a pointwise majorant for $`|r_v-L_v|`$ that can itself be tested. Define

```math
\begin{aligned}
  U_v(n)&=1+\sum_{\substack{d\mid(v,n)\\d\le T}}\tau(d),\\
  D_v(n)&=U_v(n)\sum_{\substack{f\mid(v,n)\\ \sqrt T<f\le T}}1,\qquad
    E_v(n)=U_v(n)\sum_{\substack{p\mid(v,n),\ p\ {\mathrm{prime}}\\p>\sqrt T}}1.
\end{aligned}
```

Then $`|L_v|,r_v\le U_v`$ and $`|r_v-L_v|\le D_v+E_v`$. In fact when $`(v,n)>T`$, either a prime factor exceeds $`\sqrt T`$ or multiplying the prime factors one at a time until first exceeding $`\sqrt T`$ gives a divisor in $`(\sqrt T,T]`$.

The weights $`L_v,D_v`$ are sums of divisibility indicators with moduli $`d\mid v`$, $`d\le T^2`$, and coefficients of absolute value at most $`2\tau(d)^3`$. For $`D_v`$ use the lcm of each pair. In particular, at a uniform numerator modulo $`v`$,

```math
\mathbb E D_v=o(1),\qquad
\mathbb E E_v\ll T^{-1/2}R^{o(1)},\qquad
\mathbb E L_v=\mathbb E r_v+o(1). \tag{4}
```

For $`D_v`$ use (3) on moduli $`>\sqrt T`$. For the second bound, the mean of $`U_v\mathbf1_{p\mid n}`$ is at most $`O(p^{-1})\sum_{d\mid v}\tau(d)/d`$, by writing separately $`p\mid d`$ as $`d=pe`$ with $`\tau(pe)\le2\tau(e)`$. Sum over $`O_C(J+\log N)`$ primes.

We use [the positive upper and lower smoothings](../three-directions/triple.md#3-smoothings-and-subgrids) at parameter $`T`$, with the number of convolving factors $`J_0=\lceil10^5(C+1)/\eta\rceil`$. Thus the mass per center is $`2(1\pm1/T)/(Nv)`$ and the support is within twice the original radius. A count with weights $`E_v`$ costs $`O(T^{-1/2}R^{o(1)})`$ in the integral, even when multiplied by a second count from another list with weights $`U_w`$. Indeed at different centers expand both weights into nonnegative sums on subgrids. The grid estimate gives at most $`16(\mathbb E E_v)(\mathbb E U_w)/N^2`$ for each pair of speeds, with $`\mathbb E U_w\le R^{o(1)}`$ by (3). At equal centers use $`E_v,U_w\le T R^{o(1)}`$ pointwise and (2), giving $`O(T^2R^{-1+o(1)})`$ in total. These bounds also hold for the original intervals.

## 4. Fourier estimates

Use the smoothings with any weights $`L_v,U_v,D_v`$ in place of $`r_v`$. Let a test polynomial $`P_i`$ be supported on frequencies

```math
|n|\le N B_i T,\qquad \operatorname{den}(nr_i)\le T.
```

We allow supremum norm at most $`O(T^{1/10})`$. For distinct $`i,j,k`$ take $`Y`$ to be $`Z`$ or $`C_k`$. With all counts smoothed and using the indicated weights, we claim

```math
\begin{aligned}
  \int P_i Y&=\int P_i\int Y+O(R^{-1/4}),\\
  \int P_i C_j Y&=\int P_i\int C_j\int Y+O(R^{-1/4}),\\
  \int P_i P_j C_k&=\int P_i P_j\int C_k+O(R^{-1/4}).
\end{aligned} \tag{5}
```

The same one-count estimate applies with $`C_j`$ in place of $`Y`$.

Indeed the Fourier frequencies of the $`d`$-subgrid of $`v`$ are $`m=l v/d`$ for $`l\in\mathbb Z`$. Keep $`|l|\le Nd T^3`$. The absolute coefficient is bounded by

```math
\frac{8\tau(d)^3}{Nd}
\min\left(1,\frac{J_0 N d T}{|l|}\right)^{J_0}.
```

As in the cited smoothing estimate the discarded tail is negligible uniformly, even against the other factors. The bound at the cutoff includes $`(J_0 T^{-2})^{J_0}\le N^{-90(C+1)}`$, while the number of choices of $`v,d`$ and the suprema of the counts are $`O(N^2)`$, using $`d\le T^2`$ and disjoint supports at fixed speed. The constant coefficient costs $`R^{o(1)}`$ by (3).

For a nonzero frequency $`m`$ the sum of the absolute coefficient bounds there is $`N^{-1}R^{o(1)}`$ or less. Indeed if the frequency occurs write $`m/S=b/f`$ in lowest terms. Then $`|b|\le N^{C+1}T^5`$ by $`m/S=l a_v/(d e_v)`$. For each $`d,e_v`$, $`l`$ divides $`b d e_v`$, so there are $`R^{o(1)}`$ choices. Each determines the speed, and summing $`1/d`$ costs a logarithm. This argument is independent of the size of $`|m|`$.

All frequencies of the count of group $`j`$ after truncation obey

```math
|m|\le N B_j T^4,\qquad
\operatorname{den}(m r_j)\le T^3.
```

These bounds include the test frequencies of that group. For two distinct groups there are $`O(T^{16})`$ pairs of frequencies with prescribed sum or difference. Indeed, after fixing the two orders the spacing is at least $`\operatorname{lcm}(s_i,s_j)/T^6`$, and the available interval has length at most $`2N\min(B_i,B_j)T^4`$. Use separation and at most $`T^6`$ choices of orders. For the third estimate of (5), once the constant coefficient of $`C_k`$ is removed, the absolute sum is therefore

```math
\ll N^{-1}R^{o(1)} T^{16}\|P_i\|_2\|P_j\|_2
```

by Cauchy over matching triples, fixing each of the two test frequencies in turn.

For the first estimate a nonzero frequency $`l w/d`$ matching the support of $`P_i`$ has $`D_i(w)>R`$ in the notation of the separation conditions. At fixed $`w,d`$, if $`w>RB_i`$, then $`|l|\le Nd T/R`$. Otherwise $`s_i/\gcd(s_i,w)>R`$, and $`s_i\mid q l w`$ for some $`q\le T`$. For each $`q`$, $`l`$ is a multiple of an integer larger than $`R/T`$. Thus $`O(N T^7/R)`$ choices suffice, using $`|l|\le N T^5`$. Summing over at most $`NT^2`$ pairs $`w,d`$ and using the aggregate coefficient bound shows that the squared mass on the matching nonzero modes is $`O(T^9 R^{-1+o(1)})`$. Apply Cauchy with $`P_i`$.

For the second estimate consider first the terms with both count frequencies nonzero. Write $`H(n)`$ for the convolution of those parts of $`C_j`$ and $`Y`$ on the support of $`P_i`$, so

```math
n=m+l w/d,\qquad
\operatorname{den}(m r_j)\le T^3.
```

At fixed $`n,w,d`$, if $`w>R B_j`$, then $`|m|\le NB_jT^4`$ leaves $`O(1+N T^6/R)`$ choices of $`l`$. Otherwise $`s_j/\gcd(s_j,w)>R`$, and $`s_j\mid q(nd-lw)`$ for some $`q\le T^3`$. Each $`q`$ permits at most one residue class of $`l`$ modulo an integer larger than $`R/T^3`$. This leaves $`O(N T^{11}/R)`$ choices in either case. Summing over $`w,d`$ and using the two coefficient bounds gives $`\max_n|H(n)|\ll T^{13}R^{-1+o(1)}`$. Conversely there are $`O(N^2T^7)`$ choices of $`l,w,d`$ and then $`O(T^{16})`$ matching pairs $`n,m`$. It follows that $`\sum_n|H(n)|\ll T^{23}R^{o(1)}`$. Combine the bounds to get $`\|H\|_2^2\ll T^{36}R^{-1+o(1)}`$. Cauchy gives the stated error. Terms with one count frequency zero follow from the first estimate with its stronger error above. This proves (5).

## 5. Passing back to the counts

We apply (5) for $`P_i`$ of bounded $`L^2`$ norm such that $`|P_i|^2`$ also satisfies the support and supremum requirements there. For a single test we allow $`|P_i|^2`$ itself as well. The nonnegative polynomials we use to dominate absolute tests are

```math
1,\qquad |P_i|^2,\qquad |P_j|^2,
```

or their sums. They have bounded integrals, and for the test $`P_i P_j`$ each of these majorants is used only with the single count $`C_k`$.

First (5) holds with error $`o(1)`$ for the smoothed counts with their actual masks. Indeed replacing $`r_v`$ by $`L_v`$ costs at most the positive errors of §3. In products other factors from the counts are bounded by their $`U`$ versions. The $`E`$ errors are still negligible by the direct estimates there and the supremum bounds on the tests. For $`D`$ use (5) against the nonnegative polynomial majorants just listed. Even with a second count of type $`U`$ the main term is negligible, since by (3) the $`D`$ mean saves a factor $`T^{-\sigma/2}`$ against any fixed power of $`\log(3J+3\log N)`$. All constant coefficients for $`L`$ agree with the actual means up to $`o(1)`$ by (4).

To remove smoothing, the differences between the upper and lower products are nonnegative, and their integrals against the same majorants tend to zero by the smoothed formulas, since the actual count means are bounded. This proves [the polynomial test identities (10)](../three-directions/triple.md#4-polynomial-tests) for the indicated polynomials without any height loss.

Finally let $`F_i`$ be any fixed bounded function of the count of group $`i`$. Project onto orders at most $`T^{1/100}`$ and take the Fejér mean at cutoff $`\lfloor NB_iT^{1/100}\rfloor`$. The resulting polynomial $`P_i`$ has bounded $`L^2`$ norm. The order projection costs at most $`\sum_{q\le T^{1/100}}\tau(q)`$ in supremum norm, by writing each exact-order projection by Möbius inversion of subgroup averages. Thus $`P_i`$ and $`|P_i|^2`$ have the required support and supremum bounds. We have $`\|P_i-F_i\|_2=o(1)`$ by [the logarithmic moment and variation estimates](../period-two/spectral.md#1-a-logarithmic-moment). Those arguments use only the shifts of the count under subgroups and its $`O(N\max W_i)`$ endpoints, so work here. In particular $`\log Q=o(\log T)`$, and for the Fejér estimate one can split at $`NB_i T^{1/200}`$.

The [replacement argument](../three-directions/triple.md#5-replacing-the-tests) now applies verbatim. It uses only the test identities just proved, apart from the bounded second moments of the actual counts. This gives all the mixed estimates claimed in §1.
