# Counting short integer relations by three different centers

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Consider three lists of positive integer speeds. We give a raw estimate for all relations between one speed from each list. Neither the speeds nor their common divisors have a size restriction. The proof uses the [upper tail after a center deletion](../raw-center-tail/tail.md#1-statement), together with a pair estimate that controls the deleted center. One consequence transfers short prediction lists between different coefficients of a relation.

## 1. A raw count

Let each list have at most $`N`$ distinct positive integers. Lists may overlap. For $`v=(x,y,z)`$ from these lists put

```math
G=\gcd(x,y,z),\qquad w=v/G,\qquad D=\max_i w_i.
```

Call an integer triple $`a`$ a normal at $`v`$ if it is primitive, $`a\cdot v=0`$, and no entry is zero. Use $`a_1>0`$ for normals. Write $`h=\max_i |a_i|`$. All comparisons $`\lesssim`$ allow factors $`N^{o(1)}`$ uniform as $`N\to\infty`$. Use $`\asymp_*`$ for comparisons in both directions.

**Theorem 1.** For every $`M>0`$,

```math
\sum_{v,a:\ h\le D/M}\frac1h
  \lesssim N^2(1+N/M), \tag{1}
```

where all normals are used. In particular, for $`H,D_0>0`$ the number of records

```math
(x,y,z,A,B,C),\qquad
A x+B y+C z=0,\quad ABC\ne0,\quad
\max(|A|,|B|,|C|)\le H,\qquad D\ge D_0
```

with integer coefficients, counting both signs and all multiples, is at most

```math
\lesssim N^2 H(1+NH/D_0). \tag{2}
```

Indeed a normal of height $`h\le H`$ contributes at most $`2H/h`$ records, and one may take $`M=D_0/H`$ in (1).

In particular we recover the bound in [Raw Relations, Theorem 1](../raw-relations/README.md#1-statements) whenever $`D_0\gtrsim NH`$, including the endpoint up to subpower factors. The second term in (2) is needed in general. For example, take all three lists to be $`[N]`$, choose $`x,y\in[N/2,N]`$ coprime and $`z\in[N/2,N]`$, and take $`H\ge 8N`$. There are $`\gg N^3`$ such triples by the usual coprime count, with $`D\ge N/2`$. For each $`1\le C\le H/8`$, at least a constant times $`H/N`$ choices of $`1\le A\le H/4`$ satisfy $`A x+C z\equiv0\bmod y`$. They give negative $`B=-(A x+C z)/y`$ in range. Thus there are $`\gg N^2 H^2`$ records.

## 2. Unequal scales

**Theorem 2.** Give the three lists radii $`r_i>0`$ and sizes $`n_i`$, with $`\sum n_i r_i\le1`$. Set

```math
V=\max_i(w_i/r_i),\qquad
J=\max_i(|a_i|r_i),\qquad R=r_1 r_2 r_3.
```

Then

```math
\sum_{v,a:\ V R\ge J} \frac R J
  \lesssim1. \tag{3}
```

In particular, with nonempty lists, up to the absolute constants by taking $`r_i=1/(3n_i)`$, this gives a bound with denominator $`\max_i(|a_i|n_j n_k)`$ on the records with $`\max_i(w_i n_i)\ge 3\max_i(|a_i|n_j n_k)`$. Here $`\{i,j,k\}=\{1,2,3\}`$.

## 3. Prediction lists

[Exchanging a coefficient](lists.md) gives the following use of (2). In the weighted three-list problem at maximum coefficient size $`H=N^\alpha`$ and pair heights $`\gtrsim NH`$, suppose short lists of guesses for $`C`$ at $`y,z`$ capture substantial weight. Then essentially the same total number of guesses suffices for $`A`$ at $`x,y`$ on that weight. The exact statement includes the loss for the discarded weight. Either list can be specified first. Combining this transfer with [Incident Lists](../incident-lists/README.md) forces full coefficient exponents in several other lists whenever $`\alpha>1/2`$ and the pair heights exceed $`NH`$ by a power.

[Three centers](counts.md) proves Theorems 1 and 2. [Finite checks](checks.md) cover the lifting and the exchange of lists. These results leave the unrestricted single-grid question and the Lonely Runner conjecture open.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
