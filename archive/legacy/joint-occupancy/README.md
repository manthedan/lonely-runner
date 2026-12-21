# Simultaneous occupancy after conditioning away a slow process

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Suppose two lists almost cover at the original radius and the slower one has a Poisson law from varying denominators. We produce a covering process on the faster labels alone. Its full intensity of clusters, including all marks, is the original fast intensity. Its pair measure is also unchanged. The process can be chosen stationary under real translations and invariant under rational dilations and the available prime shears. This imposes simultaneous occupancy on a family of boxes, even when no slow sample avoids all the boxes at once.

The process may have a different law at higher orders. The theorem does **not** assert that the original finite fast lists almost cover by themselves.

## 1. The hypotheses

Take the [two lists](../poisson-observers/README.md#1-a-finite-assertion) $`H,Y`$ with $`N\to\infty`$, now requiring both tight real scales. Explicitly, use distinct positive integer speeds with at most $`CN`$ labels altogether, for fixed $`C`$. Assume $`h/B`$ on $`H`$ and $`v/A`$ on $`Y`$ are tight in $`(0,\infty)`$ and $`A/B\to\infty`$. Tightness means that for any $`\epsilon>0`$ a fixed compact set contains the indicated values except for at most $`\epsilon N`$ labels, for all sufficiently large $`N`$. Suppose

```math
\begin{aligned}
  &d_h=G/\gcd(G,h)\le N^{o(1)}\quad(h\in H),
    \qquad\#\{h\in H:d_h\mid L_N\}=o(N)
    \quad\text{for every integer }1\le L_N=N^{o(1)},\\
  &\#\{(v,w)\in Y^2:\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2)
    \qquad(J>0\text{ fixed}),
\end{aligned} \tag{1}
```

where $`G=G_N`$ is a positive integer at most $`N^{C'}`$ for fixed $`C'`$. Finally assume the original almost cover at uniform time $`t`$ modulo one,

```math
\Pr\{\|vt\|>1/N\text{ for every }v\in H\cup Y\}\longrightarrow0. \tag{2}
```

Allow an arbitrary set $`\mathcal P`$ of primes, including the empty set. At each $`p\in\mathcal P`$ choose integers $`b_{p,N}`$ such that $`(b_{p,N}-\nu_p(v))_+`$ is tight on $`Y`$. No such condition is required on $`H`$. Keep as marks of the fast labels

```math
x_v=v/A,\qquad u_{v,p}=p^{-b_{p,N}}v\in\mathbb Q_p.
```

Further marks in a fixed compact metric space are allowed. For taking limits one may include the point at infinity in each $`\mathbb Q_p`$. Every tag is finite at almost every limiting root by tightness, but it can be zero.

## 2. A covering law

Use any subsequential limit $`X`$ of the [fast process](../poisson-observers/process.md#1-the-observations) at scale $`A`$. Thus for $`t`$ uniform modulo one, $`\beta`$ independently Haar on $`\widehat{\mathbb Z}`$ and every rational $`z`$, the recorded roots are

```math
(s,\ell,a)=(NA(t-z),\ell_v,v(\beta-z)),\qquad v\in Y,
```

where $`\ell_v`$ collects all the given labels. Group the roots at each common time into one cluster. Write $`\eta=ds\,\tau(dC)`$ for the cluster intensity, with $`C`$ the entire multiset of root marks. The topology of process laws used below is that of weak convergence of laws of the raw counting measures in the vague topology.

**Theorem 1.** There is a law of a process $`\widetilde X`$ supported on the support of the law of $`X`$, with the following properties.

1. It has cluster intensity $`\eta`$ and expected measure $`\eta\otimes\eta`$ of ordered pairs of distinct clusters.
2. Its law is invariant under all real time translations, all positive rational dilations $`(s,a)\mapsto(qs,qa)`$ and all shears at primes of $`\mathcal P`$ given by

```math
a_p\longmapsto a_p+c_p u_p,\qquad c_p\in\mathbb Q_p.
```

   All other coordinates are fixed by a shear.
3. For each positive rational $`q`$ and each tuple $`c`$ of rational numbers on $`\mathcal P`$ of finite support, almost surely the intervals from the roots satisfying

```math
q\big(a+(c_p u_p)_{p\in\mathcal P}\big)
\in\widehat{\mathbb Z}, \tag{3}
```

   with the added vector extended by zero outside $`\mathcal P`$, cover almost every real point. The interval from a root at $`s`$ with speed label $`x`$ is

```math
[s-1/(qx),s+1/(qx)]. \tag{4}
```

   The coverage holds simultaneously for all displayed choices. At each fixed real point the coverage holds almost surely. If $`v/A`$ lies in a fixed compact subset of $`(0,\infty)`$ on $`Y`$, the coverage holds almost surely at **every** real point simultaneously.

The proof first [cuts off the low slow valuations](cuts.md) relative to a finite set of primes. Then it [averages conditional laws](averages.md) over many rational transformations. Finally [passage to the limit](limits.md) uses [cluster rigidity](../cluster-rigidity/README.md) to recover all pair mass. See also [the congruence consequences](lattice.md) and [exact finite checks](checks.md).
