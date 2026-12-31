# Thin intervals at arbitrary bounded offsets

<!-- Sprint 10 (29 December 2026) source file round1/overlap/strips.md, copied on import. Links to files outside this package were reduced to their text and replay commands removed. Where it disagrees with blueprint.md, the blueprint is the packaged statement. -->

1. **Claim.** Fix $`C`$. A list consists of distinct positive integer speeds with Boolean gcd masks decreasing under divisibility, fractions $`f_v`$ satisfying $`\sum f_v\le C N`$, retaining at most one label at each rational center. A strip at $`j/v`$ tests $`N(vt-j)\in I_v\subset[-C,C]`$ for a deterministic interval of length $`x_v`$. Its *nominal center* remains $`j/v`$ regardless of offset. Allow two such lists with independent masks, possibly identical. If each mean $`\sum f_v x_v/N\le s`$, the integrated number of ordered cross pairs of hits at **distinct** real centers is

```math
o(s) \qquad (N\to\infty\text{ first, then }s\downarrow0). \tag{6}
```

All estimates are uniform in the stated data in this iterated sense. There is no raw cardinality bound. Take real lifts throughout, integrating over one period. No uniform rate for joint limits is asserted.

2. **Pair bound.** Use [Arithmetic](arithmetic.md) notation, ordering $`v\le w`$, and let $`A_v,B_w`$ be left endpoints. Put

```math
z=\max(x_v,(v/w)x_w),\qquad m=\min(x_w,(w/v)x_v),\qquad mz=x_v x_w.
```

Omit empty strips. A contributing displacement requires

```math
|nN-A_v b+B_w a|\le 2zb,\qquad n\ne0,\qquad |n|\le 4CR. \tag{7}
```

By (1) the pair costs at most

```math
O_C(f_v f_w/N^2)\left(x_v x_w + m W(ab)R^{-1/4}\mathbf1_{(7)\ \mathrm{possible}}\right).
```

Indeed the allowed integer interval has length $`O(zR)`$, each of the $`g`$ copies costs at most $`m/(Nw)`$, and $`g/(Nw)=1/(N^2R)`$. The product terms total $`O(s^2)`$.

3. **Locating a dense block.** Suppose the remaining sum is $`\gg s`$. In dyadic width bands $`X\le x_v<2X,Y\le x_w<2Y`$, put $`a_X=X\sum_X f_v/N`$, $`b_Y=Y\sum_Y f_w/N`$. These have sums at most $`s`$ and individual bounds $`O_C(\min(s,X)),O_C(\min(s,Y))`$. For fixed dyadic speed-band ratio $`r\le1`$, (4) bounds

```math
N^{-2}\sum_{R\le A} f_v f_w m W^{16}
  \ll_C A^{4/5}(a_X b_Y)^{3/5}\,
r^{2/5}\frac{\min(Y,X/r)}{(XY)^{3/5}}. \tag{8}
```

The last factor sums over $`r`$ to $`O(X^{-1/5})`$, maximized in order at $`r_0=\min(1,X/Y)`$, with geometric decay in either direction. Summing $`a_X^{3/5}X^{-1/5}`$ costs $`O_C(s^{2/5})`$. Summing $`b_Y^{3/5}`$ costs $`O_C(s^{3/5}(1+|\log s|)^{2/5})`$ by Hölder above $`s`$ and a geometric sum below. Also $`N^{-2}\sum f_v f_w m\ll_C s`$ by $`m\le x_w`$.

4. Put $`P=(1+|\log s|)^2`$. For $`R>P`$ use Hölder with (8) to power $`1/16`$ on dyadic shells, giving $`O_C(s P^{-1/5}(1+|\log s|)^{1/40})=o(s)`$. With $`R\le P`$, the part $`W>P`$ is negligible by (8) and $`W\le W^{16}/P^{15}`$ there, using $`R\gg_C1`$ in (7). So the normalized sum of $`f_v f_w m`$ on (7), with $`R,W\le P`$, is $`\gg s/P`$.

5. Discard $`X>sP^{20}`$ by $`m\le x_w`$ and $`\sum_{x_v>sP^{20}} f_v\le N/P^{20}`$. In (8) at $`A=P`$, discarding $`X<sP^{-20}`$ saves $`P^{-8}`$ in the first sum, $`Y<sP^{-20}`$ saves $`P^{-12}`$ in the second, and $`r/r_0\notin[P^{-20},P^{20}]`$ saves $`P^{-8}`$ in the geometric series. Discard speed bands with less than fraction $`P^{-100}`$ of their own width class's weight, saving $`P^{-10}`$ by Arithmetic §10. Together these losses are $`o(s/P)`$.

6. There are now at most polynomially many blocks in $`P`$. Write $`\asymp_P`$ for ratios bounded above and below by fixed powers of $`P`$, allowing constants depending on $`C`$ and the assumed contradiction margin. In a surviving block contributing $`\gg sN^2/P^{O(1)}`$ before normalization we have

