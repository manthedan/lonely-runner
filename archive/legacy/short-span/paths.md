# Path counting, separation and growth

[Main results and proof index](README.md)

## 8. Recovering many coefficient vectors from a sum

Choose an even integer $`r>100(C_1+2)`$.

**Claim.** For fixed sufficiently large $`B_0`$, at most $`r`$ center anchors capture a set of $`\nu`$-mass at least $`K^{-B_0}`$ among the $`z`$ centers of $`\mathcal F`$. Here a capture means (1) with exponent $`B_0`$ and with centers in place of speeds. The anchors may be chosen from the entire set of centers, including the initial $`y`$ below. The captured points must be participating $`z`$ centers.

Start at a random $`y`$ with law $`d_y/t_0`$. At each step choose an incident edge of $`\mathcal F`$ with probability proportional to its mass, move to the opposite endpoint in the $`x,y`$ positions, and record its $`z`$ center as a pivot. The law alternates between $`d_x/t_0`$ and $`d_y/t_0`$, since each edge then has unconditional probability equal to its mass divided by $`t_0`$ at every step. Thus after $`r`$ steps the chance to end in $`A`$ is at least

```math
K^{-1/20}\nu(A)\ge K^{-C_1-1}. \tag{29}
```

Write the initial value and the pivots as $`P=(P_0,\ldots,P_r)`$. Given any past history, (24) and the $`x,z`$ cap give

```math
\begin{aligned}
  \Pr(z,\alpha/\gamma\text{ prescribed on a move from }y\mid\text{past})
  &\le K^{-1+1/20}\nu(z),\\
  \Pr(z\text{ prescribed on a move from }x\mid\text{past})
  &\le K^{1/20}\nu(z).
\end{aligned}
```

On a move from $`y`$ with just $`z`$ prescribed, (24a) gives the weaker bound $`K^{C_2+1/20}\nu(z)`$. This weaker estimate will be needed at a first dependence only.

Each step writes the next value as $`s_i`$ times the previous one plus $`t_i P_i`$. The two coefficients are $`\alpha,\gamma`$ on a move to $`x`$, and $`1/\alpha,-\gamma/\alpha`$ on a move to $`y`$. All are nonzero and have heights at most $`K^{2C_0}`$. The final value is $`c\cdot P`$ where

```math
c_0=\prod_{j=1}^r s_j,\qquad
c_i=t_i\prod_{j>i}s_j\quad(1\le i\le r). \tag{30}
```

For fixed $`P`$ and fixed nonzero entries of $`c`$, the probability of obtaining these data is at most

```math
K^{(r+1)/20-r/2}\prod_{i=0}^r \nu(P_i). \tag{31}
```

Indeed the initial value has probability at most $`K^{1/20}\nu(P_0)`$ by the individual marginal bound. At step $`i`$, knowing the past, (30) requires

```math
\frac{t_i}{s_i}=\frac{c_i}{c_0}\prod_{j<i}s_j.
```

This fixes the ratio in (24) on every move to $`x`$. More precisely, prescribe the target tuple $`P`$ and vector $`c`$ in advance. Require the indicated pivot at every step and this necessary ratio on forward steps only. Each requirement depends only on the history through that step, so its conditional upper bound applies given all earlier requirements. Multiplication proves (31) even when multiple labels give the same numerical endpoint.

Call $`P`$ independent to height $`n^{B_0}`$ if no nonzero integer vector of maximum norm at most $`n^{B_0}`$ annihilates it. Assume the claim false. At any step the conditional probability to be the first pivot to create such a dependence is at most $`K^{C_2+1/20-B_0}`$. Indeed the new pivot would have a nonzero coefficient in the dependence. Solving for it gives a representation (1) using the previous entries, with exponent $`B_0`$. By assumption the possible $`z`$ centers so represented have $`\nu`$-mass below $`K^{-B_0}`$. Use the conditional pivot bound after (29).

