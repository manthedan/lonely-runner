# Residue weights for all moduli prime to 210

**AI-assisted computational preprint for independent review, 16 December 2026.** This paper proves an infinite family of cases of the [finite question](../README.md). It uses [183 integer tables and a rational summation](check.py). The proof is not formalized in Lean.

## 1. Results

**Theorem 1.** Let $`m`$ be any positive integer with $`\gcd(m,210)=1`$. In $`G=\mathbb Z/m`$ choose arbitrary sets $`E_k`$ of size $`k`$ for $`1\le k\le m`$. There exist feasible laws $`w_k`$ at $`E_k`$, invariant under multiplication by every unit, such that

```math
\sum_{k=1}^m w_k(x)=1\qquad(x\in G).
```

Furthermore, for each $`\delta>0`$ there is $`\kappa_\delta>0`$ independent of the modulus, the sets and the index such that the same laws satisfy

```math
w_k\left\{x: 1-\prod_{p\mid (x,m)}(1-1/p)<\delta\right\}
  \ge\kappa_\delta \quad(1\le k\le m).
```

In particular these moduli satisfy both estimates in the finite question. The divisibility requirement of Conjecture F still needs moduli containing arbitrary powers of five and seven along with the other primes.

**Corollary 2.** In [Theorem B of the application](../application.md), one may instead allow unrestricted joint dependence of the limiting density on every $`p`$-adic coordinate for $`p\ge11`$, with the coordinates at five and seven entering through their two divisibility indicators. All the other coordinates and the $`o(N)`$ outliers are allowed as before. Thus under this dependence hypothesis the stability conclusion at height $`7N/3`$ holds, and for $`N-1`$ speeds the conjectured clearance holds eventually.

We use the notation of the [finite question](../README.md). A table independent of the bin that works with either child order and without any pure-bin enlargements suffices. Every table used here will satisfy these stronger conditions. Sections 2 and 3 give the local construction. Sections 4 and 5 turn it into a simultaneous choice for the entire family by comparing expectations of an arbitrary price function. All occurrences of $`p`$ or $`\ell`$ in prime sums refer to primes.

## 2. Counting projections on a prime power

Work in a cyclic group of order $`M=p^j`$, $`j\ge1`$, $`p`$ odd. Use normalized counting measure $`\mu`$. For nonempty sets $`A,B`$ and a proper forbidden set $`F`$, allow pairs $`(a,b)\in A\times B`$ with $`a+b\notin F`$. Let $`D`$ consist of their differences $`b-a`$ and $`U`$ of their doubles $`2a`$. In the application here $`F`$ contains every multiple of $`p`$, so all these pairs are primitive. Put $`x=\mu(A), y=\mu(B), s=\mu(F)`$.

We need the bounds

```math
\begin{aligned}
  \mu(D)&\ge\max(x-s,y-s,\min(1,x+y-s-2/p)),\\
  x+y>1+s &\ \Longrightarrow\ D=\mathbb Z/M,\\
  y>s &\ \Longrightarrow\ U=2A,\\
  \mu(U)&\ge\max(x-s,x+y-s-1/p) \quad (y\le s).
\end{aligned} \tag{1}
```

