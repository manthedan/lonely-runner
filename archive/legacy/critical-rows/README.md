# A count below quadratic height and coprime coefficients at the critical count

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

The [raw three-harmonic count](../raw-relations/README.md) above quadratic height also gives an estimate below that height. We use the lower range to show that, above it, primitive relations with a large common divisor in any two coefficients have a power saving. The latter conclusion has no additive energy hypothesis.

## 1. Statements

Let $`V`$ contain at most $`N`$ distinct positive integers, and write $`[t]`$ for a uniform limit of $`\log_N |t|`$. Use a finite exponent $`\mu`$ and assume

```math
[v]=\mu>1,\qquad \gcd(v,w)\le N^{o(1)}
  \quad(v,w\in V,\ v\ne w). \tag{1}
```

Call such an upper bound on gcds subpower. A common factor may first be removed. Count ordered records

```math
(x,y,z,a,b,c),\qquad ax+by+cz=0,
  \quad H=\max(|a|,|b|,|c|), \tag{2}
```

where $`x,y,z`$ are distinct elements of $`V`$ and $`a,b,c`$ are nonzero integers. Both signs count.

**Theorem 1.** For every $`1\le L\le N^{1+o(1)}`$,

```math
\#\{\text{records}:H\le L\}
  \le N^{2+o(1)} L\max(1,N^{2-\mu}). \tag{3}
```

At $`L=N`$ the exponent is sharp for every $`\mu>1`$.

**Theorem 2.** Suppose now $`\mu>2`$. Write $`g=\gcd(a,b,c)`$. For every fixed $`\epsilon>0`$ there is $`\delta>0`$ along the sequence such that

```math
\#\{\text{records}:H\le L,\ \gcd(b,c)\ge g N^\epsilon\}
  \le N^{2-\delta} L. \tag{4}
```

The range of $`L`$ is the same as in (3), and the test may use any pair of coefficients. Thus above quadratic height, almost all of any family attaining the count exponent in (3) must have subpower pairwise gcds after primitive normalization.

**Theorem 3.** Suppose further that $`\mu>5/2`$ and $`E(V)\le N^{3-\kappa}`$ for some fixed $`\kappa>0`$, where $`E`$ counts ordered solutions of $`v_1+v_2=v_3+v_4`$. Put $`A=(\mu-1)/2`$. For primitive records, every fixed $`\epsilon>0`$ and some $`\delta>0`$ along the sequence, the count with $`H\le L`$ lying in rows $`x,y,c`$ having at least

```math
N^\epsilon\max(1,L/N^A) \tag{5}
```

different completing labels $`z`$ is at most $`N^{2-\delta} L`$. Row sizes here are among all primitive records with $`H\le L`$.

## 2. Proof guide

1. [The lower range](count.md) uses a spacing argument to enter the range of the original proof with a strict inequality. It also gives a matching example.
2. [Copying a divisor](copy.md) shows that a divisor of one label shared by the other two coefficients can be retained at two new labels, and an existing retained label can keep its own divisor. After two such steps we use (3) on reduced labels.

3. [Multiplicities](rows.md) forces a prime of adjustable size into a single coefficient by averaging over completions.

The [finite checks](checks.md) use only the Python standard library. The asymptotic proofs require separate verification. These are counts of harmonic relations and do not establish a general miss bound.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
