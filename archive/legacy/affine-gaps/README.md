# Short translated progressions and three sparse grids

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For at most $`N`$ distinct positive integers $`V`$ put

```math
p_N(V)=\Pr_t(\|vt\|>1/N\ \text{for all }v\in V),\qquad
E(V)=\#\{(a,b,c,d)\in V^4:a+b=c+d\}.
```

Time is uniform on the circle and $`\|\cdot\|`$ is distance to the nearest integer. Write $`[L]=\{1,\ldots,\lfloor L\rfloor\}`$. A grid $`g[L]`$ has positive integer step $`g`$. A translated progression $`h+g[L]`$ also has an arbitrary integer offset $`h`$. An almost cover has $`p_N(V)\to0`$. A sparse list has $`E(V)=o(N^3)`$.

## 1. Theorems

Call a list tight in translated progressions if for every $`\delta>0`$, eventually all but $`\delta N`$ of its members lie in at most $`C`$ translated progressions of length $`CN`$, for some constant $`C`$ depending on $`\delta`$. All steps and offsets may vary.

**Theorem 1.** There is an absolute $`\eta>0`$ with the following property. Partition an almost cover as $`V=G\sqcup W\sqcup R`$, where $`G`$ is tight in translated progressions, $`W`$ is sparse and $`|R|\le\eta N`$. Suppose $`W`$ lies on at most three grids $`d_i[N L_i]`$ with $`L_i\ge1`$ and

```math
\max_{i,j:\ i\ne j} L_i L_j\le N^{1/3+\eta}. \tag{1}
```

For a single grid impose the bound on its one length factor. Then for every prescribed $`H_N\to\infty`$,

```math
\min_{g\ge1}p_N\big((G\cup R)\cap g[N H_N]\big)\to0.
\tag{2}
```

For example three grids of length $`N^{7/6+\eta/2}`$ suffice. The conclusion uses a grid starting at zero even though the progressions for $`G`$ can be translated arbitrarily far. For **one or two** grids it suffices to bound each length factor separately by $`N^{1/3+\eta}`$. For three grids the theorem also holds in place of (1) under the following alternative, with $`B_i=d_i NL_i`$,

```math
L_i\le N^{1/3+\eta}\quad\text{for all }i,\qquad
N\operatorname{lcm}(d_i,d_j)\ge N^\eta\min(B_i,B_j)
  \quad(i\ne j).
\tag{3}
```

In (3) the power of separation can be any **fixed** positive exponent independent of the length allowance. We specify the quantifiers in the proof. As in [the result for short grids through zero](../gap-grids/README.md), if $`R`$ is sparse too, then $`G`$ itself almost covers.

**Theorem 2.** For each $`\epsilon>0`$ there is a $`\rho>0`$ such that for every fixed positive integer $`C`$ there are $`\gamma>0,N_0`$ with the following property. Let $`N\ge N_0`$ and partition $`V=G\sqcup W\sqcup R`$. Suppose

* $`G`$ lies on at most $`C`$ translated progressions of length $`CN`$,
* $`W`$ lies on at most three grids as in (1) with $`\rho`$ in place of $`\eta`$, and $`E(W)\le\gamma N^3`$,
* $`|R|\le\rho N`$ and $`p_N(V)\le\rho`$.

Then $`p_N(G)<\epsilon`$. The same holds with the individual length bounds for one or two grids, or under the alternative (3) with the length allowance $`\rho`$ and any fixed power of separation, allowing $`N_0`$ to depend on that power.

