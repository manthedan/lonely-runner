# Moving the product to the second sparse slot

[Statement](README.md) · [Insertion](insert.md) · [Covariance](bins.md)

## 1. Target tests

Use [the auxiliary products and restrictions](insert.md#1-products). In the second position put

```math
W(p)=\{w/p:w\in W,\ \nu_p(w)>k_p\}.
```

Use the election on this entire list. In it keep labels $`y/p`$ from $`A`$ with $`\nu_q(y)\ge k_q`$ at every $`q\mid d`$. Use the original interval of the second position for the reduced label at time $`dt`$, and require its numerator to be prime to $`d`$. Denote this count by $`G_d`$, with limiting mean $`g_d`$. We suppress the dependence on $`p,A`$.

For $`B>0`$ let $`S_B`$ sum on the layer with the original column conditions, the additional condition $`p\nmid v'_p`$, and vertical interval $`BJ`$ instead of $`J`$. Use the same signed centered bit as in [the insertion](insert.md#1-products). At each column multiply by the first count on all tested $`x`$ equal at $`p`$, at the original speeds with original masks. Multiply its interval by $`B`$ and require

```math
n'\equiv(x/p^{k_p})\,\ell'/v'_p\bmod p \tag{8}
```

at its numerator $`n'`$ and the column numerator $`\ell'`$.

For $`0<\epsilon<1/2`$ and a bin $`D\le d<(1+\epsilon)D`$, put $`B=p/D`$. Then

```math
d I_{p,d}(A)
  =\frac{d}{B}\,\mathbb E[(G_d-g_d)S_B]
  +O_r\left(\mu(\epsilon+D_d)+p^{-c_r}\right). \tag{9}
```

We use the [one-prime transfer](../phase-filter/transfer.md#1-moving-the-high-position-to-time-qtheta) with fixed integer $`d`$ instead of its small prime. We give the details, in particular for thresholds of positive exponent. All prime choices and bin tests are fixed in the limit in $`N`$.

## 2. Division

First put

```math
b=p^{k_p}\prod_{q\mid d}q^{k_q}.
```

All tested labels and coefficients are divisible by $`b`$. Use time $`bt`$ and divide the speeds by $`b`$, retaining on the first list the election on

```math
W^\circ=\{w/b:w\in W,\ b\mid w\}.
```

In the second slot evaluate the count at time $`pbt`$ with the election on the entire list

```math
\{w/(pb):w\in W,\ pb\mid w\}.
```

In the comparison with the old election these changes can only add hits, as availability among the retained competitors is unchanged. For the structural presentation we can use the single layer and its offset as in [division by the common powers](../prime-moving/ranks.md#3-preserving-the-election).

Before the outside factor $`d`$ in (9), the changes cost

```math
O_r\left(p^{-1}+\frac1d\sum_{q\mid d}q^{-1}\right).
\tag{10}
```

To see this, at label $`x`$ a removed competitor requires, for some $`l\mid pd`$ prime,
$`\nu_l(n)\ge \nu_l(x)-k_l+1`$. For $`l=p`$ charge all numerators divisible by $`p`$. For $`l=q\mid d`$ equality of the label's valuation with $`k_q`$ forces $`q\mid\ell`$ by (3), costing $`1/q`$ in the full column mean in addition to the $`1/d`$ matching cost. Above equality one needs $`q^2\mid n`$, again costing an extra $`1/q`$ against the product of the prescribed residue probabilities. At label $`y`$ a change requires $`p`$ or some $`q\mid d`$ to divide its numerator. These estimates on distinct-center pairs follow by subtracting the two product means or by bounding the extra hits with the indicated raw restrictions. The pair means are conditional on ordinary observations with all fixed residue choices. The same law applies while the two slots use different sparse elections. Common centers in the new product require the second numerator to be divisible by $`p`$, since the first label is equal at $`p`$. Their cost is $`O(1/p)`$ by the second single mean and uniqueness of the first partner. This proves (10) and allows use of the full product after division.

In the divided variables write $`u=x/b`$, $`Y=y/(pb)`$, $`v=v_N(j)/b`$. Both $`p`$ and the factors of $`d`$ are units of $`v`$, and $`p\nmid u`$. Now (3) is $`n\equiv u\ell/v\bmod d`$. The first and second slot counts are at speeds $`u,pY`$ in the common time, called $`\theta`$. Subtract the limiting single mean of the second count. This does not change the integral because the first count at each prescribed residue has constant mean even given the marked column, by [the single-mean formula with residues](../prime-growth/numerators.md#4-a-single-point-with-residues-on-a-plane). This use of the column bit centered at its mean given the horizontal data is valid since its conditional expectation at one ordinary column depends only on those data. We retain the same centering throughout.

## 3. The affine substitution

Write $`\rho=p/d`$ and use an integer representative $`t_0`$ of $`\ell/v`$ to sufficient precision at the primes of $`pd`$, chosen zero modulo $`m`$. Use

```math
\begin{split}
\theta'&=\rho(\theta-t_0)+t_0,\qquad \ell'=\rho(\ell-vt_0)+v t_0,\\
n'&=\rho(n-u t_0)+u t_0,\qquad k'=k+(d-p)Yt_0.
\end{split}
```

The first and column errors are multiplied by $`\rho`$, and the match becomes $`n'\equiv u\ell'/v\bmod p`$, precisely (8). The second label now uses speed $`dY`$ with the same error. Its mask of period $`Y`$ does not change. The first mask $`R^\circ_u(n)`$ becomes $`R^\circ_u(d n')`$, since $`p n\equiv d n'\bmod u`$ and $`p\nmid u`$.

As in [the integer-representative calculation](../multiplier-exchange/transport.md#3-the-incidence-identity), sum over representatives modulo $`pdL`$ for $`L`$ a sufficiently large power of $`pd`$, requiring $`\ell-vt_0\equiv0\bmod dL`$. The image has $`\ell'-vt_0\equiv0\bmod pL`$. There are $`p`$ representatives per original column and $`d`$ per image column. Each fixed representative gives the same integral after the change of variable using the normalized uniform time on the image interval. Periodicity applies since the primes are fixed before the time law modulo $`N!`$. Thus the old integral is $`1/\rho`$ times the new one. One may first cap the corresponding full ordinary column counts, keeping the additional congruence at each representative. The fixed sparse products then pass by uniform integrability from the [affine moments](../slope-colors/affine.md#1-statement), with the changed first mask a submask of its old one. Then remove the caps by conditional first and second moments against the full ordinary structural count. A bounded centering depending on the limiting horizontal data is allowed by cylinder and position approximation, using the same ordinary domination and unchanged horizontal indices.

## 4. Restoring the powers

Put $`\theta'=bt'`$ to restore the original first and structural speeds. The second speeds become $`d\,y/p`$. We now verify (9). The integral after the change has multiplier $`d/\rho`$ including the factor on the left of (9). We may bound all errors by full unmarked column counts. Before this multiplier the column width is $`O(\rho)`$, the first count with the match has mean $`O(\rho/p)`$ for each residue choice and the second has mean $`O(\mu)`$. Thus the natural cost on distinct centers is $`O(\mu)`$ after including $`d/\rho`$.

There is a uniform bound for the extra common-center terms when using these product estimates. At a common center, (8) forces the second numerator $`k'`$ to one residue modulo $`p`$ given the column, since the first speed divided by $`p^{k_p}`$ is a unit and the second speed is divisible by $`p^{k_p}`$. The raw cost is therefore $`O(\mu/p)`$ for that column and the first partner is unique. This costs $`O(d\mu/p)`$ after the multiplier, allowed in (9). All tests below and their enclosing counts can use this estimate separately.

* Replace $`R^\circ_u(d n')`$ by $`R^\circ_u(n')`$. The difference is nonnegative and independent of $`n'\bmod p`$ in the single mean. Averaged over first labels its unrestricted mean loss in the uniform numerator is at most

```math
D_d+O\left(1/p+\sum_{q\mid d}1/q\right).
```

Indeed $`R^\circ_u(d n')\ge R_x(d n')`$ while $`R^\circ_u(n')`$ can exceed $`R_x(n')`$ only if $`p`$ or a factor of $`d`$ divides $`n'`$. Thus by the preceding product estimates the cost is $`O_r(\mu D_d+p^{-c_r})`$.
* Restore $`R_x(n')`$. The same divisibilities suffice to bound the change. A factor $`q\mid d`$ costs $`1/q`$ in addition to (8). For $`p\mid n'`$ equation (8) requires $`p\mid\ell'`$, giving the extra factor $`1/p`$ in the full column mean. Restore also all first labels equal at $`p`$ that were omitted for lying below a threshold at $`q\mid d`$. Their mass is $`O_r(p^{-c_r})`$ by (2), and the raw match still costs $`1/p`$.
* Restore the second election to $`W(p)`$ at time $`dt'`$ and require $`k'`$ prime to $`d`$. The difference requires $`q\mid k'`$ for some $`q\mid d`$. In fact before that additional requirement the second election after division still compares all competitors whose original labels are divisible by $`pb`$, and an omitted competitor from $`W(p)`$ is below threshold at a factor of $`d`$. The mean change is $`O_r(\mu p^{-c_r})`$. Change the subtracted mean to $`g_d`$ as well.
* Omit the column conditions $`q\nmid v'_q`$ for $`q\mid d`$, now at cost $`O_r(p^{-c_r})`$ by the full horizontal intensity. Change $`\rho`$ to $`B`$ in the two enlarged intervals using endpoint strips, including both endpoints for intervals not containing zero. This and the change in the outside multiplier cost $`O(\epsilon\mu)+O(d\mu/p)`$.

These bounds apply to the centered product by applying the same estimates to its subtracted single terms. With (10) and $`d\le p^{1/4}`$ they give (9).
