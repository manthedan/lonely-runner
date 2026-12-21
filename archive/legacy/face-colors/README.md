# Simultaneous index tables along a long horizontal relation

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We prove conditional moment formulas for a sparse list of speeds observed together with a generalized arithmetic progression. In dimension three one may attach arbitrary tables to all three pairs of index coordinates simultaneously. In any dimension at least two one may use a table omitting each coordinate in turn. The result applies when the scaled length of one prescribed relation is sufficiently large, including lengths just below the critical scale $`N`$. The side lengths can differ.

The arithmetic step sums a modular inverse over one free column of an integer matrix. Repeated Cauchy–Schwarz removes the tables. Completion in the cyclic quotient lets us use the Weil bound for rational functions even when some of the shifts coincide.

## 1. The observations

Start with the [joint color setting](../row-colors/README.md#1-two-tables-of-index-colors), allowing the factors there and the following additional type. Take fixed $`d\ge2`$ and $`r\ge0`$. A factor has a reduced basis $`B`$ of determinant $`1/N`$, a nonzero functional $`a`$ with $`aB`$ integral, and a column $`h`$ of $`r`$ integral offsets. The columns of $`B`$ have lengths $`1/L_i`$ tending to zero, and the matrix of unit columns and its inverse are bounded. The extended lattice at time $`t`$ has points

```math
(Bj,N((aBj+h^Tk)t+n),k),\qquad
(j,n,k)\in\mathbb Z^d\times\mathbb Z\times\mathbb Z^r.
```

Prescribe one primitive horizontal relation $`z\in\mathbb Z^d`$, so $`aBz=0`$. Write

```math
L_*=\min_i L_i,\qquad M=|Bz|,\qquad e=2^{-d}.
```

Use the range

```math
M\to\infty,\qquad N/M=o(L_*^e),\qquad
N/M\le N^{e/2-\epsilon_0} \tag{1}
```

for a fixed $`\epsilon_0>0`$. In particular $`M\ge N L_*^{-e+\epsilon}`$ for any fixed $`\epsilon>0`$ suffices, since $`L_*\ll N^{1/d}`$. For balanced sides $`L_i\asymp N^{1/d}`$ the range includes $`M\ge N^{7/8+\epsilon}`$ in dimension two and $`M\ge N^{23/24+\epsilon}`$ in dimension three.

Impose the joint relation exclusion of the cited setting. With $`c`$ the integral row of all steps and offsets and $`\mathcal H`$ the direct sum of the prescribed lattices, require for some fixed $`\delta>0`$ that eventually

```math
cu=0,\quad u\text{ integral},\quad |u_i|\le\delta N L_i
\text{ for every }i
  \qquad\Longrightarrow\qquad u\in\mathcal H.
```

Here offsets have $`L_i=1`$, and $`z`$ generates the prescribed lattice of its block. As usual this hypothesis on a countable system concerns each finite subsystem.

At fixed layers allow arbitrary deterministic colors in compact metrizable spaces on each of

```math
(j_{\widehat i},k),\qquad 1\le i\le d,
```

where $`j_{\widehat i}`$ is the tuple omitting coordinate $`i`$. Use the [moving frame observation](../index-colors/observations.md), including fixed rational columns and all principal levels. The tables can vary with $`N`$ and are independent of the vertical integer $`n`$. Denote the limiting observation by $`\mathcal O`$.

## 2. Conditional moments

Let $`W`$ be a set of at most $`N`$ distinct positive integers with

```math
E_+(W)=\#\{(a,b,c,d)\in W^4:a+b=c+d\}=o(N^3).
```

At each rational center keep the least speed with that center, in $`W`$ or in a fixed containing list. Denote by $`\omega_v`$ the fraction of the centers at $`v`$ it wins. Keep these elections unchanged. Fix $`K`$ and assign deterministic intervals $`I_v,J_v\subset[-K,K]`$, possibly empty. Use uniform time modulo $`N!`$. Write $`X`$ for the count of winning hits in $`W`$ with $`N(vt-n)\in I_v`$, and $`Y`$ for the count of ordered pairs of distinct winning hits obeying the two tests in order. The single means are

```math
\mu_I=\frac1N\sum_{v\in W}\omega_v |I_v|,\qquad
\mu_J=\frac1N\sum_{v\in W}\omega_v |J_v|.
```

**Theorem.** Under §1, in every joint weak limit with convergent means,

```math
\mathbb E[X\mid\mathcal O]=\lim\mu_I.
```

For the second identity require additionally that $`W`$ and every fixed bounded window of each observation have polynomially bounded speeds, as in [the marked-pair theorem](../marked-pairs/README.md#1-the-result), and

```math
\#\{(v,w)\in W^2:H(v,w)<N^{\beta-\eta_N}\}=o(N^2),
  \qquad H(v,w)=\frac{\max(v,w)}{\gcd(v,w)},
```

for some $`\eta_N\to0`$ and the [five-prime exponent](../three-omissions/README.md#1-weighted-triples) $`\beta=2.704189443\ldots`$. Then

```math
\mathbb E[Y\mid\mathcal O]=\lim\mu_I\mu_J.
```

The [rectangular sum](inverse.md) gives the arithmetic cancellation for the [frame comparison](frames.md) when $`M=o(N)`$. For $`M\gg N`$ drop this relation in the joint exclusion after shrinking $`\delta`$, since no nonzero multiple fits in the smaller box. That case allows arbitrary full-index colors by [the critical length argument](../shorter-colors/README.md). The two cases suffice by further extraction in each finite system. The [transfer](transfer.md) verifies the moment formulas and the application below.

## 3. Application at arbitrary heights

Suppose $`V=S\sqcup W`$ has at most $`N`$ distinct positive integer speeds, $`E_+(W)=o(N^3)`$ and

```math
\Pr_t(\|vt\|>1/N\text{ for all }v\in V)\to0,
  \qquad
  \sup_{g\in\mathbb N}|V\cap g[CN]|=o_C(N)
  \quad\text{for each fixed }C,
```

where $`g[L]`$ denotes the first $`\lfloor L\rfloor`$ positive multiples of $`g`$. Allow the [finite approximations](../translated-colors/outside.md#1-admissible-selections) of $`S`$ in the arbitrary selection case there, also using [the table rules](../row-colors/application.md) for the corresponding factors and the following rules in the new factors of §1.

On bounded layers and in fixed boxes $`|j_i|\le C' L_i`$, allow bounded Boolean combinations of tests in which the permitted values of $`j_i`$ form a bounded union of intervals depending arbitrarily on $`j_{\widehat i}`$ and the layer. Different tests may use different $`i`$. Fixed residue classes are allowed. This includes arbitrary table tests on every collection of all but one index. The bounds may depend on the approximation accuracy.

**Corollary.** For constants $`c>0,C<\infty`$ and all sufficiently large $`N`$,

```math
\begin{aligned}
  \#\{(v,w)\in W^2:H(v,w)\le N^{\beta-c}\}&\ge cN^2,\\
  \max_{g\ge1}|W\cap g[N^{\beta-c}]|&\ge
    N\exp(-C\log N/\log\log N).
\end{aligned}
```

No upper bound on the original speeds is needed. The proof is in [the transfer, §3](transfer.md#3-the-moments-and-the-height-reduction).

## 4. Finite checks

Run the [standalone checks](check_faces.py) with Python 3.9 or later and assertions enabled.

```sh
python3 -IB check_faces.py
```

The checks cover 392204 finite-field shift lists including 367040 cases with cancellation of opposite signs, 5112 cyclic quotients and 200352 column lifts including 6816 at levels above one. They also test 32 box inequalities with 32080 summands. The analytic estimates and limiting steps use the proofs above.
