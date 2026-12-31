# Computing the exact minimum for a fixed number of changes

**E1 [statement].** Let $`N>4m\ge4,\ Q\ge1`$ be integers. Omit m speeds from $`Q[1,N-1]`$, inserting m distinct positive integers outside this progression. Minimize $`P=N^2p_N`$, with strict clearance at radius $`1/N`$. Put $`L=\ell(N),\ l=\ell(L)`$, with $`\ell`$ the binary digit count. Call $`q=N-d`$ paired if a replacement is $`Qtq`$, $`t\ge2`$ integral, $`2td<N`$. Let B be the finite minimum with every omission paired. Here is an explicit sufficient test for the unrestricted infimum to be B, attained only with every omission paired:

```math
L\ge64,\qquad L\ge512l^2,\qquad L>131072\,m l. \tag{1}
```

In particular this holds eventually whenever $`m=o(\log N/\log\log N)`$, including fixed m.

**E2 [algorithmic result].** The [algorithm](search.py) computes B and a minimizer in $`(2+m+L)^{O(m\log(2m))}`$ bit operations on indices. Thus for fixed m it computes the exact unrestricted optimum in time polynomial in the binary length of N for all sufficiently large N. The result is independent of Q, with the obvious extra cost if the physical speeds are printed. Neither the asymptotic calibration nor its numerical certificate is needed. The [companion result](orders.md) computes the first m sites of either full order in time polynomial in both m and L.

**E3 [one row, after U3–4].** Use $`x=Qt_{\mathrm{time}}\bmod1`$, lifts $`(j+x)/Q`$, $`0\le j<Q`$. By spacing some original fails. On success its center reduces to a fraction of denominator q also failing and necessarily omitted. Reflect so $`x=(h+z/N)/q,\ 0<z<1,\ (h,q)=1`$. Take $`d\le F<N,\ hF=-1\bmod q`$, including $`q=1,F=N-1`$. On $`z<d/F`$ all failing originals are multiples of q and reduce to this center. Indeed a nonzero residual for an original v would be $`-1`$, hence $`v\ge d,\ v=F,\ vz\ge d`$. These strips are disjoint up to endpoints, counting reflection.

For a reduced insertion $`a/b`$ in Q units, $`b\mid Q`$, failure requires

```math
|Nf+az|\le bq,\qquad f=a(h+qj)-bqk.
```

With $`g=(a,q)`$, at most $`2(bq+a)/(Ng)`$ nonzero multiples of g qualify, each for at most $`gQ/b`$ pairs $`(h,j)`$ of width at most $`\min(1,2bq/a)`$. Counting both signs with weight $`2N/(qQ)`$, the entire noncentral cost is at most 12. For $`f=0`$ one needs $`q\mid a,\ b\mid h+qj,\ z\le bq/a`$. Joint divisibilities at fixed q therefore use one uniform $`Z\bmod Q`$, since the eligible b are coprime to q. Write $`c_q`$ for the strip cost after applying the retained multiples and all zero residuals, including reflection. This is $`N^2C_q`$ in [the earlier proof](../replication/chair/scattered/blueprint.md), the source of this calculation.

**E4 [clipping, after the additive comparison].** Let U be the u unpaired omissions. Choose the least eligible t at every other omission. The partner determines t by rounding $`tq/N`$ up, so the chosen partners are distinct. Restore U and drop the u unchosen rows. Partition successes of this paired race by a failing omitted q, assigning double failures to the greater depth. Denote the resulting prices by $`Y_q`$. Each lift is successful. All these successes are disjoint from the strips at U. A dropped row can act centrally on a successful chart only if $`a=sq,\ s<bt_q`$, since $`z>1/t_q`$. This excludes integral rows by minimality. For a given nonintegral row $`0<sN-a=sd<bN/2`$, so at most b different s occur. Its total lift fractions across q are at most one. If $`h_q`$ sums these fractions, $`\sum h_q\le u`$. Subtract nonzero residuals on both groups of charts using E3. Since $`(1-h)_+Y\ge\min(Y,18m)-18mh`$,

```math
P\ \ge\ \sum_U c_q+\sum_{q\notin U\ \text{paired}}\min(Y_q,18m)-42mu.
```

Restore the a sites with $`Y_q>18m`$ and discard their partners. Any surviving failure has a retained anchor. A deleted partner cannot strike centrally there, since a stronger central action would itself be an eligible partner for that other anchor, contradicting the ceiling rule. The increase over the retained Y sum is at most $`12ma`$.
Fill $`a+u`$ slots by doubling unused sites with $`d\le m`$. By [THM_REPLICATION_CELLS](../../blueprints/replication.md), each new success has a new failure at one of those sites. Per new site the singles have $`d\le F<2d`$, pairs have F another omitted index, at most m choices each of price at most $`2N/q<3`$. Hence $`B\le\sum\min(Y_q,18m)+6mu`$ and

