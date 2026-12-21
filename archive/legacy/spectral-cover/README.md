# How many prime scales must contribute at each speed?

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We give a lower bound on the cost of suppressing three-harmonic relations by removing ranges of largest prime factors. The ranges may be chosen separately at each speed. In the common-start case at a sparse polynomial scale, near coverage forces a single positive proportion of speeds to have many relations in **each** of a list of prime ranges of total logarithmic width greater than $`0.09`$. This holds for every fixed finite subdivision, however fine.

## 1. Deleting prime ranges

Let $`V`$ consist of at most $`N`$ distinct positive integers satisfying

```math
[v]=\mu>2,\qquad (v,w)\le N^{o(1)}\quad(v\ne w\in V). \tag{1}
```

We use $`[u]`$ for a uniform limiting exponent $`\lim\log_N|u|`$, assume $`\mu`$ fixed and finite, and write $`(v,w)`$ for the gcd. A common factor may first be divided out.

Give each $`v`$ a target $`A_v`$ on the circle, a union of at most $`K`$ intervals in arbitrary positions, with

```math
m_v=|A_v|\le N^{-1+o(1)},\quad m=\sum_v m_v\le2,\qquad
p_N=\Pr\{vt\notin A_v\text{ for all }v\in V\}
```

for uniform $`t`$. Fix $`1/2<\alpha<1`$ and an integer $`J\ge1`$. For each $`v`$ one may forbid any union $`I_v`$ of at most $`J`$ intervals in $`[\alpha,1]`$, allowing any choices at endpoints. Write

```math
e_v=\int_{I_v}\frac{du}{u},\qquad
s_v=1-e_v\ge1+\log\alpha>0.
```

For a nonzero integer $`k`$ use its largest prime factor $`P^+(k)`$, taking $`P^+(\pm1)=1`$. Put

```math
u(k)=\min(1,\log_N P^+(k)).
```

The signed harmonic $`(v,k)`$ passes if $`u(k)\notin I_v`$.

**Theorem 1.** If $`\limsup p_N\le10^{-9}`$ then there exist constants $`c>0`$, $`B<\infty`$ such that the following holds eventually. Use any ranges as above with

```math
\sum_v m_v\,\frac{e_v}{1-e_v}\le0.2039. \tag{2}
```

Delete any additional set of signed harmonics of total weight at most $`c`$, giving $`(v,k)`$ weight $`m_v^2`$. Then the sum of $`m_xm_y m_z`$ over the ordered records

```math
\begin{gathered}
a x+b y+d z=0,\qquad x,y,z\in V\text{ distinct},\\
0<|a|,|b|\le BN,\qquad 0<|d|\le 2BN\max(V)/\min(V),\\
(x,a),(y,b)\text{ passing and undeleted}
\end{gathered} \tag{3}
```

is at least $`c`$. Signs and multiples count.

There is no restriction on the third harmonic other than the magnitude bound and nonvanishing. The [proof](cost.md) uses the two shifted windows of [the smooth harmonic estimate](../smooth-cert/README.md), with a separate variance cost for each speed.

## 2. Simultaneously active ranges

Suppose in addition that

```math
\mu>5/2,\qquad E(V)\le N^{3-\kappa}
```

with $`\kappa>0`$ fixed, where $`E`$ counts ordered equal pair sums. Partition $`[3/4,1]`$ into any fixed finite list of $`J`$ intervals, assigning each common endpoint to just one part. Use the width $`\int_I du/u`$ for any union $`I`$ of parts.

**Theorem 2.** If $`\limsup p_N\le10^{-9}`$, there are constants $`C>0`$ and $`B<\infty`$ such that eventually one can choose the following.

* A common subcollection of the parts with total width greater than $`0.09`$.
* A set $`S\subset V`$ with $`\sum_{v\in S}m_v\ge C`$.

For **every** $`v\in S`$ and **every** part $`I`$ in the subcollection, one has

```math
\sum_{\substack{\text{records as in (3) without the passing tests}\\
x=v,\ u(a)\in I}} m_y m_z\ge C.
```

Here no deletions are made. In particular if $`m_v\le K'/N`$ for fixed $`K'`$ then $`|S|\gg N`$ and every such speed and part have $`\gg N^2`$ records. These choices may depend on $`N`$ and the constants may depend on the partition.

For example in the common-start case $`A_v=[-1/N,1/N]`$ on the circle, the latter conclusions hold with $`K'=2`$.