To deduce Theorem 1, choose $`\epsilon`$ small enough for [the common-start bound](../torus-lines/README.md#the-direction-that-almost-covers), and take $`\eta<\rho/3`$. Move at most $`\eta N`$ speeds from $`G`$ to the exceptions to obtain a fixed finite collection of progressions. Sparsity supplies the energy bound at the corresponding $`C`$. The resulting progressions contain more than $`.51N`$ labels by Theorem 2 and the common-start bound. Apply [removal of translates, Theorem A](../affine-reduction/README.md#1-translated-progressions) to the full almost cover. This gives (2) with $`V`$ in place of $`G\cup R`$. For each fixed $`A`$ the sparse list has $`o(N)`$ members on any $`g[AN]`$, uniformly by Cauchy–Schwarz on pair sums. Slow $`H_N`$ sufficiently and discard those members at cost $`o(1)`$ as in [the linear case](../gap-grids/README.md#1-theorems). This gives (2), and also permits dropping a sparse $`R`$.

## 2. The new estimates

With one or two grids we use [a cubic estimate](transfer.md#2-one-or-two-grids) independent of the translates. With three grids the proof uses [the three-grid inequalities](../gap-grids/balance.md) without changing the numerical constants. We need a single outside count to retain its mean on the intersection of two events. One event records some counts inside another sparse grid. The other asks for misses of arbitrary selected translates. Even if the steps of a translated progression and a sparse grid have a large common divisor, the offset of that progression may point outside that divisor.

[Independent translations on a rectangle](corners.md) removes precisely these offset variables. The proof averages over two shifts adapted to the two sparse grids, obtaining four copies of the translated systems. Copies with a common base can still have conditionally independent offsets. [The outside estimate](outside.md) combines this with prime averaging and the conditional independence of horizontal colors.

## 3. Merging the grids

Suppose Theorem 2 fails for a fixed $`\epsilon`$. Take counterexamples with $`\rho=1/k`$ for increasing $`k`$, each with a fixed $`C_k`$ and with $`N\to\infty`$, $`E(W)/N^3\to0`$. In the alternative case one can have a different fixed separation exponent $`\sigma_k>0`$ for each $`k`$. We specify the uniform estimates for choosing one example from each sequence in [the diagonal argument](transfer.md#1-the-two-estimates). Require $`\sigma_k\log N/\log\log N\to\infty`$ in that case. The miss of $`G`$ remains at least $`\epsilon`$. Drop $`R`$ on the diagonal at cost $`o(1)`$.

Take the polynomial-height sublist and divide by the common divisor $`b`$ as in [the preparation of the linear case](../gap-grids/README.md#2-preparing-the-lists). Take a minimal almost-covering prefix and prune $`W`$ for reduced pair height exactly as there. A translated progression restricted to multiples of $`b`$ stays in one translated progression after division, of no larger length, by solving one linear congruence. For a sparse grid $`(d_i,B_i)`$ use the new pair

```math
(d_i/\gcd(b,d_i),\,B_i/b).
```

This cannot increase length. It also cannot decrease the ratio

```math
\frac{N\operatorname{lcm}(d_i,d_j)}{\min(B_i,B_j)}.
```

Indeed the new lcm is the old one divided by its gcd with $`b`$. Omit empty grids. The new steps are polynomially bounded. The bounds are polynomial too since their ratios to the steps are at most $`N^{4/3+o(1)}`$.

With three grids in the pair product case take a subpower $`K_N`$ growing sufficiently rapidly for the enlargement below. If two grids have the last displayed ratio at most $`K_N`$, replace them by the single grid with step $`\gcd(d_i,d_j)`$ and bound $`\max(B_i,B_j)`$. It contains both. Its length is at most

```math
\frac{K_N}{N}\frac{B_i}{d_i}\frac{B_j}{d_j}.
```

This follows by multiplying the bounds and using $`\gcd(d_i,d_j)\operatorname{lcm}(d_i,d_j)=d_i d_j`$. Its length is therefore at most $`N K_N L_i L_j\le N^{4/3+o(1)}`$. Stop after this one merger. For the separated alternative or for at most two grids no mergers are required.

Use [the nested enlargement](../gap-grids/README.md#2-preparing-the-lists) on the resulting at most three grids. For clarity, with $`D_N`$ as in [the projection corollary](../projected-hits/cuts.md), the levels are

```math
\big(d/\gcd(d,D_N^{2j}),\,B(\log N)^j\big),
  \qquad 0\le j\le J_N.
```

Choose one level short of the end or earlier with $`o(N)`$ newly included labels on passing to the next level, and delete those new labels for every chosen grid. Take $`J_N\to\infty`$ sufficiently slowly. The loss in the lcm ratio is at most $`(D_N^4\log N)^{J_N}`$. For the pair product case choose $`K_N`$ larger than this loss times $`\log N`$, still subpower. In the separated alternative choose example sizes large enough that this loss times $`\log N`$ is smaller than $`N^{\sigma_k}`$. This is possible using any fixed sufficiently slow choice of $`J_N`$ with subpower loss, since at fixed $`k`$ the separation exponent is fixed. Thus if three grids remain every pair has ratio at least $`\log N`$. Each outside label satisfies [the two alternatives (2)](outside.md#1-the-claim).

[The conditional argument](transfer.md) now finishes the proof.

## 4. Finite checks

Run the [integer checks](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

They test the length and separation comparisons, the layer substitutions in the four observations and the finite rectangle inequality. The limiting laws are separate mathematical arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
