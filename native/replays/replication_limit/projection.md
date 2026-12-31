# Reduction to bounded depths and multipliers

Use the notation in the [main proof](blueprint.md). In this page H denotes omitted indices q. The corresponding depth is $`d=N-q`$. Write $`V_D`$ for the race retaining only a subset D of the changes with one chosen insertion per site. Its threshold stays $`1/N`$. All costs are in units of $`P=N^2p_N`$.

## P1 [THM_REPLICATION_UNPAIRED]

Pair a site if an insertion $`Qtq`$ has integer $`t\ge2`$ with $`td<N/2`$. Choose the least such t. It determines $`d<N/4`$, and the insertion determines $`t=\lceil tq/N\rceil`$, so the partners are distinct. If u sites are unpaired there are exactly u unchosen insertions, including every insertion outside $`Q\mathbb Z`$. Assume $`P\le K_0m^2`$ for fixed $`K_0`$. At $`u>0`$ the unpaired theorem with $`j=u,k\le u`$, dropping its nonnegative depth term in the exponent, gives

```math
(K_0+12)m^2\ge P+12mu\gg u^2\log(eN/u)\exp(-(\log\log\log N)/u).
```

The factor after $`u^2`$ diverges. For $`u\le\sqrt N`$ it is at least a constant times $`\log N/\log\log N`$. For larger u the exponential tends to one and $`u=o(N)`$. Thus $`u=o(m)`$, including sequences on which u sometimes vanishes.

## P2 [P1, THM_REPLICATION_CENTERS]

Write each insertion in Q units as reduced $`a/b,\ b\mid Q`$. At paired q the central cost in OBJ_REPLICATION_CENTRAL is

```math
c_q=N^2C_q=\frac{2N}q\sum_{d\le F<N,\ (F,q)=1}
{\mathbf{E}}(d/F-D_q)_+,\qquad
D_q=\max_{q\mid a,\ b\mid Z} bq/a,
```

where Z is uniform modulo Q. No original multiple is retained. The largest contribution with $`b=1`$ is $`1/t`$. The sum of these costs over paired sites is at most $`(K_0+12)m^2`$.
For each fixed integer $`A\ge2`$, each nonintegral row charges $`1/b`$ at q with $`q\mid a,\ a/q<Ab`$. Fewer than Ab integer quotients qualify. The total charge is at most $`Au=o_A(m)`$. Outside $`o_A(m)`$ sites, with probability at least half all nonintegral contributions are at most $`1/A`$, by the union bound.

## P3 [P2, LEM_SHELL_TOWER]

Fix $`0<\alpha<1/4`$. Discard sites with $`c_q>K_1m`$, where $`K_1=(K_0+12)/\alpha`$, at cost at most $`\alpha m`$ sites. Discard P2 exceptions at $`A=2`$. On each remaining paired site,

```math
U(d)=\#\{d<F<5d/4:(F,q)=1\}\ll_\alpha m
```

since $`d/F>4/5`$ and $`D_q\le1/2`$ with probability at least half. With $`X=\exp((\log m)^4)`$, the shell lemma at $`i=m`$ leaves at most $`1+\log^*N=o(m)`$ such d above X. Discard them. This is the only use of the hypothesis on iterated logarithms.

## P4 [P3, LEM_PREFIX_SIEVE]

