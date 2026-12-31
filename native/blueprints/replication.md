# How one replacement can cover two omissions

For a concrete race see the [42-runner calculation](../replays/replication/Example.md). The [review map](../replays/replication/blueprint.md) identifies which steps received an independent AI audit. This is a result about the **amount of strict time after actual changes**. It leaves general Lonely Runner open.

## 1. Setting

Start with the positive speeds $`Q[1,N-1]`$ for integers $`Q\ge1`$, $`N\ge3`$. Remove $`Qq`$ for $`q\in H`$ and insert $`m=|H|`$ distinct positive integers **outside the entire starting list**, with no height restriction. Write each insertion divided by $`Q`$ as $`a_i/b_i`$ in lowest terms. The objective $`p_N`$ is the length modulo one for which all $`N-1`$ speeds have distance strictly greater than $`1/N`$ from an integer. Zero length permits isolated equalities, as on the original progression at $`1/(QN)`$.

## 2. Account for all missing positions

**Step 1.** [U1–5](../replays/replication/chair/scattered/blueprint.md) proves `THM_REPLICATION_CENTERS`. For each omitted $`q`$, set $`d=N-q`$ and take $`Z`$ uniform modulo $`Q`$. Use zero for empty maxima.

```math
\begin{aligned}
  R_q&=\max_{\ell q<N,\ \ell q\notin H}1/\ell,\qquad
    D_q(Z)=\max\left(R_q,\max_{i:\ q\mid a_i,\ b_i\mid Z} b_i q/a_i\right),\\
  C_q&=\frac{2}{Nq}\sum_{\substack{d\le F<N\\(F,q)=1}}
    \mathbb E\left[(d/F-D_q(Z))_+\right].
\end{aligned}
```

Spacing the $`N`$ points $`jQt`$ supplies a failing original index. Reduce its center and reflect to write $`Qt=(h+y/N)/q\bmod 1`$, with $`0<y<1`$. The unique $`F`$ in the sum satisfying $`hF=-1\bmod q`$ begins a second failure at $`y=d/F`$. Below that value the exact alignments remove a common initial segment. One insertion can occur in several maxima. Its other residuals cost at most $`12/N^2`$ per position. Thus for every $`S\subseteq H`$,

```math
\sum_{q\in S}C_q-\frac{12m|S|}{N^2}\le p_N\le
  \sum_{q\in H}C_q+\frac{12m(m-1)}{N^2}.
```

**Step 2.** [U6–9](../replays/replication/chair/scattered/blueprint.md) control the totient loss for unpaired omissions. [J1–10](../replays/replication/chair/scattered/optimum.md) optimize the leading term when many insertions lie outside $`Q\mathbb Z`$. The finite calculation `THM_REPLICATION_PRIME_BALANCE` in J6–9 also applies in Step 8 without the growth restriction of J1. The [Farey argument](../replays/replication/chair/farey/blueprint.md) gives a separate test at the coarser logarithmic scale when the final segment is missing. The [second derivation](../replays/replication/chair/scattered/recovery.md) allows refills only in its use of Steps U2–5.

## 3. Exact two-choice optimization

**Step 3.** For terminal omissions above half the grid, [X2](../replays/replication/chair/switch/blueprint.md) gives the single and paired intervals before inserting any replacements (`THM_REPLICATION_CELLS`). [X1–6](../replays/replication/chair/switch/blueprint.md) gives `THM_REPLICATION_CUT`. Suppose $`1\le N-q\le L`$, and assign each omission one partner with multiplier $`a`$ or $`b`$, where $`2\le a<b`$ are common integers and $`3bL<N-L`$. When the omitted indices have a common divisor greater than one, the second-failure pieces vanish. On each remaining interval each multiplier can have at most one blocking label. Survival is a constant, a single choice, or a directed cut condition. The interval lengths give nonnegative rational capacities. Without the divisor, four choices can interact. At $`N=23`$, depths 1 and 2 and multipliers 2 and 3 give a positive mixed difference $`1/1449`$.

**Step 4.** [Y1–6](../replays/replication/chair/switch/even.md) uses the intervals of Step 3. Set $`N=2n`$ and omit $`q_i=N-2i`$ for $`1\le i\le m`$. Write $`c_i=0`$ for $`3\mid n-i`$ and 1 otherwise, $`\gamma_0=1/2`$, $`\gamma_1=1/3`$. Let $`\theta_c`$ be the unique root in $`(1/9,1/3)`$ of

```math
(\log(3/2)-1/6-c/36)y=
  \gamma_c\left((1-3y)/6+(2y/3)\log((1-y)/(2y))\right).
```

Triple when $`i/m<\theta_{c_i}`$ and double otherwise. The gain comes from the other sites blocked by a triple. Equation (10) in Y defines the saving $`0.114030<\sigma<0.114031`$ relative to doubling **these same omissions**.

