# Overlapping tables of index colors in balanced progressions

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We prove two conditional moment identities for sparse speeds observed together with a balanced progression carrying a short horizontal relation. The scaled length of this relation may grow to infinity at any rate. We can observe arbitrary functions of overlapping groups of index coordinates. We also deduce an obstruction to almost coverage at unrestricted heights.

## 1. Two tables of index colors

Use the presentations and observations of [the joint color theorem](../translated-colors/README.md#2-joint-version), allowing its factors and the following additional type. In each new factor take a horizontal dimension $`d\ge2`$, a reduced basis $`B`$ of determinant $`1/N`$ with column lengths $`1/L_i`$ and

```math
L_i\asymp L=N^{1/d}.
```

The unit column matrix and its inverse are bounded. The nonzero linear functional $`a`$ has $`aB`$ integral, and the column $`h`$ of $`r`$ offsets is integral. The extended lattice at time $`t`$ has points

```math
(Bj,N((aBj+h^Tk)t+n),k),\qquad
(j,n,k)\in\mathbb Z^d\times\mathbb Z\times\mathbb Z^r.
```

Prescribe one primitive relation $`z\in\mathbb Z^d`$ with

```math
aBz=0,\qquad M=|Bz|\to\infty.
```

The following is a joint hypothesis. Let $`c`$ be the integral row of all steps and offsets, $`\mathcal H`$ the direct sum of the prescribed relation lattices in their own blocks, and $`L_i=1`$ on offsets. For some fixed $`\delta>0`$ and all large $`N`$ require

```math
cu=0,\quad u\text{ integral},\quad |u_i|\le\delta N L_i
\ \text{for all }i\qquad\Longrightarrow\qquad u\in\mathcal H.
```

In each new block $`z`$ generates the prescribed lattice. The bases, speeds, relations and colors may all depend on $`N`$.

Choose $`I`$ of size $`d-1`$ among the horizontal coordinates. Observe arbitrary deterministic colors on $`(j_I,k)`$ and finitely many linear phases $`\exp(2\pi i\alpha_N^T j)`$ with arbitrary real frequencies. When $`d\ge3`$ split the horizontal coordinates into blocks $`B_0,U,V_0`$ of sizes $`d-3,2,1`$, with $`I=B_0\cup U`$. We may simultaneously observe arbitrary deterministic colors on

```math
(j_{B_0},j_U,k),\qquad (j_{B_0},j_{V_0},k).
```

For instance in dimension four the first table can use coordinates $`1,2,3`$ and the second can use $`1,4`$. Each table may be chosen arbitrarily. As in [the moving frame model](../index-colors/observations.md), colors take values in fixed compact metrizable spaces and do not depend on $`n`$. Allow all principal levels and fixed rational indices. Write $`\mathcal O`$ for the limiting joint observation.

## 2. Moment formulas

Let $`W_{\mathrm{sp}}`$ be a set of at most $`N`$ positive integers with $`E_+(W_{\mathrm{sp}})=o(N^3)`$, where $`E_+`$ counts ordered solutions of $`x+y=z+w`$. At a rational center $`n/v`$ keep only the least speed having that center in $`W_{\mathrm{sp}}`$ or in a prescribed containing list. Use these winning choices throughout. At fixed $`K>0`$ allow arbitrary intervals $`I_v,J_v\subset[-K,K]`$, including empty ones, for each label. Let $`A`$ count winning hits from $`W_{\mathrm{sp}}`$ with $`N(vt-n)\in I_v`$, and $`Y`$ count ordered pairs of distinct winning hits with respective errors in the two families in order. Take uniform time modulo $`N!`$ and write $`\mu_I,\mu_J`$ for the individual means.

**Theorem.** Under the preceding assumptions, in any joint weak limit with converging means,

```math
\mathbb E[A\mid\mathcal O]=\lim\mu_I.
```

For this estimate there is no bound on the size of the speeds. For the pair estimate additionally assume the [polynomial size requirements](../marked-pairs/README.md#1-the-result) and the [fourth-stage pair hypothesis](../fourth-stage/applications.md#2-conditional-moments). Thus $`W_{\mathrm{sp}}`$ and every fixed bounded window of each presentation have polynomially bounded speeds, and

```math
\#\{(v,w)\in W_{\mathrm{sp}}^2:\max(v,w)/\gcd(v,w)<N^{\beta-\eta_N}\}
  =o(N^2)
```

for some $`\eta_N\downarrow0`$, with $`\beta=2.70997420427112\ldots`$ as in [the fourth-stage bound](../fourth-stage/README.md#1-weighted-triples). Then

```math
\mathbb E[Y\mid\mathcal O]=\lim\mu_I\mu_J.
```

Both conclusions allow countably many factors if the hypotheses hold on each finite subsystem.

## 3. Application at arbitrary heights

Write $`g[L]=\{gj:1\le j\le L,\ j\in\mathbb Z\}`$. Let $`V=S\sqcup W`$ have at most $`N`$ distinct positive integer speeds, with

```math
\Pr_{t\in\mathbb R/\mathbb Z}(\|vt\|>1/N\text{ for all }v\in V)\to0,
  \qquad
  \sup_{g\in\mathbb N}|V\cap g[CN]|=o_C(N)
  \quad\text{for every fixed }C.
```

Use the [finite approximations](../translated-colors/outside.md#1-admissible-selections) from the arbitrary selection case there, also permitting our new factors with the [table and interval rule](application.md#1-describing-a-selection). In particular one may use both tables and additionally cut the last coordinate by a bounded number of intervals depending arbitrarily on all the others.

**Corollary.** If $`S`$ admits such approximations and $`E_+(W)=o(N^3)`$, some constants $`c>0`$, $`C<\infty`$ satisfy, for all sufficiently large $`N`$,

```math
\begin{aligned}
  \#\{(v,w)\in W^2:\max(v,w)/\gcd(v,w)\le N^{\beta-c}\}&\ge cN^2,\\
  \max_{g\in\mathbb N}|W\cap g[N^{\beta-c}]|&\ge
    N\exp(-C\log N/\log\log N).
\end{aligned}
```

There is no bound on the speeds in this corollary.

## 4. Proof map

1. [Lattice tails](tail.md) bounds the contribution of the exceptional relation columns even when $`N/M`$ grows arbitrarily slowly.
2. [Averaging one row](row.md) compares the auxiliary phase law with independent phases while retaining arbitrary colors of all but one horizontal coordinate.
3. [A second moment with parameters](incidence.md) permits another arbitrary table that shares $`d-3`$ coordinates with the first.
4. [Transfer](transfer.md) proves the moment formulas. A four-point average verifies that the nilmanifold approximation can retain the two blocks of variables.
5. [Selection rules](application.md) proves the corollary by preserving the tables and interval cuts through height reduction.

## 5. Arithmetic checks

Run with Python 3.10 or later and assertions enabled. The [standard-library script](check_rows.py) tests 1,431,000 prime-residue configurations, 64,260 normalization and exponent identities, 10,640 cases of congruence compatibility, 32,400 terms of four-point sums and 1,944 interval meshes with masks. The limiting statements use the proofs above.

```sh
python3 -IB check_rows.py
```
