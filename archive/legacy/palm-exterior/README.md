# Two sparse hits across a grid boundary and a selected progression hit

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Consider two sparse lists of speeds. The first is outside a grid by divisibility or by size. The second is inside. We prove that the product of their winning counts has the product mean against an arbitrary selection of a higher-dimensional progression. There is no alignment requirement between that progression and the grid.

The application concerns almost covers with a sparse part on two grids and a remaining part captured by progressions of bounded rank and linear volume. It allows arbitrary translates, higher-dimensional progressions and arbitrary selections in all of them.

## 1. The mixed moment

Use at most $`N`$ distinct positive integer speeds in each list, with fixed polynomial height bounds throughout. A list $`A`$ is sparse if

```math
E(A)=\#\{(a,b,c,d)\in A^4:a+b=c+d\}=o(N^3).
```

Take sparse lists $`U,V`$. At each center $`n/v`$ elect the least speed realizing it, separately in each list. Count hits $`N(vt-n)\in I_v`$ only at the centers won by that speed. The intervals are deterministic, can be empty and lie in a fixed compact interval. Denote the counts on $`U,V`$ by $`X,Y`$. Use uniform time modulo $`N!`$.

Suppose $`V\subset d\mathbb Z\cap[1,B]`$ for a positive integer $`d`$ and $`B\ge1`$. Require $`U`$ to be a union of speeds with $`v/B\to\infty`$ uniformly and a list $`S`$ satisfying

```math
\sup_{A>0}\Pr_{j\bmod d}\left(
  \exists v\in S\cap(A,2A]: d/\gcd(d,v)\mid j
\right)\longrightarrow0. \tag{1}
```

Take one [observed progression layer](../marked-profiles/README.md#1-counts-and-profiles) of horizontal dimension at least two. Its integral speed at horizontal index $`i`$ is $`w=s_N i+h_N`$. Use a fixed bounded box in horizontal coordinates, omitting the zero column on the zero layer. We allow either sign for $`w`$. Keep **any** deterministic horizontal selection in this box and count all its hits, without election, with $`N(wt-l)\in J_i`$ and $`m\mid l`$ for a fixed positive integer $`m`$. The intervals $`J_i`$ are also arbitrary in a fixed compact interval. Denote this count by $`T`$.

**Theorem 1.** In every joint limiting law, writing $`\mu`$ for the limiting single means,

```math
\mathbb E[XYT]=\mu_X\mu_Y\mu_T. \tag{2}
```

The same holds if the two sparse lists use the common election on $`U\cup V`$. Sublists can keep the elections specified here by testing empty intervals on the omitted labels. The identity concerns the expectation **in the limit law**. We need no uniform integrability of the finite triple counts.

## 2. Application to almost covers

Write $`g[L]=\{gj:1\le j\le L,\ j\in\mathbb Z\}`$ and at uniform time modulo one put

```math
p_N(A)=\Pr(\|vt\|>1/N\text{ for all }v\in A).
```

Call a list tight in progressions if, for each $`\epsilon>0`$, eventually all but $`\epsilon N`$ labels lie in a union of at most $`C`$ generalized arithmetic progressions of rank at most $`C`$ and volume at most $`CN`$, with $`C`$ fixed depending on $`\epsilon`$. Here volume counts the parameter tuples. Offsets and steps are arbitrary integers.

**Theorem 2.** Let $`A`$ consist of at most $`N`$ distinct positive integer speeds of arbitrary size. Suppose $`p_N(A)\to0`$ and that outside two arbitrary grids $`g_i[N^{4/3+o(1)}]`$, the remaining list is tight in progressions. Then for every prescribed $`H_N\to\infty`$,

```math
\min_{g\ge1}p_N(A\cap g[N H_N])\longrightarrow0. \tag{3}
```

No sparsity condition on the labels on the two grids is needed. The hypothesis on the remaining list is equivalent to requiring that no sparse sublist of it has size bounded below by a positive multiple of $`N`$ along any subsequence. One implication is Cauchy–Schwarz on pair sums, the other follows by extracting the [sparse remainder](../progressions/README.md#1-separating-the-speeds) on a sequence violating tightness.

## 3. Proof and checks

1. [Conditional means and cuts](cuts.md) handles the sparse positions in opposite orders of divisibility.
2. [The prime comparison](comparison.md) averages over primes dividing the determinant of the exterior and progression hits.
3. [A common selection across primes](batches.md) controls the interior fluctuation before removing the horizontal selection.
4. [Passing to one grid](application.md) proves Theorem 2 and identifies the part of the argument that works for more grids.

Run the [finite checks](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

The checks concern the finite arithmetic of the shifts, the lifting multiplicity and the order cuts. The limiting estimates require the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
