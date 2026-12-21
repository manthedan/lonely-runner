# A sequence with excess pairs almost everywhere

[Main results and proof index](README.md)

For large $`x`$ use either of the following functions, with $`b>1`$ fixed in the second case.

```math
\begin{aligned}
  \psi(x)&=\frac{2}{3\log x}
    \exp\left(-\frac1{1000}\sqrt{\frac{\log\log x}{\log\log\log x}}\right),\\
  \psi(x)&=\frac{2}{3\log x\,(\log\log x)^b}.
\end{aligned} \tag{9}
```

Use $`F(x)=x^3\psi(x)`$. Both functions $`\psi`$ are eventually decreasing with $`x\psi'(x)=o(\psi(x))`$, so $`F'(x)\sim3x^2\psi(x)`$. In particular $`F(y)\sim F(x)`$ if $`y/x\to1`$.

## 1. Block parameters

For all sufficiently large integers $`m`$ use [the block construction](blocks.md) with the least sufficiently large even integer $`k=k_m`$ satisfying

```math
2k\log 2-\tfrac32 h(k)\ge \log m.
```

Fix the choice of the $`r=r_m`$ steps and $`D=D_m`$ once per $`k`$. Use

```math
L=L_m=\lfloor 2^m/r\rfloor,\qquad n=n_m=rL.
```

The left side of the choice inequality is eventually increasing with bounded increments. Thus

```math
\begin{aligned}
  2k\log 2-\tfrac32 h &=\log m+O(1),\quad k\sim\log m/(2\log 2),\\
  h&\sim(2000\log2)^{-1/2}\sqrt{\log m/\log\log m},\\
  r&=m^{1/2+o(1)},\quad \log P=O(\log m\log\log m),\quad n\sim2^m.
\end{aligned}
```

In particular $`L\ge P^3`$. Take the common dilation

```math
d=d_m=\lceil r_m\, e^{3k_m\log k_m}/D_m\rceil.
```

The arc radius from (6) satisfies

```math
\Delta_m\sim \frac1{100 H_m \cdot 4^m e^{3k_m\log k_m}},
```

where $`H_m=e^{h(k_m)/10}`$. Thus $`\Delta_{m+1}\le\Delta_m/2`$ for large $`m`$. By (1), (4) and (8),

```math
\begin{aligned}
  \frac{E(B_m)}{n_m^3}&\ll e^h/r^2
    \le e^{1.1h-2k\log2}
    \ll m^{-1} e^{-0.4h}=o(\psi(2^m)),\\
  A'_m&\gg r^{-2} e^{1.65h}\gg m^{-1}.
\end{aligned} \tag{10}
```

We will place the blocks to meet the sum condition used in (4).

## 2. Excess pairs infinitely often

Use a prefix ending after each block $`B_m`$ with at most $`4n_m`$ terms, as arranged below. First count only the arcs in (6) with $`\gcd(b,q)=1`$. For any finite interval of block indices let $`Z`$ count these arcs at $`t`$ over the interval, and $`M=\mathbb E Z=\sum_m A'_m`$. In its second moment, pairs at distinct centers cost at most $`(\sum_m A_m)^2\ll M^2`$. Indeed, for each pair of denominators $`d_m q,d_{m'}q'`$, enlarge to all numerators while requiring distinct centers. If the radii are $`\Delta,\Delta'`$, their overlap $`K(u)`$ on the line at displacement $`u`$ is even and nonincreasing for $`u\ge0`$. With $`g`$ the gcd and $`l`$ the lcm of the denominators, the sum over distinct centers is

```math
2g\sum_{j\ge1} K(j/l)
  \le 2gl\int_0^\infty K(u)\,du=4gl\Delta\Delta',
```

the product of the two unfiltered total lengths.
The grid formula follows from subtraction in the two cyclic groups, since its image is the subgroup of order $`l`$ and its kernel has order $`g`$.

For pairs at equal centers, each arc of the restricted family has at most one partner in each later block, by distinctness in that block. Their total intersection length per arc is $`O(\Delta_m)`$ by geometric decrease, including the diagonal. Thus $`\mathbb E Z^2\ll M^2+M`$. Cauchy–Schwarz and (10) give a uniform positive lower bound for the measure of the union from any starting index onward. Its limsup has positive measure.

Now use the limsup $`U`$ of *all* arcs (6), and $`U_2`$ of the same arcs with twice the radii. Then $`|U_2\setminus U|=0`$. In fact, for any fixed tail union of the original arcs, a point of $`U_2`$ has arbitrarily small neighborhoods of radius $`3\Delta_m`$ containing an original arc of that tail. It cannot be a density point of the complement. Apply the Lebesgue density theorem and take countably many tails. Since the numerators are unrestricted, $`t\in U`$ implies $`2t\in U_2`$. Hence $`U`$ is invariant modulo null sets under the doubling map, which preserves measure and is ergodic. One can see ergodicity by taking Fourier coefficients of an invariant indicator, whose coefficients at all odd frequencies vanish and whose coefficient at twice any frequency equals that at the original frequency. Consequently $`|U|=1`$. By (7) the pair statistic at $`s=1/H_m`$ exceeds $`10H_m`$ infinitely often almost everywhere. For any fixed $`s>0`$, eventually $`s\ge1/H_m`$. In fact for these prefixes $`H_m\ge\exp(0.002\sqrt{\log\log N/\log\log\log N})`$ for large $`m`$ by §1 and $`N\asymp 2^m`$.

