# Predicting ordinary returns using divisibility alone

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

A forecast for an exact return in the full marked process still has a detectable consequence after discarding all nonordinary returns, the speed labels and all unit residues. The observer uses the order of earlier ordinary returns in one finite band and the multisets of numerator valuations there. Even the earlier timestamps and the target time can be dropped. Any set of primes with divergent sum of reciprocals suffices. A prescribed lead time is allowed.

## 1. Model

Use the [cluster process](../cluster-pairs/process.md#1-roots-and-clusters) $`X`$ on real time. At each point $`(s,C)`$ the cluster mark $`C`$ is a nonempty locally finite multiset of roots $`(\ell,a)`$ with label $`\ell`$ in a standard Borel space and finite coordinate

```math
a\in\mathbb A_f=\bigcup_{d\ge1}d^{-1}\widehat{\mathbb Z},
  \qquad \widehat{\mathbb Z}=\prod_r\mathbb Z_r.
```

There is at most one point per time. The law is stationary for shifts $`\theta_t`$ subtracting $`t`$ from times, and invariant under all positive rational dilations $`D_q`$ multiplying every time and every $`a`$ by $`q`$.

Assume that the expected counting measure of roots is bounded by $`ds\,\sigma(d\ell)\,da`$, for a sigma-finite measure $`\sigma`$ with increasing exhaustion $`L_n`$ of finite measure and Haar measure $`da`$ giving $`\widehat{\mathbb Z}`$ mass one. Assume the factorial pair intensity of points at distinct times is the product of their intensities.

At one prime $`p`$, assume the following shear model. The labels have a class $`j`$ in a countable linearly ordered set and a tag $`u\in\mathbb Q_p^\times`$.

* All roots at a given time have the same class and the same $`\lambda=a_p/u`$.
* In the joint law of a class and all higher classes, the change $`a_p\mapsto a_p+c u`$ in the chosen class fixes the higher classes and preserves the law, for every $`c\in\mathbb Q_p`$.

A single class is allowed. The class assumption accommodates the [valuation classes of the arithmetic application](../profile-clocks/classes.md#2-simultaneous-selection).

Call an actual point of $`X`$ **announced** if its time has positive mass in the predictable compensator of $`X`$ in its usual augmented natural filtration, taking the mass over all marks. This refers to the possibility of a point at the time. It need not be certain that a point occurs.

## 2. Reduced observations and singularity

Choose any measurable label band $`L`$ with $`\sigma(L)<\infty`$, and any set of primes $`J`$ satisfying

```math
\sum_{q\in J}\frac1q=\infty. \tag{1}
```

Retain only the ordinary roots $`\ell\in L`$, $`a\in\widehat{\mathbb Z}`$. Drop times with no retained root. At each remaining time retain only the finite multiset

```math
c=\left\{(\nu_q(a_q))_{q\in J}
:\text{retained roots}\right\}.
```

Here $`\nu_q`$ denotes additive valuation, with value $`\infty`$ at zero. Coordinates of value $`\infty`$ have zero intensity. Write $`Y`$ for this finite-rate process on time and multiset marks, and $`ds\,\tau(dc)`$ for its intensity.

For $`H\ge0`$ write $`Y^{<-H}`$ for the restriction to times strictly below $`-H`$. Form the finite measures on a candidate mark and an earlier observation

```math
\begin{aligned}
  K_H(g)&=\mathbb E\!\sum_{\substack{(s,c)\in Y\\0\le s<1}}
    g(c,(\theta_sY)^{<-H}),\\
  R_H&=\tau\otimes\mathcal L(Y^{<-H}).
\end{aligned} \tag{2}
```

**Theorem 1.** For each fixed $`H\ge0`$, the restriction of the sum in $`K_H`$ to the times announced in $`X`$ gives precisely the singular component of $`K_H`$ relative to $`R_H`$. The restriction to the other times gives the absolutely continuous component.

Equivalently, almost surely all the observed times can be classified by a fixed measurable test of the multiset mark and the history strictly earlier than the time by $`H`$. It selects all and only those observed points that are announced in $`X`$, and has zero measure when the candidate mark and the earlier observation are taken independently as in $`R_H`$. The theorem concerns singularity on the product of marks and history. It does not assert that the time alone has an atomic conditional law after the projection.

**Order-only version.** Given any $`D,H>0`$, a single test can classify all the observed points on $`[-D,D]`$ using only the candidate multiset mark and the sequence of earlier multiset marks in reverse order before $`-D-H`$. It is null under the independent product of candidate mark intensity and the law of that sequence. The test receives no candidate time or earlier timestamps. Even a record retaining a vanishing fraction of the earlier marks in expectation suffices, with indexing still by all earlier observed points.

The argument applies to any countable family of choices of $`L,J,H`$ simultaneously, and (1) allows sets of zero density among primes.

### Proof guide

* [Division of an ordinary observation](division.md) proves that the absolutely continuous part in (2) at $`H=0`$ comes from a conditionally Poisson process, using the one-way maps that divide by primes.
* [A block of selected bits](bits.md) bounds the information in candidate divisibility bits against observations on other balls at $`p`$. This allows latent classes and assignments to balls which are absent from $`Y`$.
* [The score test](score.md) excludes any point of this absolutely continuous part on the time atoms in $`X`$.
* [Earlier cutoffs](leadtime.md) identifies both components and proves the assertion at every fixed lead.
* [Order alone](order.md) removes the timestamps and the target time.

## 3. A finite necessary condition

Let $`V=V_N`$ consist of at most $`N`$ distinct positive integers, $`N\to\infty`$, and assume

```math
\Pr_{t\in[0,1)}(\|vt\|>1/N\text{ for all }v\in V)\to0. \tag{A}
```

At a center $`n/v`$ the winner is the smallest speed $`w\in V`$ such that $`wn/v`$ is integral. Write $`\omega_v`$ for the fraction of numerators modulo $`v`$ on which $`v`$ wins. Put

```math
M_V(W)=\frac2N\sum_{v\in W}\omega_v,\qquad
E_+(W)=\#\{(a,b,c,d)\in W^4:a+b=c+d\}.
```

Here is an experiment on a sublist $`W`$ and speed scale $`B\ge1`$. Fix finitely many observers with pairwise disjoint sublists $`U_i\subset W`$. Give each a set $`J_i`$ as in (1) and choose a fixed modulus $`d_i`$ having all prime divisors in $`J_i`$. Draw $`T`$ uniformly on $`[0,d)`$ with $`d`$ a common multiple of the $`d_i`$. For each observer and each of its speeds $`v`$, use the ordinary returns

```math
s=NB(T-n/v),\qquad g=\gcd(n,d_i)
  \quad(n\in\mathbb Z).
```

At equal times group the entries $`g`$ into a multiset. Fix a rational horizon $`D>0`$ and a lead $`H>0`$. An observer sees only the last fixed number of multisets, in order, in a fixed bounded interval with rational endpoints strictly below $`-D-H`$. Multiplicities of each $`g`$ may be capped, and use an empty symbol for any missing positions. No timestamps, labels, unit residues or nonordinary returns are observed.

The output of observer $`i`$ is a mask $`\mathcal M_i\subseteq\{g:g\mid d_i\}`$. Its volume is

```math
|\mathcal M_i|_*=\frac1{d_i}\#\{0\le a<d_i:
\gcd(a,d_i)\in\mathcal M_i\}.
```

A deterministic rule maps the finitely many input states to such masks. Success means a **single** original winner $`v`$ at a center $`n/v`$ satisfies all of

```math
\begin{gathered}
v\in W\setminus\bigcup_i U_i,\quad v/B\in I,\quad
\omega_v\ge\alpha,\quad |s|\le \min(D,B/v),\\
\gcd(n,d_i)\in\mathcal M_i\quad
\text{for every }i,
\end{gathered} \tag{B}
```

where $`I`$ is a compact positive interval and $`\alpha>0`$ is fixed.

**Theorem 2.** Under (A), assume

```math
\sup_{g\in\mathbb N}|V\cap g\{1,\ldots,\lfloor CN\rfloor\}|
  =o_C(N) \qquad(C>0\text{ fixed}). \tag{C}
```

Every subsequence admits a further subsequence with $`B/N\to\infty`$, a sublist $`W\subseteq V`$, $`E_+(W)=o(N^3)`$, and constants $`c,\alpha>0`$, $`D`$ and $`I`$ such that $`M_V(W)>c`$. For every fixed number of observers, every choice of $`J_i`$ satisfying (1) and every $`H,\delta,\epsilon>0`$, there are deterministic disjoint $`U_i\subset W`$ and a fixed experiment as above with

```math
\sum_i |U_i|\le\delta N,\qquad |\mathcal M_i|_*\le\epsilon
\ \text{for every output},\qquad \Pr(\text{success})>c
```

eventually on that subsequence. The lists $`U_i`$ may vary with $`N`$. The modulus, intervals, caps and rules are fixed. There is no upper bound on the speeds.

**Theorem 3.** Instead of (C) suppose the speeds are tight at a scale $`B\ge1`$ and have few pairs of small reduced height:

```math
\lim_{C\to\infty}\limsup_N |V\setminus[B/C,CB]|/N=0,\quad
\#\{(v,w)\in V^2:\max(v,w)/\gcd(v,w)\le CN\}=o_C(N^2)
  \qquad(C>0\text{ fixed}).
```

For each $`0<\gamma<1`$ one has the experiment on a further subsequence with $`W=V`$ and $`\Pr(\text{success})>1-\gamma`$. The constants $`D,I,\alpha`$ may depend on $`\gamma`$, and are chosen before the observer parameters. There is no energy conclusion in this version.

Given any output and an independent time for scoring, success has probability at most $`2\epsilon`$, by testing one observer and summing expected counts at the speeds in the target interval. The bounds in Theorems 2 and 3 can thus hold at arbitrarily small volume relative to a control with an independent time. The output selects divisor marks throughout the horizon and need not locate the winner within that interval.

* [Sampling and masks](sampling.md) constructs the decision rules from a limit process.
* [Finite lists](finite.md) proves both theorems and the independent-time comparison.

## 4. Finite checks

Run the following with Python 3.10 or later and assertions enabled.

```sh
for f in check_*.py
do
    echo "$f"
    python3 -IB "$f" || exit 1
done
```

The first script checks entropy and reference-law comparisons for dependent selections of independent divisibility bits. It uses exact ratios obtained by exponentiating each entropy times the finite sample size. The second checks the division map at ordinary centers including partially retained clusters, and integrates divisor masks over full periods. The final script tests grouped reconstruction by backwards indices. These are checks of finite identities.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
