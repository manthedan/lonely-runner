# Concentration and centers of large conditional mass

[Main results and proof index](README.md)

## 4. Concentration on the classes $`m>1`$

This section concerns ideal conditional averages as functions of $`x`$. The bounds will hold simultaneously even at specified residues of the previously exposed coordinates.

Fix a dyadic $`Z`$ in (5). Allow the basic hits and weighted tests of (10) and its $`b`$ variant. In every case, including the original test with no extra factor, we require $`b`$ supported on $`U_0`$, $`b\le Z^{o(1)}`$ and the weight bounded in absolute value by $`Z^{o(1)}`$. Only $`Z^{o(1)}`$ distinct $`b`$ and types of weights occur. Here the exponents tend to zero at fixed $`j`$. We always include the first mask, and weights can vary by row and by gcd. The estimates are for preselected arrays of weights. We use one common exceptional set for their declared number, all index intervals, all moduli $`h`$ in range and all their residues. Arbitrary further selections of **base points** are allowed in the integrals in §8. There is no such assertion about choosing the **row list** after seeing the base point.

For $`u_0\le2Z`$, sum the tests in the class with $`u_0\mid m`$, further restricting the ordered list to any initial segment or interval. Use projections at a common $`h\mid m b`$ with

```math
h\le Z^{\sigma/(10^6(r+1))}.
```

Thus for each fixed $`h,b`$ the sum uses only rows with $`h\mid mb`$. We claim that outside a set of base points of measure at most $`Z^{-\sigma/1000}`$, uniformly over all these choices and all residues $`z_0\bmod h`$, the sum differs from its ideal mean by at most $`Z^{-\sigma/1000}`$, for large $`N`$ at fixed $`j`$.

Here are details. At a center and direction, the total absolute weight in (10) for fixed $`b`$ is bounded by

```math
Z^{o(1)}\sum_{m\in\mathcal M_Z}\sum_{R\le N^A}\frac{h}{m R}
  \le Z^{-6\sigma}. \tag{12}
```

Indeed there is at most one hit per $`d`$, and $`\log N=L`$ is absorbed by the two ranges in (5). In the smaller range $`L\le (2Z)^{1/K_0}`$, in the larger $`L=Z^{o(1)}`$. For summing the mean bounds over the divisibility restrictions $`u_0`$ a row is counted at most $`\tau(m)=Z^{o(1)}`$ times. For ordered intervals pad with zeros to a power of two and test all dyadic index intervals. A row is then counted $`O(L)`$ times, and any interval is a disjoint union of $`O(L)`$ tested intervals.

Write $`H=cd/(hNt_b)`$ for radius times grid order. For $`H\le1/2`$ apply (11) with (12) to each sum. The sum of variances over $`u_0`$ and dyadic intervals is at most $`O(L)Z^{-3\sigma+o(1)}`$, since each absolute mean is $`Z^{o(1)}`$ and their sum is $`O(L)Z^{o(1)}`$. For $`H>Z^{\sigma/4}`$ the second variance estimate of §3 instead bounds the sum of the $`L^1`$ errors over those tests by $`O(L)Z^{-\sigma/16+o(1)}`$, using the rowwise bound $`O(Z^{o(1)}/(Nb t_b))`$ for the uncentered size.

For $`1/2<H\le Z^{\sigma/4}`$ partition the radii in $`\omega`$ into bins $`[w,(1+\delta)w)`$ with $`\delta=Z^{-\sigma/16}`$. The number of occupied bins is $`O_j(L/\delta)`$ by polynomial heights. Within one bin replace each interval by the convolution of the interval of radius $`w`$ with the unit-mass interval of radius $`w'=\delta w/(4Z^{\sigma/4})`$, periodizing throughout. The relative $`L^1`$ change costs $`O(\delta)`$, so the sum of the errors over the lists is at most $`O(L)Z^{-\sigma/16+o(1)}`$. Write this convolution instead as the short interval of radius $`w'`$ with weight multiplied by $`w/w'`$, convolved with the unit-mass kernel of radius $`w`$. The short intervals satisfy the radius restriction in (11) and weight bound $`Z^{-5\sigma}`$, with total absolute mean bounded as before. Convolution does not increase the centered $`L^2`$ norm. Summing the variances over the lists and bins gives $`O(L)Z^{-5\sigma/2+o(1)}`$. Recombining the bins by Cauchy–Schwarz costs at most $`O_j(L/\delta)`$ in squared norm.

These estimates use $`x,z_0`$ both uniform. Markov's inequality and the union bound for $`h,z_0`$ cost $`O(Z^{\sigma/10^6})`$ for the number of choices, summing $`h^r`$ times the average exceptional measure for each $`h`$, in addition to the reciprocal thresholds. For example impose error $`Z^{-\sigma/500}`$ on each tested dyadic index interval and then sum $`O(L)`$ such errors. The bounds give the claim with room for the $`Z^{o(1)}`$ choices and later summation over dyadic $`Z`$. In both ranges of (5), $`L^{10}\le Z^{\sigma/10^5}`$ for large $`N`$.