The initial center is nonzero. Take $`B_0\ge C_1+C_2+5`$ and enlarge it below as needed. By (29), the probability to end in $`A`$ with an independent tuple is at least $`K^{-C_1-1}-rK^{C_2+1/20-B_0}\ge K^{-C_1-1}/2`$. Since $`\sum_P\prod_{i=0}^r\nu(P_i)=1`$ over all tuples of centers, (31) shows that for some independent tuple there are at least

```math
\tfrac12 K^{r/2-(r+1)/20-C_1-1}
```

distinct coefficient vectors from paths ending in $`A`$.

For each coordinate put its absolute value into a dyadic bin. By (30) there are $`O_r(\log K)`$ bins per coordinate since $`H(c_i)\le K^{2C_0r}`$. Keep one choice of bins to obtain a set $`\mathcal C`$ of at least $`K^{r/3}`$ coefficient vectors for all sufficiently large $`K`$. In particular $`c\cdot P\in A`$ for each of them. The decisive bounds, independent of $`r`$, are

```math
H(c_r)\le K^{2C_0},\qquad
H(c_i/c_{i+1})\le K^{6C_0}\quad(0\le i<r). \tag{32}
```

They follow by cancellation in (30), since $`c_0/c_1=s_1/t_1`$ and $`c_i/c_{i+1}=t_i s_{i+1}/t_{i+1}`$ for $`1\le i<r`$.

For every $`k\ge1`$ the map

```math
\mathcal C^k\longrightarrow\mathbb Q^{r+1},\qquad
(c^{(j)})_{0\le j<k}\longmapsto
\sum_{j=0}^{k-1}\lambda^j c^{(j)} \tag{33}
```

is injective. Compare two inputs giving the same vector. Start at the last coordinate, then proceed in decreasing order of coordinates. If the inputs already agree at coordinate $`i+1`$ for every $`j`$, then the two candidates at coordinate $`i`$ and index $`j`$, if different, differ by at least

```math
|c_{i+1}^{(j)}| K^{-12C_0}.
```

This is the separation of distinct rationals of height at most $`K^{6C_0}`$ in (32). If the coordinate-$`i`$ bin is $`[T,2T)`$ in absolute value, this difference is at least $`T K^{-18C_0}`$. The same lower bound holds for the last coordinate by $`H(c_r)\le K^{2C_0}`$. At the largest $`j`$ with a disagreement, the contribution from all smaller indices, after division by $`|\lambda|^j`$, is at most $`4T/(|\lambda|-1)`$. This is smaller than the separation by (27). This proves injectivity. The dyadic restriction keeps the base in (27) independent of the path length.

Take $`k=\lceil\log n/\log K\rceil`$. Then $`K^k\le nK\le n^{M_0+3}`$. For this $`k`$ the images in (33) remain distinct after taking the dot product with $`P`$, provided $`B_0`$ was chosen large enough. Indeed each difference in (33) clears to an integral vector of polynomial height. For example, take the product of the denominators of all coordinates of the $`2k`$ digit vectors and multiply by the denominator of $`\lambda`$ to power $`k`$. By (30) and (27) this multiplier is at most $`K^{(4C_0r(r+1)+C_1)k}`$. Before clearing, the absolute values are at most $`2k K^{2C_0r+C_1 k}`$. Since $`2k\le 2^k\le K^k`$, one may take

```math
B_0=\max\{C_1+C_2+5,\ (M_0+3)(4C_0r(r+1)+2C_0r+2C_1+2)\}.
```

This depends only on previously fixed constants, so there is no dependence on the tuple chosen above.

The dot products now give at least $`K^{rk/3}`$ distinct elements of the set in (28). Its size is at most $`nK^{C_1 k}\le K^{(C_1+1)k}`$, impossible. This proves the claim.

## 9. From the captured centers to positive mass

Start with the represented $`z`$ set from §8. Its incident mass in $`\mathcal F`$ is at least $`K^{-B_0-1/20}`$ by (24). For fixed $`x`$, let $`Y_x`$ consist of all $`y`$ reached on such edges. By (24a),

