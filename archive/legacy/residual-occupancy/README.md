# Simultaneous occupancy outside a diffuse list and Poisson parts

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Suppose an almost cover consists of a list $`Y`$ on one tight speed scale together with a diffuse list and several separated parts obeying a denominator condition. The other lists can lie **below, above or within** the scale of $`Y`$. A stationary process supported on the original limiting configurations of $`Y`$ must cover simultaneously after all rational dilations and the available prime translations. For this coverage we can omit every time sharing **any** limiting root of the other lists. The process has the full original first and second factorial measures, including the mark recording whether such a sharing occurs.

This gives a necessary condition. It does not assert that $`Y`$ by itself almost covers on the original circle.

## 1. Lists

Use distinct positive integer speeds, $`V=Y\sqcup H`$, $`|V|\le CN`$ for fixed $`C`$, and almost coverage at uniform time $`t`$ modulo one,

```math
p_N(V)=\Pr\{\|vt\|>1/N\text{ for every }v\in V\}\to0.
```

All sublists use the original $`N`$. For a list $`W`$ let $`m_N(W)`$ be the mean number of distinct centers hitting at uniform time. Equivalently, at each center in $`W`$ elect the least speed $`v`$ and add its interval length $`2/(Nv)`$. Write $`M_V(Y)`$ for the sum over centers in the **original** list whose winner belongs to $`Y`$.

Assume that $`x_v=v/A`$ is tight on $`Y`$ in $`(0,\infty)`$ at some scale $`A=A_N\ge1`$, and

```math
\#\{(v,w)\in Y^2:\max(v,w)/\gcd(v,w)\le JN\}
  =o_J(N^2)\qquad(J>0\text{ fixed}). \tag{1}
```

By tightness we mean that outside some fixed compact set there are at most $`\epsilon N`$ labels eventually for any given $`\epsilon>0`$.

Use the [class of lists in diffuse exchange](../diffuse-exchange/README.md#1-concentration) for $`H`$. In detail allow a union of the following parts.

* A diffuse part $`H_d`$, meaning $`\sup_{B>0}|H_d\cap[B,2B]|=o(N)`$.
* A fixed finite number of parts $`T_i`$ at scales $`B_i`$ with $`B_{i+1}/B_i\to\infty`$. Require $`h/B_i`$ tight in $`(0,\infty)`$ on $`T_i`$ and, for a positive integer $`G_i\le N^{C_i}`$ with $`C_i`$ fixed,

```math
d_h=G_i/\gcd(G_i,h)\le N^{o(1)}\quad(h\in T_i),\qquad
\#\{h\in T_i:d_h\mid L_N\}=o(N)\quad(1\le L_N=N^{o(1)}). \tag{2}
```

The first bound is uniform and the second must hold for every such integer sequence $`L_N`$. Empty parts are allowed. We also include any list approximable from within by such lists to within $`\epsilon N`$ deletions for each fixed $`\epsilon>0`$, with all constants and parts allowed to depend on $`\epsilon`$.

At any set $`\mathcal P`$ of primes, possibly empty, keep the tags

```math
u_{v,p}=p^{-b_{p,N}}v.
```

At each fixed $`p\in\mathcal P`$ require $`(b_{p,N}-\nu_p(v))_+`$ tight on $`Y`$ for the chosen integers $`b_{p,N}`$. There is no valuation assumption on $`H`$.

## 2. The covering law

Take any subsequential limit at scale $`A`$ of the [joint root process](../poisson-separation/arithmetic.md#1-joint-limits). Include both lists with their colors, any additional compact metric labels, and the tags above in the compactified spaces $`\mathbb Q_p\cup\{\infty\}`$. The roots for label $`v`$ and $`z\in\mathbb Q`$ have real time and finite coordinate

```math
s=NA(t-z),\qquad a=v(\beta-z),
```

where $`\beta`$ is independently Haar in $`\widehat{\mathbb Z}=\prod_p\mathbb Z_p`$. The speed mark $`x_v`$ takes values in $`(0,\infty)`$ and $`a`$ in the finite adeles $`\mathbb A_f=\bigcup_d d^{-1}\widehat{\mathbb Z}`$. Group all roots at a common time into a cluster with all its marks.

In this **limit** keep every $`Y`$ root. Give it an additional bit equal to one precisely when its cluster contains no $`H`$ root at all. Call the resulting process $`X`$ and the bit-one clusters its residual part. This operation is made after taking the limit on finite windows. It would generally give a different result at the finite stage, where a root is recorded for every rational $`z`$ at every speed. Write $`\eta=ds\,\tau(dC)`$ for the resulting cluster intensity, including the bit.

**Theorem 1.** There exists a law supported on the support of the law of $`X`$, in the vague topology of raw counting measures with these bits, such that the following hold.

1. The cluster intensity is $`\eta`$. The ordered pair measure of different clusters is $`\eta\otimes\eta`$.
2. The law is invariant under all real translations, the positive rational dilations $`(s,a)\mapsto(qs,qa)`$, and the shears $`a_p\mapsto a_p+c_p u_p`$ for $`p\in\mathcal P`$ and $`c_p\in\mathbb Q_p`$. These actions leave the labels and bit unchanged.
3. At every fixed real point, almost surely the point is covered by intervals

```math
[s-1/(q x),s+1/(q x)]
  \quad\text{from residual roots with}\quad
q\big(a+(c_p u_p)_{p\in\mathcal P}\big)
\in\widehat{\mathbb Z}. \tag{3}
```

   Here $`q>0`$ is rational and $`c`$ is any finitely supported tuple of rationals, extended by zero outside $`\mathcal P`$. Coverage holds simultaneously at almost every real point for all these choices. When $`x_v`$ is confined to a fixed compact range on $`Y`$, it holds simultaneously at every real point.

The residual mean $`m^\circ`$, defined by counting **distinct** residual clusters covering zero in the ordinary gate $`q=1,c=0`$, is unchanged. It satisfies

```math
1\le m^\circ\le\liminf_N M_V(Y) \tag{4}
```

on the subsequence specifying the limit.

## 3. Consequences and proof

[Congruence classes and gaps](gaps.md) gives the simultaneous lattice constraints when unit tags are available. In particular, if $`v/A`$ tends to $`1`$ on $`Y`$ apart from $`o(N)`$ exceptions at each fixed tolerance, then

```math
\liminf_N M_V(Y)>1.5415257773.
```

If additionally all but $`o(N)`$ of $`Y`$ have the same valuation at $`2`$, then $`\liminf_N M_V(Y)>1.6008284187`$. These conclusions use the original winners, even when there are shared centers with other speeds on this scale.

* [Residue windows](residues.md) proves the slow comparison with fixed residue restrictions.
* [The scale of the observed labels](scale.md) separates the other speeds and proves coverage by the residual clusters on the ordinary slow miss.
* [Prime shifts](shifts.md) removes low valuations and verifies transport of the residual mark.
* [Conditioning](conditioning.md) proves the support and symmetry claims. The pair upper bound suffices here. Equality follows at the end from cluster rigidity.
* [Checks](checks.md) gives the finite tests.
