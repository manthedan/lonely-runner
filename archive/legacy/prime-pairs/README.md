# How prime factors in high Lonely Runner triples fit together

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

For a short integer relation on three speeds, one can ask which integers occur as the coefficient at the last speed when the first two speeds are fixed. Above normalized height $`N^{5/2+\delta}`$, almost every such coefficient, in a reciprocal-weighted sense, contains a large prime. This conclusion requires **no prescribed weights, hit scores or coverage hypothesis**. When all three divisor estimates from the Lonely Runner application are available, we give a constraint on every pair of primes and a common multiple bound on the remaining factors across different relation heights.

## 1. Statements

Use a set of at most $`N`$ distinct positive integers at most $`N^C`$, where $`C`$ is fixed. On ordered triples of distinct speeds consider primitive relations

```math
ax+by+cz=0,\quad abc\ne0,\qquad
G=\gcd(x,y,z),\quad N^\mu=\max(x,y,z)/G,\quad
h=\max(|a|,|b|,|c|)=N^\alpha.
```

Assume $`N^\kappa\le h\le N^{1+o(1)}`$ for some fixed $`\kappa>0`$, and that each coefficient magnitude is $`hN^{o(1)}`$, the two largest speeds agree up to subpower factors and every pair gcd is $`G N^{o(1)}`$. All comparisons are uniform in both directions. Fix $`\delta>0`$ and work throughout with $`\mu>5/2+\delta`$. There is at most one primitive relation here up to sign and reordering, as the cross product of two independent ones would have maximum magnitude at least $`N^\mu`$.

**Distinct coefficient values.** Fix $`\epsilon>0`$. For each $`x,y`$, collect all distinct $`j=|c|`$ with at least one such completion violating the lower bound

```math
\log_N P^+(j)>
  \max\big(\mu-1-\alpha,\,2\mu/3-1\big)-\epsilon,
```

where $`P^+`$ denotes the largest prime factor.
Call this set $`\mathcal C(x,y)`$. For some $`\eta>0`$ along the sequence, eventually

```math
\boxed{\displaystyle\sum_{x,y}\ \sum_{j\in\mathcal C(x,y)} \frac1j\le N^{2-\eta}.}
```

The [proof](single.md) establishes a weighted form. Give each triple a weight $`0\le w\le1/h`$. Assume just one family of estimates, the **opposite divisor bound** at $`x,y`$,

```math
\sum_{z:\ n\mid c}w(x,y,z)\le N^{o(1)}/n\qquad(n\ge1).
```

Then outside $`o(N^2)`$ weight we have $`|c|=p_c s_c`$ for a prime $`p_c`$ with

```math
\pi_c=\log_N p_c\ge\max\big(\mu-1-\alpha,\,2\mu/3-1\big)-o(1).
```

In particular, even this one hypothesis forces the prime exponent above $`2/3`$ by a fixed margin. Taking one completion per value gives the first statement.

**Pairs of prime factors.** Now suppose the divisor bound holds at all three pairs. Apply [the one-prime theorem](../high-primes/main.md) at each position. After deleting $`o(N^2)`$ weight the factorizations $`|i|=p_i s_i`$ for $`i=a,b,c`$ satisfy

```math
\boxed{\displaystyle p_i p_j\ge N^{\mu-1-o(1)}
  \quad(i\ne j),}\qquad
  s_i s_j\le N^{2\alpha+1-\mu+o(1)}.
```

Thus at most one prime exponent can be below $`(\mu-1)/2`$ by a fixed margin. Where at least two of the $`s_i`$ exceed $`N^\xi`$ for fixed $`\xi>0`$, we also get

```math
\min_i\log_N p_i\ge (4\mu-5)/7-o(1).
```

**A common multiple up to small factors.** With the same hypotheses and after the same type of deletion, at each fixed $`x,y,p_c`$ there are positive integers $`T_a,T_b`$ such that

```math
p_c T_i\le N^{1+o(1)},\qquad
  \frac{s_i}{\gcd(s_i,T_i)}\le N^{o(1)}\qquad(i=a,b)
```

for **every** remaining completion. The heights $`h`$ and the sizes of $`s_c`$ may vary among these completions. In each role this gives a list of only $`N^{o(1)}`$ cofactor values by the divisor bound. All these statements hold simultaneously with their permutations.

## 2. Proof map

We use the limiting notation of [the prime-size estimates](../prime-cells/#2-general-hypotheses-and-proof-map). A family with total weight $`N^{2-o(1)}`$ is called large. Restrict to subsequences and large subfamilies with limiting exponents $`[v]=\lim\log_N|v|`$ for the finitely many parameters used in an argument. Write $`\mu,\alpha,\pi_i`$ also for their limits, and $`\gamma_i=[s_i]`$, $`L=2\alpha+1-\mu`$. A parameter is specified by given data if at each setting of these data it has at most $`N^{o(1)}`$ possible values.

1. [Full-exponent prediction](zero.md) extends the cofactor iteration to the case where the opposite prime and the relation height have the same exponent. Its weighted path observation also applies before any primes have been found.
2. [Quotient recovery](quotient.md) and [one divisor bound](single.md) show that a family violating the prime cutoff would admit restrictions supplying the other two divisor bounds as well. Applying the earlier three-pair results gives the contradiction.
3. [Short slopes](short-slopes.md) gives a count for approximate congruences with small multipliers, without weights. Its last two sections extend the parameter ranges of the count.
4. [Pairing twice](pair-sums.md) uses this count, first fixing the pair of prime factors and then the pair of cofactors. Comparing the two estimates gives the bound on the product of the primes.
5. [Different heights](mixed.md) considers ordered tuples of completions with the same $`x,y,p_c`$. It bounds the least common multiple of the cofactors in one role for each fixed tuple length, then constructs one integer for all the surviving completions.

To pass from the limiting inequalities to uniform versions, a violation by any fixed margin on a large family would survive joint dyadic restriction and passage to limits. Hence the violations have weight $`o(N^2)`$ for each fixed margin, even on subsequences. Let the margin decrease sufficiently slowly. The last chapter gives the quantifiers separately for the common multiples.

In particular the weighted conclusions apply to the high central triples from almost covers after the [individual displacement reduction](../prime-cells/raw.md#1-from-individual-hits-to-the-opposite-divisor-bounds). They are necessary conditions for the corresponding weights. They do not force high triples to occur or prove the Lonely Runner conjecture.

## 3. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_single.py
python3 -IB check_slopes.py
python3 -IB check_sums.py
python3 -IB check_mixed.py
```

* [Quotient checks](check_single.py) cover 600,724 quotient pairings, 355,010 recovery equations, 13,974 restrictions of normalized pair weights and 5,838,540 divisor windows.
* [Slope checks](check_slopes.py) cover 4,452 accepted factorizations, 8,400 walks, 50,320 spacing inequalities, 40,500 marginals and 160,656 walk exponent configurations.
* [Prime pair checks](check_sums.py) include 52,436 crossing cases, 319,837 pair inequalities, 4,000 even or odd walks, 6,000 cofactor eliminations and 34,512 normalized pairings.
* [Mixed-height checks](check_mixed.py) include 9,753 eliminations with distinct primes, 1,047 with equal primes, 116,471 paths, 773,161 exponent tests and 150 examples of the common multiple construction.

These finite tests supplement the proofs. They do not verify the limiting arguments.