```math
\sum_x\nu(x)\nu(Y_x)\ge K^{-B_0-C_2-1/20}.
```

Add one $`x`$ attaining at least this average as an anchor. Solving (21) shows that all of $`Y_x`$ are represented. Thus we have represented $`y`$ centers of mass at least $`K^{-B_0-C_2-1}`$. This ends the use of (24a).

Return to the full surviving family of §6 before restricting to one shell or one triple of bins. From now on measure mass on the active copy of the corresponding position in this family. All of $`x,y`$ here have degrees at least $`d`$ times their $`\nu`$-masses. The coefficients in (21) have polynomial heights, by the input height bound and §2. The load at any $`y,z`$ per ratio in (21) is at most $`\nu(y)\nu(z)/K`$.

Suppose a set of $`y`$ centers of mass $`m`$ is represented in the current anchors. For each pivot $`z`$, read off every $`x`$ reached on an edge from this set. The incident mass is at least $`dm`$ and the pair cap at $`x,z`$ is $`\nu(x)\nu(z)`$. Averaging as above, one choice of $`z`$ as a new anchor therefore gives a represented set of $`x`$ centers of mass at least $`dm`$.

Conversely suppose a set of $`x`$ centers of mass $`m'`$ is represented. If a pair $`y,z`$ occurs with two different ratios $`\alpha/\gamma`$ in (21) on edges using these $`x`$ centers, the two equations have nonsingular coefficient matrix in $`y,z`$. Thus both $`y,z`$ are already represented with an enlarged polynomial bound, by solving a two-by-two system. The same assertion applies if the two edges use the same $`x`$. If the set of all such $`z`$ has mass at least $`d/2`$, this gives the required capture and we stop. Otherwise, by the pair cap at $`x,z`$, the edges with these pivots have total mass at most $`dm'/2`$. For all other pivots there is at most one ratio for each $`y,z`$ from the represented $`x`$ set. Hence if $`Y_z`$ consists of the $`y`$ centers reached from that set,

```math
dm'/2\le K^{-1}\sum_z\nu(z)\nu(Y_z).
```

Adding one $`z`$ as an anchor gives a represented set of $`y`$ centers of mass at least $`Kdm'/2`$.

One pair of steps therefore increases the mass by a factor at least $`Kd^2/2\ge K^{1/2}`$, by the choice of $`K_0`$. Repeating $`J_0=2\lceil B_0+C_2\rceil+3`$ times from the initial $`y`$ set would give mass greater than one. Thus the stop at mass $`d/2`$ must occur, or we can stop sooner when the represented mass already reaches that threshold.

Here are the height bounds in detail. We used at most $`R=r+1+2J_0`$ center anchors. Put $`H_0=A_0+16`$. The coefficient ratios of the input relations have height at most $`n^{A_0}`$ and each label has height at most $`n^8`$. Thus $`H(\alpha),H(\gamma)\le n^{H_0}`$ throughout the surviving family. If the current representation exponent is $`E`$, a step with one new anchor has exponent at most $`E+2H_0+1`$ by clearing denominators in (21), adding the two contributions if the chosen anchor was already present. For a system of two equations clear the two coefficient denominators separately in each row. Each integer coefficient and right side multiplier then has magnitude at most $`n^{2H_0}`$. Cramer's rule and the product of the two old representation denominators give exponent at most $`2E+4H_0+1`$ for all entries and the common denominator in (1). Iterate the latter bound from $`B_0`$ at most $`2J_0+2`$ times, padding earlier representations by zeros for fresh anchors. Substituting actual speeds as in §6 adds at most $`8(R+1)`$ to the exponent.

The choices of $`C_0,C_2,C_1,r,B_0`$ can all be made before the lower threshold on $`K`$ and the cutoff constant in §6. The growth argument gives a fixed number of anchors and a captured proportion at least $`d/2=\delta/64`$. Together with the part below the cutoff this proves Theorem 1. $`\square`$
