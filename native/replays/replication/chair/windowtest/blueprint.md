# Approximating the actual set of good times

> **Open proposal.** These steps were outside the independent reviews. See the [scope of the evidence](../../blueprint.md).

Independent chair reconstruction, 31 December 2026. This version uses the finite assignment idea from [L2](../layers/blueprint.md) to extend [A3–7](../beyond/blueprint.md) to arbitrary patterns. The new parts are research drafts awaiting review. [Selecting times](local.md) and [adding translated tests](strips.md) use this set comparison. [Scope and checks](sources.md) records dependencies.

## W1. Family and units

Let $`m\to\infty,\ m=o(N),\ m\le L\le Cm`$, C fixed. From $`Q[1,N-1]`$ remove the m entries $`Qq`$, $`q\in H\subseteq[N-L,N-1]`$. Insert m distinct positive integers outside the original progression, without any height bound. The resulting list V has $`N-1`$ speeds. Write

```math
S(V)=\{t\bmod 1:\|vt\|>1/N\ \forall v\in V\},\qquad
\mu(E)=N^2|E|/m^2,\qquad \Pi=\inf_V\mu(S(V)).
```

Here Q is any positive integer. The factor of two in A's normalization is absent. Let $`\Pi_T`$ restrict V to one insertion $`Q t_q q`$ at each q, $`2\le t_q\le T`$ integral. Always take the integer $`T\ge3`$ fixed before sending m to infinity. These are distinct legal speeds as soon as $`TL<N`$. We obtain

```math
0\le\Pi_T-\Pi\le O_C(1/\log T)+o_{C,T}(1).
\tag{W}
```

The second term vanishes at fixed T uniformly in the other data. No lower bound on the infimum is assumed.

## W2. Cells, including double failures

Use $`x=Qt\bmod1`$. Discard finitely many endpoints. Spacing of $`0,x,\ldots,(N-1)x`$ forces at least one original failure. Upon clearing the retained speeds its closest fraction $`h/q`$ is reduced, since any proper denominator is below $`N/2`$ and retained. Orient it as $`x=(h+z/N)/q,\ 0<z<1`$, or reflect. Put $`d=N-q`$ and choose $`d\le F<N,\ hF\equiv-1\bmod q`$. The interval for F has exactly q integers.

Any second original failure has residual $`vh-qj'=-1`$ and $`vz\ge d`$, so only F can give it, with opposite sign. The other possible representative $`F-q<d`$ cannot. Thus singles have $`0<z<d/F`$, with weight $`1/(Nq)`$ on each sign. Pairs have $`F\in H,\ d/F<z<1`$. Take $`F>q`$ and both signs, once per unordered coprime pair. Their total length per pair is at most $`3/N^2`$. This is [X2](../switch/blueprint.md).

Let $`\mathcal W_T`$ include all pairs and the singles with $`F\le TL`$. Every bounded assignment in W1 clears only there since its own speed fails for $`z\le1/T`$. All doubles leave length at most $`3L/N^2`$ on the singles of each q by $`F<2d`$. In particular $`\Pi_T=O_C(1)`$.

## W3. The cost of one insertion

Write its ratio to Q in lowest terms $`a/b,\ b\mid Q`$. On positive lifts $`t=(j+x)/Q`$ a hit needs $`f=ah-qj'`$ with $`|Nf+az|\le bq,\ b\mid aj+j'`$. Reflection gives the same estimate. For $`f\ne0`$, put $`g=(a,q)`$. At most $`2(bq+a)/(Ng)`$ nonzero multiples of g occur, each with at most g choices of h. Each choice costs at most $`\min(1/(Nqb),2/(Na))`$ per sign after averaging j. Hence the nonzero cost is at most $`12/N^2`$ per q, using the whole strip.

A central hit $`f=0`$ requires exactly $`q\mid a,\ b\mid qj+h,\ z\le bq/a`$. Assign the row to one q dividing a if possible, giving priority for an integral row to $`a=\ell q,\ \ell d<N/2`$. In this last case $`\ell=\lceil a/N\rceil`$, so the preference is unique. The distinct integers $`a/q`$ span an interval of length at most $`aL/(N-L)^2`$, and central cost per q is at most $`4/a`$ by the lift fraction and z range. Thus all central hits away from the assigned q together cost at most $`16L/N^2`$. These bounds require only $`4L<N`$.

## W4. A comparison in absolute integral

Mark the holes having an integral multiplier in $`[2,T]`$, keeping the smallest. They use distinct rows at large N. Write u for the number unmarked and k for the number of nonintegral rows. Form R from the unmarked holes and all sites assigned a nonintegral row. Then $`k\le u`$ and $`r=|R|\le2u`$. Keep the chosen multiplier outside R and put doubles on R to obtain $`\widehat V`$.

