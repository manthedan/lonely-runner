# Dispersed real speeds in a valuation range

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

In the [prime-time theorem](../prime-time/README.md) the faster speeds could occupy finitely or countably many tight real scales. We remove this condition. The new issue concerns a list spread thinly over many multiplicative ranges of real speeds. For this list we prove a Poisson void estimate against the joint observation of a slow test and a test on an arbitrarily fine time quotient.

## 1. Removing a part in a fixed valuation range

Use sets of distinct positive integer speeds with at most $`N`$ labels in total, $`N\to\infty`$, one common starting point and ordinary hits $`\|vt\|\le1/N`$ at uniform time $`t`$ modulo one. As in [the common shear theorem](../shared-shear/README.md#2-a-finite-consequence), $`p_N(A)`$ is the miss probability for a sublist $`A`$, $`m_N(A)`$ is the sum of lengths keeping the longest interval at each center in $`A`$, and $`p_N^{\mathrm{old}}(A)`$ is the miss probability on the intervals in $`A`$ that won in the **whole** list. Use the same $`N`$ throughout.

Let $`H\subseteq V`$ satisfy two conditions.

* For some $`B=B_N\ge1`$ the coordinate $`v/B`$ is tight on $`H`$ in $`(0,\infty)`$.
* For some positive integer $`G=G_N\le N^{C_0}`$ with fixed $`C_0`$,

```math
d_v=G/\gcd(G,v)\le N^{o(1)}\quad(v\in H),\qquad
\#\{v\in H:d_v\mid D_N\}=o(N)
  \quad\text{for every }1\le D_N=N^{o(1)}. \tag{1}
```

Fix a prime $`p`$ and let $`a_N`$ be integers. Write $`e_v=\nu_p(v)-a_N`$. Suppose $`e_v`$ is tight on $`H`$ in $`\mathbb Z`$, and $`\max(0,-e_v)`$ is tight on $`V`$. Here tight means that for every $`\epsilon>0`$ a fixed compact set contains the coordinate of all but at most $`\epsilon N`$ of the indicated labels for large $`N`$. In particular **there is no speed restriction on $`V\setminus H`$**.

**Theorem 1.** Under these assumptions,

```math
\begin{aligned}
  p_N(V)&=p_N(V\setminus H)
    \exp\big(-[m_N(V)-m_N(V\setminus H)]\big)+o(1),\\
  p_N^{\mathrm{old}}(V\setminus H)&\le e^2 p_N(V)+o(1).
\end{aligned} \tag{2}
```

In particular if $`V`$ almost covers, all the original winners outside $`H`$ still almost cover.

## 2. The dispersed part

Call a nonempty list $`D`$ of at most $`N`$ positive integer speeds dispersed if

```math
\delta_N=\sup_{A>0}\frac{|D\cap(A,2A]|}{N}\longrightarrow0.
```

Take $`T`$ uniform modulo a fixed positive integer $`M`$. At each $`v\in D`$ use the intervals

```math
|N(vT-n)|\le R_v(n),\qquad n\in\mathbb Z, \tag{3}
```

where $`R_v(n)\in[0,R]`$ for fixed $`R`$ and the radius may depend arbitrarily on $`v`$ and $`n\bmod M`$. Use zero radius for an omitted center and ignore endpoint conventions. Let $`X`$ denote the number of distinct hit centers and $`\mu=\mathbb E X`$. Thus all intervals at one center are counted just once, using the widest. Write $`E=\mathbf1_{\{X=0\}}`$.

Suppose the valuations in $`D`$ lie in $`[a,a+K_0]`$ where $`a=a_N\ge0`$ and $`K_0`$ is fixed. Let $`A(T)`$ be bounded by one in absolute value and invariant under all shifts by $`M/p^{b_N}`$, with $`b_N-a\to\infty`$. Let $`B_0(T)`$ be a step function bounded by one with

```math
\#\partial B_0=o(N\min D).
```

Here $`\#\partial`$ counts jump locations. Measurability of all observations is understood.

**Theorem 2.** Uniformly for such sequences,

```math
\mathbb E[A B_0 E]
  =e^{-\mu}\mathbb E[A B_0]+o(1). \tag{4}
```

There is no bound on the number of jumps of $`A`$, nor a periodicity requirement on the slow observation $`B_0`$ beyond being defined on the original circle.

The [slow test argument](slow.md) first proves (4) without $`A`$ or any valuation condition, including a more general election rule. The [joint test argument](joint.md) uses two shifted copies and the rarity of shared centers between them. The [application to all faster speeds](scales.md) proves Theorem 1. See also the [exact finite checks](checks.md).
