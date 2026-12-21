# Short modular ratios and boxes of fractions

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

A dense set of congruences with small multipliers forces many labels into one set of fractions when the modulus is large enough. We allow composite moduli and repeated labels. Applied to Lonely Runner almost covers, the result describes one obstruction to keeping only exact multiples of a common divisor.

## 1. Unit residues

Take a list of at most $`N`$ units modulo an integer $`M\ge2`$. Count ordered pairs of labels, including repetitions. Let $`H_M(x,y)`$ be the least height $`\max(|p|,q)`$ of a reduced signed fraction with

```math
q>0,\qquad \gcd(pq,M)=1,\qquad qx\equiv py\pmod M.
```

For a unit $`h`$ and positive integers $`A,B`$ define the box of area $`AB`$ by

```math
Q_M(h;A,B)=
  \left\{h a b^{-1}\bmod M:
0<|a|\le A,\quad 1\le b\le B,\quad \gcd(ab,M)=1\right\}.
```

**Theorem 1.** Fix $`\theta\ge0`$, $`0\le\rho\le1`$ and $`\xi>0`$. Suppose each residue occurs at most $`N^{\rho+o(1)}`$ times and

```math
M\ge N^{4\theta-1+\rho+\xi}.
```

Along any sequence $`N\to\infty`$ the following are equivalent.

* At least $`N^{2-o(1)}`$ ordered pairs have $`H_M(x,y)\le N^{\theta+o(1)}`$.
* One box of area at most $`N^{\theta+o(1)}`$ contains at least $`N^{1-o(1)}`$ labels.

Neither condition can hold if $`\theta<1-\rho`$. With $`\theta=1`$ the threshold on $`M`$ is $`N^{3+\xi}`$ for subpower multiplicities and $`N^{4+\xi}`$ for arbitrary multiplicities. There is also a [version with two lists and different multiplier bounds](lifts.md#3-descent-with-two-lists).

**Theorem 2.** Suppose $`M\ge N^{3+\xi}`$ for fixed $`\xi>0`$ and each residue has multiplicity at most $`N^{o(1)}`$. If at least $`(\delta-o(1))N^2`$ ordered pairs have height at most $`N^{1+o(1)}`$, for fixed $`0<\delta\le1`$, a box of area at most $`N^{1+o(1)}`$ contains at least $`(\Lambda(\delta)-o(1))N`$ labels, where

```math
m=\lfloor1/\delta\rfloor,\qquad
\boxed{\displaystyle
  \Lambda(\delta)=\frac{m+\sqrt{m((m+1)\delta-1)}}{m(m+1)}.}
```

The constant is sharp. In particular $`\delta=5/8`$ forces at least $`(3/4-o(1))N`$ labels in one box.

[Proofs](lifts.md). These statements extend the [ordinary pair theorems](../ratio-boxes/README.md#1-an-inverse-theorem). Two anchors now have many possible rational lifts. We bound the total contribution of every lift other than one of least height by spacing their determinants. For arbitrary $`M`$, subpower multiplicities and $`1\le T\le N`$ we also obtain

```math
\#\{(x,y):H_M(x,y)\le T\}
  \le NT N^{o(1)}\left(1+\sqrt{N^3/M}\right).
```

## 2. A consequence for almost covers

Let $`V=V_N`$ consist of at most $`N`$ distinct positive integer speeds, with no upper size bound. For uniform $`t`$ on the circle put

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for every }v\in V).
```

Assume $`p_N(V)\to0`$ and that for every fixed $`A>0`$,

```math
\sup_{d\ge1}\#\{v\in V:v=dj,\ 1\le j\le AN,\ j\in\mathbb Z\}=o_A(N).
```

The second assumption follows if the additive energy of $`V`$ is $`o(N^3)`$ by Cauchy on sums inside a progression.

Let $`g=g_N\ge1`$ be any positive integer. For $`W=V\setminus g\mathbb Z`$ and $`v\in W`$ put

```math
d_v=\frac{g}{\gcd(g,v)},\qquad
r_v=\#\{w\in W:w\equiv v\pmod g\}.
```

**Theorem 3.** Suppose

```math
\limsup_{N\to\infty}|W|/N<55/98,\qquad
  \liminf_{N\to\infty}p_N(V\cap g\mathbb Z)>0.
```

For each fixed $`\xi>0`$ there is a constant $`c>0`$ such that for every sufficiently large $`N`$ at least one of the following holds.

1. At least $`cN`$ outside labels have $`d_v\le N^{3+\xi}r_v`$.
2. There are $`D\mid g`$, $`e\mid D`$, $`M=D/e`$ and a box modulo $`M`$ such that $`N^{1-o(1)}`$ outside labels satisfy

```math
d_v=D>N^{3+\xi}r_v,\qquad
  \frac{v}{g/D}\bmod M\in Q_M(h;A,B),\qquad
eAB\le N^{1+o(1)}.
```

In particular the first alternative only uses orders at most $`N^{4+\xi}`$. In the second, reducing the order from $`D`$ to $`M`$ costs a factor $`e`$ in the bound on area. If $`g`$ is prime, $`g>N^{3+\xi}`$ and all $`r_v\le N^{o(1)}`$, a **positive fraction** of all labels lies in one box modulo $`g`$ of area at most $`N^{1+o(1)}`$.

[Proof and a counting version for general congruences](orders.md). The input from almost coverage is the [short congruence alternative](../near-half/modular.md). We group the congruences by the additive orders of the two labels and of the common product. This permits reduction to unit ratios even for highly composite $`g`$. The conclusion is structural and does not establish the Lonely Runner conjecture.

## 3. Finite checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_lifts.py
python3 -IB check_orders.py
```

[The lift checks](check_lifts.py) cover 1,933 residue groups, 24,876 two-anchor decompositions and 12,656 products in the enlargement step. [The order checks](check_orders.py) cover 313,600 witnessed pairs including 131,712 nonunit cancellations, 23,805 normalizations and 117 examples for sharpness. The proofs of the asymptotic results are separate.
