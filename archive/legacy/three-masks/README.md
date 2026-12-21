# Three sparse families with separate projections

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We exclude almost coverage by three sparse families without estimating triples that use one speed from each. The input across two families is a first moment against any event of the other family. In the interval argument we charge the last departure from a family and also test whether each possible receiving family has lost all its initial intervals.

## 1. Statement

For a set $`V`$ of at most $`N`$ distinct positive integer speeds write

```math
p_N(V)=\Pr_{t\bmod 1}(\|vt\|>1/N\text{ for all }v\in V)
```

with uniform time. Write $`g[L]=\{gj:1\le j\le L,\ j\in\mathbb N\}`$. A family is sparse if the number of its ordered solutions to $`a+b=c+d`$ is $`o(N^3)`$.

**Theorem.** Partition $`V`$ into three sparse families $`V_0,V_1,V_2`$ with

```math
V_i\subseteq g_i[N^{4/3+o(1)}].
```

The positive integer steps have no height restriction. For each ordered pair $`i\ne j`$ put $`d_v=g_i/\gcd(g_i,v)`$ for $`v\in V_j`$ and suppose

```math
\sup_{A>0}\Pr_{n\bmod g_i}
(\exists v\in V_j\cap(A,2A]:d_v\mid n)=o(1). \tag{1}
```

Then $`\liminf p_N(V)>0`$. Deleting $`o(N)`$ exceptional speeds before the hypotheses is harmless.

For example suppose for every ordered pair of steps and some fixed $`\delta>0`$,

```math
g_i/\gcd(g_i,g_j)\ge N^{1/3+\delta}.
```

No polynomial bound on the steps is needed even in this example. For $`D=g_i/\gcd(g_i,g_j)`$ a speed $`g_j k`$ has denominator $`D/\gcd(D,k)`$. If $`D>N^4`$, summing reciprocals over the labels proves (1). Otherwise $`D`$ has $`N^{o(1)}`$ divisors. There are at most $`N^{1-\delta/2+o(1)}`$ indices in the grid with denominator at most $`N^{\delta/2}`$, since each such index is divisible by $`D/d_v`$. Delete these for every pair. Summing over the remaining distinct denominators gives (1). The conclusion also applies directly whenever the reciprocal sum of distinct denominators is small for other reasons.

**Uniform consequence.** For each fixed $`\delta>0`$ there are $`c,\eta>0`$ such that, for all sufficiently large $`N`$, under this separation of steps and with grid lengths at most $`N^{4/3+\eta}`$, either $`p_N(V)\ge c`$ or one family has additive energy at least $`cN^3`$. Otherwise use counterexamples with $`c,\eta\downarrow0`$. The theorem leaves open arbitrary overlaps of the grids and families of large additive energy.

## 2. Single counts and marginal laws

Assume toward a contradiction that $`p_N(V)\to0`$ along a subsequence. In each family separately prune to obtain

```math
\#\{(v,w)\in V_i^2:\max(v,w)/\gcd(v,w)\le JN\}
  =o_J(N^2) \qquad(J>0\text{ fixed}). \tag{2}
```

Indeed any $`b[CN]`$ with fixed $`C`$ contains $`o(N)`$ members of the family by Cauchy–Schwarz on pair sums and sparsity. Use [the pruning argument](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) within the family. The deleted winning intervals have total length $`o(1)`$, so the remaining families still almost cover. All grid and projection assumptions persist.