### Using a prior modulus

Here is the precise consequence for tuples. Take up to two preceding entries in the order. Put $`Q^0`$ equal to the product of their $`d_i`$ and $`Q`$ equal to the product of their $`d_i b_i`$, where any earlier extra factors obey the same bounds as above. Rows with $`m_i=1`$ take $`b_i=1`$. A product larger than the least common multiple can be used since it still exposes all earlier digits. Write $`Q_Z,Q^0_Z`$ for their restrictions to $`\mathcal P_Z`$. By (5) they are $`\le Z^{O(1)}`$ since the preceding $`m_i`$ are at most $`2Z`$. The extra factors contribute $`Z^{o(1)}`$. In the later band keep the rows satisfying

```math
(m,Q^0_Z)\le Z^{2\gamma_0}. \tag{13}
```

Project a test at $`h=(mb,Q_Z)`$. It is within the preceding size bound since $`h\le Z^{2\gamma_0+o(1)}`$ and $`\sigma\ge c_0`$. If $`R`$ is coprime to $`Q`$, this is the true conditional probability given $`y\bmod Q`$. Otherwise use the **same formula** as a nonnegative extension for nonnegative tests, averaging the rare part afresh. Equivalently, fix the $`Q`$ digits at primes dividing $`mb`$ and no others before integrating the row.

The sum of these values over (13) and any ordered interval differs by $`o(L^{-100})`$ from the sum of their individual means, uniformly in the preceding rows, extra factors and residues, away from one exceptional set of $`x`$ of measure $`o(1)`$. Indeed prescribe $`(m,Q_Z)=q_0`$ for each divisor $`q_0\mid Q_Z`$. This determines (13) and $`h`$ since $`Q_Z^0\mid Q_Z`$ and $`(mb,Q_Z)=(q_0 b,Q_Z)`$. Use

```math
\mathbf1_{(m,Q_Z)=q_0}
  =\sum_{b'\mid Q_Z/q_0}\mu(b')\mathbf1_{q_0 b'\mid m}.
```

There are $`Z^{o(1)}`$ terms in all, and each is one of the preceding tests. On every summand $`q_0 b^\prime\mid m`$ the chosen $`h=(q_0 b,Q_Z)`$ still divides $`mb`$. Here $`\mu`$ is the Möbius function. Terms with $`q_0 b'>2Z`$ are empty. The same holds after summing over all $`b`$ in the allowed list. One may replace (13) by individual gcd bounds against each earlier $`d_i`$, by using the same $`q_0`$ partition. All error assertions follow from the powers above.

A useful separate bound concerns a prescribed center $`(u,z)`$ on the original base. The total projected mass there of the basic hits in the band, using (13) with $`b=1`$, is at most $`Z^{-6\sigma}`$ by the calculation of (12). Indeed at each such label the conditional probability is at most $`h/d`$. This is true independently of the values of $`x`$ and of the preceding residues.

## 5. Heavy centers for $`m=1`$

At $`m=1`$ every prime is at least $`P`$ and the first-mask mass at a center $`(u,z)`$ is a sum of weights $`1/d`$ over the active basic labels in (8). Call the full basic mass, over all such rows and centers, $`\Lambda(x)`$. Its integral is at most $`2c`$.

Split the $`m=1`$ rows into short $`d\le N/(2c)`$ and long $`d>N/(2c)`$. The distinct long $`d`$ have reciprocal sum $`o(1)`$. Up to $`A_1 N`$ with $`A_1`$ fixed their number is $`o(N)`$ since they have no fixed small prime factors. Indeed count integers coprime to any fixed primorial, then let that primorial grow, using divergence of the harmonic series and the Euler product. Beyond $`A_1 N`$ the reciprocal sum is at most $`1/A_1`$. Thus long rows give $`o(1)`$ basic mass at each center, uniformly.

We will also use concentration in $`L^1`$ for the total projected sum at $`h=1`$ on these long rows, with arbitrary predetermined gcd weights between zero and the first mask. For $`d>A_1 N`$, taking $`A_1`$ large enough that $`cA_1>1`$, the second variance estimate in §3 costs $`O_c(A_1^{-1/4})`$ in total. For the remaining rows group by $`d`$, with $`n_d`$ rows per group. We include details to avoid any rate assumption in the $`o(N)`$ count. For each group, $`H=cd/N`$ is bounded in terms of $`c,A_1`$. At each direction separately, put the radii into geometric bins as in §4 with fixed $`0<\delta<1/4`$, smooth with radius $`\delta w/(4(1+cA_1))`$ in a bin starting at $`w`$, and use the short intervals followed by convolution. This costs $`O_c(\delta)`$ globally in $`L^1`$. In a group and direction of size $`n`$, the weights at short centers are $`O_{c,A_1,\delta}(1/N)`$ with that bound also for their sum at a reduced center. There are at most $`n`$ nonempty bins. With the bin means summed to $`O_{c,A_1,\delta}(n/N)`$, the centered norm after convolution is

