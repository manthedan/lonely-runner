# Information from a class of higher valuations

[Main results and proof index](README.md)

Here we give a consequence of [the restriction theorem](README.md#2-result) that does not require any entropy hypothesis.

## 1. An observation fixed under the shears

Let $`Y`$ be any standard Borel observation coupled with $`X`$ so that their joint law is invariant under every finite shear of $`X`$ acting as the identity on $`Y`$. Then

```math
\boxed{\qquad X\ \text{and}\ Y\ \text{are conditionally independent given }
  \mathcal T_{\mathbb Q_p}.\qquad} \tag{6}
```

In particular for each ball $`B`$ the whole conditional law of $`X_B`$ given $`(\mathcal T_{\mathbb Q_p},Y)`$ is its law given $`\mathcal T_B`$.

Write $`\mathcal T=\mathcal T_{\mathbb Q_p}`$ for this proof. Take a bounded real test $`f`$ on a bounded $`\lambda`$-ball and a bounded real function $`g`$ of $`Y`$. Center $`f`$ conditionally by $`f^\circ=f-\mathbb E[f\mid\mathcal T]`$ and put $`F=\mathbb E[f^\circ g\mid\mathcal T]`$. Choose $`k`$ shears $`T_i`$ whose inverse images of the ball are pairwise disjoint. The tail is preserved as a sigma field by all shears. Thus the functions $`f_i=f^\circ\circ T_i`$ are conditionally centered and pairwise orthogonal given $`\mathcal T`$, by the conditional independence of disjoint balls. Also

```math
\mathbb E[f_i g\mid\mathcal T]=F\circ T_i
```

since the joint law is preserved and $`g`$ is unchanged.

By conditional Bessel's inequality, as in [the separated-class argument](../entropy/separation.md#2-the-smallest-class-and-the-other-classes),

```math
\sum_{i=1}^k |F\circ T_i|^2
  \le4\|f\|_\infty^2\,\mathbb E[g^2\mid\mathcal T].
```

Taking expectations and sending $`k`$ to infinity gives $`F=0`$. Exhaust the balls to prove (6). The assertion for $`X_B`$ follows since its law given $`\mathcal T`$ uses only $`\mathcal T_B`$.

## 2. The arithmetic application

Consider two sublists $`L_N,H_N`$ of a speed list satisfying [the large reduced height condition](../cluster-pairs/README.md#1-the-theorems). At a common real speed scale $`B_N`$ form their joint return processes as in [Cluster pairs §1](../cluster-pairs/process.md#1-roots-and-clusters). In this chapter the symbols $`L_N,H_N`$ refer to **valuation order** at $`p`$. Assume there are nonnegative integers $`m_N`$ such that

```math
\begin{aligned}
  &v_p(v)\ge m_N\quad(v\in L_N),\\
  &\lim_{j\to\infty}\limsup_N
    \frac1N\#\{v\in L_N:v_p(v)>m_N+j\}=0,\\
  &\inf_{w\in H_N}(v_p(w)-m_N)\longrightarrow+\infty.
\end{aligned}
```

Include the label $`u_N=p^{-m_N}v\in\mathbb Z_p`$ in the lower process. Other compact speed tags are allowed on both lists. Take any joint limit and write $`X`$ for the lower process and $`Y`$ for the higher process.

The second condition and raw domination imply $`u\ne0`$ at every limiting root of $`X`$, almost surely. Use compact speed, time and finite-coordinate windows, then exhaust. In the solenoid construction the ratio $`a_p/u_N=p^{m_N}(\beta_p-z)`$ is common at a given center $`z`$, so the common-value condition passes by grouped convergence. Translating $`\beta_p`$ by $`p^{-m_N}b`$ for fixed $`b\in\mathbb Q_p`$ adds $`b u_N`$ to the lower finite coordinate. On the higher process the addition tends uniformly to zero by the last assumption. This proves the shear invariance of the joint law, and the exact pair law for $`X`$ holds by [Cluster pairs](../cluster-pairs/README.md#1-the-theorems). Consequently (6) applies. No bound on the additive energy or entropy of either list enters this argument.

For example if $`D`$ is an event of the higher process, and $`X`$ must hit a finite-intensity window $`A`$ almost surely on $`D`$, then

```math
\Pr(X(A)\ge1\mid\mathcal T)=1
  \qquad\text{on }\{\Pr(D\mid\mathcal T)>0\}.
```

This follows by multiplying the two conditional probabilities of $`D`$ and the miss event. By the conditional marked Bernoulli and Poisson law, at least one time must have conditional hit mass one there. If its conditional mark is supported in a particular $`\lambda`$-ball, its conditional intensity in the ball is already determined by that ball's tail. No claim that the probability of $`D`$ given the tail is constant is needed.
