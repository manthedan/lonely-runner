# Imposing all the divisibility conditions

[Main results and proof index](README.md)

## 1. Normalizing the speeds

Use the [theorem's notation](README.md#1-statement). First delete the common exceptional labels at cost $`o(1)`$ in uncovered measure. By [polynomial normalization](../fixed-height/README.md) retain one almost covering sublist $`U`$ with every label of the form $`q u`$, $`u\le N^C`$, for an absolute $`C`$ and a common positive integer $`q`$. Take $`W,H`$ in [the product estimate](products.md#2-restricting-the-multipliers) with $`C+1`$ and choose $`A`$ so large that $`R_N>H^7`$. We keep the original labels $`qu`$ in the congruences. Only the normalized integers $`u`$ need to have bounded size.

## 2. Exact divisibility

In the exact case, for a single $`g`$ use [the single-modulus transfer](transfer.md#1-a-single-modulus). Its reciprocal sum is empty eventually since all outside orders exceed $`R_N`$. Thus the multiples still almost cover and there are more than $`0.51N`$ of them. This applies to any sequence of chosen $`g`$ and also on any current almost covering sublist of $`U`$. In particular the family is finite for large $`N`$, since otherwise a modulus dividing none of the finitely many labels could be chosen along a subsequence.

Starting at $`U`$, choose successively any $`g\in\mathcal G`$ for which some current label is not a multiple, and delete all such labels. Let $`G`$ be the least common multiple imposed so far, initially one. The normalized integer $`G'=G/\gcd(G,q)`$ divides every surviving $`u`$. At a step deleting $`qu`$ it increases by a factor of at least $`d_{qu}`$. Indeed the new value is the least common multiple of $`G'`$ and $`g/\gcd(g,q)`$ by prime valuations. The latter modulus divided by its gcd with $`u`$ is $`d_{qu}`$, and $`G'\mid u`$ before the step.

This factor always exceeds $`R_N`$. If any deleted label $`v`$ has $`h(v)\le J`$ then $`d_v>NR_N/J>N`$ by (2) of the theorem applied to $`d_v\mathbf b`$ using the relation for $`v`$. As $`G'\le N^C`$ whenever the current list is nonempty, there are at most $`O_C(1+L/\log R_N)`$ steps even if the final list is empty. Only $`O_C(1)`$ of them delete any label with $`h(v)\le J`$. At these latter steps use the single-modulus result.

For any other step let $`\mu N`$ be the number of deleted labels, so $`\mu\le1/2-\epsilon`$ by the theorem's count (1). Write $`p,p'`$ for the avoidance before and after the step. Then

```math
(1-2\mu)p'\le p+O(W^{-1/2}).
```

Indeed test the union of hits from the deleted labels against the holes after the step, which depend only on $`gt`$. In [the projection argument](projection.md#2-labels-without-a-very-short-relation) we now need just frequencies $`av`$ divisible by $`g`$, so $`d_v\mid a`$. This gives $`O(Y/H)`$ possible nonzero multipliers per label. The same Parseval bound costs $`O(W^{-2})`$ and the total Fejér error is $`O(N\log Y/Y)=O(W^{-1/2})`$. The constant terms give $`2\mu p'`$.

In any run of these steps the product of the factors $`(1-2\mu)^{-1}`$ is bounded by $`\exp(O_\epsilon(1))`$, since $`\sum\mu\le1`$ by disjointness of deletions. Also the total of all step errors tends to zero by the step count. Thus each such run preserves almost coverage. There are boundedly many runs and boundedly many remaining steps. Apply the single-modulus statement along any subsequences on which the latter steps occur. This proves almost coverage for the final list, which therefore is nonempty. It is contained in $`V\cap Q\mathbb Z`$.

## 3. Orders with small prime factors

In the second case let

```math
E=\prod_{p<P}p^{\lfloor\lambda^3/\log p\rfloor}.
```

We first show for any $`g\in\mathcal G`$ that $`U`$ has more than $`0.51N`$ multiples of $`g/\gcd(g,E)`$ eventually. Fix any sequence of these moduli. Write $`d_v^{(0)}=g/\gcd(g,v)`$ for initial orders and define

```math
b(v)=\max_{p<P}\nu_p(d_v^{(0)})\log p,
```

where $`p`$ ranges over primes. As in [the divisor transfer](../fixed-height/fibers.md#1-exposing-a-divisor), choose $`T\in[\lambda^3/2,\lambda^3]`$ so that only $`o(N)`$ labels have $`T<b(v)\le T+6\lambda`$, by averaging. Delete them and put

```math
D=\gcd\left(g,\prod_{p<P}p^{\lfloor T/\log p\rfloor}\right),
  \qquad G=g/D.
```

Then $`D\mid E`$ and $`G`$ is a multiple of $`g/\gcd(g,M_N)`$. Thus nonvanishing (2) of the theorem holds at $`G`$. The count of outside labels with relation height greater than $`J`$ cannot increase on passing to $`G`$, since all the original congruences remain true.

We verify the reciprocal sum [in the transfer condition (2)](transfer.md#1-a-single-modulus). The orders at $`G`$ are

```math
d=d_v^{(0)}/\gcd(d_v^{(0)},D).
```

If $`d`$ has a prime factor below $`P`$ then $`b(v)>T`$, hence $`b(v)>T+6\lambda`$. Thus $`d`$ contains a power exceeding $`L^6`$ of some prime below $`P`$. The sum of reciprocals of all distinct such orders through $`M H\le N^2`$ is bounded by $`P(1+2L)/L^6=o(1)`$, summing multiples of the first power exceeding $`L^6`$ for each small prime.

All orders divide $`G'=G/\gcd(G,q)`$ because the labels are $`q u`$. If there is any order $`d\le M H`$ then $`G'\mid d u`$ at its label, so $`G'\le N^{C+2}`$. Therefore

```math
\sum_{\substack{p\mid G'\\p\ge P}}1/p=o(1).
```

Indeed the dyadic prime bound between $`P`$ and $`L`$ gives $`O((1+\log(L/P))/\log P)=o(1)`$, and there are $`O_C(L/\log L)`$ prime factors above $`L`$. Thus even summing over all divisors of $`G'`$ greater than one supported on primes at least $`P`$ costs at most

```math
\prod_{\substack{p\mid G'\\p\ge P}}(1-1/p)^{-1}-1=o(1).
```

This proves the required reciprocal sum. The single-modulus transfer at $`G`$ now gives more than $`0.51N`$ multiples of $`G`$, hence at least as many multiples of $`g/\gcd(g,E)`$.

## 4. Combining the relaxed divisors

The preceding conclusion holds simultaneously for all $`g\in\mathcal G`$ eventually, since any failure would allow a sequence violating it. This proves finiteness as each $`g`$ must divide $`Ev`$ for some $`v\in U`$.

Apply [the simultaneous majority theorem](../fixed-height/simultaneous.md) to $`U`$ with the family of divisors $`g/\gcd(g,E)`$ and any speed cutoff above the whole list. Use that theorem with loss $`E`$ in place of $`M_N`$. To see that this change is allowed, keep $`J_*=\lceil\lambda^{3/2}\rceil`$ in its proof and use per step

```math
E_*=\prod_{p<P}p^{\lfloor\lambda^3/(J_*\log p)\rfloor}.
```

In the proof's divisor exposure take $`T\in[\lambda^3/(2J_*),\lambda^3/J_*]`$. The discarded strip still costs $`O(NJ_*/\lambda^2)=o(N)`$ labels and still leaves a prime power exceeding $`L^6`$ whenever a small prime remains. We have $`E_*^{J_*}\mid E`$. The rest of the proof uses the same ordering argument and bounds.

The least common multiple of the divisors in this application is $`Q/\gcd(Q,E)`$. The resulting sublist of multiples of $`Q/\gcd(Q,E^2)`$ still almost covers. As $`E^2\mid M_N`$, this proves the second assertion.
