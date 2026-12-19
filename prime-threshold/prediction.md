# Specified divisors at different resolutions

[Main results and proof index](README.md)

Use the [anchored graph and exponents](paths.md). A divisor $`d\mid |c|`$ is assigned on the edges, with $`\rho=\alpha-[d]>0`$. We compare the information given by different choices of $`d`$.

## 1. A short part cannot be omitted

**Claim.** If $`0<\rho<\min(\nu,1/2)`$, $`b`$ cannot be specified by $`x,y,d`$ on a large family. Consequently $`e\ge\nu`$ in [Paths (2)](paths.md#3-the-interval-missed-by-every-even-path) in that range.

We check the short range of the [own coefficient proof](../one-anchor/no-own.md#2-pairing-after-fixing-b). The only change needed is the bound on $`\mu`$. We may assume the largest square divisor of $`|c|`$ is subpower. Indeed the weight with $`m^2\mid c`$ for some $`m>N^\epsilon`$ is bounded by $`N^{2-\epsilon+o(1)}`$ by summing the cap. At the same time impose $`(c,x)=N^{o(1)}`$ by summing the cap at each $`x,y`$ over the subpower many divisors of $`x`$ above $`N^\epsilon`$. Take $`\epsilon`$ to zero slowly. Drop the part of $`d`$ supported on primes of $`x`$. It is at most $`(c,x)|c|/\operatorname{rad}(|c|)`$, a subpower, so the original and modified data specify one another.

If $`b`$ is specified, then $`e=0`$ and [Paths (2)](paths.md#3-the-interval-missed-by-every-even-path) gives $`S=0`$. Thus $`s=|c|/d`$ is specified by $`x,z`$. Keep fixed signs, fix $`b,G`$ at $`x,y,d`$, and fix $`s`$ at $`x,z`$ on a further large restriction.

Pair two edges at each $`x,y,d`$, with weights $`d w_1 w_2`$. These pairs have total weight $`N^{2-o(1)}`$ by Cauchy–Schwarz, since the sum of $`1/d`$ over the settings is at most $`N^{2+o(1)}`$ by the harmonic sum. Each marginal is bounded by a subpower times the original weights by the cap on $`d\mid c`$. Subtract the two equations and divide by $`d`$. After a possible change of signs we obtain

```math
kX+s_1 Z_1-s_2 Z_2=0,\qquad
|k|\le N^{\rho+o(1)},\qquad [s_i]=\rho.
```

Here $`k`$ is integral because $`(d,X)=1`$. At fixed $`x,z_1`$ the weight with $`n\mid s_2`$ is at most $`N^{o(1)}/n`$, using the total bound at $`x,z_1`$ for the first edge and the cap on $`dn\mid c_2`$ at $`x,y`$ for the second. Thus we may assume $`(s_2,Z_1),(s_1,s_2)`$ subpower by summing over the divisors of $`s_1 z_1`$. To exclude $`k=0`$ use the same divisors as possibilities for $`s_2`$ itself, each of cost at most $`N^{-\rho+o(1)}`$. We have also $`(X,Z_i)=N^{o(1)}`$ and the two $`z_i`$ have the same exponent relative to $`M`$, with $`x`$ fast if that exponent is negative.

This is precisely the graph of the [small-height lemma](../prime-cells/small.md) with $`g=\rho`$. Its proof works for $`0<g<1/2`$ and $`\mu>2+g`$. Here are the range checks.

* Its modulus is $`m`$ with $`[m]=\mu-t-E`$ for $`t=[M/z_1]`$, $`E=[(Z_1,Z_2,|k|)]`$ and $`t+E\le g`$. The determinant in its §1 has exponent at most $`2g-t-E<\mu-t-E`$, so the aggregate estimate holds.
* The local divisor construction and path count in §§2–3 use this estimate and subpower gcd and divisor bounds. At the first crossing for positive parameter $`A`$ there, the derived inequality is $`\mu-t-E\le2+g-t-E`$, impossible. The argument when $`A=0`$ uses no further modulus threshold.

Thus no such large family of pairs exists. This proves the claim. In particular $`S=0`$ is impossible, giving the stated lower bound on $`e`$.

## 2. The effect of a block

Write

```math
|c|=\prod_{j\in I} c_j
```

for a fixed finite set $`I`$ and positive pairwise coprime blocks assigned to each edge. Use $`\theta_j=[c_j]`$ after taking further bands. Write $`d_J=\prod_{j\in J} c_j`$ for $`J\subseteq I`$, including $`d_\varnothing=1`$. Simultaneously attain the following maxima on one large family for all $`J`$, by the finite iteration of [Paths §2](paths.md#2-two-inequalities-from-the-paths).

* Let $`f(J)`$ be the largest exponent of a divisor of $`|b|`$ specified by $`x,y,d_J`$.
* Let $`u(J)`$ be the largest exponent of a divisor of $`|c|/d_J`$ specified by $`x,z`$.

Take $`e(J)=\alpha-f(J)`$, $`\rho(J)=\alpha-[d_J]`$, $`r(J)=\rho(J)-u(J)`$. We can define these even when $`\rho(J)=0`$, using the path inequalities only for $`\rho(J)>0`$.

The function $`f`$ is nondecreasing and supermodular. That is,

```math
f(J)+f(K)\le f(J\cap K)+f(J\cup K). \tag{1}
```

Indeed a larger divisor specifies each smaller divisor by the usual subpower bound on divisor counts. Let $`B_J,B_K`$ realize the maxima at $`J,K`$. Their lcm is specified by $`x,y,d_{J\cup K}`$. Their gcd is specified both by $`x,y,d_J`$ and by $`x,y,d_K`$, so it is specified on a further large restriction by $`x,y,d_{J\cap K}`$ since $`(d_J,d_K)=d_{J\cap K}`$. This is [Rule 2](../high-primes/main.md#2-restrictions-and-two-counting-rules), which only uses the cap on $`c`$.

For completeness, fix $`x,y`$ and the common divisor $`g=(d_J,d_K)`$ with $`[g]=t`$, and let $`l=[d_J]`$, $`m=[d_K]`$. For each possible value $`B`$ of the common specified quantity, count the multiples of $`g`$ listing $`B`$ in the two systems, say $`a_B,b_B`$. Their respective sums over $`B`$ are at most $`N^{l-t+o(1)},N^{m-t+o(1)}`$. An exact pair of these multiples with gcd $`g`$ costs at most $`N^{t-l-m+o(1)}`$ weight by the lcm and the cap. Values with $`a_B<N^{l-t-\epsilon}`$ therefore cost a total at most $`N^{-t-\epsilon+o(1)}`$ at this setting. Sum over $`x,y,g`$ and take $`\epsilon`$ to zero sufficiently slowly. The remaining list has subpower size. Applying this to the gcd of the two maximizing divisors and using the lcm above proves (1).

Thus for $`j\in J`$ the increment

```math
e(J\setminus\{j\})-e(J)=f(J)-f(J\setminus\{j\}) \tag{2}
```

is nonnegative and can only decrease as the other indices are removed. This follows by applying (1) to a smaller set containing $`j`$ and the original set with $`j`$ removed.

In the same step $`\rho`$ increases by $`\theta_j`$, and $`r`$ increases by an amount in $`[0,\theta_j]`$. Indeed the largest available exponent $`u`$ for $`x,z`$ cannot decrease. It grows by at most $`\theta_j`$, since intersecting a newly specified divisor with the previous $`|c|/d_J`$ by taking their gcd gives a divisor of the new specification, still available to $`x,z`$ up to subpower choices, and loses at most the size of $`c_j`$.
