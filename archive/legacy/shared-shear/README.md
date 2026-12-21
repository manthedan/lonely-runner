# A common shear and the labels at shared centers

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

A Poisson family of returns can be removed from an almost cover at the same valuation level as an arbitrary second family. The key is to include every simultaneous return at its times in the Poisson marks. At the other times one finite-prime coordinate separates the two families. We prove independence in the presence of further observations at all higher valuation levels and a slow observation.

## 1. Independence from a common shear

Use the marked cluster processes of [Poisson separation, §2](../poisson-separation/README.md#2-the-process-theorem). Thus each process consists of points $`(s,C)`$ at distinct real times with nonempty locally finite multisets of roots $`(\ell,a)`$, where $`a\in\mathbb A_f`$ is a finite adele. The label space is standard Borel with a sigma-finite measure $`\sigma`$ and an increasing exhaustion by sets of finite measure. The expected number of individual roots counted with multiplicity is bounded as a measure by

```math
ds\,\sigma(d\ell)\,da,
```

where $`da`$ is additive Haar measure giving $`\widehat{\mathbb Z}`$ mass one. Different processes can have different label spaces and measures.

Let $`Y,Z`$ be two such processes with simultaneous real shifts $`\theta_t`$ subtracting $`t`$ from times and simultaneous dilations $`D_q`$ multiplying times and all finite coordinates by $`q\in\mathbb Q_{>0}`$. Permit further observations $`F,J`$ in standard Borel spaces. These carry measurable actions of the shifts and dilations with the same relation $`D_q\theta_t=\theta_{qt}D_q`$, and all real shifts fix $`J`$. Assume joint invariance in law under these actions. One may use for $`F`$ an entire collection of further jointly observed processes.

Fix a prime $`p`$. In both $`Y`$ and $`Z`$ suppose the labels include $`u\in\mathbb Q_p^\times`$, and

```math
\lambda=a_p/u
```

is common to the roots of each cluster. Require the following.

* $`Z`$ marginally is a Poisson process of clusters.
* Almost surely no $`\lambda`$ of any point of $`Z`$ equals the $`\lambda`$ of any point of $`Y`$.
* The law of $`(Y,Z,F)`$ is invariant under simultaneous shears $`a_p\mapsto a_p+c u`$ in both processes, fixing $`F`$, for every $`c\in\mathbb Q_p`$. There is no requirement on $`J`$ under shear.

**Theorem 1.** The process $`Z`$ is independent of the entire observation $`(Y,F,J)`$.

The theorem does not require a pair law for $`Y`$. The two processes here move under the same shear. To handle a lower part that moves under a shear fixing $`Z`$, one can then apply [the ordered family theorem](../poisson-separation/layers.md#1-the-process-statement).

## 2. A finite consequence

Let $`V=H\sqcup L\sqcup S`$ consist of at most $`N`$ distinct positive integers. At a speed $`v`$ use intervals of radius $`1/(Nv)`$ around the centers $`n/v`$ modulo one. Write $`p_N(A)`$ for the miss probability on $`A\subseteq V`$ with the original value of $`N`$ and a single uniform time. At each distinct center keep the longest interval, hence the one of least speed at that center. Write $`m_N(A)`$ for the sum of lengths with this choice made inside $`A`$, and $`p_N^{\mathrm{old}}(A)`$ for the miss probability using only the intervals chosen in the **whole list $`V`$** at speeds in $`A`$.

Take $`N\to\infty`$. For some $`B=B_N\ge1`$ suppose $`\sup_{v\in S}v/B\to0`$ and

```math
\lim_{C\to\infty}\limsup_N
  \frac1N\#\{v\in H\cup L:v/B\notin[1/C,C]\}=0.
```

Fix a prime $`p`$ and integers $`a_N`$. With $`e_v=\nu_p(v)-a_N`$ suppose

```math
\lim_{j\to\infty}\limsup_N
  \frac1N\left(\#\{v\in H:|e_v|>j\}
  +\#\{v\in L:e_v<-j\}\right)=0. \tag{1}
```

Thus the other speeds in $`L`$ are unrestricted above this valuation range.

Assume the [denominator hypotheses](../poisson-rows/README.md#1-the-law) on $`H`$. Explicitly, for some positive integer $`G=G_N\le N^{C_0}`$ with fixed $`C_0`$,

```math
d_v=G/\gcd(G,v)\le N^{o(1)}\quad(v\in H),\qquad
\#\{v\in H:d_v\mid D_N\}=o(N)
  \quad\text{for every }1\le D_N=N^{o(1)}. \tag{2}
```

Empty lists are allowed with vacuous conditions.

**Theorem 2.** With no height bound on the speeds themselves,

```math
\begin{aligned}
  p_N(V)&=p_N(V\setminus H)
    \exp\big(-[m_N(V)-m_N(V\setminus H)]\big)+o(1),\\
  p_N^{\mathrm{old}}(V\setminus H)&\le e^2 p_N(V)+o(1).
\end{aligned} \tag{3}
```

In particular the original winning intervals outside $`H`$ still almost cover if the original list almost covers. The formulas allow a positive total length of intervals at shared centers. The exponent is the **gain** in elected length on adding $`H`$. It need not equal $`m_N(H)`$.

## 3. Proof map and checks

* [Entropy across children](entropy.md) proves finite information for a Poisson point against all observations away from its child ball.
* [Dividing and refining](division.md) gives independence and proves Theorem 1.
* [The enlarged marks](enrichment.md) proves the process statement at a single valuation range, including the interaction with arbitrary higher ranges.
* [The original election](election.md) proves (3).
* [Finite checks](checks.md) test the simultaneous marks, gains and entropy comparisons.
