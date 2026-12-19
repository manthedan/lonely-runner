# Normalizing at an ordered pair in the adèles

[Statement and proof index](README.md)

## 1. Scope

Let $`G=\mathbb R\times\mathbb A_f`$, with Haar measure $`dz`$ giving $`[0,1]\times\widehat{\mathbb Z}`$ volume one. Consider a locally finite point process $`X`$ on $`G`$ with auxiliary labels in a standard Borel probability space $`(B,\sigma)`$. Require invariance under all translations of $`G`$ and the dilations by positive rationals, which fix labels. Suppose the factorial pair intensity is

```math
c^2\,dx\,dy\,\sigma(db)\sigma(db')
```

with $`0<c<\infty`$. We use ordered pairs. In the speed model these hypotheses apply directly to a sublist with a common valuation profile and unit speed tags in the coordinates used as positions, subject also to simplicity and local finiteness. Projecting arbitrary root clusters or an arbitrary family of nonunit tags to this model needs separate justification.

Call a difference $`d\in G`$ regular if all its coordinates are nonzero. Haar almost every difference is regular. For an ordered pair $`x,y`$ write $`d=y-x`$ and form the following counting measure

```math
Y_{x,y}=\sum_{(z,b_z)\in X:\ (z-x)/d\in G}
\delta_{((z-x)/d,b_z)}.
```

Division here is coordinate by coordinate, and membership in $`G`$ is part of the test. In particular the two distinguished points are retained at 0 and 1. The measure is locally finite since $`r\mapsto x+rd`$ is continuous on $`G`$. Use its usual counting sigma field. By exhaustions over compact windows and the nonzero-coordinate tests the construction is measurable. On the null exceptional pairs take an arbitrary convention.

**Pair law.** Under the measure summing over ordered pairs and then taking expectation, conditional on $`x,y,b_x,b_y`$ the law of $`Y_{x,y}`$ depends only on $`b_x,b_y`$ and the sign of $`d_\infty`$. This includes the joint law of all compact restrictions and requires no bound on the third factorial moment.

The substantial point is that the image in this statement is locally finite, even though division by $`d`$ on the whole of $`G`$ generally makes no sense. Independent Haar points give no further image points almost surely. For fixed compact restrictions on the three positions, use integer finite coordinates after a common dilation. For all large primes $`p`$ the event $`x=y\ne z`$ modulo $`p`$ has probability $`(1-1/p)/p`$ independently. Almost surely it happens for infinitely many primes. Product Haar measure of triples with ratio in $`G`$ is zero.

## 2. A one-variable ergodicity argument

An essentially bounded measurable function $`F`$ of $`d\in G`$ invariant almost everywhere under positive rational dilations is constant on each of the two real signs. Here is a direct proof using the prime number theorem for fixed arithmetic progressions, as in the existing two-prime argument.

It suffices to prove this for $`s=d_\infty>0`$ and $`a=d_f\in\widehat{\mathbb Z}`$, since integer dilations exhaust the finite adèles. Put $`H=\widehat{\mathbb Z}`$. Fix a continuous compactly supported function $`g`$ on the positive real axis, an integer $`m\ge1`$, and a residue $`u`$ modulo $`m`$. Write

```math
J(g,u)=\int g(s)1_{a\equiv u\pmod m} F(s,a)\,ds\,da
```

on this restricted domain. For any $`t>0`$ and any unit $`v`$ modulo $`m`$ we claim

```math
J(g,u)=J(t^{-1}g(\,\cdot\,/t),vu).
```

Indeed fix $`\epsilon>0`$ small and choose disjointly spaced blocks indexed by integers $`j`$ with $`P_j=D^j`$, $`D>2`$. In each block match primes $`p\equiv1\pmod m`$ in $`[P_j,(1+\epsilon)P_j]`$ with primes $`k\equiv v\pmod m`$ in $`[tP_j,(1+\epsilon)tP_j]`$. Match without repetition on each side, using the smaller count. The sums $`L=\sum_p1/p`$ over the matched primes diverge by the prime number theorem for arithmetic progressions. Also $`k/p=t(1+O(\epsilon))`$. Throughout $`H`$, the functions $`\sum_p1_{a\in pH}`$ have mean $`L`$ and variance at most $`L`$ under Haar probability. The corresponding weighted sum $`\sum_k(k/p)1_{a\in kH}`$ has mean $`L`$ and variance $`O_t(L)`$. Thus inserting either sum divided by $`L`$ costs $`o(1)`$ in either bounded integral as the number of blocks tends to infinity. In the first integral with the unweighted sum use the substitution $`(s',a')=(k/p)(s,a)`$ in each term. This preserves ambient Haar measure, sends $`pH`$ onto $`kH`$, replaces $`u`$ by $`vu`$, and keeps $`F`$ unchanged. On the common compact set of real supports, $`g((p/k)s')`$ differs from $`(k/p)t^{-1}g(s'/t)`$ by a quantity tending uniformly to zero with $`\epsilon`$. After integration the normalized error still tends to zero, proving the claim.

