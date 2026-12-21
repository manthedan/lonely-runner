# When deleting nonmultiples changes the winning intervals

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For a list of positive integer speeds, keep just the longest interval at each center. Deleting every speed outside a given divisibility class can expose many previously hidden intervals of the survivors. We give a threshold for this effect, using [flat projection](../flat-projection/README.md) and a two-family variant of its [replacement construction](../flat-projection/examples.md).

## 1. The threshold

Take $`N\to\infty`$, a set $`V`$ of at most $`N`$ distinct positive integers, and an integer $`Q\ge1`$. A hit by $`v`$ at uniform time $`t`$ modulo one means $`\|vt\|\le1/N`$. At each center $`m/v`$ modulo one choose the smallest label giving this center, so its interval contains every other interval there. For $`v\in U\subseteq V`$ let $`\omega_v(U)`$ be the fraction of its centers chosen when using the labels of $`U`$. Write

```math
V_0=\{v\in V:Q\mid v\},\qquad V_1=V\setminus V_0,\qquad
q_v=Q/\gcd(Q,v).
```

Our quantity is the total interval length gained in the election on $`V_0`$,

```math
\Delta(V,Q)=\frac2N\sum_{v\in V_0}
\big(\omega_v(V_0)-\omega_v(V)\big).
```

This is a sum of lengths, without merging overlaps between different centers. It bounds the increase in covered measure from re-electing on $`V_0`$ instead of keeping just its original winners.

**Theorem.**

1. If $`q_v\ge\exp((\log N)^{1-o(1)})`$ uniformly on $`V_1`$ then $`\Delta(V,Q)=o(1)`$. One may also allow exceptions to this lower bound on $`o(N)`$ labels, and on labels whose defects $`q_v`$ have a prime factor in a set of reciprocal sum $`o(1)`$.
2. For each fixed $`\alpha<1`$ there are examples with $`\Delta(V,Q)\gg_\alpha1`$, even with the following properties.
   * Each $`q_v`$ on $`V_1`$ is a prime at least $`\exp((\log N)^\alpha)`$. The integer $`Q`$ is squarefree, its least prime tends to infinity, and each prime dividing $`Q`$ fails to divide only $`o(N)`$ speeds, uniformly in the prime.
   * All speeds lie within a factor five of each other. For every fixed $`J`$ only $`o(N^2)`$ pairs have reduced ratio height $`\max(v,w)/\gcd(v,w)\le JN`$. In particular every grid $`g[1,JN]`$ with integral $`g\ge1`$ contains $`o(N)`$ speeds.
   * Both parts have size $`\gg_\alpha N`$. Re-electing among $`V_0`$ increases its covered measure by $`\gg_\alpha1`$ compared with retaining its original winners.

The examples have no almost-covering hypothesis. They show an obstruction to deducing preservation of the original winners purely from small individual prime exceptions or large defects below the stated threshold.

## 2. The upper bound by narrowing the intervals

For $`0<\epsilon<1`$ let $`X_i`$ count hits in $`V_i`$ at radius $`\epsilon/N`$, merging at each center using the election **within** $`V_i`$. Then $`\mathbb E X_i\le2\epsilon`$. We have

```math
\mathbb E X_0^2\le2\epsilon+4\epsilon^2.
```

Indeed for each ordered pair of distinct labels the probability of simultaneous hits at distinct centers is at most $`4\epsilon^2/N^2`$. To see this, for labels $`v,w`$ set $`g=(v,w)`$ and let $`F(x)`$ be the intersection length of two real intervals of radii $`\epsilon/(Nv),\epsilon/(Nw)`$ with center separation $`x`$. There are $`g`$ classes of integer numerators modulo adding $`(v,w)`$ for each difference $`mw-nv=gk`$. Unfolding over one period bounds the probability by

```math
g\sum_{k\ne0}F(gk/(vw))\le vw\int_{\mathbb R}F(x)\,dx
  =4\epsilon^2/N^2.
```

The inequality uses the monotonicity of $`F`$ on the positive half-line.