Fixing one member of a pair gives the first two terms of the maximum for $`D`$, and also $`\mu(U)\ge x-s`$. If $`x+y>1+s`$, each difference has more than $`|F|`$ representations, with distinct sums since doubling is invertible. The third line follows by counting partners. We prove the other inequalities and an additional two-digit test next. For background on the polynomial method for restricted sums see [Pan and Sun](https://arxiv.org/abs/math/0503620).

### Coefficients

For integers $`d\ge |D|`$ and $`f\ge |F|`$ one has

```math
(Y-X)^d(Y+X)^f\in(X^{|A|},Y^{|B|})
  \quad\text{over }\mathbb F_p. \tag{2}
```

For a primitive $`M`$th root $`\zeta`$ use the polynomial with factors $`T-\zeta^u S`$ for $`u\in D`$ and $`ST-\zeta^v`$ for $`v\in F`$, padding either list of factors to its prescribed length. It vanishes on $`(\zeta^a,\zeta^b)`$ for $`a\in A,b\in B`$. Divide by the two monic grid polynomials in $`S`$ and $`T`$. The remainder vanishes identically by interpolation. Reduce $`\zeta\mapsto1`$ in $`\mathbb F_p`$, which is valid since $`\Phi_{p^j}(1)=p`$, and put $`S=1+X,T=1+Y`$. The two grid polynomials become the indicated powers. The lowest homogeneous part gives (2). For unrestricted sums the same proof gives $`(Y+X)^f`$ in the grid ideal when the sumset has at most $`f`$ elements.

Write $`H=M/p`$ and

```math
R=\lfloor(|A|-1)/H\rfloor,\qquad S=\lfloor(|B|-1)/H\rfloor,\qquad
|F|=KH+t,\quad 0\le t<H.
```

We claim $`|D|\ge\min(M,(R+S)H-|F|)`$. If $`x+y>1+s`$ this holds. Otherwise let $`J=R+S-K-1`$, which is at most $`p-1`$ because $`(R+S)H<|A|+|B|\le M+|F|`$. For $`J<0`$ the claim is trivial. If it fails apply (2) with $`d=JH+H-1-t`$ and $`f=|F|`$. The polynomial factors as

```math
(Y^H-X^H)^J(Y^H+X^H)^K (Y-X)^{H-1-t}(Y+X)^t.
```

At least one of the two coefficients of $`(1-z)^J(1+z)^K`$ at indices $`R-1,R`$ is nonzero, with out-of-range coefficients regarded as zero. Indeed the two-variable polynomial in degree $`l=J+K=R+S-1`$ survives modulo $`(X^p,Y^p)`$ because the invertible change of variables preserves this ideal. Thus there is a nonzero coefficient $`c_i`$ for $`\max(0,l-p+1)\le i\le\min(l,p-1)`$. The recurrence

```math
(i+1)c_{i+1}=(K-J)c_i+(i-1-l)c_{i-1}
```

from differentiation propagates any two adjacent zeros throughout this interval. Both indices are in the interval if $`R,S\ge1`$. Otherwise use the constant or leading coefficient. Multiplying the surviving term by the appropriate pure end of the last two factors gives a term at exponents $`(RH-1,SH)`$ or $`(RH,SH-1)`$. Its coefficient cannot cancel since the last factors have total degree $`H-1`$. This contradicts (2) and proves the claim. In particular $`R\ge px-1`$, $`S\ge py-1`$, as required in (1).

For the last bound in (1), if $`A_0=A\setminus(U/2)`$ is nonempty then $`A_0+B\subseteq F`$. The ordinary sumset has size at least $`|A_0|+|B|-H`$ when it is proper. Here is a direct check. Write $`|A_0|=rH+u`$, $`|B|=s'H+v`$, $`1\le u,v\le H`$. If $`r+s'\ge p-1`$ and $`|A_0|+|B|>M`$ the sumset is full, which is impossible. Thus $`r+s'\le p-1`$. Choose $`i=rH+u-1`$ and $`j'=s'H`$. The coefficient of $`X^i Y^{j'}`$ in $`(X+Y)^{i+j'}`$ is nonzero by Frobenius. The ordinary version of (2) gives $`|F|\ge i+j'+1\ge |A_0|+|B|-H`$. This yields the result, also when $`A_0`$ is empty and $`y\le s`$.

### Two digits

Put $`q=p^2`$. When necessary pull every set back under reduction from a higher power, so $`M=qL`$ for some integer $`L`$. All densities of these projections are unchanged since every lifted difference can be obtained by choosing a lift of its first input and adding that difference.

Suppose $`K<q`$ with $`qs\le K`$, and $`0\le d<q`$. If

```math
i+j'=d+K,\quad i<qx,\quad j'<qy,\qquad
[z^i]\,(1-z)^d(1+z)^K\ne0\quad\text{in }\mathbb F_p,
```

then $`\mu(D)\ge d/q`$. If also $`i+1<qx`$ or $`j'+1<qy`$, then $`\mu(D)\ge (d+1)/q`$. In the first case $`|D|\le dL`$ would contradict (2) at degrees $`(iL,j'L)`$ with padding to $`dL,KL`$. In the second, pad the difference factors to $`dL+L-1`$. The extra factor $`(Y-X)^{L-1}`$ supplies the corresponding pure power of degree $`L-1`$ without cancellation. This proves both bounds.

## 3. A law on a single prime power

For prime $`p\ge11`$ take the largest $`P\le p`$ in the list

```math
11,\ 13,\ 17,\ 19,\ 23,\ 29,\ 31,\ 47,\ 67.
```

A row of [weights.txt](weights.txt) is $`P,h,\Delta`$ followed by positive nonincreasing integers $`t_i`$. Put $`n=Ph`$ and $`k_i=h+i\Delta`$, starting at $`i=1`$. Here $`n`$ is a resolution and has no connection to the number of runners. Write $`\mu_0`$ for the uniform probability measure on multiples of $`p`$.

**Local lemma.** At any listed pair $`k=k_i,t=t_i`$, if $`E`$ consists of units with $`n\mu(E^c)<k`$, the following law is feasible.

```math
w=\frac{n\mu+t\mu_0}{n+t}.
```

We detail the proof and exact finite computation. Multiply table entries and weights by $`n+t`$ for the calculation. Use states $`(a,b,f,g)`$ with $`0\le a,b\le n`$ integers and $`f,g\in\{0,1\}`$. Define

```math
\begin{aligned}
  l&=a+b-n+t(f+g-1),\\
  (u,z)&=
  \begin{cases}
    (a,f)& b>k,\\
    ((a-\min(k,k+h+1-b))_+,0)& b\le k,
  \end{cases}\\
  (d,v)&=
  \begin{cases}
    (n,1)& a+b>n+k,\\
    (\max(0,a-k-1,b-k-1,a+b-k-2h-1,D_*),0)& a+b\le n+k.
  \end{cases}
\end{aligned}
```

Here $`D_*=0`$ for $`P\ge31`$. Otherwise $`P=p`$, and we use the two-digit test with $`K=\lceil kq/n\rceil`$ and every eligible coefficient with exponents $`i,j'`$ and degree parameter $`d_0<q`$. Require $`in/q\le a-1`$ and $`j'n/q\le b-1`$. Take the maximum of zero and all $`\lfloor d_0 n/q\rfloor`$ so obtained. Include $`\lfloor (d_0+1)n/q\rfloor`$ as well if either exponent may be increased by one while retaining its size inequality.

[The integer checker](verify.cpp) verifies a table $`P_*`$ symmetric under swapping the two inputs with

```math
\begin{aligned}
  \max(0,l)&\le P_*\le\min(a+tf,b+tg,d+tv),\\
  P_*(i)&\le P_*(j)-l(j)
\end{aligned} \tag{3}
```

for every state $`i`$ and every $`j`$ at most the corner $`(n-u,n-d,1-z,1-v)`$ of $`i`$ coordinatewise or its swap. To find a candidate it takes maximum incoming demands including the current loss $`l`$, starting at zero. For verification it checks each bound in the first line, computes the minimum of the slack $`P_*-l`$ over each lower box by successive minima, and checks the two corner minima for each state. The iteration only generates a candidate. All checks use integer arithmetic. For the two-digit step the array of coefficients starts at $`(1+z)^K`$ and is updated by multiplying by $`1-z`$. Each new bound is recorded at its smallest applicable pair of input integers and extended over all larger input pairs by cumulative maxima.

### Turning an integer table into a potential

For nonempty $`A,B`$ put $`X=n\mu(A),Y=n\mu(B)`$ and $`\alpha=\mu_0(A),\beta=\mu_0(B)`$. Use three independent uniform variables $`R,S,V`$ on $`(0,1)`$ and set

```math
a=\lfloor X+R\rfloor,\quad b=\lfloor Y+1-R\rfloor,\quad
f=\mathbf1_{S<\alpha},\quad g=\mathbf1_{V<\beta}.
```

Use the same definitions for empty sets. Each has the desired mean, and $`a-X,b-Y,a+b-X-Y`$ are all strictly between $`-1`$ and $`1`$ almost surely. Set the potential to $`\mathbb E P_*/(n+t)`$. Its lower bounds follow immediately from (3), since $`\mathbb E l=(n+t)L(A,B)`$. It is zero if either set is empty, so in that case the other requirements hold automatically.

Take $`F=E^c`$. By (1) and $`n/p\le h`$ we have $`d\le n\mu(D)`$ and $`v\le\mu_0(D)`$ almost surely. Indeed $`a+b>n+k`$ forces $`X+Y>n+k`$ and full $`D`$. In the other case $`a+b-k-2h-1\le n`$, and each unrounded input or sum exceeds its rounded value minus one. This also verifies all hypotheses for $`D_*`$ since $`K\ge q\mu(F)`$ and $`K<q`$ for the rows in use. Thus the upper bound in (3) gives the terminal inequality.

For a child avoiding $`U,D`$ in this order use rounding variables $`1-R,1-S,1-V`$ and primes on the child quantities. If $`b>k`$, then $`Y>k`$ and $`U=2A`$. Hence $`X'+X\le n`$, $`\alpha'+\alpha\le1`$ and $`a'+a\le n,f'+f\le1`$ by complementary rounding. Otherwise (1) gives

```math
X'+X\le n+k,\qquad X'+X+Y\le n+k+h
```

when $`\mu(B)\le\mu(F)`$. For $`\mu(B)>\mu(F)`$ they also hold since $`U=2A`$ and $`Y<b+1\le k+1\le k+h`$. Therefore $`a'+a\le n+k`$ and $`a'+a+b\le n+k+h+1`$ by taking floors, since the three offsets sum to $`2-R`$. This gives $`a'\le n-u`$ in every case. Likewise $`b'\le n-d`$ by the integer lower bound for the difference mass, and $`g'\le1-v`$. The inequalities in (3) now apply pointwise. The symmetric law and table handle the opposite order by swapping the two inputs. Taking expectations proves the local lemma.

## 4. Combining primes

Fix a modulus as in Theorem 1, $`m>1`$. Let $`\mathcal P`$ be its distinct prime divisors. For a uniform residue $`e`$ the set $`T(e)`$ of prime divisors in $`\mathcal P`$ has independent membership probabilities $`1/p`$. Write $`\nu_T`$ for uniform sampling of a residue that is a unit at every $`p\in T`$.

We offer the following laws at a nonempty set $`E\subset G`$.

1. For each $`e\in E`$ offer $`\nu_{T(e)}`$. Indeed reflection in $`e`$ and doubling preserve this law, and all pairs $`(x,e-x)`$ on its support are primitive. Use the potential $`\nu_{T(e)}(A\cap(e-B))`$. The matched pairs map injectively to $`(2x,e-2x)`$ or their reverses. These pairs lie outside both child sets and still sum to $`e`$. Their mass is bounded by the mass of pairs outside both child sets, exactly the child potential less its loss. The terminal bound follows from the same map to $`e-2x`$.
2. Fix $`p\in\mathcal P`$ and in the Chinese remainder decomposition fix the entire denominator coordinate $`e'`$ away from $`p`$. Let $`T`$ be the primes there dividing $`e'`$. In this slice of $`E`$ consider just the unit part of the $`p`$-coordinate. If it satisfies a threshold of the local lemma, use the corresponding law on the $`p`$-coordinate and the ordinary uniform law conditioned on avoiding $`T`$ on the rest.

Here is why the second offer works. Fix the first speed coordinate away from $`p`$ at $`x'`$, distributed uniformly subject to avoiding $`T`$. For the second use $`e'-x'`$. Restrict $`A,B`$ to the respective slices, use the local potential on the resulting two subsets of the prime power, and average over $`x'`$. The pairs are primitive away from $`p`$ and have the required sum there. At the successor, the two fixed coordinates become $`2x',e'-2x'`$ or their reverses, so each individually has the same marginal law. The projections of the sliced pairs lie in the corresponding slices of the full projections. The child losses, child potentials and terminal difference masses therefore average to the ones required. This proves feasibility. Both types of offers are invariant under every unit.

Fix any real price function $`f`$ on $`G`$ and let $`A_T=\mathbb E_{\nu_T} f`$. Write

```math
\delta_p(T)=A_T-A_{T\cup\{p\}}\qquad(p\notin T).
```

The second offer at threshold $`k_i,t_i`$ has price

```math
A_T+(p-1)\frac{t_i}{n+t_i}\delta_p(T). \tag{4}
```

Indeed if $`p\notin T`$ the conditional mean under $`\nu_T`$ on multiples of $`p`$ is $`pA_T-(p-1)A_{T\cup\{p\}}`$.

### Distribution of the best price

Let $`h(E)`$ be the largest price of the offers at $`E`$. Fix a real level $`z`$. Among the sets $`E_k`$ with $`h(E_k)\le z`$, take one of largest size and call it $`E`$ for this paragraph. Take the empty set if none qualify. The proportion of indices with $`h(E_k)>z`$ is at least $`1-|E|/m`$, since the sizes are the distinct integers from one to $`m`$.

Let $`u_T`$ be the missing fraction of $`E`$ among denominators with $`T(e)=T`$. By the first offer $`u_T=1`$ when $`z<A_T`$. Now take $`z\ge A_T`$, $`p\notin T`$ and $`\delta_p(T)>0`$. If (4) exceeds $`z`$, every slice with the other coordinates fixed and divisor set $`T`$ must have missing fraction on the units at $`p`$ at least

```math
r_i=\frac{k_i/n-1/p}{1-1/p}
\ \ge\ \frac{i\Delta}{(P-1)h}.
```

Otherwise the allowed units have measure strictly greater than $`1-k_i/n`$ among all $`p`$-coordinates, permitting the second offer. Averaging the slices yields the same lower bound on $`u_T`$.

The prices (4) are nonincreasing with $`i`$. Consequently for this $`p`$ and $`T`$, on $`z\ge A_T`$, $`u_T`$ dominates the sum of the indicators that (4) exceeds $`z`$, each multiplied by $`\Delta/((P-1)h)`$. The integral of that sum is at least $`p\rho_P\delta_p(T)`$ where

```math
\rho_P=\sum_i\frac{\Delta t_i}{n(n+t_i)}.
```

Indeed the coefficient is $`(p-1)P\rho_P/(P-1)\ge p\rho_P`$. We may take any convex combination of these bounds over $`p`$ at a fixed $`T`$.

### Cancellation of the conditioning costs

Use primes $`p\in\mathcal P`$ smaller than every member of $`T`$, with every prime allowed when $`T`$ is empty. For these primes use the coefficients

```math
\theta_p=\frac{b_p}{p\rho_P},\qquad
b_p=\frac1{p-1}
\prod_{\substack{\ell\in\mathcal P\\ \ell<p}}(1-1/\ell)^{-1}.
```

Section 5 verifies $`\sum_{p\in\mathcal P}\theta_p<1`$. Use the remaining coefficient on the trivial lower bound zero for $`z\ge A_T`$.

Average $`u_T`$ over the random $`T`$, which gives $`1-|E|/m`$. Integrate the resulting bound on the proportion of indices with $`h(E_k)>z`$ from $`\min f`$ to $`\max f`$, adding $`\min f`$ to recover the mean. All the offer prices lie in this interval when the corresponding law is considered, whether or not a particular set supplies it. We obtain

```math
\frac1m\sum_k h(E_k)
\ \ge\ \mathbb E A_T+
  \sum_{p\in\mathcal P} b_p
\mathbb E\left[\mathbf1_{p<\min T}(\delta_p(T))_+\right]
\ \ge\ A_\varnothing. \tag{5}
```

For the last step omit the positive parts. The event $`p<\min T`$ is independent of the part of $`T`$ above $`p`$, and $`b_p\Pr(p<\min T)=1/p`$. Thus the corresponding summand is exactly

```math
\mathbb E\big[A_{T\cap(p,\infty)}-A_{T\cap[p,\infty)}\big].
```

They telescope, proving (5). This comparison of distributions is why the sets of different ranks can be arbitrary.

The mean of the convex hulls of the offers at the $`m`$ sets is compact and convex. If it did not contain the uniform law, a separating linear functional $`f`$ would contradict (5). The feasible tables can be averaged with the same coefficients, proving the balancing assertion.

Finally each offer dominates half of some $`\nu_T`$ as a measure since $`t_i<n`$. Uniformly in $`m,T`$ the chance under $`\nu_T`$ of avoiding all primes at most $`R`$ is at least the product of $`1-1/p`$ over $`11\le p\le R`$. Independently the expected loss from larger primes is at most $`\sum_{p>R}p^{-2}`$. Choose $`R`$ to make this less than $`\delta/2`$ and use Markov's inequality. One quarter of the displayed finite product works for $`\kappa_\delta`$, including after taking convex combinations. The modulus one is immediate.

## 5. Verification of the sum

It suffices to let $`\mathcal P`$ contain all primes at least eleven in the sum, since this only increases the products and supplies extra terms. We claim

```math
\sum_{p\ge11}\frac1{\rho_{P(p)}p(p-1)}
\prod_{11\le\ell<p}\frac{\ell}{\ell-1}
  <\frac{49}{50}.
```

Here $`P(p)`$ is the starting prime of the group in Section 3. With $`M_0=10^6`$ use the sieve of Eratosthenes below $`2M_0`$. At each prime add the current product divided by $`p(p-1)`$ to its group, then multiply the product by $`p/(p-1)`$. Round each summand and each updated product upwards to a multiple of $`10^{-20}`$. Call the last product $`K_0`$.

For $`p=2j+1`$, $`j\ge M_0`$, the part of the product following this cutoff is at most

```math
\exp\left(\sum_{i=M_0}^{j-1}\frac1{2i}\right)
  \le\sqrt{\frac j{M_0-1}}.
```

Thus the remaining sum before dividing by $`\rho_{67}`$ is at most $`K_0/(2(M_0-1))`$, by summing $`K_0j^{-3/2}/(4\sqrt{M_0-1})`$ over all such integers $`j`$. Add this to the last group. The checker divides each group by its exact $`\rho_P`$ and verifies an upper bound of $`0.975997589`$ for the total. This completes the finite proof.

Run `python3 -IB check.py` from this directory with `c++` available. It compiles [verify.cpp](verify.cpp) in a temporary directory, verifies the 183 potentials, then checks the sum by [integer and rational arithmetic](check.py). The largest grid has $`n=203`$. There are no search files or solver dependencies. As an independent check of the tables run `python3 -IB reverse.py` with NumPy installed. [This version](reverse.py) computes the coefficients by binomial convolution. It starts each potential at its upper bound and lowers entries until all edge conditions hold, checking the lower bounds along the way.

## 6. Application to the height problem

We give the details of combining the two arguments of [the application](../application.md). On a sequence as there, assume the hypothesis of Corollary 2. Sample four disjoint sets of primes as in Section 2 of that paper, this time only at five and seven. The resulting tuple has a finite distribution. Conditional on any bijective assignment of indices to the four positions, the specified divisibility pattern has positive probability for a primitive pair at these two primes. The individual density implications therefore transfer to the sampled profiles, with the same single-position marginals. The other prime coordinates are still unrestricted.

Now let $`m`$ run through the numbers obtained by deleting the powers of two, three, five and seven from $`j!`$, as $`j\to\infty`$. In each sampled profile average over the primes from eleven up conditional on the residue modulo $`m`$. Use the good-cell enlargement from Section 5 of the application with a fixed $`\epsilon>0`$. The argument with independent lifts in that section applies unchanged at the primes from eleven up to each assignment of the four indices. In particular at most five good-cell tests are needed for each individual implication. All missed common primes have total probability at most $`\sum_{p\ge11}p^{-2}`$. The two-term tests transfer by single lifts. All enlargements converge in mean to within $`C\epsilon`$ in mass of the corresponding originals.

Use Theorem 1 and the four-index comparison (4) of the application on these enlarged profiles. For every sampled tuple this gives a sum of at least four for the four masses. Average over the tuple and let $`m`$ tend to infinity, followed by $`\epsilon\downarrow0`$. The original density has mass one.

If stability fails, (5) of the application supplies a fixed window and a totient loss bound. Take the tuple in which neither five nor seven is assigned to any index. It has fixed positive probability $`(1-4/5)(1-4/7)`$. Every profile in this tuple has unit labels at both primes. The uniform saving argument at the end of Section 5 of the application therefore applies, since the loss from omitted primes from eleven up tends to zero and the second estimate in Theorem 1 implies the required rank average with $`b_\delta=\delta\kappa_\delta`$ for $`0<\delta<1`$. In this tuple the sum of masses must exceed four by a fixed positive amount for all sufficiently large $`m`$ at fixed small $`\epsilon`$. In every other tuple the lower bound of four still holds. Averaging and taking the same limits contradicts the original mass bound. This proves Corollary 2.