```math
P\ge B+\sum_U c_q-48mu. \tag{2}
```

This is the balanced part of A13 of the parallel additive comparison, reproduced here for the balanced problem with the unpaired prices left intact.

**E5 [elementary prime screen].** Write $`\theta(x)=\sum_{p\le x}\log_2 p`$. Induction gives $`\theta(n)\le2n`$, splitting off primes above $`\lceil n/2\rceil`$ with $`\binom{n}{\lfloor n/2\rfloor}\le 2^n`$ and using $`2^{n-1}`$ for odd n. For $`d\ge4096`$, $`\binom{2d}{d}\ge2^{2d}/(2d+1)`$. Each prime power contributes at most one in the floor difference, so primes through $`\sqrt{2d}`$ cost at most $`\sqrt{2d}\log_2(2d)`$ bits. The other primes up to d cost at most $`4d/3`$ since those in $`(2d/3,d]`$ do not contribute. Hence

```math
\theta(2d)-\theta(d)\ge 2d/3-\sqrt{2d}\log_2(2d)-\log_2(2d+1)\ \ge 3d/8.
```

The last two error terms divided by d decrease, and at 4096 their sum is below $`7d/24`$. The final $`\lfloor d/32\rfloor`$ integers up to $`2d`$ contain primes of total weight at most $`d/4`$, since their product of distinct primes in that range divides $`\binom{2d}{\lfloor d/32\rfloor}\le(64e)^{d/32}`$, by the factorial bound.

**E6 [consequence of E5].** For $`\max(4096,16L)\le d\le N/2`$, primes in $`(d,2d-\lfloor d/32\rfloor]`$ not dividing q have weight at least $`d/8-L\ge d/16`$. Each contributes at least $`1/64`$ to

```math
\sigma_d=\frac Nq\sum_{\substack{d\le F<2d,\ F\ {\mathrm{odd}}\\(F,q)=1}}(2d/F-1)
\ \ge\ \frac{d}{1024\ell(2d)}. \tag{3}
```

With $`k=\lfloor d/32\rfloor`$, $`k/(2d-k)\ge1/64`$ since $`65k\ge2d`$ for $`d\ge4096`$ (write $`d=32k+r,\ 2r\le62<k`$). Thus even its last possible prime has the required contribution.


**E7 [elementary harmonic estimate].** Put $`\beta=\varphi(q)/q`$, including $`\beta=1`$ for $`q=1`$. For $`L\ge64`$, $`x\ge L`$,

```math
\prod_{p\le x\ \text{or}\ p\mid q}(1-1/p)^{-1}\le 32\ell(\lfloor x\rfloor).
```

Indeed counting prime powers just at the first level in $`\lfloor x\rfloor!`$ gives $`\sum_{p\le x}(\log p)/p\le2\log x`$. Compare with exponent $`s=1+1/(4\log x)`$. The log ratio through x is at most $`(s-1)\sum_{p\le x}(\log p)/(p-1)\le1`$, and $`\sum n^{-s}\le1+4\log x`$. The remaining primes dividing q cost a factor at most $`\exp(L/(\lfloor x\rfloor\log x))\le2`$. The same estimate holds with $`\max(L,64)`$ in place of L for small N.
Write $`H_z^{(q)}=\sum_{1\le F\le z,(F,q)=1}1/F`$. Factoring each integer into the part supported on primes of q and its coprime part gives $`H_z^{(q)}\ge\beta\log(z+1)`$ for integral z. Also $`H_{d-1}^{(q)}/\beta\le32\ell(\max(64,L,d))`$ by the product above. These bounds suffice even at depths smaller than any given power of N.

**E8 [unpaired against integral rows].** Assume (1) and take $`q\in U`$. Use only strip portions at $`z>d/(2N)`$ that clear all integral central hits. Their price before nonintegral tests is at least $`L/(128l)`$, by three cases.
* If $`d<L^2`$, take $`d\le F\le\lfloor N/4\rfloor,\ d/(2F)<z<d/F`$. There are no retained multiples of q. An integral central hit would require $`\ell' d\ge N/2`$ and $`z\le 1/\ell'`$, impossible. By E7 and $`\log 2>1/2`$, the sum of $`1/F`$ over these units is at least $`(L-3)/(64l)-1-2l\ge L/(128l)`$. The price multiplies this by $`Nd/q\ge1`$.
* If $`L^2\le d\le N/2`$, take $`1/2<z<d/F`$ on the prime screen. Every integral central multiplier is at least two. Equation (3) applies since $`d/(2+\log_2 d)`$ increases, so the price is at least $`L^2/[1024(2+2l)]\ge L/(128l)`$.
* If $`d>N/2`$, take $`1/2<z<2/3`$. For $`q\le N/3`$ every unit F is available. For larger q take $`d\le F<d+q/2`$, so $`d/F\ge2/3`$. Here $`\beta\ge 1/L`$ by bounding the i-th distinct prime below by $`i+1`$ and telescoping. Inclusion-exclusion costs at most $`2^{\omega(q)}\le2\sqrt q`$. Since $`q>N/3\ge64L^2`$, there are at least $`q/(4L)`$ units. In either case the price is at least $`N/(12L)`$.

