# All missing speeds at once

External research draft, 31 December 2026. The proof builds on inverse residues in Alvarez and on the existing scaled replacement proof, which already contains the nonzero-residue and pairing bounds. See [sources and tests](sources.md). The proposed additions are the simultaneous length approximation for arbitrary deletions, the logarithmic lower price even with exceptional totients and the [extremal calculation](optimum.md).

## U1. Setting

Let $`p=p_N(V)`$ be the length of times $`t\bmod1`$ with $`\|vt\|>1/N`$ for all $`v\in V`$. Fix $`N\ge3`$, an integer $`Q\ge1`$, and $`m`$ arbitrary missing indices $`H\subset[1,N-1]`$. Take $`N-1`$ distinct positive integer speeds

```math
V=Q([1,N-1]\setminus H)\cup\{Qa_i/b_i:1\le i\le m\},
  \qquad (a_i,b_i)=1,\quad b_i\mid Q.
```

We require $`a_i\ge N`$ when $`b_i=1`$, so H is the actual set of omissions. Put $`k=\#\{i:b_i>1\}`$. Throughout $`q\in H,\ d=N-q,\ \beta(q)=\varphi(q)/q`$, with $`\beta(1)=1`$. Call q paired if an integral insertion $`\ell q`$ in Q units has $`\ell d<N/2`$. It determines $`\ell=\lceil\ell q/N\rceil`$, so distinct paired holes consume distinct rows. The unpaired count u is at least k.

## U2. Approximate the length by one divisibility average per hole

Put $`R(q)=\max\{1/\ell:\ell q<N,\ \ell q\notin H,\ \ell\ge1\}`$, taking empty maxima as zero. With Z uniform modulo Q put

```math
D_q(Z)=\max\left(R(q),\max_{i:\ q\mid a_i,\ b_i\mid Z} b_iq/a_i\right),\qquad
C_q=\frac2{Nq}\sum_{\substack{d\le F<N\\(F,q)=1}}
\mathbb E\,(d/F-D_q(Z))_+.
```

For every $`S\subset H`$, allowing equality of sets, the following finite bound holds

```math
\sum_{q\in S}C_q-\frac{12m|S|}{N^2}\ \le p\le\
\sum_{q\in H}C_q+\frac{12m(m-1)}{N^2}. \tag{U}
```

A row can occur in several averages. With $`Q=5`$, the insertion 6 has a full central contact on one fifth of the lifts at each of $`q=2,3`$. Replacing each numerator by a single assignment without a location restriction would discard such contacts.

## U3. Disjoint intervals

Write $`x=Qt\bmod1,\ t=(j+x)/Q`$, with j uniform modulo Q. Endpoints have measure zero. Among $`0,x,\ldots,(N-1)x`$ two points are within $`1/N`$ by spacing. Reduce the corresponding rational approximation to obtain $`x=(h+y/N)/q`$, h a unit modulo q, $`|y|\le1`$. The index q itself fails the full test, hence belongs to H if t is good. Reflect to take $`0<y<1`$. The representative $`0\le h<q`$ includes $`h=0`$ when $`q=1`$.

Let F be the unique integer in $`[d,N)`$ with $`hF=-1\bmod q`$, also for $`q=1`$. For $`y<d/F`$ every index $`w<N`$ not divisible by q clears. Indeed the integer residual $`wh-qj'`$ must be $`-1`$ for a noncentral hit since $`0<wy<N`$ and $`q<N`$. Such a w is at most F, and $`wy<d`$ rules it out. At $`y\ge d/F`$, F itself fails, necessarily with $`q>1`$ except for an endpoint. All retained multiples of q clear on the first interval exactly when $`y>R(q)`$. Their shift is at most $`1-1/N`$.

The open intervals $`0<y<d/F`$ and their reflections are disjoint across reduced centers. A different reduced center inside the list of hits at x would give a noncentral hit relative to the first, since a central hit reduces to the same fraction. This argument works before taking lifts. Reflection preserves all tests.

## U4. The residual charge

A hit by $`a/b`$ in Q units requires $`|ax-j'|\le b/N,\ b\mid aj+j'`$. Put $`f=ah-qj'`$. A nonzero f satisfies

```math
0<|f|\le(bq+a)/N,\qquad (f,q)=g=(a,q).
```

