# Recovering smooth factors from the opposite rough part

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Take a relation $`a x+b y+c z=0`$ with $`|b|,|c|\le N^{1+o(1)}`$ at reduced height at least $`N^{2+\nu}`$. Suppose at fixed $`x,y`$ a divisor $`n`$ of $`c`$ costs a factor $`1/n`$ in weight and likewise for $`b`$ at fixed $`x,z`$. Throughout the range $`\nu>0`$ we prove that the entire small-prime part of $`|b|`$ is recoverable, up to subpower lists, from $`x,y`$ and the large-prime part of $`|c|`$. Any fixed cut slightly below $`N^{\nu/2}`$ is allowed.

## 1. Setup

Use the [anchored graph hypotheses](../prime-threshold/paths.md#1-the-anchored-setting), recalled here.
A weighted finite family consists of possibly parallel edges carrying

```math
aX+bY+cZ=0,\qquad X=x/G,\quad Y=y/G,\quad Z=z/G
```

for positive integer speeds $`x,y,z`$ and a common positive integer divisor $`G`$. There are at most $`N`$ distinct labels in each position, all bounded by a fixed power of $`N`$. We use limiting exponents $`[u]=\lim\log_N|u|`$ with uniform convergence over the edges considered. We call a bound $`N^{o(1)}`$ a subpower bound.

* For $`0<\alpha\le1`$ take integer coefficients $`|a|\le N^{\alpha+o(1)}`$, $`[b]=[c]=\alpha`$. The coefficient $`a`$ may vanish.
* Use a common scale $`M`$ with $`[M/G]=\mu>2`$, $`x,y,z\le M N^{o(1)}`$, and take limiting speed exponents. If $`[x/M]<0`$ require $`[y/M]=[z/M]=0`$.
* The gcds $`(X,Y),(X,Z),(b,c),(b,XZ),(c,XY)`$ are subpower. Parentheses on integers denote gcds in such conditions.
* At the indicated pairs, for all positive integers $`n`$ the nonnegative weights obey

```math
\sum_{x,y\ \mathrm{fixed},\ n\mid c} w\le N^{o(1)}/n,
  \qquad
\sum_{x,z\ \mathrm{fixed},\ n\mid b} w\le N^{o(1)}/n.
```

Each inequality is an opposite divisor bound, or cap. It includes the sum over $`G`$.

Use $`0<\nu\le1`$ with $`\mu\ge2+\nu`$. A family with total weight $`N^{2-o(1)}`$ is called large. It is always permissible to take a further large restriction and subsequence, for example to fix common dyadic bands for finitely many quantities, signs or limiting exponents. A quantity is specified by given data if it belongs to a list of $`N^{o(1)}`$ possible values determined by those data.

## 2. Theorems

**Theorem 1.** Fix $`\beta,\gamma>0`$ with $`\beta+\gamma<\nu`$. Write

```math
|b|=b_s b_r,\qquad |c|=c_s c_r,
```

where $`b_s`$ contains all prime powers of $`|b|`$ at primes $`\le N^\beta`$, and $`c_s`$ uses the cutoff $`N^\gamma`$. On any large family, on a further large restriction,

```math
b_s\ \text{is specified by }x,y,c_r,\qquad
c_s\ \text{is specified by }x,z,b_r. \tag{1}
```

There is no restriction on the size of either smooth part. We may take any fixed finite collection of allowed pairs of cutoffs at once.

We prove a more flexible result on arbitrary factor assignments. On each edge choose factorizations into positive integers

```math
|b|=F_z B,\qquad |c|=F_y C.
```

At each endpoint the tag $`F`$ comes from the opposite coefficient. Let $`G_y\mid B`$ have maximal possible exponent subject to being specified by $`x,y,F_y`$ on any further large restriction. Take $`G_z\mid C`$ similarly with $`x,z,F_z`$. As in [the maximal specification convention](../prime-threshold/paths.md#2-two-inequalities-from-the-paths), maximize successively, with each attained maximum preserved in all later restrictions. Put

```math
e_y=[B/G_y],\qquad e_z=[C/G_z],\qquad S=e_y+e_z.
```

**Theorem 2.** For every fixed integer $`k\ge0`$,

```math
\alpha+kS\notin(1,\mu-1). \tag{2}
```

In particular either $`S=0`$ or $`S\ge\mu-2\ge\nu`$.

The new feature in [the path proof](walks.md) is that both endpoints carry tags. The price of prescribing the starting tag and both endpoint factors appears in the same product as all the arriving multipliers. A prime coloring prevents cancellation between the two opposite endpoint tags on odd paths. [Applications](factors.md) proves Theorem 1 and gives consequences for the ordinary three-role problem.

These are arithmetic restrictions, compatible with all three coefficients being large primes. They do not prove concentration on a single grid or resolve the Lonely Runner conjecture.

## 3. Finite checks

Run with Python 3.10 or later, standard library only and assertions enabled.

```sh
python3 -IB check_walks.py
python3 -IB check_factors.py
```

The checks illustrate the identities and combinatorial implications. The asymptotic argument is separate.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