**E9 [unpaired against other rows, E3–4,8].** As in [U7](../replication/chair/scattered/blueprint.md), let $`h'_q`$ sum $`1/b`$ over nonintegral rows with $`a=sq,\ sd<2bN`$. Other nonintegral rows cannot strike centrally on E8. Again $`0<sN-a<2bN`$ implies $`\sum_U h'_q\le2u`$. The events $`b\nmid Z`$ are decreasing in the independent prime valuations truncated at Q. They are positively associated by conditioning on one coordinate at a time, using the nonnegative expected product of differences of two decreasing functions on independent copies of one variable. Thus joint avoidance has probability at least $`\prod(1-1/b)\ge4^{-h'_q}`$, since $`b\log(1-1/b)`$ increases for $`b\ge2`$. Arithmetic-geometric means give $`\sum_U c_q\ge u L/(2048l)`$. Equation (2) now shows $`P>B`$ whenever $`u>0`$. With $`u=0`$ all insertions are the chosen partners, proving E1 including attainment and uniformity.

**E10 [exact minimizer in the paired class, E3–4].** For a pair at d with multiplier t put

```math
c(d,t)=\frac{2N}q\sum_{d\le F<td,\ (F,q)=1}(d/F-1/t).
```

The other partners have no stronger central action by E4. These singles cost at least $`c(d,t)-12(m-1)`$. Restoring the original and deleting its partner costs at most $`12(m-1)`$ on remaining charts. Refill one unused depth through m for at most $`6m`$. It follows that every optimizer for B has $`c(d,t)\le30m`$ at each site. Also $`c(d,t)\le B_0+12(m-1)`$ with $`B_0`$ the cost of any paired competitor. The algorithm uses the smaller bound and initial terminal doubles. In particular $`\sigma_d\le c(d,2)\le c(d,t)`$ forces $`d=O(L+m\ell(m))`$ by (3). See [the finite screening rule](orders.md).

**E11 [size of the multiplier menu, E7,10].** The price increases weakly with t. For $`F\le td/2`$ each summand contributes at least $`d/F`$ after the prefactor. E7 then shows

```math
c(d,t)\ge d\beta\{\log(td/2)-32\ell(\max(64,L,d))\}.
```

Using $`\beta^{-1}\le32\ell(\max(64,L))`$, any surviving t and the first failed t in the successive search satisfy $`td\le(2+m+L)^{O(1+m/d)}`$. Thus scanning each menu by cumulative rational harmonic sums is polynomial in this bound and L. There are at most $`(2+m+L)^{O(m)}`$ possible sets of depths. For any m distinct depths $`\sum 1/d\le1+\log m`$, so the total enumeration obeys E2.

**E12 [exact evaluation, THM_REPLICATION_CELLS].** In the chart of an omitted q consider singles $`d\le F<td,\ 1/t<z<d/F`$, and pairs with $`F=N-e`$ for another omitted depth $`e<d,\ \max(1/t,d/F)<z<1`$. Require $`(F,q)=1`$. This counts pairs once before reflection. Any other partner at depth i of multiplier v blocks precisely the interval

```math
|v(N-i)z-jN|\le q,\qquad jF\equiv v(d-i)\pmod q,\quad 0\le j\le v.
```

This is E3 with $`f=-j`$. Since $`v<N/2<q`$, at most one j qualifies. Remove the union of these rational intervals. Multiply remaining z lengths by $`2N/q`$, counting both signs. For m sites the number of charts is bounded by $`\sum td+m^2`$. Each arithmetic operation starts from interval endpoints of $`O(L)`$ bits, and summing widths costs at most polynomial time in the number of terms and L by a common product denominator. This proves E2. The method does not enumerate the orbit of any speed.

**E13 [two large examples, exact tests].** For $`J=2^{22},\ N=2^J+1,\ m=1`$, every prime factor of N is 1 modulo $`2J`$, since 2 has order $`2J`$ there. [Eight modular tests](verify.py) exclude every possible such prime through $`16L`$. If $`d<16L`$, then $`F=d`$ is a unit modulo $`N-d`$, so the paired price is at least $`N/(N-d)`$. Larger d cost more than 30 by (3). Condition (1) holds. Hence the unique optimizer omits $`N-1`$ in Q units and doubles it, giving $`P=N/(N-1)`$. At $`N=6\cdot2^J+2`$, depth 2 gives zero since both 2 and 3 divide $`N-2`$. Neither example assumes primality of a large constructed integer. For small sizes the [replay](results.txt) compares to the native oracle. At $`N=13,m=2`$ the paired winner requires a triple. No assertion of a uniform polynomial running time in m for exact optimization is made.