There are at most $`2(bq+a)/(Ng)`$ possibilities. Each allows at most g values of h, determining $`j'`$. Each pair costs at most $`\min(1/(Nqb),2/(Na))`$ in length after paying lift probability $`1/b`$. The product is at most $`6/N^2`$ on one side, splitting the sum $`bq+a`$ and using the first and second bounds respectively. This is the existing replacement estimate, uniform at arbitrary height.

Zero residual requires $`q\mid a`$. Then $`(q,b)=1`$, the lift condition is $`b\mid qj+h`$, and the failure is $`y\le bq/a`$. At fixed q the joint distribution of all these divisibility tests is that for Z since their least common multiple divides Q and is coprime to q. Thus the central calculation on U3 gives exactly $`C_q`$. For the lower bound subtract all nonzero insertion contacts at S. For the upper bound charge each omitted portion $`y\ge d/F`$ of a good time to the *other* hole F, a nonzero contact with $`a=F,b=1`$. This proves (U).

## U5. Reusing a row on short terminal ranges

On any set of holes with $`d\le L\le N/2`$, assign one row to just one such divisor q of a if any exist. Omitting all its other central contacts there increases the sum by at most $`16L/N^2`$. Indeed the distinct integers $`a/q`$ lie in a range of length at most $`aL/(N-L)^2`$, bounding the count after the first. For each q, fewer than N choices of h and the single central $`j'`$ cost at most $`4/a`$ over both signs. Multiplying proves the estimate. This also gives a shorter treatment of the terminal case in [A6–8](../farey/blueprint.md).

## U6. Quantitative lower price for arbitrary scattered defects

In the remaining statements $`1\le m=o(N)`$. Use natural logarithms, $`R_j=\log(eN/j)`$, $`B_j=j^2R_j/N^2`$, $`H_*=\log\log\log N`$, and $`\log_+x=\max(0,\log x)`$. For **any** j unpaired holes forming S,

```math
p+12mj/N^2 \gg B_j\exp\left(-H_*/j-4k/j+
  \frac{1}{4j}\sum_{q\in S}\log_+(d/j)\right). \tag{L}
```

In particular when $`m=o(k R_k e^{-H_*/k})`$ and $`k>0`$ this gives $`p\gg B_k e^{-H_*/k}`$ by itself. The location penalty in (L) is important for the extremal problem.

## U7. Charge on a single order

For $`b_i>1`$ count a possible central obstruction to q when $`q\mid a_i,\ \ell=a_i/q,\ \ell d<2b_iN`$. Let $`h_q`$ be the sum of $`1/b_i`$ over these rows. Then $`\sum h_q\le2k`$ since $`0<\ell N-a_i<2b_iN`$ allows at most $`2b_i`$ integers $`\ell`$. On $`y>d/(2N)`$ no other nonintegral central contact is possible. The fraction avoiding all the counted divisibilities is at least $`\prod(1-1/b_i)\ge e^{-2h_q}`$. Indeed avoidance is decreasing in the independent prime valuations of Z truncated at Q. Positive correlation follows by conditioning on one coordinate at a time, using $`\mathbb E[(f(X)-f(X'))(g(X)-g(X'))]\ge0`$ for decreasing f,g and independent copies.

For unpaired q with $`d\le N/8`$, use $`d\le F\le N/4`$ and $`d/(2F)<y<d/F`$. No retained multiple exists and all integral central contacts are excluded by $`\ell d\ge N/2`$. The sum of $`1/F`$ over these units is $`\gg\beta(q)\log(eN/d)`$. Start at $`\max(d,N^{1/3})`$, count coprime integers with error $`O(\tau(q))`$ by inclusion-exclusion, then use partial summation. Here $`\tau(q)=N^{o(1)}`$ uniformly by the divisor bound and $`\beta(q)\gg1/\log\log N`$ by the prime product estimate.

For $`d>N/8`$ use $`1/2<y<2/3`$. A multiple can only be of order $`\ell\ge2`$. For $`q\le N/3`$ take every F. Otherwise the units with $`F<\min(N,4d/3)`$ in the prescribed range number $`\gg\varphi(q)`$ by the same interval count. Both cases give

```math
C_q\gg e^{-2h_q}\beta(q)d\log(eN/d)/N^2.
```

## U8. A short-interval product bound that allows scattering

For any j distinct holes and any fixed $`\eta>0`$,