## 4. Unrestricted insertion heights

**Step 5.** Let $`m\to\infty`$, $`m=o(N)`$. For $`g=1,2`$ omit $`q_i=N-gi`$, requiring even $`N`$ for $`g=2`$. [A3–5](../replays/replication/chair/beyond/blueprint.md) and [D8](../replays/replication/chair/consecutive/blueprint.md) use Step 1 and the short residue averages. When $`N^2p_N/m^2`$ is bounded, the fraction without an integral partner of multiplier at most $`T`$ tends to zero as one takes the upper limit in $`N`$ and **then** sends $`T`$ to infinity. Replacing the unmatched rows by doubles raises the normalized price by at most a constant times that fraction plus an error vanishing for fixed $`T`$.

**Step 6.** For $`g=2`$, [B](../replays/replication/chair/beyond/contacts.md) and [certificate C](../replays/replication/chair/beyond/certificate.md) reduce the bounded problem to Step 4. The [alternate proof H](../replays/replication/r3/switchcheck/heights.md) shares the corrected low-contact comparison [Z6](../replays/replication/chair/switch/menu.md). That comparison has a vanishing error. For $`g=1`$, [D2–8](../replays/replication/chair/consecutive/blueprint.md) and [certificate F](../replays/replication/chair/consecutive/bounds.md) use both orientations of the second-failure intervals. The best leading choice is to double every omission.

**Step 7.** Steps 5–6 give `THM_REPLICATION_TERMINAL` and `THM_REPLICATION_EVEN` uniformly in $`Q`$. For $`b_*=\log2-1/2`$,

```math
\inf p_N=(\rho_g+o(1))m^2/N^2,\qquad
\rho_1=4b_*/\pi^2,\quad \rho_2=8b_*(1-\sigma)/\pi^2.
```

By [A7](../replays/replication/chair/beyond/blueprint.md) and D8, being within $`o(m^2/N^2)`$ of the infimum is equivalent to **both** $`|E|=o(m)`$ and $`\sum_{i\in E} C_{q_i}=o(m^2/N^2)`$, where $`E`$ indexes absent predicted partners. One bounded multiplier per site makes the second condition automatic given the first. [One missed partner](../replays/replication/r4/even/blueprint.md) can otherwise cost $`2\log 2`$ in these normalized units. [Even all doubles](../replays/replication/r4/terminal/blueprint.md) need not attain the exact finite minimum for consecutive omissions.

## 5. Outside speeds and movable locations

**Step 8.** [L1–6](../replays/replication/chair/layers/blueprint.md) uses Steps 1 and 3. For arbitrary terminal omissions with $`4L<N`$, let $`\pi_k`$ be the infimum with exactly $`k`$ inserted speeds outside $`Q\mathbb Z`$. Require $`Q>1`$ if $`k>0`$. Minimize the cost of selecting $`k`$ sites and distributing at most $`k`$ discounts among them. Start each selected site at $`C_q`$ with $`D_q=0`$. Successive discounts multiply by $`1-1/p`$ for the increasing primes dividing $`Q`$ but not $`q`$, each once per site. Call this minimum $`M_k`$. Retaining one principal alignment for each changed row bounds the loss elsewhere, giving

```math
-100 kL/N^2\le \pi_k-\pi_0-M_k\le31 kL/N^2.
```

[Both signs occur](../replays/replication/r4/additive/blueprint.md). [T1–4](../replays/replication/chair/layers/transition.md) combines Steps 2, 7 and 8 for $`k=o(m)`$ and evaluates the crossover under the additional growth hypothesis in T2.

**Step 9.** [P1–4](../replays/replication/chair/placement/blueprint.md) uses the consecutive comparison. Allowing $`m`$ omissions among the last $`(1+\delta)m`$ positions decreases the first coefficient by $`b_*(1-8/\pi^2)\delta+o(\delta)`$ for the lower and upper limits as $`\delta\downarrow0`$ after the large-parameter limit. The [free-location theorem](replication_limit.md) gives convergence under the additional condition $`\log^* N=o(m)`$.

## 6. Independent results on shared divisibility tests

**Step 10.** [Divisor covers](../replays/replication/references/previous/Copies.typ) and the [review](../replays/replication/r1/audit/blueprint.md) connect positive avoidance to bounded cover cost at fixed squarefree rank. The [weighted rounding proof](../replays/replication/r1/product/blueprint.md) converts a fractional cover of rank $`r`$ to an integral one with factor $`8r^2+1`$ at unchanged prices. [Window conditioning](../replays/replication/chair/interval/blueprint.md) and [lift existence](../replays/replication/chair/interval/survival.md) concern interval averages. An isolated base point need not lift. None of these is a premise of Steps 3–9.