Translation by $`1/Q`$ permutes all centers and their labels within $`V_0`$. Thus $`X_0`$ depends only on $`Qt\bmod1`$. With the defect bound on all of $`V_1`$, [flat projection, Theorem in §1](../flat-projection/README.md#1-the-flat-projection-theorem) gives

```math
\mathbb E[X_0 X_1]=\mathbb E X_0\,\mathbb E X_1+o(1)
  \le4\epsilon^2+o(1)
```

by Cauchy. The weights in $`X_1`$ depend only on the label and the gcd of the numerator with that label, and total at most one at each center, as required there.

Each center newly won by a label of $`V_0`$ has a smaller label of $`V_1`$ at the same center. Its entire narrowed interval therefore contributes to the product. Hence

```math
\epsilon\Delta(V,Q)\le\mathbb E[X_0X_1].
```

Taking first the upper limit and then $`\epsilon\downarrow0`$ proves the assertion.

For the extensions, deleting $`o(N)`$ exceptional competitors from $`V_1`$ changes the lost length by at most $`o(1)`$, by summing their original interval lengths before merging. If $`w\in V_1`$ meets a center $`m/v`$ with $`v=Qa`$ and $`w/Q=b/q_w`$ reduced, then $`mb/(a q_w)`$ is an integer, forcing $`q_w\mid m`$. For primes $`p`$ drawn from a set of reciprocal sum $`o(1)`$ the affected fraction of the $`v`$ numerators is at most $`\sum_{p\mid Q}1/p`$ with the sum restricted to that set. Their lost length is therefore $`o(1)`$ as well.

## 3. Three families of prime bands

Fix $`m\ge1`$ such that $`\alpha<m/(m+1)`$. Constants in the construction may depend on $`m`$. For an integer $`h\to\infty`$ put

```math
s=2m+6,\qquad L=2^{sh},\qquad \nu=1/(10m),\qquad
K=\lfloor c_m h^{1/m}\rfloor
```

with a sufficiently small $`0<c_m<1/4`$. A band starting at $`x`$ contains the primes in $`[x,(1+\nu)x)`$. Use the bands

```math
\begin{array}{c|c|c}
  \text{band}&\text{starting point}&\text{indices}\\ \hline
  \mathcal P_i&L^{10} 2^{si}&0\le i<h\\
  \mathcal R_j&L^2 2^{sj}&0\le j<h\\
  \mathcal Q_k&2 L^{8m} 2^{sk}& -m(h-1)\le k\le m(h-1).
\end{array}
```

All bands are disjoint. In fact the last family lies between powers $`7m`$ and $`9m`$ of $`L`$ up to a constant, below the first family for $`m=1`$ and above it for $`m\ge2`$. The prime number theorem gives reciprocal sum $`\asymp1/h`$ in each band, uniformly in its indices. Write $`M`$ for the product of all primes in the first two families and $`Q`$ for the product from the last family.

Use two types of divisors of $`MQ`$. Choose at most one prime from each band.

* Type 0 has $`K`$ primes of family $`\mathcal P`$ and $`K-m`$ of family $`\mathcal R`$.
* Type 1 has $`K-m`$ primes of family $`\mathcal P`$, $`K`$ of family $`\mathcal R`$ and one of family $`\mathcal Q`$.

Let $`S_i`$ be the total reciprocal sum of type $`i`$. Write $`e_a`$ for the elementary symmetric sum of order $`a`$ in the band masses of a single family $`\mathcal P`$ or $`\mathcal R`$. For $`1\le a\le K`$,

```math
a e_a\asymp e_{a-1}.
```

Indeed each choice of $`a-1`$ bands has remaining mass bounded above and below. Consequently $`S_1\asymp S_0`$, since passing between the types changes these two factors by orders $`K^m`$ and $`K^{-m}`$, and the total mass of the last family is of constant order. We also have

```math
\exp(-O(K\log h))\le S_0=o(1), \tag{1}
```

by taking any one choice of bands for the lower bound and using $`e_a\le C^a/a!`$ for the upper bound.

A type 0 divisor is called good if among its $`K`$ indices from $`\mathcal P`$ there are at least $`c'_m h`$ different sums of $`m`$ distinct indices, for some $`c'_m>0`$. At least half its type's reciprocal mass is good, with a suitable $`c'_m`$. To see this choose type 0 with probability proportional to the reciprocal divisor. For any $`r\le2m`$ specified first-family indices, the probability of including them all is

```math
\ll h^{-r} e_{K-r}/e_K\ll(K/h)^r.
```

Count ordered pairs of $`m`$-subsets of the chosen indices having equal sum. There are $`O(K^m)`$ identical pairs. For different pairs with union size $`r`$, the number in all $`h`$ indices is $`O(h^{r-1})`$ since one index is determined by the others. The expected total is therefore $`O(K^m+\sum_{m<r\le2m}K^r/h)=O(h)`$. Markov's inequality and Cauchy applied to the $`\binom Km\asymp h`$ sums prove the claim.

## 4. Selecting comparable speeds

For each dyadic $`D`$ let $`W_D`$ be the reciprocal mass of good type 0 divisors in $`[D,2D)`$, and let $`Z_D`$ be that of all type 1 divisors in $`[D,5D)`$. There is a $`D`$ with

```math
W_D\gg S_0/(hK),\qquad Z_D\ll W_D. \tag{2}
```

Indeed $`\sum_D W_D\ge S_0/2`$ and $`\sum_D Z_D\le3 S_1`$. Discard bins with $`Z_D>C W_D`$ for a large enough constant, then choose one of maximal remaining $`W_D`$ among the $`O(hK)`$ possible bins. Use the divisors $`c`$ counted by these two masses at the selected $`D`$ and take the speeds

```math
v_c=MQ/c.
```

Their type equals their part in $`V_0,V_1`$, because $`q_{v_c}=1`$ at type 0 and is exactly the chosen prime of $`\mathcal Q`$ at type 1. If $`n_i`$ is the number in part $`i`$, then $`n_0\asymp D W_D`$ and $`n_1\ll n_0`$. Set $`N=A(n_0+n_1)`$ with $`A`$ a sufficiently large fixed integer. By (1) and (2),

```math
\log N\asymp\log D\asymp hK,\qquad D/N\longrightarrow\infty.
```

Thus $`\log q_v\asymp h\asymp(\log N)^{m/(m+1)}`$ throughout $`V_1`$.

For any given prime $`p`$ the reciprocal mass of all divisors of either type containing $`p`$ is $`O(S_0 K/p)`$, by the same ratio estimate for symmetric sums, or directly for the last family. Hence the proportion of selected divisors divisible by $`p`$ is $`O(h K^2/p)`$. This proves the claimed individual exception bound. The proportion of ordered pairs whose divisors have a common prime is at most

```math
O\left(h^2 K^4\sum_{n\ge L^2}n^{-2}\right)=o(1).
```

For the remaining pairs the reduced ratio height equals the larger divisor, at least $`D`$. This proves the pair assertion. A grid $`g[1,JN]`$ has all its pair heights at most $`JN`$, giving the grid conclusion.

## 5. Newly won centers

Fix a selected type 0 divisor $`c`$. Let $`I,J`$ be its sets of indices from $`\mathcal P,\mathcal R`$, respectively. There are $`\gg h^m`$ choices of $`m`$ fresh indices $`F`$ from $`\{0,\ldots,h-1\}\setminus J`$ such that **no** sum of $`t`$ distinct elements of $`F`$ equals a sum of $`t`$ distinct elements of $`J`$ for any $`1\le t\le m`$. Indeed among ordered fresh tuples the excluded number is

```math
\ll_m\sum_{t=1}^m K^t h^{m-1}\ll_m c_m^m h^m.
```

Choose the $`t`$ old elements and the new positions involved, then use the sum constraint to fix one new index. Taking $`c_m`$ sufficiently small makes the bound a small fraction of the available tuples.

For any such $`F`$ take one prime from each corresponding $`\mathcal R`$ band and let $`r`$ be their product. For each different sum $`u`$ of $`m`$ distinct members of $`I`$ fix a witnessing subset and let $`p_*`$ be the product of those $`m`$ primes of $`c`$. Choose

```math
k=u-\sum_{j\in F}j,\qquad q\in\mathcal Q_k.
```

By the band locations

```math
1<2(1+\nu)^{-m}\le\frac{rq}{p_*}
  \le2(1+\nu)^{m+1}<5/2.
```

Thus $`c'=c r q/p_*`$ is a selected divisor of type 1, and $`v_{c'}<v_c`$.

For a uniform numerator $`n`$ modulo $`v_c`$ require that the primes dividing $`n`$ among those of $`v_c`$ are precisely the $`m`$ factors of $`r`$ and the one prime $`q`$. The probability of this configuration is at least $`c''_m/(r q)`$ for a constant $`c''_m>0`$. This follows from independence and the bounded sum of reciprocal primes over all bands. The configurations are disjoint as $`F,r,u,q`$ vary, since $`r`$ determines $`F`$ and the band of $`q`$ then determines $`u`$. For each $`F`$ the reciprocal sum over $`r`$ is $`\gg h^{-m}`$ and the reciprocal sum over $`q`$ from all the permitted sums $`u`$ is $`\gg1`$ by goodness. Summing gives probability at least $`\eta_m>0`$ uniformly in $`c`$.

At that center $`n/v_c`$ the smaller speed $`v_{c'}`$ also has a center, since $`c'\mid nc`$. Within $`V_0`$ there is no other label giving this center. In fact its divisor would have to use all $`K`$ primes of $`\mathcal P`$ from $`c`$ and $`K-m`$ of the $`\mathcal R`$ primes in $`c r`$. Changing $`t\ge1`$ of those from $`c`$ shifts the sum of their band indices by at least one in absolute value, by the choice of $`F`$. The ratio between the larger and smaller resulting products is at least $`2^s/(1+\nu)^m>2`$, impossible within $`[D,2D)`$.

This proves

```math
\Delta(V,Q)\ge 2\eta_m n_0/N\gg_m1.
```

The newly won intervals at these centers are each contained in an interval of a winning label of $`V_1`$, and a fixed center occurs just once among them. Their total length is at most $`2n_1/N`$, giving $`n_1\gg_m N`$. Finally the loss in passing from their summed lengths to the gain in covered measure on re-election is at most $`4n_0^2/N^2`$ by the distinct-center bound of §2, charging overlaps with **all** the other winning intervals of $`V_0`$. Taking $`A>4/\eta_m`$ gives the claimed positive gain and completes the proof.

## 6. Finite checks

Run `python3 -IB check_election.py` in this directory with Python 3.10 or later. The [finite checks](check_election.py) enumerate small examples of the exchange construction, verify the center elections both by divisibility and by reduced denominators, and compare the actual gain in covered measure with the overlap estimate. They use compressed bands with a single prime each, 389 starting divisors, 1,365 fresh choices, 30 excluded choices and 3,857 witnessed centers yielding 225,564 comparisons. They also test the narrowing argument on 234,034 cells from 2,964 scalar instances with two radii each. Of these radius tests, 5,180 give positive gains and 42 exhibit a strict loss from overlap. The prime number theorem and the asymptotic argument above are separate from these finite tests.
