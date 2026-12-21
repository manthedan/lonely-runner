# A single almost-covering grid beyond exponent 15/11

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

For a nonempty set $`V`$ of at most $`N`$ distinct positive integers put

```math
M(V)=\frac{\max V}{\gcd V},\qquad
p_N(V)=\Pr_t(\|vt\|>1/N\text{ for every }v\in V),
```

with $`t`$ uniform modulo one and $`\|\cdot\|`$ distance to the nearest integer. Write $`b[L]=\{bj:1\le j\le L,\ j\in\mathbb Z\}`$. We increase the range of reduced heights in [the single-grid theorem](../mixed-subcover/README.md#1-the-theorem).

## 1. The results

**Theorem 1.** There is an absolute $`\xi>0`$ such that whenever $`N\to\infty`$,

```math
M(V)\le N^{15/11+\xi},\qquad p_N(V)\to0
  \quad\Longrightarrow\quad
\min_{b\in\mathbb Z_{>0}}p_N\big(V\cap b[N H_N]\big)\to0
  \quad\text{for every prescribed } H_N\to\infty. \tag{1}
```

In particular for any $`\epsilon>0`$ there exist $`C,c>0`$ and $`N_0`$ such that under the same height bound, $`N\ge N_0`$ and $`p_N(V)<c`$ imply $`p_N(V\cap b[CN])<\epsilon`$ for some $`b`$. The same $`\xi`$ works for all $`\epsilon`$. The height restriction remains essential to our proof. The result concerns the measure covered by a sublist and does not prove exact clearance.

Choose the absolute $`\alpha>4/11`$ in [Exterior Scores](../exterior-scores/README.md#1-the-estimate). Fix $`4/11<\alpha_0<\alpha`$ and take $`\xi=\alpha_0-4/11`$. The main estimate we need is the following.

**Theorem 2.** Let $`W\subset[1,N^{1+\alpha_0}]\cap\mathbb Z`$, $`|W|\le N`$, satisfy

```math
\begin{aligned}
  E_+(W)&=\#\{(a,b,c,d)\in W^4:a+b=c+d\}=o(N^3),\\
  \#\{(v,w)\in W^2:\max(v,w)/\gcd(v,w)\le JN\}&=o_J(N^2)
    \qquad(J>0\text{ fixed}).
\end{aligned}
```

At each rational center $`n/v`$, $`v\in W`$, elect its least speed in $`W`$. Choose arbitrary $`0\le a_v\le1`$. Let $`x`$ count the elected intervals containing $`t`$ with $`|N(vt-n)|\le a_v`$ on a common lift. For each fixed integer $`k\ge1`$,

```math
\mathbb E\left[(x)_2\min((x-2)_+,k)\right]
  \le\left(\frac2N\sum_{v\in W}a_v\right)^3+o(1), \tag{2}
```

where $`(x)_2=x(x-1)`$. The right side uses every label even when many of its centers are lost in the election.

[The descent](descent.md) proves (2). Its new [geometric step](boxes.md) shows why the single common progression tested in Exterior Scores suffices in the positive-power range. In particular a common box containing enough labels from two ordinary lists with separate box descriptions forces those descriptions to be compatible. A grid with $`N^{1-o(1)}`$ labels in a common box forces either a grid for the ordinary lists or a shared long axis.

## 2. Proof of Theorem 1

Divide $`V`$ by its gcd. Uniform time is preserved under integer dilation, and a grid scales back with its length unchanged. Apply [the prefix and presentation reduction](../grid-blocks/cover.md#1-what-is-needed-at-arbitrary-heights) up to the pruning step. It applies at any fixed polynomial height. The parameter remains $`N`$ on every restriction. The resulting sparse list $`W`$ satisfies both assumptions of Theorem 2. Its labels are actual speeds of the normalized list, hence at most $`N^{1+\alpha_0}`$.

Use [the shortened-interval criterion](../raw-common/README.md#1-criterion). Its mixed identity for the higher-dimensional classes, including selections and the displaced interval tests, follows from [Prime Mixed](../prime-mixed/README.md#1-the-theorem). This identity is needed in the joint limiting laws, exactly as in that theorem. For the sparse input use (2) at $`a_v=1`$ and at

```math
a_v=(1-N\tau v/2)_+
```

for the four displacements of the criterion. These intervals are centered at the midpoint of the two time tests in the sense that a winner covers both times precisely when the midpoint lies within its shortened interval, up to null sets. After truncation at any fixed count, (2) passes to the limiting law. Monotone convergence in that truncation and then in $`k`$ gives the required third factorial moment bound. Thus both inputs hold along further subsequences and the criterion gives (1).

The fixed-tolerance statement follows by contradiction with $`C=H_N=j`$, $`c=1/j`$ on increasing sizes. The [simultaneous choice of step](../grid-blocks/cover.md#4-absolute-constants-and-simultaneous-sublists) applies as well. Indeed every nonempty sublist has reduced height at most $`M(V)`$. Apply the fixed-tolerance statement to all sublists with tolerance below [the absolute miss bound for at most $`.51N`$ speeds](../uniform-turnover/transfer.md). This gives (16) of the cited argument, so the same step works for all almost-covering sublists of $`V`$ at the prescribed $`H_N`$.

## 3. Checks

Run [the finite checks](check.py) with Python 3.10 or later, assertions enabled.

~~~sh
python3 -IB check.py
~~~

The script tests 553 box matches and 160 sumsets, then makes 7,200 checks each of the cap under deletions and of raw products under mesh rounding. The examples include 408 changes of election. The limits and the power gaps rely on the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