Discard $`d<\alpha m`$. All remaining q lie in an interval of length X. Pad to m distinct positive integers in that interval, moving its left endpoint to 1 if necessary. Put $`Y=(\log m)^8`$ and $`B(q)=\prod_{p\mid q,p\le Y}p/(p-1)`$. The prefix sieve with fixed integer $`K\ge2/\alpha`$ gives $`U(d)\ge d/(8B(q))`$ off $`o_K(m)`$ sites. The shell length is $`d/4`$, its upper endpoint is five times that length and is at most KX. Thus $`d\le D_1m B(q)`$ for a fixed $`D_1`$.
On any interval of length L one has $`\sum B(q)^2\ll L+1+Y^2`$. Expand in squarefree divisors with factors $`c_p=(p/(p-1))^2-1`$. The length coefficient is bounded by $`\prod_p(1+c_p/p)<\infty`$ and the rounding coefficient by $`\prod_{2\le j\le Y}(j/(j-1))^2\le Y^2`$.
For $`2^jB<B(q)\le2^{j+1}B`$ use the whole possible depth interval of length $`2^{j+1}BD_1m`$. Sum the second moment bounds divided by $`(2^jB)^2`$ over $`j\ge0`$. The result is $`O(D_1m/B+(1+Y^2)/B^2)`$. For B large, at most $`\alpha m`$ sites are lost. The rest have $`B(q)\le B,\ \alpha m\le d\le Cm`$ with fixed $`C\ge D_1B`$.

## P5 [P2, P4, LEM_PREFIX_SIEVE]

Take a large fixed integer T. Use P2 at $`A=T`$ and the prefix sieve at fixed $`K\ge T+2/\alpha`$. If $`t>T`$, with probability at least half $`D_q\le1/T`$. Every full dyadic block $`(F_0,2F_0)`$ starting at d and lying in $`[d,Td/2]`$ contains at least $`F_0/(2B)`$ units outside a common $`o_K(m)`$ exception set. The entire range is eventually below N and below KX. On the event above, each unit contributes at least $`d/(4F_0)`$ before the prefactor. Consequently $`c_q\ge\lfloor\log_2(T/2)\rfloor d/(8B)`$, contradicting $`c_q\le K_1m`$ for large fixed T. Given $`\delta>0`$, choose $`\alpha`$ small enough that at most $`\delta m`$ sites altogether are unpaired, too deep or have $`t>T`$, eventually. C and T depend on the price bound and $`\delta`$ only.

## P6 [P1–5, THM_REPLICATION_CELLS, THM_REPLICATION_CENTERS]

Keep the sites D passing the three tests and their chosen partners, restoring all other originals and discarding the other $`s=m-|D|\le\delta m`$ rows. A strict time of $`V_D`$ has an original failure at a member of D by spacing. For a fixed q in D use the reflected charts $`x=Qt_{\mathrm{time}}\bmod1=(h+z/N)/q,\ 0<z<1,\ (h,q)=1`$. Set $`d\le F<N,\ hF=-1\bmod q`$. Strict singles require $`1/t<z<d/F`$, hence $`F<td\le TCm`$. Pairs require another member of D as F. Each F contributes at most $`2N/q<3`$ per unit z. Thus the entire cost with q failing is at most $`3(TC+1)m`$. All lifts of each surviving x clear $`V_D`$.

A discarded row can remove at most 12 per q by nonzero residuals, from [U4](../replication/chair/scattered/blueprint.md). A zero residual requires $`q\mid a,\ z\le bq/a`$, hence $`a/q<bt`$. This excludes integral rows since t was chosen least. For a nonintegral row, the lift cost fraction is $`1/b`$, and the integers $`l=a/q`$ satisfy $`0<lN-a=ld<bN/2`$. There are at most b possibilities. Summing gives

```math
P(V_D)\le P(V)+12ms+3(TC+1)mu.
```

Only u is multiplied by a cutoff-dependent constant.

## P7 [P6]

Fill the s unused slots at distinct unused depths through m, all with doubles. These insertions are legal and distinct by the ceiling rule. Any new success requires an additional original failure at one such depth. At each, singles have $`F<2d`$ and cost at most $`3m`$, pairs cost at most $`3m`$ by the same chart count. The resulting bounded race differs by at most s replacements of omissions and s replacements of insertions. Its cost is bounded by

```math
P_{\mathrm{bounded}}\le P(V)+18\delta m^2+o_{C,T}(m^2).
```

This controls the increase only. [Independent reconstruction](reduction/blueprint.md) Steps 11–15 give a second proof using a designated site and show why monotonicity can fail.