```math
O_{c,A_1,\delta}((1+\log n)n^{3/4}/N).
```

To verify the logarithm, at each nonzero frequency the normalized convolution multipliers $`\sin(2\pi k w)/(2\pi k w)`$ have bounded variation along the bins, depending on $`\delta`$. Sum $`O(1/(|k|w))`$ when $`|k|w>1`$, and use bounded derivative in the argument otherwise. Summation by parts bounds the absolute Fourier coefficient by a constant times the maximum absolute partial sum of the coefficients before convolution. Each prefix splits into $`O(1+\log n)`$ dyadic index intervals. By Cauchy–Schwarz, Parseval and (11), the sum of the squared maxima is $`O_{c,A_1,\delta}((1+\log n)^2 n^{3/2}/N^2)`$, since per dyadic level the means sum to $`O_{c,A_1,\delta}(n/N)`$. This proves the estimate. Combine directions in squared norm by independence, using $`(1+\log n)n^{3/4}\ll n^{7/8}`$. Sum $`O_{c,A_1,\delta}(n_d^{7/8}/N)`$ over the $`o(N)`$ groups by Hölder, then let $`\delta`$ decrease and $`A_1`$ increase.

For a short center write $`c_z(x)`$ for its basic mass with $`u`$ understood. Choose $`\delta_0\to0`$ sufficiently slowly so that

```math
\int \delta_0\,\#\{(u,z):c_z(x)>\delta_0\}=o(1). \tag{14}
```

Indeed for thresholds $`2^{-l}`$ the sum of these integrals over all $`l\ge1`$ is at most $`2\int\Lambda`$. Choose a least one for $`l`$ in a slowly growing interval $`[l_0,2l_0]`$. The choice may ensure that all preliminary errors still tend to zero after multiplication by the fixed powers of $`1/\delta_0`$ needed below. Call the centers in (14) heavy. At all other centers the total $`m=1`$ basic mass is at most $`\delta_0+o(1)`$. The total mass from long rows at heavy centers is $`o(1)`$ in $`L^1`$.

For any predetermined gcd weights between zero and the first mask, the total $`m=1`$ projected sum over nonheavy centers has centered $`L^1`$ norm $`o(1)`$. For short rows replace the weighted profile at each center by its minimum with $`\delta_0`$. It is decreasing in the distance from that center and identical at all reduced numerators of that denominator and direction. It is a sum of concentric intervals of total weight at most $`\delta_0`$, with radius times reduced denominator at most $`1/2`$. Its sum over centers thus concentrates by (11), and removing the heavy centers costs $`o(1)`$ by (14). Combine this with the long-row estimate.

At fixed $`x`$ let $`B`$ be avoidance of all $`m=1`$ basic hits at the heavy centers, including long rows. Write $`b(x)`$ for its probability in the ideal law. For every fixed $`C`$ and $`\Lambda(x)\le C`$,

```math
b(x)\ge \exp(-4C) \tag{15}
```

eventually. Indeed each test at such a center prescribes one scalar residue modulo $`d`$ as in (8). At a prime $`p\mid d`$ the necessary equation modulo $`p`$ is $`u\cdot y\equiv -z`$, with $`z`$ reduced modulo $`p`$, independent of the label at this center. There are at most $`C/\delta_0`$ centers. We have

```math
\sup_{1\le n\le N^{O_j(1)}}\ \sum_{p\mid n,\ p\ge P}1/p=o(1) \tag{16}
```

for any of the fixed bounds used here. Up to $`L^{1+e}`$ the sum is $`O(e)+o(1)`$ by the elementary dyadic estimate $`\#\{p:X\le p<2X\}\ll X/\log X`$, obtained from the central binomial coefficient. Above $`L^{1+e}`$ count the factors by $`\log n/\log(L^{1+e})`$. Use slow growth of $`j`$.

To add one test, first condition on avoiding the preceding tests whose moduli are coprime to its $`d`$. This costs the test nothing in relative probability. Requiring in addition avoidance of all heavy equations at primes of $`d`$ keeps a fraction at least $`1-(C/\delta_0)\sum_{p\mid d}1/p=1-o(1)`$ and suffices for the remaining preceding tests. Thus the conditional hit probability given all preceding avoidances is at most $`2/d`$. Multiply the resulting bounds, using $`\sum 1/d\le C`$ on the list, to obtain (15).

Continue to [§§6–7, the approximation and product moments](moments.md).