Let $`E_q`$ consist of the original singles of q avoiding all central hits of the original insertions, on their actual lifts. Then

```math
\int\left|1_{S(V)}-1_{S(\widehat V)}-\sum_{q\in R}1_{E_q}\right|\,dt
  \le100rL/N^2. \tag{1}
```

On R singles pay $`12mr/N^2`$ for nonzero hits and $`3rL/N^2`$ for the projected length. For pairs touching R pay $`3rm/N^2`$. Elsewhere each of at most r dropped rows costs at most $`28L/N^2`$ by W3 because its assigned central hit is covered by the smallest multiplier if relevant. Each new row costs at most the same amount since assigned in R. The estimates sum to less than the displayed allowance. The argument bounds error on every measurable selection of times by the same absolute allowance.

## W5. What the unmarked sites contribute

At least $`u/2`$ unmarked sites receive at most one assigned nonintegral row, since $`k\le u`$. Call this subfamily U. On their singles take $`1/T<z<d/F`$, so $`F<Td`$. Exclude just the congruence $`b\mid qj+h`$ when there is such a row, using reflected lifts on the other sign. Call this union D. At most half the lifts of each interval are excluded since $`(b,q)=1,\ b\ge2`$. No integral central hit can occur in that range. Central hits from other nonintegral rows cost at most $`16kL/N^2`$ by W3. In particular

```math
\mu(S(V)\cap\mathcal W_T\cap I)
\ \ge\ \mu(S(\widehat V)\cap I)+\mu(D\cap I)-216C u/m \tag{2}
```

for **every** measurable I, by (1). This argument needs no association inequality or independent choices across q.

## W6. A uniform lower bound

Put $`b_T=\log T+1/T-1,\ w_q=\prod_{p\le L,\ p\mid q}(1-1/p)`$ over primes. At fixed T,

```math
\sum_{d=1}^{L}\left|
\sum_{d\le F<Td,\ (F,N-d)=1}(d/F-1/T)-b_Td\,w_{N-d}
\right|=o_{C,T}(m^2).
```

For fixed prime cutoff B, residue counting against a monotone weight gives the truncated formula with $`O_B(1)`$ error per d. Primes $`B<p\le TL`$ discard at most $`\sum_p(1+L/p)(1+TL/p)\ll_{C,T}m^2/B+m\log(2m)`$ pairs. The mean error from truncating w is $`O_C(1/B+\log(2m)/m)`$. Send B to infinity.

With mass $`1/m`$ per d the scores $`d w_{N-d}/m`$ have, along $`L/m\to c`$, limiting measure given by $`xW`$, with $`dx`$ on $`[0,c]`$ and independent $`W=\prod_p(1-1/p)^{X_p}`$, $`X_p`$ independent Bernoulli of mean $`1/p`$. This follows first for finitely many primes by the Chinese remainder theorem, then by the mean bound just proved. Since $`A=\mathbb E(1/W)=\prod_p(1+1/(p(p-1)))<\infty`$, W is positive almost surely and this measure has continuous distribution with mass at most As below s. The empirical upper bound $`As+o(1)`$ holds uniformly in s by monotonicity and compactness, hence also uniformly before taking the subsequence.

Drop scores below $`u/(4Am)`$ in U. At least $`u/4-o(m)`$ remain. Both signs and half the lifts therefore give

```math
\mu(D)\ge b_T(u/m)^2/(16A)-o_{C,T}(1). \tag{3}
```

## W7. Consequences and limits

Apply (2) on the whole circle and use (3). Minimizing the quadratic in $`u/m`$ proves (W). Bounded global price implies $`\limsup u/m=O_C((\log T)^{-1/2})`$ with dependence also on the price bound. For a sequence within $`o(1)`$ of the infimum this improves to $`O_C(1/\log T)`$, since the projected price is at least the infimum. In either case the proportion of nonintegral rows tends to zero. For near minimizers, (1) and $`\mu(S(\widehat V))\ge\Pi`$ also imply

```math
\limsup\mu(S(V)\mathbin{\triangle} S(\widehat V))=O_C(1/\log T).
```

For the consecutive and even patterns substitute the respective fixed-T stability inputs [D](../consecutive/blueprint.md) and [B](../beyond/contacts.md). If the prescribed speed is absent in a positive fraction of positions, for large fixed T the projected list still disagrees on a positive fraction. The uniform fixed-T price gap contradicts (2). Then [A7](../beyond/blueprint.md) or its consecutive counterpart gives the extra central condition and the converse. See [the precise qualification](boundary.md).

The bounded reduction is useful even if both special evaluations are withdrawn. It does not by itself identify $`\Pi`$ or prove $`\Pi>0`$ for arbitrary omissions.
