# Prime sizes and coefficient loads in high Lonely Runner triples

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

For the weighted high triples arising from an almost cover, the [one-prime theorem](../high-primes/main.md) forces a large prime in each coefficient of a shortest relation, apart from a set of negligible weight. We raise the lower bound on those primes and bound the weight of triples that share a pair of speeds and a coefficient. A count of possible displacements then bounds the total weight above any fixed height exponent between $`5/2`$ and $`3`$.

## 1. Application to almost covers

Let $`V\subset[1,N^C]`$ consist of at most $`N`$ distinct positive integers, with $`C`$ fixed and $`N\to\infty`$. Take time $`t`$ uniform on the circle. Write $`\|u\|`$ for the distance to the nearest integer. Assume

```math
\Pr(\|vt\|>1/N\text{ for every }v\in V)\to0,\qquad
\#\{(a,b,c,d)\in V^4:a+b=c+d\}\le N^{3-\kappa}
```

for some fixed $`0<\kappa<1`$. We work in the [polynomial normalization](../triple-heights/README.md) with the ordered triples of distinct speeds and the weights of the [raw surplus proposition](../triple-heights/central.md). That construction assigns total weight at least $`c_0N^2`$ for an absolute $`c_0>0`$.

For each triple $`x,y,z`$ use its chosen shortest nonzero integer relation $`ax+by+cz=0`$, minimizing the maximum absolute coefficient. Write

```math
G=\gcd(x,y,z),\qquad D=\frac{\max(x,y,z)}{G}=N^\mu,\qquad
h=\max(|a|,|b|,|c|)=N^\alpha,\qquad L=2\alpha+1-\mu.
```

A central hit has integers $`m_v`$ with $`|vt-m_v|\le1/N`$ at the three speeds, distinct centers $`m_v/v`$ modulo one, and $`a m_x+b m_y+c m_z=0`$. The weight $`w(x,y,z)`$ on a central triple is the sum of the normalized hit contributions from the construction. The construction makes every triple with $`D>N^2\log N`$ central, so this holds throughout the ranges below for large $`N`$.

**Prime sizes and loads.** Fix $`\delta>0`$. Among triples with $`D>N^{5/2+\delta}`$, after deleting $`o(N^2)`$ weight, write

```math
|i|=p_i s_i,\qquad
\pi_i=\log_N p_i,\qquad \gamma_i=\log_N s_i\qquad (i=a,b,c).
```

Here $`p_a,p_b,p_c`$ are distinct primes and $`s_i`$ are positive integers. Uniformly,

```math
\boxed{\displaystyle \pi_i\ge 2\mu/3-1-o(1).}
```

In particular the lower bound on each prime exponent exceeds $`2/3`$ by a fixed margin. On the retained high triples, uniformly in the speeds $`x,z`$ and positive integer $`j`$, the weight with the coefficient at $`z`$ fixed in absolute value, or with just its prime fixed, satisfies

```math
\sum_{y:\, |c|=j} w(x,y,z)\le N^{-1/2+o(1)},\qquad
\sum_{y:\, p_c=j} w(x,y,z)\le N^{-1/4+o(1)}.
```

The same holds after permuting the roles. We call these sums the coefficient and prime loads. The [product cell argument](cells.md) gives the stronger exponent

```math
R_c=\min\big(2\alpha-1-\min(\gamma_b,L/2),\,\mu-1-\alpha\big)
  \ge\mu-2
```

for the decay of the coefficient load on a band with limiting parameters.

**Upper tail in the raw normalization.** Fix $`1/2<\theta_0<1`$. The central weight with $`D>N^{2+\theta_0}`$ is at most

```math
\boxed{\displaystyle \big(F_*(\theta_0)+o(1)\big)N^2,}
```

where

```math
A=\frac{1+2\theta}{3},\qquad
F_*(\theta)=\log(1/A)-
  \frac12\int_A^{1+\theta-A}
\log\!\left(\frac{1+\theta-v}{A}\right)\frac{dv}{v}.
```

The logarithms in $`F_*`$ are natural. The [displacement count](raw.md) uses the individual hit estimate at the first and second positions, where there is no extra subpower multiplier.

