# An explicit allowance for the number of groups

[Main results and proof index](README.md)

We quantify the losses in [the main theorem](growing.md). This permits a number of groups larger than $`N^{1-\delta}`$ for every fixed $`\delta>0`$ in the common-return setting.

## 1. Statement

Use the three alternatives of that theorem and the corresponding quantity

```math
H=K,\qquad H=K^2,\qquad
H=K+\max(K_1\sqrt{K_2},K_2\sqrt{K_1}),
```

respectively. Write

```math
R=N/H,\qquad D_N=(1+\log N)\max_{1\le m\le N^{20(C+2)}}\tau(m).
```

Replace all power savings $`H\ll N^{1-\delta}`$ in the hypotheses by the single condition

```math
R\ge D_N^{200}. \tag{1}
```

Use also the corresponding scales for the approximation errors and denominator bounds. More precisely require

```math
\begin{aligned}
  \sum_i\sum_{v\in W_i}\log\operatorname{den}(v r_i)&=o(N\log R),\\
  \operatorname{lcm}(s_i,s_j)&\ge N R^{-o(1)}\min(B_i,B_j)
  &&(i\ne j),\\
  B_i|\theta-r_i|&\le R^{o(1)}/N
  &&\text{within each common-return family}.
\end{aligned} \tag{2}
```

The last line is omitted in the spacing-only case. As before, the spacing in the second line is automatic within a family of distinct directions satisfying the third. Keep the other assumptions unchanged. Then $`\min_i p_N(W_i)\to0`$.

We verify this by tracking the estimates summed over the varying groups. Put $`L=R^{1/200}\ge D_N`$. First delete $`o(N)`$ speeds so the remaining orders $`\operatorname{den}(vr_i)`$ are uniformly $`R^{o(1)}\le L`$. The spacing loss and the last-line loss in (2) are each at most $`L`$ for large $`N`$. Every remaining $`s_i`$ is at most $`N^C L`$. Keep the old $`B_i`$ as upper bounds if desired.

## 2. One or two prescribed tests

