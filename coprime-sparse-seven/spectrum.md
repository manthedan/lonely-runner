# Which Fourier frequencies can witness a failure at a single seven?

Small arithmetic checks appear in [spectrum.py](spectrum.py). No numerical optimization is needed.

## 1. Statement

Suppose $`n=7h`$, $`h>1`$, $`7\nmid h`$, and all prime divisors of $`n`$ are one modulo three. Use normalized counting measure $`\mu`$. Let $`A=-A`$ in $`G=\mathbf Z/n`$ have density at least $`1/3`$. Suppose $`A`$ has no primitive triple, that is, no $`x,y,x+y\in A`$ with $`\gcd(x,y,n)=1`$. As before put $`H=\mathbf Z/h`$ and write

```math
B_t=\{i\in\mathbf Z/7:(i,t)\in A\},\qquad
d_j=\Pr_{t\in H}(|B_t|\ge j),\quad
g_j=\Pr_{t\in H}(|B_t\setminus\{0\}|\ge j).
```

Call a character **pure** if trivial on the subgroup of order seven, and **mixed** otherwise. The notation includes characters factoring through the quotient of order seven in the second class.

**Theorem.** Some Fourier coefficient of $`1_A`$ is strictly below $`-0.14`$. Exactly one of the following cases holds.

* If $`d_6\ge1/13`$, then $`d_7\ge1/9`$, $`d_1\le22/39`$, and every mixed coefficient has magnitude at most $`19/182<0.105`$. In particular the large negative coefficient must be pure.
* If $`d_6<1/13`$, then $`g_4<1/13`$, $`d_2\ge17/33`$, and every nontrivial pure coefficient has magnitude less than $`0.14`$. In particular the large negative coefficient must be mixed.

The conclusions have a uniform strict margin in the Fourier bounds with threshold $`0.14`$. Section 6 gives a sequential version.

## 2. The negative coefficient

We first allow repeated sevens here and apply the argument to a symmetric $`f:G\to[0,1]`$ of mean $`1/3`$ supported on a primitive-triple-free set. In the theorem, take the appropriately scaled indicator. For $`p\mid n`$ write $`H_p=pG`$ and let $`c_p`$ be the mean of $`f`$ there. Write $`\tau_p`$ for the normalized triple integral of $`f`$ inside $`H_p`$, and $`\tau`$ for its triple integral on $`G`$.

We will use $`c_7\le22/39`$. For a single seven the same bound holds for the indicator even before scaling. Indeed write $`C`$ for its density on $`H_7`$ and choose the densest other coset of density $`b`$. Then $`b\ge(7/3-C)/6\ge2/9`$. Two points of this coset and their difference in $`H_7`$ would automatically pass the test at seven. Translate this coset into $`H_7`$ by a representative zero at all other tests, so that the remaining tests are unchanged. By the [rank lemma](../coprime-thirds/rank.md) with parameter thirteen on the resulting three subsets,

```math
L_{13}(C)+2L_{13}(b)\le1,\qquad
L_{13}(x)=\min(13x-1,(13x-1)/12).
```