Taking $`v=1`$ shows that every finite-residue projection of $`F`$ is constant in positive real time. Taking $`t=1`$ gives invariance under all unit multipliers on each residue. Consequently on this domain $`F`$ depends only on the sequence $`(\nu_p(a))_p`$ almost surely. Invariance under multiplication by any prime now makes it independent of that prime's valuation. More explicitly these valuations are independent geometric variables with strictly positive mass at every nonnegative integer, and replacing any chosen valuation by its successor preserves the value almost everywhere. Apply this to every finite set of valuations, then use the tail zero-one law. This proves the asserted constancy.

## 3. Conditional law and rerooting

For any bounded measurable test of $`Y_{x,y}`$ take its conditional expectation under the pair measure. Translation invariance removes $`x`$ with $`d`$ fixed, by using the countable dense subgroup of translations and the continuity of translations on locally integrable functions. Positive rational dilations then make the expectation invariant in $`d`$. This holds for almost every pair of labels simultaneously for a countable generating family of tests, so §2 gives the pair law.

There is also a change-of-pair identity. Write $`\mathcal I=G^\times`$ for the idèles, having nonzero coordinates and finite units at all but finitely many primes. Use both signs in the pair law, and average over the two labels. Let $`\mathcal Y_+`$ and $`\mathcal Y_-`$ denote the resulting laws. Write

```math
|r|_G=|r_\infty|\prod_p|r_p|_p
```

for $`r\in\mathcal I`$. For any nonnegative measurable test $`f`$ of a sign, the marked configuration and a third distinguished location, one has

```math
\sum_{\sigma=\pm}\int\sum_{r\in Y\cap\mathcal I,\ r\ne1}
f(\sigma,Y,r)\,d\mathcal Y_\sigma(Y)
  =
  \sum_{\sigma=\pm}\int\sum_{r\in Y\cap\mathcal I,\ r\ne1}
  \frac{f(\sigma\operatorname{sgn}(r_\infty),Y/r,1/r)}{|r|_G}
\,d\mathcal Y_\sigma(Y).
```

Here the locations in $`Y`$ carry their labels, and division by $`r`$ transports those labels. To see the identity, start with the triple sum testing $`f`$ on the pair $`x,y`$ and third point $`z`$. Insert finite-volume cutoffs on $`x`$ and $`y-x`$, choosing the latter to have volume one on either sign. Swap $`y,z`$. In the rerooted coordinates the second cutoff is on $`r(y-x)`$, and integrating over $`y-x`$ now gives $`|r|_G^{-1}`$ since the pair law is constant on each sign. The restriction to $`\mathcal I`$ makes $`Y/r`$ exactly the normalized configuration of the new pair. This argument allows infinite values by nonnegativity.

## 4. Finite normalized selections beyond the adelic ratios

The preceding argument has a useful converse. Write

```math
P=\mathbb R\times\prod_p\mathbb Q_p
```

with its product Borel structure. Coordinatewise ratios always belong to $`P`$. Let a measurable rule at an ordered pair select a finite sublist of the other points almost surely for the pair measure. Suppose the rule is equivariant under translations and positive rational dilations. Then every selected ratio belongs to $`G`$ almost surely.

Indeed the finite marked list of ratios in $`P`$ is a standard Borel random variable invariant under those transformations. As in §3 its conditional law given the two endpoints and their labels is independent of the difference on each sign, given the labels. But for fixed $`r\in P\setminus G`$, Haar almost every regular $`d`$ satisfies $`rd\notin G`$. On each fixed compact denominator window, there are infinitely many primes at which $`r`$ has a pole and $`d`$ is a unit. Fubini's theorem for the independent finite list gives the result. It also holds for countably many finite rules. There is no use of a measurable ordering of an arbitrary dense countable set of ratios.

For example, outside a null set every triple has distinct real locations by the pair law, so a real ratio prescribed by the ordered pair of labels can pick at most one point. It must have adelic ratio. More generally, if a Borel subset of $`P`$ times the label space, depending measurably on the endpoint labels and sign, contains only finitely many normalized candidates on an event, select all of them on that event and none elsewhere. Thus the existence of even one ratio outside $`G`$ there forces infinitely many such ratios there, by applying the rule to the nonadelic part. The same argument holds for finite selections depending on the complete process in an equivariant way, including any jointly invariant auxiliary data transformed with the process.

If the adjacency rule for selecting a third point works in all three choices of the pair, with finitely many choices in each, then every pair-normalized ratio $`r`$ has $`r,1-r\in\mathcal I`$. This follows by applying the result also to the two reciprocal ratios and using the regularity of all differences.