## 3. Setting the exact energy

Call the $`n_m`$ entries of $`B_m`$ the main entries of stage $`m`$. Take consecutive stages $`m=m_0,m_0+1,\ldots`$ with $`m_0`$ large. Within each stage partition its $`r_m`$ progressions into $`J_m=\lfloor m^{1/4}\rfloor`$ consecutive groups as equally as possible by number. Between groups, including at the end of a stage, we insert one extra progression.

Enumerate the group ends by $`j`$, with $`x_j`$ the cumulative count of main entries through that group. Except for a finite initial segment we have in stage $`m`$

```math
x_j\asymp2^m,\qquad x_j-x_{j-1}\asymp2^m m^{-1/4}.
```

Take the extra progression there to have step $`p_j`$, the $`j`$-th prime, and length

```math
\ell_j=\left\lfloor\left(\frac32
  (F(x_j)-F(x_{j-1}))\right)^{1/3}\right\rfloor, \tag{11}
```

with arbitrary positive lengths at the finitely many initial exceptions. Write $`U_m=2^m(m^{-1/4}\psi(2^m))^{1/3}`$. The derivative estimate for $`F`$ gives $`\ell_j\asymp U_m=2^m m^{-5/12+o(1)}`$ within stage $`m`$. Since $`U_{m+1}/U_m\to2`$, all earlier lengths are $`O(\ell_j)`$. Cumulatively through stage $`m`$ these progressions contain $`o(2^m)`$ entries by the geometric summation and $`J_m U_m=o(2^m)`$. The total size through stage $`m`$ is therefore $`\sim 2^{m+1}`$ as required in §2.

Place all progressions in the indicated order, with positive increasing entries. We detail the placement in §4. It enforces the condition used in (4) within each main block. Among extra entries, an equal sum requires that the latest extra progression involved occur equally often on both sides.

The energy of a progression of length $`\ell`$ is $`(2\ell^3+\ell)/3`$. Thus the sum of the individual energies through group $`j`$ is $`\sim F(x_j)`$ by (11), since $`\ell_j\to\infty`$ makes the rounding error negligible compared with each increment. For the other energy contributions among extra entries with latest index $`j`$, the placement requires one entry from the latest progression on each side. Write $`Y`$ for the set of entries from earlier extra progressions. The other two entries must be congruent modulo $`p_j`$. Each earlier progression has step prime to $`p_j`$, so every residue occurs at most $`|Y|/p_j+j`$ times in $`Y`$. For each ordered pair of such old entries, at most $`\ell_j`$ choices of the two new entries satisfy the equality in a fixed order. The cross terms therefore cost at most

```math
4\ell_j |Y| (|Y|/p_j+j)=o(\ell_j^3).
```

Indeed $`|Y|\ll m^{1/4}\ell_j`$, $`j\asymp m^{5/4}`$ and $`p_j\ge j`$. Summing proves the energy asymptotic for the extra entries at group ends. By monotonicity and $`x_{j+1}/x_j\to1`$, their energy in any prefix of length $`N`$ is $`\sim F(N)`$, since the total number of entries through group $`j`$, including its extra progression, is $`\sim x_j`$.

The main entries in any such prefix have energy $`o(F(N))`$. In fact $`E(B_m)=o(F(2^m))`$ by (10). The fourth root of energy is the $`L^4`$ norm of the sum of the corresponding characters on the circle. By the triangle inequality the fourth root for the main entries is bounded by $`\sum_{i\le m} E(B_i)^{1/4}=o(F(2^m)^{1/4})`$ using $`F(2^{i+1})/F(2^i)\to8`$ and monotonicity of energy for partial blocks. Here $`N\asymp2^m`$. Combining the main and extra entries by the same triangle inequality, and using the extra entries alone for a lower bound, proves $`E(W_N)\sim F(N)`$.

## 4. Placement in nearly linear height

Before stage $`m`$ let $`R_m`$ be the maximum of one and the diameters of all progressions through the end of this stage, before any translations. Then $`R_m\le 2^m\exp(O(\log m\log\log m))`$ by $`d_m D_m\sim r_m e^{3k_m\log k_m}`$, $`L_m\sim2^m/r_m`$, and $`p_j=O(j\log(2j))`$. There are only polynomially many progressions in $`m`$ through this stage.

Place each progression in turn by choosing its initial term $`z`$ at least $`10R_m`$ above the preceding last term. Forbid all equal sums among the progressions so far in which the new progression occurs more often on one side than on the other. For each pattern of four progression indices this rules out at most $`O(R_m)`$ consecutive integer values of $`z`$. Indeed in the equation between initial terms the coefficient of $`z`$ is nonzero and the total error from internal offsets is at most $`4R_m`$. Therefore one may always take the increment to be at most a polynomial in $`m`$ times $`R_m`$. Start with a positive integer satisfying the same estimate. Summing through stage $`m`$ gives height at most $`2^m\exp(O(\log m\log\log m))`$, so the final sequence has $`a_N\le N\exp(O(\log\log N\log\log\log N))`$.

This ensures the required latest-index property among extra entries. Within any one main block the latest progression in a sum equality must likewise occur equally often on both sides. If it occurs once on each, the two older entries are within $`R_m`$ of each other, so must lie in the same progression by the chosen gaps in that stage. This proves the placement condition for (4).
