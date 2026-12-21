# Factor assignments on raw three-harmonic relations

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We obtain the [odd path restriction](../tagged-paths/README.md#2-theorems) for distinct primitive equations, without assuming a divisor bound on their degrees. We can also switch the roles of the two endpoint factors, assign part of either coefficient to either endpoint, or combine these choices. The cost of a repeated residue on the path is measured using a shorter equation on the original list.

## 1. Critical families

Suppose $`V`$ has at most $`N`$ distinct positive integer labels satisfying

```math
[v]=\mu>2,\qquad \gcd(v,w)\le N^{o(1)}\quad(v\ne w\in V), \tag{1}
```

where $`[u]`$ denotes a uniform limit of $`\log_N|u|`$ and $`\mu`$ is finite. A common factor may first be divided out. Call an upper bound $`N^{o(1)}`$ subpower.

Use primitive equations

```math
a x+b y+c z=0 \tag{2}
```

on distinct labels of $`V`$ with nonzero integers $`a,b,c`$ and $`[H]=h\in[0,1]`$ for $`H=\max(|a|,|b|,|c|)`$. Count ordered triples, with one choice of sign. By [the raw count](../raw-relations/README.md#1-statements) there are at most $`N^{2+h+o(1)}`$ equations even with repetitions by nonprimitive multiples and both signs. A family of primitive equations of count $`N^{2+h+o(1)}`$ is called critical.

A **full restriction** retains this count exponent, allowing subsequences. We may take full restrictions to fix signs and limiting exponents for finitely many quantities of polynomial size by dyadic ranges and compactness. We call an integer specified by given data if it belongs to a list of subpower size determined by those data.

## 2. The path theorem

In a critical family fix the first position as anchor. Assign arbitrary positive factors

```math
|b|=b_L b_R B,\qquad |c|=c_L c_R C,\qquad
[b_L c_L]=t\le h,\qquad [b_R c_R]=u\le h. \tag{3}
```

The two vertices of this equation are

```math
L=(x,y,b_L,c_L),\qquad R=(x,z,b_R,c_R).
```

Among full restrictions maximize the exponent of $`F_L F_R G_L G_R`$ over choices

```math
B=F_L F_R B_*,\qquad C=G_L G_R C_* \tag{4}
```

into positive integers with $`F_L,G_L`$ specified by $`L`$, and $`F_R,G_R`$ by $`R`$. Take such a restriction and put $`s=[B_* C_*]`$. The maximum exists by [diagonal selection](prepare.md#1-restrictions).

**Theorem 1.** For every integer $`k\ge0`$,

```math
h+k s\notin(1,\mu-1). \tag{5}
```

In particular, if $`[B C]<\mu-2`$, then $`s=0`$. On a full restriction each unassigned factor $`B,C`$ is a product of two specified factors, one at each endpoint. Subpower residuals can be included in either list.

## 3. A consequence for high row multiplicities

A row $`x,y,c`$ fixes two labels and the opposite coefficient. Use the analogous definition at each position. A family is regular with multiplicity exponent $`r`$ if every occupied row in every position has $`N^{r+o(1)}`$ completing labels. We can always regularize on a full restriction with a common exponent by [the row comparison](../raw-relations/rows.md#2-rows-of-completions).

Assume for the remainder of the statement that

```math
\mu>5/2,\qquad A=(\mu-1)/2,\qquad E(V)\le N^{3-\kappa}
```

for a fixed $`\kappa>0`$, where $`E(V)`$ counts ordered quadruples in $`V`$ with equal pair sums. Suppose there exists a regular critical family with $`r>0`$. On the given sequence of lists maximize $`r`$, then minimize $`h`$ at this maximum, allowing subsequences. Both extrema exist by diagonal selection. We have $`0<r\le h-A`$ by [the multiplicity estimate](../critical-rows/README.md#1-statements). Call any family at these exponents extremal.

**Theorem 2.** The following are necessary conditions.

1. In any extremal family on a full restriction, write $`|c|=P_c s_c`$ where $`P_c`$ is its largest prime factor. Then

```math
[s_c]\le r,\qquad
s_c\text{ is specified by }x,y,P_c. \tag{A}
```

No divisor of $`b`$ or $`a`$ of positive exponent can be specified by $`x,y,c`$ on a full restriction. The conclusions apply at all three positions.

2. There is an extremal family where in **every** coefficient, the largest prime has exponent $`h-r`$ and the second largest prime has exponent $`r`$. For such a family take one common full restriction on which the following hold for all permutations of the positions.
   * At fixed $`x,y`$, the prime $`P_c`$ in (A) has the full number of choices in exponent. More precisely, the number of triples $`x,y,P_c`$ is $`N^{2+h-r+o(1)}`$, even on further full restrictions.
   * The second prime of $`c`$ is specified by one of

```math
(x,y,P_b),\qquad (x,z,P_c). \tag{B}
```

Here one choice works throughout the restriction. The second prime of $`c`$ cannot be specified by $`(x,z,P_b)`$ there.

These are restrictions on possible large multiplicities. We do not show that the extremal families exist.

## 4. Proof guide

1. [Residue keys](prepare.md) bound the cost of recovering intermediate vertices of a path, using shorter harmonic equations.
2. [Odd paths](paths.md) prove Theorem 1. Reversal uses a count of the factors removed in reducing the endpoint fraction.
3. [A minimal height](minimal.md) excludes specified factors at a full opposite row and proves (A).
4. [Forcing the second prime](primes.md) uses two projections with auxiliary primes and then changes the assignment of the large primes to obtain (B).

Run the [finite checks](checks.md) with Python 3.10 or later and assertions enabled. They test finite identities only. The asymptotic results do not imply a general covering estimate.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
