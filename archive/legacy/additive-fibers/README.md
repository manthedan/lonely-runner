# Short harmonic relations with an additive third list

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We count all three-term harmonic relations in which two speeds have a fixed polynomial scale above the square of the list size, with small pair gcds. The third speed can come from a list of small additive growth. This list can include much slower speeds and need have no gcd restrictions. The argument uses differences within a residue class and sums across several distinct primes.

## 1. The count

Use a sequence $`N\to\infty`$, write $`[u]`$ for a uniform limit of $`\log_N |u|`$ and call a bound $`N^{o(1)}`$ subpower. Take two lists $`W,Z`$ of distinct positive integers with

```math
\begin{gathered}
|W|,|Z|\le N^{1+o(1)},\qquad
[x]=\mu>2 \quad(x\in W),\qquad (x,y)\le N^{o(1)}
  \quad(x,y\in W,\ x\ne y),\\
z\le N^{\mu+o(1)}\quad(z\in Z),\qquad
|k(Z\cup(-Z)\cup\{0\})|\le N^{1+o(1)}
  \quad(k\ge1\ \text{fixed}).
\end{gathered} \tag{1}
```

Here $`\mu`$ is fixed and finite, $`(x,y)`$ denotes gcd and $`kS`$ is the set of sums of $`k`$ elements with repetitions. The lists may overlap.

Count all ordered records

```math
ax+by+cz=0,\qquad abc\ne0,\qquad
x,y\in W,\quad x\ne y,\quad z\in Z,\qquad
H=\max(|a|,|b|,|c|). \tag{2}
```

The coefficients are integers, both signs and all common factors allowed.

**Theorem 1.** For $`1\le L\le N^{1+o(1)}`$ the number of records with $`H\le L`$ is at most

```math
N^{2+o(1)} L. \tag{3}
```

**Theorem 2.** Suppose further that for some fixed $`\kappa>0`$

```math
E(W)=\#\{w_1+w_2=w_3+w_4:\ w_i\in W\}\le N^{3-\kappa}. \tag{4}
```

In either of the following cases there is a fixed $`\delta>0`$ along the sequence such that the count in Theorem 1 is at most $`N^{2-\delta}L`$.

* $`Z`$ lies in a generalized arithmetic progression of fixed rank and volume at most $`N^{1+o(1)}`$.
* $`\mu\ge2.70`$.

In the first case, after increasing the rank by one if necessary, we can use a centered progression

```math
\left\{\sum_{i=1}^d n_i g_i:\ |n_i|\le L_i,\ n_i\in\mathbb Z\right\},
  \qquad\prod_{i=1}^d (2L_i+1)\le N^{1+o(1)}
```

with integer steps. There is no properness requirement. For instance a translated interval of $`N`$ integers inside $`[1,N^{\mu+o(1)}]`$ satisfies this condition.

## 2. Three lists at a common scale

**Corollary 3.** Assume (1), (4), one of the two additional conditions of Theorem 2 and

```math
[v]=\mu,\qquad (v,v')\le N^{o(1)}\quad(v\ne v')
```

throughout $`W\cup Z`$. For records on distinct labels with two from $`Z`$ and just one from $`W`$ the same power saving holds.

Thus at a common scale under these conditions any **mixed** product of three centered interval counts from $`W`$ and $`Z`$ on distinct labels has power saving, even after arbitrary bounded changes to the Fourier multipliers. The [application](consequences.md#3-interval-counts) gives the precise statement. In particular the interval locations are free.

## 3. Proof map

1. [Changing the anchor](rows.md) compares multiplicities in the two positions from $`W`$. If one is positive we can produce a prime dividing the third coefficient. A second projection to three labels in $`W`$ controls the multiplicity at that third position.
2. [Working at one prime and at several](sums.md) forces the first two multiplicities to be subpower. Otherwise the prime just produced lets us lower the height by taking differences of two labels in $`Z`$. If too many primes give the same data after division, combining labels belonging to distinct primes gives an excess at larger height.
3. [Consequences](consequences.md) uses the [one divisor estimate](../prime-floor/README.md) to make all three coefficients usable at fixed pairs. We apply the [determinant for modular fractions](../slope-sieve/README.md) or the [difference bound](../slope-translate/README.md) to complete the argument.

The assertions here concern counts and mixed moments. They do not alone imply lower bounds on uncovered measure.

## 4. Finite checks

Run the scripts with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_rows.py
python3 -IB check_sums.py
```

The [row check](check_rows.py) verifies both projections, including cases needing gcd restoration and cases where the prime survives division. The [sum check](check_sums.py) tests residue recovery across distinct primes, one-prime differences with both regular and degenerate coefficients, and the comparison of exponents. These are finite checks of the identities, separate from review of the limiting arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