```math
\sum_S-\log\beta(q)\le H_*+O_\eta(j)+\eta\sum_S\log_+(d/j).
```

Indeed $`g_p=-\log(1-1/p)\le2/p`$. Primes above $`\log N`$ cost $`O(1/\log\log N)`$ per q by counting factors. For each smaller prime pay for its first occurrence, in order of increasing d, once globally. Mertens' theorem bounds their sum by $`H_*+O(1)`$. The remaining occurrences in bin $`d\le j`$ (index 0) or $`2^{l-1}j<d\le2^lj`$ (index l) number at most $`\min(n_l,2^lj/p)`$ for a bin of $`n_l>0`$ sites, since an earlier occurrence is present among all sites through $`2^lj`$. Split at $`p=2^lj/n_l`$ and use $`\sum_{n>X}n^{-2}\ll1/X`$. The bin charge is at most

```math
O(n_l(1+\log\log(3+2^lj/n_l)))\le C_\epsilon n_l+\epsilon n_l(l+\log(j/n_l)).
```

Jensen with weights $`2^{-l-1}`$ gives $`\sum n_l\log(j/n_l)\le(\log2)\sum(l+1)n_l`$. Choose $`\epsilon`$ small to conclude.

## U9. Combine

The relative factor $`d\log(eN/d)/(jR_j)`$ is at least $`d/j`$ below j and at least $`c\sqrt{d/j}`$ above, by $`z/(1+\log z)\gg\sqrt z`$ for $`z\ge1`$. The sum of negative logarithms from distinct $`d\le j`$ costs at most j by the factorial bound. Take $`\eta=1/4`$ in U8, apply the arithmetic-geometric mean inequality to U7 and use (U). This proves (L).

## U10. Optional combination with quadratic isolation

Assume the project's **quadratic isolation theorem** for its term alone. Then for an absolute A, uniformly,

```math
p\gg N^{-2}(m-\log^*N-A)_+^2+B_u e^{-H_*/u},
```

omitting the second term if $`u=0`$. The project result supplies the first term. For $`m\ge2\log^* N`$ and N large it bounds $`m^2/N^2`$ by a constant times p, absorbing the error in (L) at $`j=u`$. For smaller m, $`u R_u e^{-H_*/u}\gg\log N/\log\log N\gg m`$ when $`u\ge1`$, so the error is negligible directly. This use of the project theorem is separate from U1–9 and [J](optimum.md).

## U11. Sharp arithmetic obstruction on actual races

Given any sequence of integers $`1\le k\le m`$, we may choose N tending to infinity with $`m=o(N)`$ and

```math
p\ll m^2/N^2 + B_k e^{-H_*/k},\qquad u=k.
```

Use $`Q=2,\ H=\{N-d:1\le d\le m\}`$, insert $`4(N-d)`$ for $`k<d\le m`$ and $`1,3,\ldots,2k-1`$. Choose $`Y\ge m^2`$ tending to infinity, $`P=\prod_{p\le Y}p`$. Split the primes $`k<p\le Y`$ among k bins by adding $`g_p`$ to the currently least loaded. Loads differ by at most $`\log2`$. Take $`P\le N<2P`$ with $`N=d\bmod p`$ on bin d, and zero residue at primes through k. Then $`H_*=\log\log Y+O(1)`$, and $`\beta(N-d)\ll e^{-H_*/k}`$ for $`d\le k`$, since omitted small-prime charge is $`O(k)`$. Here $`\log(N/k)\asymp\log N`$.

For $`d>k`$ only $`F<2d`$ can contribute, at cost $`O(d/N^2)`$. Otherwise bound the harmonic sum on units by $`\prod_{p\le N,\ p\nmid q}(1-1/p)^{-1}\ll\beta(q)\log N`$. Apply (U). A strict witness is $`t=(1+1/(N-1))/2`$, since $`d=1`$ is unpaired, the paired indices $`2(N-d)`$ miss every multiple of $`N-1`$, and the odd insertions are $`o(N)`$. For arbitrary N the same construction without the congruences gives $`O(m^2/N^2+B_k)`$ by the ordinary harmonic sum.

No implication concerning all races or equality at $`1/N`$ follows from an asymptotic length formula. The [finite diagnostics](results.txt) include a case with positive central approximation, zero strict length and a closed time.
