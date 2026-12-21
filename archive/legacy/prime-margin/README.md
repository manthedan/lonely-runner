# A fixed margin below five halves for the prime-factor theorem

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For many short relations $`ax+by+cz=0`$, a bound on the multiplicity of $`|c|`$ at fixed $`x,y`$ forces a prime factor of $`|c|`$ larger than $`N^{2/3}`$ by a fixed power. We obtain this for reduced speed heights starting a fixed power **below** $`N^{5/2}`$. The argument extends [the two-cap prime theorem](../one-anchor/README.md) and [the count of distinct multiplier values](../prime-pairs/single.md).

## 1. Counting distinct values

Let $`N\to\infty`$. Use three lists of at most $`N`$ distinct positive integers each, all bounded by a fixed power of $`N`$. Use $`[u]=\lim\log_N|u|`$ for uniform limiting exponents. A subpower bound means $`N^{o(1)}`$.

Take the [ordinary hypotheses](../prime-threshold/README.md#1-counting-distinct-coefficients). For each triple $`x,y,z`$ under consideration use

```math
G=\gcd(x,y,z),\qquad D=\max(x,y,z)/G.
```

Suppose each pair gcd is at most $`G N^{o(1)}`$ and the two largest speeds have ratio at most $`N^{o(1)}`$. Consider primitive integer relations with $`[a]=[b]=[c]=\alpha\in(0,1]`$ and $`[D]=\mu`$. Write $`P^+(m)`$ for the largest prime factor of $`m>1`$, with $`P^+(1)=1`$.

**Theorem 1.** There is an absolute $`\delta>0`$ such that the following holds for

```math
\mu\ge 5/2-\delta.
```

At fixed $`x,y`$ count distinct values $`j=|c|`$ arising from such relations, allowing any completion $`z`$. Let $`\mathcal C(x,y)`$ consist of those values with

```math
\log_N P^+(j)<
  \max\big(\mu-1-\alpha,\ 2\mu/3-1+33\delta\big)-\epsilon \tag{1}
```

for fixed $`\epsilon>0`$. Then there exists $`\xi>0`$ along the sequence such that

```math
\sum_{x,y}\sum_{j\in\mathcal C(x,y)}\frac1j
  \le N^{2-\xi}.
```

The same holds for the sum of weights on these triples given one relation per triple, weights $`0\le w\le1/\max(|a|,|b|,|c|)`$ and the single opposite bound $`\sum_{x,y\ \mathrm{fixed},\,n\mid c}w\le N^{o(1)}/n`$ for every positive integer $`n`$.

The cutoff inside the maximum is at least $`2/3+32\delta`$. One may use the current logarithms $`\log_N D,\log_N\max(|a|,|b|,|c|)`$ in place of $`\mu,\alpha`$ and allow any height from $`N^\kappa`$ through $`N^{1+o(1)}`$ for fixed $`\kappa>0`$, retaining the comparability of the three coefficients and $`D\ge N^{5/2-\delta}`$. This follows by the same subsequence argument as in [the proof](products.md#4-one-bound-and-distinct-values).

## 2. Two bounds with the same anchor

Use [the anchored setting](../coefficient-recovery/README.md#1-the-weighted-setting). We give the assumptions so that the scope of the extension is clear. Weighted edges may be parallel. They carry positive integer labels $`x,y,z`$ in lists as above, a common positive divisor $`G`$ and integer coefficients satisfying

```math
\begin{gathered}
X=x/G,\qquad Y=y/G,\qquad Z=z/G,\qquad
aX+bY+cZ=0,\\
|a|\le N^{\alpha+o(1)},\qquad [b]=[c]=\alpha,\quad 0<\alpha\le1.
\end{gathered}
```

The coefficient $`a`$ may vanish. There is a scale $`M`$ with $`[M/G]=\mu`$, $`x,y,z\le M N^{o(1)}`$. Take all three limiting exponents relative to $`M`$. If $`[x/M]<0`$, require $`[y/M]=[z/M]=0`$. Suppose

```math
(X,Y),(X,Z),(b,c),(b,XZ),(c,XY)
```

are subpower, where parentheses denote gcds. There is no assumption on $`(Y,Z)`$. For nonnegative weights of total $`N^{2-o(1)}`$, assume for every integer $`n\ge1`$ that

```math
\sum_{x,y\ \mathrm{fixed},\,n\mid c} w\le N^{o(1)}/n,\qquad
\sum_{x,z\ \mathrm{fixed},\,n\mid b} w\le N^{o(1)}/n. \tag{2}
```

Call these the two caps and such total weight large.

**Theorem 2.** At $`\mu\ge 5/2-\delta`$, with the same absolute constant as above, put

```math
p=P^+(|c|),\quad q=P^+(|b|),\quad
\pi=[p],\quad \sigma=[q],\quad
g=\alpha-\pi,\quad v=\alpha-\sigma,\quad H=(\mu-1)/2.
```

Take limiting exponents as needed. Then

```math
\begin{aligned}
  H&\le\alpha\le1-100\delta,\\
  \min(\pi,\sigma)&\ge\max(\mu-1-\alpha,\ 2\mu/3-1+33\delta),\\
  \pi+\sigma&\ge\mu-1,\qquad
    g>0\ \Longrightarrow\ \sigma\ge H,\qquad
    v>0\ \Longrightarrow\ \pi\ge H.
\end{aligned} \tag{3}
```

Moreover $`\sigma+g,\pi+v\le 1-100\delta`$. On a further large restriction, $`x,y,p`$ specify $`|b|/q`$ and $`x,z,q`$ specify $`|c|/p`$, each up to lists of subpower size.

As usual a fixed positive violation of an exponent inequality permits at most $`N^{2-\xi}`$ weight for some $`\xi>0`$ along the sequence, requiring a fixed positive lower bound on the exponent in the premise of an implication. Otherwise take a further large restriction with limiting exponents. The assumptions use no almost-coverage hypothesis. We do not prove that such triples are rare when all the multipliers have the required primes.

## 3. Proofs

1. [An interval excluded by pairing](pairing.md) uses [the quadratic theorem with a single multiplier](../one-multiplier/README.md) to put a uniform gap below height exponent one. Every pairing at a divisor of a multiplier inherits this gap. This part applies at every $`\mu>2`$, with a margin depending on a lower bound for $`\mu-2`$.
2. [The dominant prime](prime.md) gives a dichotomy for every divisor when $`\mu\ge 5/2-\delta`$. Two incompatible specifications would predict too large a factor of the other multiplier. This recovers the reduction to three prime factors in each multiplier, where [the earlier entropy argument](../one-anchor/arrays.md) applies.
3. [Products and a single bound](products.md) gives the remaining conclusions of Theorem 2 and then proves Theorem 1.

## 4. Finite tests

Run with Python 3.10 or later, using assertions.

```sh
python3 -IB check_pairing.py
python3 -IB check_bounds.py
```

These check the finite pairing identities and numerical comparisons in the argument. They do not determine the ineffective margin in the theorems.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