```math
X\asymp_P s,\quad r\asymp_P s/Y,\quad z\ll sP^{O(1)},\quad m\le2Y.
```

Here the ratios are comparable up to powers of $`P`$ even if $`X>Y`$, since $`Y\ge sP^{-20}`$. The product weight of contributing edges is therefore $`\gg r N^2/P^{O(1)}`$. The vertex totals $`m_1,m_2`$ satisfy $`m_1m_2\le C sN^2/Y`$, so the density is at least an inverse polynomial. On each edge $`ab\le 2P^2 r N^2`$. Apply (3) to these edges with $`D=P^{O(1)}`$.

7. **Why both numerator ranges grow.** The resulting box contains product weight $`\gg m_1m_2/P^{O(1)}`$, and $`m_i\gg_s N`$. For fixed $`s`$, if $`J`$ stays bounded, (3) gives $`D_1=O_s(N)`$. Arithmetic §11, summing geometric bands of denominators, bounds the left weight by $`o_s(N)`$ as $`N\to\infty`$ at fixed $`s`$. Here and below this means little-oh in $`N`$, with $`s`$ fixed. This contradicts the weight lower bound. Likewise $`K\to\infty`$. In particular we may demand $`J,K>s^{-2}`$ by taking $`N`$ large enough for each fixed $`s`$. This order of limits is essential.

8. **Four edges and two varying coefficients.** By pigeonholing $`n,d,e`$, since $`0<|n|\ll_C P`$ and $`JD_1KD_2\le P^{O(1)}m_1m_2`$, and every vertex weight is at most one, we obtain an unweighted graph of density $`\delta\ge P^{-O(1)}`$ on $`[J]\times[K]`$. By (3) and (7), putting $`p=x/J,q=y/K`$, its edges satisfy

```math
|F(p)q+G(q)p-n|\le\eta,\qquad \eta\ll sP^{O(1)}.
```

Indeed take $`F(p)=F_2 d K A_v/N`$ and $`G(q)=-F_1 e J B_w/N`$. On four edges with coordinates $`p,p'`$ and $`q,q'`$, put $`E(p,q)=F(p)q+G(q)p-n`$. A cancellation removes *all four* independently chosen coefficients:

```math
p'q'E(p,q)-p q'E(p',q)-p'q E(p,q')+p q E(p',q')=-n(p'-p)(q'-q).
```

Thus $`|(p'-p)(q'-q)|\le4\eta`$ since $`n\ne0`$. Two applications of Cauchy give at least $`\delta^4 J^2 K^2`$ ordered rectangles including repetitions (sum the squared common-neighbor counts). Those with either spacing below $`\delta^4/16`$ account for at most $`(\delta^4/4+1/J+1/K)J^2K^2`$, leaving a rectangle with product at least $`\delta^8/256`$, impossible for small $`s`$. This proves (6). Fixing just one vertex and counting a free factor, as for the common-radius estimate, would not justify this step.

9. **One departure and one arrival.** Allow a bounded number of lists as in §1. Write $`\ell_v`$ for each full interval length in scaled phase and put $`x_v=\min(Nvh,\ell_v)`$. Assume $`\sum f_v x_v/N\le s`$ over the lists. For $`u`$ uniform in $`[h,2h]`$, average the pairs where a retained interval contains $`t`$ only and another at a distinct real center contains $`t+u`$ only. Their expected number is $`o(s)`$ in the same limits. Indeed for $`v\le w`$ with $`Nvh\le1`$, view the later time as the variable if the slower interval is at the earlier time, and conversely. For each assignment one may drop the pair-order restriction after restricting the slower role to labels with $`Nvh\le1`$, since the summands are nonnegative. Only the slower label is translated, by scaled phase at most two. Both changes are strips of lengths at most $`2x_i`$, so (6) applies at each $`u`$, separating the two assignments and the lists.

10. If $`Nvh>1`$, then both full intervals have scaled lengths $`\ll_C x_i`$. For each displacement the averaged overlap is at most the product of their time lengths divided by $`h`$, by integration over all shifts. The bound on the center difference is $`2h+O_C(1/(Nv))=O_C(h)`$. Only $`|n|\ll_C U=hgab`$ can contribute. Apply (1) and multiply by $`g`$. When there is a nonzero displacement we have $`U\gg_C1`$ and $`U\ge R`$, giving the upper bound

```math
\ll_C N^{-2} f_v f_w x_v x_w (1+W(ab)\max(1,R)^{-1/4}).
```

This sums to $`O_C(s^2+s^{15/8})`$ by Hölder with (4) on $`R\le1`$ and dyadic shells above one, using $`x_i\le2C`$. No uniformity in the number of raw labels is lost.
