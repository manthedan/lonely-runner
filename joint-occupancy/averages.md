# Conditioning on finite collections of misses

[Main results and proof index](README.md)

## 1. A single finite collection

Let $`D_q`$ denote the dilation by $`q>0`$ rational and $`L_b`$ the shear with a finitely supported vector $`b`$ of rational entries at primes in $`\mathcal P`$. Take a finite set $`T`$ of transformations $`g=D_q L_b`$. Use a finite $`S`$ containing all their active shear coordinates, and the coupling of [the valuation cuts](cuts.md#2-joint-processes). Let

```math
E_T=\{g Z_S\text{ misses at zero for all }g\in T\}.
```

This event has positive probability. It is the vacancy of a union of sets of points in a Poisson process on time and cluster marks. Each set has intensity at most $`2C`$ by [§3 of the cuts](cuts.md#3-vacancy-forces-a-hit), so the probability is at least $`\exp(-2C|T|)`$.

By conditional moments (6), the law of $`X`$ given $`E_T`$ still has cluster intensity $`\eta`$ and ordered factorial pair measure $`\eta\otimes\eta`$. This conditional law is invariant under all real time translations, by the second symmetry in that chapter. By joint invariance and (7), for every $`g\in T`$ the transformed process $`gX`$ hits at zero almost surely under this law.

Consequently, for any fixed probability weights $`w_g`$ on $`T`$, the law

```math
\mu_T=\sum_{g\in T}w_g\,\mathcal L(g X\mid E_T) \tag{8}
```

has the following properties.

* It is absolutely continuous with respect to the original law of $`X`$, since each unconditional $`gX`$ has that law.
* It is invariant under real translations. A shear commutes with these translations and a dilation only rescales their parameters.
* It has intensity $`\eta`$ and pair measure $`\eta\otimes\eta`$, since both measures are preserved by $`g`$.
* Under $`\mu_T`$ the process hits at zero almost surely.

There is no lower bound required on the probabilities of the events $`E_T`$ as $`T`$ increases.

## 2. Averaging over the symmetries

The transformations above form a countable group. We construct probability measures of finite support $`T_n`$ on the group for which left multiplication by any fixed element changes the measure in total variation by $`o(1)`$.

Take the primes in their usual order. For $`q`$ use the uniform law on products of the first $`n`$ primes with exponents in $`[-n,n]`$. For every fixed positive rational $`r`$, multiplying by $`r`$ changes this law by $`o(1)`$ in total variation. Indeed only finitely many exponents shift and each shifts by a fixed amount.

Enumerate the rational shear vectors. At step $`n`$ choose $`b`$ independently of $`q`$ so that its law changes by at most $`1/n`$ in total variation under addition by any vector $`c/q`$ for the first $`n`$ choices of $`c`$ and every $`q`$ used at that step. This is a finite requirement on finitely many coordinates. Take a common denominator and use uniform integers in a sufficiently long symmetric interval at each coordinate, divided by the denominator. For a fixed integer translation of size $`r`$ on $`[-K,K]\cap\mathbb Z`$ the loss is at most $`|r|/(2K+1)`$. Sum this bound over the finite coordinates.

Use the law of $`D_q L_b`$ for the weights in (8). The identity

```math
L_c D_q L_b=D_q L_{b+c/q}
```

and the preceding bounds give the required invariance in total variation for each dilation and each shear, hence for the whole countable group. Write $`\mu_n`$ for the resulting measures on root processes in (8). For each fixed transformation $`g`$ we therefore have

```math
\|g_*\mu_n-\mu_n\|_{\mathrm{TV}}\to0. \tag{9}
```

Here it is important that *the same conditional law* of $`X`$ is used throughout the finite average at step $`n`$. The coupling and the conditioning may depend on $`n`$.