Thus either $`C<1/13`$ or $`C+2b\le15/13`$, giving the bound. The same argument works with repeated sevens using the [rank extension for untested steps](rank.md#1-stronger-rank-averaging-without-exceptions) in the kernel and using the supports of $`f`$.

Suppose every Fourier coefficient of $`f`$ is at least $`-F`$, where $`F=7/50`$. The Fourier expansion of the triple integral and Parseval give the usual bound $`\tau\ge1/27-2F/9`$. We retain two savings at every tested prime. The $`p-1`$ characters with kernel $`H_p`$ have coefficients summing to $`c_p-1/3`$. With $`u_p=(c_p-1/3)_+`$, their positive coefficients thus contribute at least $`F u_p^2/(p-1)+u_p^3/(p-1)^2`$ above the usual bound. These character families are disjoint, so

```math
\frac1{27}-\frac{2F}9\le
  \sum_{p\mid n}\left(\frac{\tau_p}{p^2}
  -\frac{F u_p^2}{p-1}-\frac{u_p^3}{(p-1)^2}\right).
\tag{1}
```

Here $`\tau\le\sum_p\tau_p/p^2`$ since every triple in the support fails some test.

On each $`H_p`$, every nonconstant Fourier coefficient has magnitude at most $`1/3`$. Indeed it is bounded by the integral of the positive part of a rotated cosine. At order $`m\ge7`$, summing consecutive roots of unity bounds this by $`1/(m\sin(\pi/m))<1/3`$. Thus

```math
\tau_p\le c_p^3+\frac{c_p(1-c_p)}3\le
  \frac19+\frac49u_p+\frac23u_p^2+u_p^3.
```

For $`p=7`$ the resulting bound on the summand in (1) increases on $`0\le u_p\le3/13`$, giving at most $`0.00376`$. For $`p\ge13`$ the cubic term cancels or better. Maximizing the quadratic bounds the summand by

```math
\frac1{p^2}\left(\frac19+\frac{4}{81(Fp^2/(p-1)-2/3)}\right)
  <\frac{0.15}{p^2}.
```

The reciprocal squares of primes one modulo three from thirteen on sum to less than $`0.0141`$, by counting $`13,19,31,37,43,61`$ and bounding the remaining sum by $`1/(6\cdot61)`$. Thus (1) is impossible.

## 3. Restrictions on the rows

Return to a single seven and write $`M=\sum_{j=1}^7d_j\ge7/3`$ and $`C=\sum_{j=1}^7(d_j-g_j)\le22/39`$ as above. We have $`g_7=0`$ and $`d_i\ge g_i\ge d_{i+1}`$ for $`i<7`$. Set

```math
r=1/13,\qquad R=15/13,\qquad
\psi(x)=\min(x,12x-11/13).
```

We will use the following rank inequalities, denoting them by $`R_{ijk}`$ and $`G_{ijk}`$ respectively.

```math
\begin{aligned}
  \psi(d_i)+\psi(d_j)+\psi(d_k)&\le R&& (i+j+k=10),\\
  \psi(g_i)+\psi(d_j)+\psi(d_k)&\le R&& (i+j+k=9).
\end{aligned}
\tag{2}
```

Indeed on a primitive zero-sum triple of positions in $`H`$ the three nonempty rows can sum to zero only by $`0+0+0`$. Cauchy–Davenport thus bounds the sum of their sizes by nine, by deleting zero from one row containing at least two points. With only nonzero entries used at one of the three positions, the sum is at most eight. Hence the associated three sets of positions avoid primitive triples, using symmetry to negate one position. Apply the rank lemma as before, noting $`12L_{13}(x)=13\psi(x)-1`$.

We also have

```math
d_3+g_3\le2/3,\qquad d_2+2d_6\le1.
\tag{3}
```

For the first bound, all primitive additive triples among rows of size at least three have two identical input rows $`\{0,a,2a\}`$ and their negative as output, by the [row test](rank.md#3-a-row-test). Remove the rows of one sign in each pair of opposite such types. Symmetry implies that this costs at most $`(d_3-g_3)/2`$. The remaining set has density at most $`1/3`$ by [the theorem away from seven](../coprime-42/). For the second bound give value one to rows of size at least six and $`1/3`$ to rows of size two through five. Give zero to all others. This is feasible since no primitive triple among rows of size two or greater can meet a row of size six or greater. Its mean is at most $`1/3`$ by the [feasible mean theorem](../coprime-finite-primes/multipliers.md) and the same bound away from seven.

## 4. Many large rows

Suppose $`d_6\ge r`$, so $`\psi(d_i)=d_i`$ through level six. Take the following linear combination of upper bounds.

* Use $`3R_{136}+6R_{145}+4R_{226}`$.
* Add six copies of $`d_3+d_4\le2/3`$ and one of $`d_2+2d_6\le1`$, both from (3).
* Add three copies of $`d_5-d_4\le0`$.

This gives $`9\sum_{j=1}^6d_j\le13R+5=20`$, so $`d_7\ge1/9>r`$. Now $`R_{127}+R_{136}+R_{145}`$ gives $`2d_1+M\le3R`$, proving $`d_1\le22/39`$.

Let

```math
W=2d_1+2d_2+d_3-d_5-2d_6-2d_7.
```

Summing at most seven consecutive seventh roots shows any mixed coefficient has magnitude at most $`W/14`$. In fact a row of size $`j`$ contributes at most $`\sin(j\pi/7)/(7\sin(\pi/7))`$ before averaging the rows, and for sizes one through six these are at most $`(2,4,5,5,4,2)/14`$.

Add $`7R_{127}+3R_{136}+5R_{145}+4R_{226}`$, ten copies of $`d_3+d_4\le2/3`$, four copies of $`d_5-d_4\le0`$, and eleven copies of $`-M\le-7/3`$. We obtain $`2W\le19R-19=38/13`$, giving the asserted bound.


## 5. Few large rows

Suppose $`d_6<r`$. Write $`x=d_1,y=d_2,z=d_3,w=d_4`$ and $`m=x+y+z+w`$. We first show $`z>r`$. Certainly $`y>r`$ by mass. If $`z\le r`$, then $`R_{127}`$ and $`R_{226}`$ give $`12(d_6+d_7)\le4-x-3y`$. Thus $`M\le x+y+3r+(4-x-3y)/12\le2+3r<7/3`$, impossible.

### Excluding a large fourth nonzero level

Suppose $`g_4\ge r`$. Write $`g_4=r+s`$, $`m=28/13-t`$. By $`G_{414}`$ and $`G_{423}`$,

```math
x+w,\ y+z\le14/13-s,
  \qquad x+w,\ y+z\ge14/13-t+s,
  \qquad t\ge2s\ge0.
```

Since $`d_5\le g_4`$, mass gives $`d_6+d_7\ge4/39+t-s`$. By $`R_{127},R_{136},R_{226}`$,

```math
12(4/39+t-s)\le12(d_6+d_7)\le
  \min(4-x+w-m,\ 4-x-3y).
```

The first option with the lower bound on $`x+w`$ gives $`w\ge3/13+5t-11s/2`$. In the second use the lower bound on $`x+w`$ together with $`y\ge16/39+w-t+s`$, from the lower bound on $`y+z`$ and (3). This gives $`w\le3/13-4t+4s`$. As $`t\ge2s`$, both must vanish.

All these bounds are now equalities. In particular

```math
(d_1,\ldots,d_7)=\frac1{117}(99,75,51,27,9,7,5).
```

But $`G_{144},G_{216},G_{315}`$ give $`g_1\le9/13,\ g_2\le17/39,\ g_3\le3/13`$, respectively. With $`g_4=r`$, these give $`C\ge28/39`$, a contradiction. Thus $`g_4<r`$.

### A pure coefficient bound

For $`j\ge5`$ we now have $`d_j<r`$. If $`w\ge r`$, adding $`R_{127},R_{136},R_{145}`$ gives $`12(M-m)\le6-2x-m`$. Since $`z+w\le2/3`$, this implies $`9x+11y\ge44/3`$ and hence $`y\ge17/33`$.

Put $`\phi(u)=\sin(\pi u)/\pi`$. Any pure, nonconstant character has order $`l\ge13`$. Each set of density $`u`$ has coefficient at this character of magnitude at most $`\pi\phi(u)/(l\sin(\pi/l))`$. Indeed for a fixed phase use consecutive roots in order of their projections until all mass has been used. The bound for intermediate densities follows by concavity from the cases of an integral number of roots. Since $`l\sin(\pi/l)/\pi>0.99`$, it suffices to prove

```math
\sum_{j=1}^7\phi(d_j)<0.97<7\cdot0.99\cdot0.14.
\tag{4}
```

For $`w\le r`$, sum $`R_{127},R_{136},R_{235},R_{334}`$ to obtain

```math
2x+2y+4z+12\sum_{j=4}^7d_j\le8.
```

With $`M\ge7/3`$ this implies $`20\le10x+10y+8z`$, so $`y\ge5/9`$. Multiply the display by $`0.17`$ and add $`-1.04M\le-1.04\cdot7/3`$. This yields (4) on using

```math
\phi(u)\le\min(0.751-0.70u,\ 0.520-0.36u,\ u)
```

at $`x,y`$, at $`z`$ and at the remaining positions respectively.

Finally let $`w\ge r`$, so $`g_1,g_2,g_3\ge r`$. Use the following sum of inequalities from (2).

```math
\begin{aligned}
  &3(G_{711}+G_{612}+G_{522})+
    7(G_{117}+G_{126}+G_{225})\\
  &\qquad{}+G_{414}+2G_{423}
    +22G_{144}+29G_{234}+5G_{324}.
\end{aligned}
```

Add thirty-one copies of $`z+g_3\le2/3`$, thirty-six of $`C\le22/39`$ and eighty-six of $`-M\le-7/3`$. All the $`g`$ variables cancel, giving

```math
-33x-20y+12z+29w+34\sum_{j=5}^7d_j\le-378/13.
```

This implies (4) using the five lines, in that order, of

```math
34\phi(u)\le\min\left(
  33.06-33u,\ 22.76-20u,\ 5.51+12u,\ 0.58+29u,\ 34u
\right).
```

For example the claimed linear bounds for $`\phi`$ can be checked by taking tangents at the points listed in [the checker](spectrum.py), using Taylor bounds for sine and cosine. This completes the proof.

## 6. The sequential version

Suppose now that $`n=7h\to\infty`$, $`\gcd(h,42)=1`$, and each bounded prime two modulo three is eventually absent. Allow symmetric $`A`$ of density $`1/3-o(1)`$ or larger with $`o(n^2)`$ primitive triples. By [uniform removal](../coprime-finite-primes/primitive-removal.md) and intersecting with negatives, first delete $`o(n)`$ points to remove all such triples. This changes every density and Fourier coefficient used here by $`o(1)`$.

The rank bounds are unchanged eventually. The quotient bound away from seven becomes $`1/3+o(1)`$ by its general comparison-prime statement. For the first part of the proof, scale down only when necessary to obtain mean $`1/3+o(1)`$ and note that primes two modulo three contribute $`o(1)`$ to the sum of reciprocal squares. Every estimate with a fixed prime changes by $`o(1)`$, and truncating the sum of reciprocal squares makes the tail uniformly negligible. In particular the strict numerical margin in (1) still forces some coefficient below $`-0.14`$.

On a subsequence with limiting row densities, all the inequalities of §§3–5 hold for the limiting densities. If the limiting $`d_6`$ equals $`1/13`$, §4 would give limiting $`d_7\ge1/9`$, impossible. The two cases are therefore separated. In the second case the limiting bound on nonconstant pure coefficients is at most $`0.97/(7\cdot0.99)<0.14`$. In the first their mixed counterparts are at most $`19/182`$ in the limit. These are necessary conditions. They do not rule out a mixed direction in the second case or a pure one in the first.