In [the mixed estimate](pruning.md#1-a-mixed-estimate) and [the approximation step](pruning.md#2-replacing-the-tests), use projection to $`\operatorname{den}(nr_i)\le L`$ and Fejér cutoff $`NB_i L`$. The logarithmic moment is $`o(\log R)`$, so projection costs $`o(1)`$ in squared norm. The variation estimate for Fejér approximation works with cutoff split at $`NB_i\sqrt L`$. Thus the approximating polynomials have $`L^2`$ errors $`o(1)`$, and supremum at most a constant times $`\tau(s_i)^2\le L^2`$ for bounded tests. We also use their squared absolute values. All the resulting tests have supremum $`O(L^4)`$, order at most $`L^2`$ and frequencies of size at most $`NB_i L^2`$.

In the Möbius expansion of the outside count use $`d\le L^{12}`$, so truncation against a product of two such tests costs $`O(L^8 L^2/L^{12})=o(1)`$. Each occurring frequency $`\ell`$ from group $`k`$ has order at most $`L^{13}`$. At any nonzero $`\ell`$ in the required polynomial range the coefficient bound (4) there becomes

```math
O\!\left(\frac{L^3}{N}\min(1,NB_k/|\ell|)\right)
```

by $`\tau(v),\tau(|\ell|),1+\log N\le L`$. Indeed sum first over $`v/d\mid\ell`$, then over $`d`$ with weight $`1/d`$.

For fixed $`n`$ in the dyadic block calculation there are at most $`L^{15}`$ order pairs. At fixed orders the spacing is at least $`N\min(B_j,B_k)/L^{16}`$ in an interval of length $`O(T N L^2\min(B_j,B_k))`$. Thus at most $`O(T L^{33})`$ choices occur for $`m`$, and likewise for $`n`$ given $`m`$. Cauchy, the two supremum bounds and the coefficient estimate give total error

```math
O_C(K L^{33+8+3+1}/N)=o(1),
```

where one factor $`L`$ covers the dyadic blocks. This gives the dominant group and pair result, including the bounded-test replacements, since all remaining steps there require only $`o(1)`$ errors.

## 3. Small groups and the majorant

For [the common-grid exclusion](many.md#1-spacing-and-common-grids) discard the groups with fewer than $`\sqrt R`$ selected speeds. This loses at most $`K\sqrt R\le N/\sqrt R=o(N)`$ speeds. Each remaining group has $`d_i\ll_A NL^2/\sqrt R`$, since the possible products $`a q_v`$ are at most $`ANL`$ and each has at most $`L`$ divisors. Two such groups would have lcm at most $`O_A(gN^2 L^4/R)`$, contradicting the lower bound $`\gg gN^2/L`$.

In [the majorant construction](many.md#2-counts-and-a-fourier-majorant) take $`D=L^6`$. The mask error in mean is $`O(L^3/D)=o(1)`$ on each normalized grid. For [the upper smoothing](../period-two/two.md#4-low-order-test-functions) use dilation $`1+1/L`$ and $`J=\lceil50(C+1)\log N\rceil`$ convolution factors. At the subgrid $`v/d`$ retain harmonics $`|k|\le Nd L^4`$. Beyond this the ratio in (12) there at $`u=k/d`$ is bounded by

```math
O_C(L^{-2})\,\frac{Nd L^4}{|k|}.
```

Summing the $`J`$-th powers gives negligible uniform error, even after multiplying by any fixed power of $`N`$. Thus each group has frequencies $`|n|\le NB_i L^4`$ of orders at most $`L^{13}`$. At nonzero $`n`$ the absolute coefficient is $`O(L^4/N)`$, since the mask coefficients are bounded by $`2L^2`$ and $`\tau(|n|)(1+\log N)\le L^2`$. Each speed contributes at most $`O(NL^{17})`$ frequencies, allowing $`L`$ divisors $`d`$ each at most $`L^{12}`$. Therefore by Parseval

```math
\sum_i\|X_i^+\|_2^2\ll L^{25}. \tag{3}
```

The same estimate holds for any subset of the majorants in the proof with first groups and a tail. It also absorbs any one additional bounded-test polynomial or its squared absolute value from §2, with at most one such test in place of the majorant at a fixed index.

## 4. Triple sums

Apply [the incidence calculation](many.md#3-distinct-groups-in-the-third-moment). In the spacing-only count, at fixed $`(i,n)`$ and fixed $`j,k`$, there are at most $`L^{26}`$ order pairs, and the spacing at each such pair is at least $`N\min(B_j,B_k)/L^{27}`$. The interval length is at most $`2NL^4\min(B_j,B_k)`$. Thus this step costs $`O(L^{57})`$ choices per pair of indices. The same bound applies to the number of nonzero common frequencies on any two groups.

When $`j,k`$ belong to a common family, at fixed $`(i,n)`$ the rational $`D=n r_i+m r_j+\ell r_k`$ lies in an interval of length at most $`4L^5`$ with denominator at most $`L^{39}`$. There are $`O(L^{83})`$ such rationals, by summing over the possible denominators. For each, the reciprocal count costs $`O(K_P L^3)`$ choices where $`K_P`$ is the size of the common family. Indeed each divisor count of $`|n|,|A_j|,B'_j`$ in that proof is bounded by $`L`$. To check the height range even for two different families, $`|n|\le N^{C+2}`$ and $`b=r_i-D/n`$ has denominator at most $`N^C L^{40}|n|`$. The nonzero differences $`r_j-b`$ have absolute value $`O(L^5)`$ and denominator at most $`N^{2C}L^{41}|n|`$. Their reduced numerators and denominators lie well below $`N^{20(C+2)}`$.

Thus the geometric mean of the two degrees needed in each application of Cauchy is $`O(H L^{86})`$. Use one majorant coefficient $`O(L^4/N)`$ and (3) on the other two factors. This gives

```math
O(H L^{86+4+25}/N)=o(1). \tag{4}
```

For two tail factors and one prescribed test, choose a tail factor in the repeated family when applying the two-family estimate. For one tail factor and one or two prescribed tests, fix the indices and use the spacing-only degree $`O(L^{57})`$ on the two tests. Thus even the total over all $`K`$ tail groups is $`O(K L^{57+4+8}/N)=o(1)`$.

A single zero frequency in the three-majorant sum leaves a pair error bounded in total by $`O(K^2 L^{57+8}/N^2)=o(1)`$, since the means have bounded sum. In the mixed sums the prescribed test has bounded mean if it is a bounded-test approximation or its squared absolute value. If a tail frequency vanishes and another tail frequency is nonzero, sum the zero-frequency means first. This costs at most $`O(K L^{57+4+4}/N)=o(1)`$ by the common frequency count.

These estimates replace the summed Fourier errors in [the tail argument](growing.md#2-mixed-estimates-with-the-tail) by $`o(1)`$. In the passage to bounded tests one uses the ordinary $`L^2`$ bounds for the original counts and the nonnegative comparison of first moments against their majorants, exactly as there. The later steps involve qualitative limits only, proving the claimed extension.
