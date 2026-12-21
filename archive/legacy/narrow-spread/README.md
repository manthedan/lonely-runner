# Three sparse hits in a narrow speed interval

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We rule out almost coverage for sparse lists with relative speed range $`O(1/N)`$. The constant in that range can be arbitrarily large and fixed. We allow unrestricted heights, including after common division. A separate cubic estimate allows arbitrary sublists and varying centered error windows. Its proof uses a divisibility projection without a loss at small primes.

## 1. Theorems

Take a sequence $`N\to\infty`$ and at most $`N`$ distinct positive integer speeds $`V=V_N`$. Write

```math
E(V)=\#\{(w,x,y,z)\in V^4:w+x=y+z\},\qquad
p_N(V)=\Pr_t(\|vt\|>1/N\text{ for all }v\in V).
```

Time $`t`$ is uniform modulo one, $`\|\cdot\|`$ denotes distance to the nearest integer, and $`V`$ is sparse if $`E(V)=o(N^3)`$. Assume for a fixed $`C>0`$ and a variable scale $`M>0`$ that

```math
V\subset [M,M+C M/N]. \tag{1}
```

**Theorem 1.** For each $`C`$ there is $`c>0`$ such that for all sufficiently large $`N`$ and all lists satisfying (1),

```math
p_N(V)\ge c\quad\text{or}\quad E(V)\ge cN^3.
```

No height bound is required.

For the cubic result assume sparsity, still without any bound on $`M`$. In each of three positions take a sublist $`V_i\subseteq V`$, retaining the same $`N`$ even for a small sublist. At $`v\in V_i`$ test

```math
|vt-n|\le r_{i,v}/N,\qquad 0\le r_{i,v}\le K
```

for fixed $`K>0`$. Give ordered triples of hits measurable periodic scores in $`[0,1]`$, supported on three different rational centers $`n/v`$ using a real lift. At each time, fixing any two of the labels in their positions, require that the sum of scores over the third label is at most a fixed $`K_1`$. Let $`S`$ denote the total score. One need not elect winners at common centers.

**Theorem 2.** Under these assumptions,

```math
\mathbb E S\le m_1m_2m_3+o(1),
  \qquad m_i=\frac2N\sum_{v\in V_i}r_{i,v}. \tag{2}
```

The conclusion concerns centered windows. The argument does not establish the corresponding comparison on arbitrary translated windows, or for general sparse lists.

## 2. Proof of Theorem 1

If Theorem 1 fails, take a sparse sequence satisfying (1) with $`p_N(V)\to0`$. For labels $`v,w`$ put $`H(v,w)=\max(v,w)/\gcd(v,w)`$. Different labels satisfy $`H(v,w)\ge N/C`$. For fixed $`J`$ there are $`o_J(N^2)`$ ordered pairs with $`H(v,w)\le JN`$, by [the common neighbor bound](projection.md#1-common-neighbors).

At radius $`K/N`$ the total expected number of unordered simultaneous hits at the same center from different labels is $`o(1)`$. Each pair contributes at most $`2K/(NH(v,w))`$. Use the preceding count through $`JN`$ and then take $`J`$ large. In particular, at radius $`1/N`$ the mean $`m`$ of the number $`X`$ of hits elected by the least speed at each center differs by $`o(1)`$ from $`2|V|/N`$.

Use [the displacement inequality](../short-relations/moments.md#triple-counts-at-distinct-centers) for almost covers on this list. It gives

```math
\mathbb E (X)_2\min((X-2)_+,13/2)\ge m^3+8/17-o(1)
```

where $`(X)_2=X(X-1)`$. On $`X\ge3`$ give each triple of different elected hits score $`\min(1,13/(2(X-2)))`$, otherwise zero. These scores meet Theorem 2 with $`K_1=13/2`$. The resulting upper bound $`m^3+o(1)`$ is a contradiction.

## 3. Proof of Theorem 2 and checks

1. [The geometry of three hits](geometry.md) removes collinear triples and bounds the remaining probabilities at each fixed triple of labels.
2. [Projection onto multiples](projection.md) gives (2) when two positions have a common divisor and the third is missing a growing part of it. A maximal choice of sublists uses this to find a common scale. The [raw cubic at high reduced height](../central-unbounded/README.md#2-a-raw-estimate) then lets us work with polynomially bounded labels on that scale.
3. [The common divisor of a typical pair](divisors.md) controls the size of the pair gcd at this scale. The same chapter gives the thin divisor estimate needed for the random pair displacement.
4. [The final comparison](comparison.md) combines these arguments. The normalization by the densities of only **two** sublists is used to control the errors independently of the size of the first sublist.

Run the finite checks with Python 3.10 or later with assertions enabled.

```sh
python3 -IB check.py
```

The checks illustrate the argument and are unnecessary for its proof.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
