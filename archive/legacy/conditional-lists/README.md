# Conditional hit counts and predictions of original winners

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Consider one tight range of speeds with few pairs of small reduced height. We show that any departure of its hit count from a Poisson law can be detected by predicting actual winners from earlier observations. This holds also after conditioning on slowly changing observations. A near cover is needed only for the application giving high confidence.

The prediction is a list of bounded length, independently of the number of residue digits to be read. After scoring the list on actual hits, we obtain an approximation to the conditional count distribution by adding a Poisson variable whose parameter is estimated from earlier observations. Here we use [prediction with several valuation classes](../profile-clocks/README.md) and an identity for removing dispersed classes.

## 1. Setting

Use distinct positive integers $`Y=Y_N`$, with $`|Y|\le CN`$ for a fixed $`C`$. Suppose that $`x_v=v/A`$ are tight in $`(0,\infty)`$ in units of $`N`$ and that for every fixed $`J>0`$

```math
\#\{(v,w)\in Y^2:\max(v,w)/\gcd(v,w)\le JN\}
  =o_J(N^2).
```

Here $`A=A_N\ge1`$, and tightness means that for each $`\epsilon>0`$ some compact interval contains all but at most $`\epsilon N`$ of the $`x_v`$ eventually.

Take independent $`t`$ uniform modulo one and $`\beta`$ Haar in $`\widehat{\mathbb Z}`$. Using the representative $`0\le t<1`$, a hit is a pair $`v\in Y,z\in\mathbb Q`$ with $`vz\in\mathbb Z`$ and $`|t-z|\le1/(Nv)`$. At any such center $`z`$, the winner is the **smallest** speed giving the center. It gives a hit by interval containment. Set

```math
X_N=\#\{\text{distinct hit centers of }Y\},\qquad
m_N=\mathbb E X_N\le2C.
```

Use the original common time, start and $`N`$ throughout. The count does not use $`\beta`$.

Allow any observation $`B_N`$ in a standard Borel space with

```math
\Pr\{B_N(t+\Delta/(NA),\beta)\ne B_N(t,\beta)\}\to0
  \quad(\Delta\in\mathbb R\text{ fixed}), \tag{1}
```

using circle addition. We call such observations slow. They may also use independent randomness, kept fixed in (1). For example the full vector of hit bits from $`O(N)`$ speeds of maximum $`o(A)`$ is slow, by summing the lengths swept by its endpoints. Write $`\mathcal B_N=\sigma(B_N)`$, $`\Pr_B,\mathbb E_B,\mathcal L_B`$ for conditional probabilities, expectations and laws given $`\mathcal B_N`$.

## 2. Predictions and scoring

Use a sublist $`W\subseteq Y`$ selected on a subsequence, with the [valuation classes and levels](../clock-occupancy/profiles.md#1-choosing-a-sublist-of-the-observed-speeds) at each prime. These are a finite or countable set $`J_p`$, an index $`j_p(v)`$ at each label of $`W`$, and integers $`m_{p,j,N}\ge0`$ with diverging differences between distinct classes and tight pairs $`(j_p(v),\nu_p(v)-m_{p,j_p(v),N})`$. We allow $`W`$ empty.

Fix a modulus $`M\ge2`$. For $`v\in W`$ the target at a center $`z`$ is the tuple

```math
\left(j_p(v),\ p^{m_{p,j_p(v),N}}(\beta_p-z)
\bmod M\mathbb Z_p\right)_{p\mid M}. \tag{2}
```

The output is a list of at most $`L`$ such tuples. Also output an estimate $`a_N\in[0,m_N]`$, which can be the same for all moduli. Score one point per distinct hit center $`z`$ of $`Y`$ satisfying all the following.

* The winning speed of $`Y`$ at $`z`$ belongs to $`W`$.
* Its real time $`s=NA(t-z)`$ satisfies $`|s|\le T`$.
* Its tuple (2) occurs on the output list.

Write $`K_N`$ for the score. The output uses only the [bounded observations of earlier clocks](../profile-clocks/README.md#2-observations-and-proof) of $`W`$ at times $`s<-T-H`$, for a prescribed lead $`H>0`$. Specifically use finitely many capped counts in bounded time intervals, compact speed intervals and label bins, on finitely many clocks. A clock $`\gamma`$ has finitely many nonzero rational entries $`\gamma_{p,j}`$ and records at each $`v\in W,z\in\mathbb Q`$ the finite coordinate

```math
a^\gamma=v(\beta+c^\gamma-z),\qquad
c^\gamma_p=\sum_j\gamma_{p,j}p^{-m_{p,j,N}}.
```

One may test $`a^\gamma\in d^{-1}\widehat{\mathbb Z}`$ and $`d a^\gamma`$ modulo a fixed integer, for fixed $`d`$. Label bins may read the indices and compact open tests on $`u_{v,p}=v p^{-m_{p,j_p(v),N}}`$ at finitely many primes. The rule has a finite output menu, allowing the final clipping of $`a_N`$ to $`[0,m_N]`$. It does not receive $`B_N`$ as input.

## 3. The finite theorem

Use total variation distance $`d_{\mathrm{TV}}`$ defined by the supremum over events.

**Theorem 1.** On a subsequence there are $`W`$ and data as in §2, and a deterministic function $`r(M)\ge0`$ with $`r(M)\to0`$ whenever $`\nu_2(M)\to\infty`$, with the following properties. For each $`\epsilon>0`$ choose $`T>0`$. For each lead $`H>0`$ there is a finite $`L`$, independent of $`M`$. For every fixed $`M\ge2`$ there is a rule as above, fixed on the subsequence, such that for **every** slow observation (1) we have

```math
\begin{aligned}
  \limsup_N\mathbb E\big[
    \Pr_B\{K_N=0\}-e^{m_N}\Pr_B\{X_N=0\}\big]_+
  &\le\epsilon,\\
  \limsup_N\mathbb E\big[
    d_{\mathrm{TV}}(\mathcal L_B(X_N),\operatorname{Pois}(m_N))
  -2\mathbb E_B K_N\big]_+&\le\epsilon.
\end{aligned} \tag{3}
```

Here and below the positive part is inside the outer expectation. In addition

```math
\begin{aligned}
  \limsup_N\mathbb E\,\big|\mathbb E_B(K_N-a_N)\big|
  &\le\epsilon+Lr(M),\\
  \limsup_N\mathbb E\,d_{\mathrm{TV}}
    \big(\mathcal L_B(X_N),\mathcal L_B(K_N+P_N)\big)
  &\le\epsilon+Lr(M).
\end{aligned} \tag{4}
```

Here $`P_N`$, given the entire sample and outputs, is drawn with Poisson law of parameter $`m_N-a_N`$ using fresh randomness.

All bounds concern the original winner and the original count on $`Y`$. The second comparison in (4) concerns the two conditional count **laws**. It gives no independence assertion about the actual difference $`X_N-K_N`$. The values $`\epsilon,H`$ are fixed before the modulus. Thus one can make the errors in (4) small by choosing $`\epsilon`$ small, then fixing the lead and taking sufficiently many binary digits. Inequalities (3) apply also to small moduli.

[Removing dispersed levels](deletion.md) gives an identity for normalized probability generating functions. [The limit law](mixture.md) combines this with the clock decomposition into a conditional Poisson process and points whose marks can be listed in advance. [Finite rules](rules.md) and [conditional estimates](bounds.md) prove Theorem 1. [Applications](applications.md) includes the high-confidence version for a contaminated almost cover and an explicit concentration consequence. See also [finite checks](checks.md).