Elect afresh in each family, retaining the smallest speed at each center $`n/v`$ and its interval $`|vt-n|\le1/N`$. This preserves the union. For fixed displacement $`u\ge0`$, possibly depending on $`N`$, let $`X_i(u)`$ count winning intervals containing both $`t,t+u`$. We use the [projection theorem](../projection-cuts/README.md#1-the-projection-theorem) for family $`j`$ with modulus $`g_i`$ when $`i\ne j`$. Its marks depend only on the gcd of numerator and speed and have total weight at most one per center. For any single count $`Z_j`$ listed below we obtain

```math
\left\|\mathbb E[Z_j\mid g_i t\bmod 1]-\mathbb E Z_j\right\|_2=o(1). \tag{3}
```

* One can take $`X_j(u)`$ or an increment of departures between two displacements. These are single intervals in the scaled error at the initial time.
* One can count winners present at $`t+u`$ but whose intervals did not contain $`t`$. Use the scaled error at $`t+u`$. Conditioning on the shifted residue gives the same information.

The estimates are uniform in the displacements. Every event defined from the corresponding intervals of family $`i`$ at fixed displacements is measurable in $`g_i t\bmod1`$. Indeed translation by $`1/g_i`$ preserves its entire configuration with time measured relative to $`t`$, since all speeds in that election are multiples of $`g_i`$. This is why we elect separately.

Take subsequences with joint limiting laws for the counts at the displacements under consideration. Let

```math
w_i=\lim 2|V_i|/N,\quad
H_i^*(u)=\lim\sum_{v\in V_i}(2/N-vu)_+,\quad
h_i(u)=\lim\mathbb E X_i(u).
```

Then in the limiting law, writing $`(x)_k`$ for the falling factorial,

```math
\mathbb E X_i(u)=h_i(u)\le H_i^*(u),\qquad
\mathbb E(X_i(u))_2=h_i(u)^2,\qquad
\mathbb E(X_i(u))_3\le H_i^*(u)^3. \tag{4}
```

For the last assertion use the [centered estimate for varying widths](../residual-grid/widths.md), with scaled radii $`(1-Nvu/2)_+`$ at the uniform midpoint. Divide out $`g_i`$ first. This preserves (2), sparsity and uniform time, and the internal election descends exactly since all labels share this step. The estimate with cap $`k`$ gives an upper bound $`H_i^*(u)^3`$ in the upper limit for

```math
\mathbb E\left[(X_i(u))_2 \min((X_i(u)-2)_+,k)\right].
```

This proves the limiting cubic bound and uniform integrability of the squares, using the cap equal to $`k`$ in the tail $`X_i(u)\ge k+2`$ and then letting $`k\to\infty`$. The finite second factorial moment is the square of the single mean up to $`o(1)`$ by (2) and [the marked pair estimate (6)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers). In that estimate use the overlap of the two shortened intervals divided by the shorter original length, with distances measured in the longer original length, adding the two signs. These kernels have bounded support and variation. Their integrals give the product of the two shortened lengths after restoring the two scales. Equal centers never contribute to the factorial count within this election. This gives (4).

For $`i\ne j`$, (3) can be paired with $`X_i(u)`$ by its bounded second moment. Thus in the joint limiting law at any such displacement

```math
\mathbb E X_i X_j=h_i h_j,\qquad
\mathbb E X_i 1_{\{X_j>0\}}=h_i\Pr(X_j>0). \tag{5}
```

## 3. Excluding almost coverage

We must have $`w_i\le1`$. Otherwise the other families have total raw mean strictly below one in the limit. Pair their initial counts by (3) with the event that family $`i`$ misses. Almost coverage would force this event to have probability tending to zero. The [fixed linear grid theorem](../relative-grid/README.md#1-statement), after dividing by $`g_i`$, then contradicts sparsity.

Choose $`\tau`$ with $`\sum_{v\in V}\min(v\tau,2/N)=2/5`$, using continuity and almost coverage. Set $`s_i=w_i-H_i^*(\tau)`$ and enlarge $`H_i^*(\tau)`$ to $`H_i`$ so that

```math
\sum H_i=8/5,\qquad H_i+s_i\le1.
```

This is possible since $`\sum w_i\le2`$ and $`\sum s_i=2/5`$. Here and below use limiting values. Relabel so that $`s_0`$ is largest and $`H_1\ge H_2`$. Put $`X_i=X_i(\tau)`$, $`h_i=h_i(\tau)`$, $`q_i=\Pr(X_i>0)`$ and $`Q_i=\Pr(X_i(0)>0)`$. The second and third Bonferroni bounds from (4) give

```math
h_i-h_i^2/2\le q_i\le h_i-h_i^2/2+H_i^3/6,\qquad
Q_i\le U(H_i+s_i),\qquad U(x)=x-x^2/2+x^3/6,
```

using monotonicity of $`x-x^2/2`$ on $`[0,1]`$ for the initial counts. By (5) we have all inputs to [the three-count inequality](balance.md). It contradicts [the mesh bound](mesh.md#3-charging-one-family), proving the theorem.

## 4. Exact check

Run the [certificate](check.py) with assertions enabled, using Python 3.10 or later.

```sh
python3 -IB check.py
```

[The verification](balance.md#3-exact-verification) uses only integer arithmetic, including the signs of all coefficients on the terminal simplices.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
