# One opposite divisor bound suffices

[Main results and proof index](README.md)

The first inputs are the [quotient lemma](quotient.md) and [the existing three-cap prime theorem](../high-primes/main.md). The quotient lemma itself uses the weighted path calculation through §3 of that theorem and an elementary slope count. The proof also gives a cap-free statement on distinct coefficient values.

Use the hypotheses of the three-cap theorem except for the opposite divisor bounds at $`x,z`$ and $`y,z`$. We retain only the one at $`x,y`$ on $`c`$. Thus the individual weight is at most $`1/h`$ and for all $`n\ge1`$,

```math
\sum_{z:\ n\mid c}w(x,y,z)\le N^{o(1)}/n
  \quad\text{at fixed }x,y.
```

**Theorem.** For every fixed $`\delta>0`$, after deleting $`o(N^2)`$ weight on triples with $`\mu>5/2+\delta`$, the coefficient $`|c|`$ has a prime factor $`p_c`$ with

```math
\log_N p_c\ge\mu-1-\alpha-o(1),\qquad
|c|/p_c\le N^{2\alpha+1-\mu+o(1)}.
```

In particular $`2\alpha+1-\mu\ge-o(1)`$ there. The analogous conclusions hold simultaneously for every position with the corresponding opposite cap.

## Proof

Suppose instead a fixed-width violation occurs on a family of weight $`N^{2-o(1)}`$. Take limiting exponents $`\mu,\alpha`$ and fixed signs, as in [quotient recovery](quotient.md). We may assume the initial $`c`$-gcd and square deletions there, since only the cap at $`x,y`$ is needed. Use

```math
X=x/G,\quad Y=y/G,\quad Z=z/G.
```

Set $`d`$ to be $`|c|`$ with the part supported on primes of $`x`$ removed. This removes only a subpower factor. By the quotient lemma at anchor $`x`$ there is a further large family where $`x,G`$, the residue of $`Y/d\bmod X`$ and its real bin of width $`N^{-\alpha}X`$ specify $`y,d`$.

At fixed $`x,z,|b|`$ guess $`G\mid x`$ and $`c/d`$ in subpower many ways. The relation gives

```math
b(Y/d)\equiv -(c/d)Z\pmod X,\qquad
  \left|b(Y/d)+(c/d)Z\right|\le |a|X/d.
```

The gcd $`(b,X)`$ divides $`cZ`$ and is subpower by $`(c,x),(X,Z)=N^{o(1)}`$, so the congruence permits subpower many residues of $`Y/d`$. Since $`[a]=[b]=[d]=\alpha`$, the real bound permits only subpower many bins. Hence $`x,z,|b|`$ specify $`y`$.

At fixed $`x,z`$ each value of $`|b|`$ therefore costs at most $`N^{-\alpha+o(1)}`$ weight by the individual bound and the unique assignment on each triple. The number of such values divisible by $`n`$ is at most $`N^{\alpha+o(1)}/n`$. This proves the full opposite divisor bound at $`x,z`$ on this family.

Interchange $`x,y`$ and repeat the argument using the original cap on $`c`$, on a further large family. The previous bounds persist and now the opposite divisor bound at $`y,z`$ on $`a`$ holds too. The three-cap prime theorem excludes any large family with a fixed-width violation, as proved through its §8. Thus no such family exists. Taking the width to zero sufficiently slowly gives the uniform statement.

## A formulation without any assumed weights

Keep only the speed, height, gcd and primitive-relation hypotheses. At fixed $`x,y`$ let $`\mathcal C(x,y)`$ denote the distinct positive values $`|c|`$ arising from any completions with

```math
\mu>5/2+\delta,\qquad
\log_N P^+(|c|)\le \mu-1-\alpha-\epsilon,
```

where $`\delta,\epsilon>0`$ are fixed and $`P^+`$ is the largest prime factor. Then for some $`\eta>0`$ along the given sequence and all sufficiently large $`N`$,

```math
\sum_{x,y}\sum_{j\in\mathcal C(x,y)}\frac1j
  \le N^{2-\eta}.
```

In particular in a common band $`h=N^{\alpha+o(1)}`$ the number of distinct settings $`(x,y,|c|)`$ with such violations is at most $`N^{2+\alpha-\eta+o(1)}`$.

Indeed choose one witnessing completion per ordered setting and give it weight $`1/h`$, with $`N^{-o(1)}/|c|\le1/h\le1/|c|`$. These assignments do not conflict. If two primitive relations on the same triple were independent, their cross product would be a nonzero integral multiple of $`(X,Y,Z)`$, impossible because its entries are at most $`N^{2+o(1)}`$ and $`\mu>5/2+\delta`$. Proportional primitive relations give the same $`|c|`$. At each $`x,y`$, summing the reciprocal weights over multiples of $`n`$ gives at most $`N^{o(1)}/n`$ by the harmonic bound. The proof of the theorem excludes weight $`N^{2-o(1)}`$ even on a subsequence, proving the claimed power saving.

## A stronger cutoff using one-anchor iteration

The conclusion holds with

```math
\log_N p_c\ \ge\ \max\left(\mu-1-\alpha,\frac{2\mu}{3}-1\right)-o(1).
```

It suffices to prove the second bound after restricting to the first conclusion and thus $`\mu\le1+2\alpha+o(1)\le3+o(1)`$. The same replacement is valid in the unweighted formulation above. This improvement uses [one-anchor iteration §2](../prime-cells/iteration.md) and [the improved three-cap cutoff](../prime-cells/raw.md).

Indeed the [quotient lemma](quotient.md) works on a family where $`c`$ has a fixed prime gap below $`(\mu-1)/2`$ in place of $`\mu-1-\alpha`$. Repeat its proof through the conclusion that the residual $`r=d/F`$ of exponent $`h'>0`$ has a prime of exponent at least $`\mu-1-h'>1/2`$. In forming the pairs we may first take limiting bands for the largest prime factor of $`r`$ on the single-edge family, so that both $`r_i`$ have the same prime exponent $`\pi`$. The earlier argument then proves this lower bound on $`\pi`$.

Suppose $`\pi<h'`$. In the auxiliary graph between $`y_1`$ and $`y_2`$ the opposite prime from $`r_1`$ is known from the first edge. No positive-exponent factor of the own coefficient $`r_2`$ can be specified by that first edge on a large restriction of pairs, by maximality of $`F`$. Therefore the non-specification branch of [iteration §2](../prime-cells/iteration.md) applies with both cofactor exponents equal to $`h'-\pi>0`$. It specifies the cofactor of $`r_2`$ by $`x,y_1`$ and the prime of $`r_1`$, contradicting the same maximality. Consequently $`\pi=h'\ge(\mu-1)/2`$. This contradicts the stronger prime gap and proves the strengthened quotient lemma.

If a fixed-width violation of the second asserted bound persisted, we would have a gap below $`(\mu-1)/2`$ since $`(\mu-1)/2\ge 2\mu/3-1`$ for $`\mu\le3`$. Both missing caps would again follow, contradicting the improved three-cap cutoff. In fact every three-cap result whose other hypotheses hold applies on the restrictions obtained by this recovery whenever there is a strict prime gap below the square-root threshold.