These estimates concern the specified weights. They give no lower bound on the weight of high triples and leave open whether those triples can carry positive weight on the $`N^2`$ scale. They do not settle the almost-cover problem or the Lonely Runner conjecture.

## 2. General hypotheses and proof map

The arguments through the load estimates apply under the [general hypotheses of the one-prime theorem](../high-primes/main.md). Take the same size and height bounds on the speed set $`V`$. Each ordered triple in the family has one primitive integer relation with $`abc\ne0`$ and one aggregate weight $`0\le w\le1/h`$. For some fixed $`\eta>0`$ we require $`N^\eta\le h\le N^{1+o(1)}`$. Each coefficient has absolute value $`hN^{o(1)}`$, the two largest speeds agree up to subpower factors, and each pair gcd is $`GN^{o(1)}`$. At every pair $`x,y`$ and positive integer $`d`$ assume the opposite divisor bound

```math
\sum_{z:\,d\mid c}w(x,y,z)\le N^{o(1)}/d
```

and its permutations. These hypotheses require neither minimality of the relation nor coverage.

A family is **large** if its weight is $`N^{2-o(1)}`$. We pass to subsequences and large restrictions with limiting exponents $`[u]=\lim\log_N|u|`$, writing $`\alpha,\mu,\pi_i,\gamma_i`$ also for their limits. We work with $`\mu>5/2`$. Data are **specified** by given parameters when they belong to lists of $`N^{o(1)}`$ choices depending only on those parameters. At the pair $`x,y`$ we call $`a,b`$ the own coefficients and $`c`$ the opposite coefficient. We use the initial gcd and square deletions and the prime factorization from the one-prime theorem.

1. [Repeated pairings](iteration.md) prove Proposition 1. If $`\gamma_c>0`$, on a further large family $`x,y,p_c`$ specify both $`s_a,s_b`$. Neither $`p_a`$ nor $`p_b`$ can be specified there on any large family. A comparison of successive heights gives $`|\gamma_i-\gamma_j|\le1-\alpha`$.
2. [The small-height lemma](small.md) completes the exceptional case of Proposition 1. It excludes a paired relation with one coefficient specified and a divisor bound at just one pair.
3. [An auxiliary determinant](determinants.md) proves Proposition 2. If $`\gamma_c>0`$ then $`\gamma_a+2\gamma_b\le L+\gamma_c`$, also with $`a,b`$ interchanged. Together with the comparison this gives the prime bound in §1.
4. [Residual divisors](residual.md) give Proposition 3, replacing the last $`\gamma_c`$ in the inequality by the positive limiting exponent of any divisor of $`s_c`$.
5. [Exclusion of specified primes](prime.md) proves Proposition 4. Given $`n\mid c`$ with $`[n]<\alpha`$, neither $`p_a`$ nor $`p_b`$ can be specified by $`x,y,n`$ on a large family. This includes $`n=1`$ even if all cofactor exponents vanish.
6. [Product cells](cells.md) prove Proposition 5 on coefficient and prime loads. The coefficient bound needs only the $`n=1`$ case of Proposition 4. Summing over cofactors gives the prime bound for loads.
7. [Central hits and the upper tail](raw.md) verify the hypotheses for the application, derive the prime exponent from Propositions 1 and 2, and count displacements. The tail estimate is independent of the load estimates.

## 3. Finite checks

Run in this directory with standard Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_pairing.py
python3 -IB check_cells.py
```

* The [pairing script](check_pairing.py) tests 100,953 iteration steps, 5,143 determinant windows, 4,477 residual windows, 16,022 ordinary difference windows and 3,571 prime exponent bounds. It also tests 32,884 projected divisor bounds and the pairing identities on 20,232 nonzero and 14,468 zero determinants.
* The [cell script](check_cells.py) tests 36,803 exponent configurations, 1,164 occupied cells, 340,981 paths and 148,600 comparisons of distinct slopes. It includes both signs, composite moduli and nontrivial endpoint divisors.

These checks test finite identities and inequalities. The limiting arguments are separate.