To prove the theorem apply Theorem 1 with $`\alpha=3/4`$. Use its constants $`B,c`$ and call a part active at $`v`$ when the indicated sum is at least $`c/(4J)`$. Take $`I_v`$ to be the union of all active parts there. Records with $`u(a)<3/4`$ contribute $`o(1)`$ in total by [the smooth coefficient estimate](../raw-relations/README.md#1-statements) at cutoff $`N^{1+o(1)}`$, since $`(\mu-1)/2>3/4`$. The remaining records passing even the first test have total weight at most $`mc/4\le c/2`$ by summing over inactive parts. Therefore the left side of (2) must exceed $`0.2039`$ eventually.

For $`e_v\le0.09`$, the price per unit $`m_v`$ is at most $`9/91`$, and for all $`v`$ it is at most $`1/2`$ since $`\log(4/3)<1/3`$. Thus the speeds with $`e_v>0.09`$ have total target length at least

```math
2(0.2039-18/91)>0.
```

Keep the most massive of the at most $`2^J`$ patterns of active parts there, decreasing $`C`$ as necessary. This proves Theorem 2.

There is a closed-set consequence independent of the partition. Let $`\mathcal P`$ be the compact set of all largest prime exponents on any coefficient in [critical primitive families](../height-spectrum/README.md#1-the-minimum-height) along subsequences of these lists. If no such family exists take $`\mathcal P=\varnothing`$.

**Corollary 3.** Under the assumptions of Theorem 2,

```math
\int_{\mathcal P}\frac{du}{u}\ge
  1-\frac{10001538263}{11039581612-10^6}>0.0939.
```

In particular $`\mathcal P`$ has positive Lebesgue measure. Its lower endpoint equals the least critical height by [the height theorem](../height-spectrum/README.md#1-the-minimum-height).

To see this, enclose $`\mathcal P`$ in any relative neighborhood $`I`$ that is a finite union of intervals in $`[3/4,1]`$, with width $`e`$. Forbid $`I`$ at all speeds. If the sum in (3) without deletions does not tend to zero at some fixed cutoff $`B`$, the number of records has exponent $`3`$ along a subsequence by (1), the weight bound and [the raw count](../raw-relations/README.md#1-statements). Restrict to one limiting exponent $`f`$ of the common gcd of the harmonics and one limiting exponent $`h`$ of the primitive height, preserving the count exponent. Then $`f+h\le1`$ and division gives at least $`N^{3-f-o(1)}`$ primitive records up to sign. The raw count forces $`f+h=1`$ and criticality. The primitive largest prime exponents are at least $`(\mu-1)/2>3/4`$, while $`f<1/4`$. Hence the original largest prime exponent in the first position, after a subsequence and full restriction, belongs to $`\mathcal P`$, impossible for the passing records.

Thus in [the cost computation](cost.md#3-the-numerical-margin) we may take $`B_N\to\infty`$ sufficiently slowly with zero deletions. Since $`q_j\le d_j e/(1-e)`$ and $`100\sum_j T_j d_j=10001538263`$, it gives

```math
-10^6\le-11039581612+\frac{10001538263}{1-e}.
```

Approximate the compact set from outside to obtain the result.

## 3. A mixed moment with two full counts

We can restrict just **one** of three factors in a centered cubic moment, leaving both other counts untruncated. This uses the additional arithmetic assumptions of §2. Give a fixed finite list of tests, indexed by $`i`$. Each uses targets $`A_{i,v}`$ as in §1 with total measure $`O(1)`$. They may overlap. Put

```math
f_{i,v}=\mathbf1_{A_{i,v}},\qquad
X_i=\sum_v\big(f_{i,v}(vt)-|A_{i,v}|\big).
```

Choose forbidden sets $`I_{i,v}`$ as in §1, with a common fixed $`\alpha,J`$ and all containing some fixed relative neighborhood of $`\mathcal P`$ in $`[\alpha,1]`$. Here require $`\mathcal P\subset(\alpha,1]`$. If $`\mathcal P`$ is empty this last condition on the forbidden sets is vacuous.

Define

```math
Z_i=\sum_{v}\frac1{s_{i,v}}
\sum_{\substack{k\ne0\\u(k)\notin I_{i,v}}}
\widehat f_{i,v}(k)e^{2\pi i k v t},
  \qquad s_{i,v}=1-\int_{I_{i,v}}\frac{du}{u}.
```

There is no cutoff on $`k`$. The sums converge in $`L^3`$ for each list by the coefficient bound $`O(1/|k|)`$ and Hausdorff–Young.

**Theorem 4.** Write $`m_{ij,v}=|A_{i,v}\cap A_{j,v}|`$ and let $`m_{ijl,v}`$ denote the analogous triple intersection length. Then

```math
\begin{aligned}
  \mathbb E X_i X_j&=\mathbb E X_i Z_j+o(1)=\sum_v m_{ij,v}+o(1),\\
  \mathbb E Z_i Z_j&=\sum_v m_{ij,v}
    \frac{1-\int_{I_{i,v}\cup I_{j,v}}du/u}{s_{i,v}s_{j,v}}+o(1).
\end{aligned}
```

Moreover for $`Y_i,Y_j,Y_l`$ chosen separately to be either $`X`$ or $`Z`$ at their respective indices, with at least one $`Z`$,

```math
\mathbb E Y_iY_jY_l
  =\sum_v m_{ijl,v}+o(1).
```

Repeated indices are allowed. In particular any difference between two choices of $`Z`$ on the same targets has vanishing limiting third mixed moment against **any two** of these fields, including two full counts. The theorem makes no coverage assumption.

We give the [unbounded harmonic estimate](tails.md) first and then [prove the moment identities](mixed.md). These are asymptotic moments on the original probability spaces. Passing third moments to a limiting distribution could require additional control on tails.

## 4. Finite checks

Run the two scripts from this directory with Python 3.10 or later and assertions enabled. Both use only the standard library.

```sh
python3 -IB check_cost.py
python3 -IB check_tails.py
```

[The price calculation](check_cost.py) checks the exact constants, the margin in (2) and 6,930 individual cell prices. [The counting test](check_tails.py) verifies the span alternatives at 10,400 small triples and cutoffs, including 4,398 planar cases and 38,228 nonzero projected minors. The checker of [the original quadratic inequality](../smooth-cert/check_pencil.py) is also used by the proof. The Fourier and limiting arguments require separate proof review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
