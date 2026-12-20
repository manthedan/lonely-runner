# THM_ROUGH_TRANSFER

[THM_ROUGH_TRANSFER](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_ROUGH_TRANSFER]. Write $`\lesssim,\gtrsim,\asymp_*`$ with uniform subpower losses and $`[D]=\lim\log_N D`$ on subsequences. Fix $`\epsilon>0`$ and polynomial scales

```math
h\ge1,\quad Y=Nh,\quad M,A\ge N^\epsilon,\quad W=MA,
  \quad M^2,hW\le N^{1-\epsilon},\quad T=N/M,\quad
\sigma=M/(N A^2),\quad X=YW,\quad K=h M^2.
```

Take at most $`N`$ distinct integer labels $`V\subset[Y/2,Y]`$. Let $`|E|\gtrsim\sigma`$ and at every $`t\in E`$ suppose $`\gtrsim T`$ hits $`|vt-n|\lesssim1/W`$ have **distinct** centers $`n/v`$. Suppose $`[W]`$ minimal for saturation on this sequence of lists with fixed $`[A]`$, in the sense of [Divisor Flow](THM_DIVISOR_FLOW.md) Step 17. That minimum includes samples at $`[M]=0`$.

Step 2 [uses Step 1]. Let $`F(y)=N^{-1}\sum_{w\in B} c_w e^{2\pi i w y}`$ with any distinct positive integers $`B\subset[1,Y]`$, $`|B|\le N`$, $`|c_w|\lesssim1`$. Fix $`0<\delta<\epsilon/10`$ and subpower $`C\ge1`$. For positive integers $`m\le C M`$ call $`m`$ exceptional if

```math
m\ge M N^{-\delta},\qquad m=p a,\quad p\text{ prime},\quad a<N^\delta.
```

For some $`c>0`$ we have

```math
\int_E\#\left\{r\in[A/C,CA]\cap\mathbb N:
\sum_{\substack{1\le m\le C M\\m\ \mathrm{not\ exceptional}}}
|F(mrt)|\ \ge N^{-c}\right\}\,dt
  \le \sigma A N^{-c}. \tag{1}
```

The same holds for $`F(-y)`$. No absence of progression or energy hypothesis on either list is used.

Step 3 [uses THM_LIFT_TAIL, Step 1]. A family of arcs about all fractions with denominator $`q`$ at radius $`U/(YM)`$, with $`U\ge1`$ and $`\sum qU\lesssim K`$, cannot contain $`rt`$ for $`\gtrsim\sigma A`$ integrated pairs $`(t,r)`$ in Step 2. Otherwise by dyadic selection take common $`q\sim Q`$, $`U`$ enlarged to a common value, assigned to $`\gtrsim A`$ integers $`r\asymp_* A`$ at each of $`\gtrsim\sigma`$ times. Here $`|E|\lesssim\sigma`$ by the raw tail. Each witness gives an integer $`d=q r`$ with $`\|dt\|\lesssim Q U/(YM)`$. A label $`d`$ occurs at most subpower many times per $`t`$. For this new list the product of count and width is $`\lesssim A K/(YM)=AM/N`$, and each width is $`\lesssim M/N`$.
At times with no center shared by at least half of the chosen $`r`$, at least $`\gtrsim A`$ hits on distinct labels survive one largest-center deletion. Their measure is

```math
\lesssim(AM/N)^2/A^3=\sigma W/N,
```

saving a power. For application of the raw tail the number of labels is at least a fixed power whenever such times exist, and one may use that number as size parameter.

Step 4 [uses THM_RAW_COLLAPSE, Step 3]. Otherwise a center of reduced denominator $`b`$ satisfies $`b\mid qr`$ for $`\gtrsim A`$ witnesses, with $`b`$ polynomial. Some such $`r`$ has $`g=(b,r)\lesssim1`$: multiples of divisors of $`b`$ above $`G`$ cost $`\lesssim A/G`$ choices. Thus $`b\mid gq`$. The original $`t`$ is within $`\lesssim U/X`$ of a fraction of denominator $`gq`$. All subpower $`g`$ up to a uniform bound enlarge the original budget $`\sum qU`$ by subpowers only. Hence [Raw Collapse](THM_RAW_COLLAPSE.md) Step 1 forces $`\gtrsim N`$ labels on a translated arithmetic progression of length $`\lesssim N`$. This applies also to any sublist retaining $`\gtrsim T`$ distinct-center hits on those $`\gtrsim\sigma`$ times.

We verify that a sublist excluding this conclusion exists.

* In a progression as above, choose one retained label $`v`$ and write the others $`v+ij`$, $`j>0`$, integral $`|i|\lesssim N`$. The step is integral after intersecting with the integers and $`j\lesssim h`$ by the occupied span. Write $`d=(v,j)`$. If $`d\lesssim h/A`$, set $`a=v/d,\ b=j/d`$. Then $`a\asymp N h/d,\ b\lesssim h/d`$. For every integer $`1\le s\le \max(1,a/(NA))`$ take the unique $`0\le k<b`$ and integer $`n`$ with $`ak-bn=s`$. At $`dt\bmod1=u=(k+\theta)/b`$ use $`|\theta+s/a|\le b/(A a)`$. Then $`|\theta|\lesssim1/(NA)`$ and $`|au-n|\le1/A`$. The normalized labels $`a+ib`$ all hit at width $`\lesssim1/A`$ with distinct centers $`(n+ik)/(a+ib)`$ by $`s\ne0`$. This property lifts back by $`d`$. These $`u`$-intervals are disjoint modulo one, since $`k\bmod b`$ and the two nearest-integer errors determine $`s`$. They have total measure $`\gtrsim 1/(NA^2)`$. This contradicts minimality via $`W'=A`$.
* Thus some fixed $`\eta>0`$, $`2\eta<\epsilon`$, makes every integral progression of length $`\le N^{1+\eta}`$ carrying $`\ge N^{1-\eta}`$ labels satisfy $`d>hN^{2\eta}/A`$ eventually, by diagonal selection. Greedily remove these groups in at most $`N^\eta`$ steps. Each supplies at most $`\lesssim 1+Y/(dW)`$ distinct centers per time: after division the vectors $`(v/d,n)`$ of the hits belong to a parallelogram of area $`\lesssim Y/(dW)`$. In rank two triangulate the convex hull with the origin adjoined, using these vertices and area at least $`1/2`$ per triangle, and in rank one there is only one center. The total removed is $`\lesssim N^\eta+T N^{-\eta}`$, negligible. The residual list contradicts the Raw Collapse conclusion, proving Step 3.

Step 5 [uses THM_MARKED_FLOW, Steps 1,3–4]. For any selection of $`\gtrsim\sigma A`$ integrated pairs let $`y=rt\bmod1`$ and let $`R(y)`$ count selected preimages $`(r,(y+j)/r)`$, $`0\le j<r`$. Then $`\int R\asymp_* M/N`$ and for any measurable $`Z`$

```math
\int_Z R \lesssim |Z|+|Z|^{1/3}(M/N)^{2/3}. \tag{2}
```

This is [Marked Flow](THM_MARKED_FLOW.md) (3) with $`D=1,\ \mu\asymp_*T`$, summing dyadic bands of $`r`$. In particular if all images lie in $`\lesssim K`$ cells of mesh $`1/(YM)`$, some $`\asymp_*K`$ cells each receive $`\gtrsim 1/(YM)`$ mass of $`R`$. Discard the lighter cells at a sufficiently small subpower cutoff, then use (2). Choose a spaced subset of this order, keeping one actual image per cell. Their rational assignment ratio at cost $`K`$ and resolution $`YM`$ is power small. Indeed coverage of $`\gtrsim K`$ images by arcs of cost $`\lesssim K`$ would cover their cells at double radii, contradicting Steps 3–4 after converting $`\int R`$ back to integrated pairs. If the ratio fails a fixed power bound on every subsequence then along a further subsequence exactly such a family exists, by its definition as covered count divided by $`K`$ plus cost.

Step 6 [uses THM_BRANCH_TRANSPORT Step 2]. For $`1\le J_0\lesssim M`$ and $`1\lesssim L\lesssim J_0`$ the set of points $`z`$ with $`\gtrsim L`$ integers $`b\asymp_*J_0`$ satisfying $`|F(b z)|\gtrsim1/L`$ meets

```math
\lesssim h J_0^2
```

cells of mesh $`1/(YJ_0)`$. Indeed only $`\lesssim h L^2`$ target cells at mesh $`1/Y`$ can support $`|F|\gtrsim1/L`$, by interval Sobolev and $`\int(|F|^2+|F'|^2/Y^2)\lesssim1/N`$. Take $`J`$ spaced input representatives. The counts $`m_{b,v}`$ of inputs mapping into cell $`v`$ under $`b`$ satisfy

```math
\sum_{b,v}\left(m_{b,v}-C_*J/Y\right)_+^2\lesssim J J_0
```

for some subpower $`C_*`$. This is the projection square with its constant term removed: majorize each input by a smooth bump of width $`\lesssim1/(YJ_0)`$ covering the full cell preimages, as in Branch Transport (1). The mean contributes $`\lesssim J/Y`$ per $`(b,v)`$ and the nonzero frequencies cost subpower multiplicity by divisors. The same bound holds with subpower enlargement of target distances. Hence

```math
JL\lesssim h L^2 J_0 J/Y+\sqrt{h J}\,L J_0.
```

The first term absorbs by $`M^2/N\le N^{-\epsilon}`$. This proves the assertion, also for cells with a qualifying point chosen arbitrarily by keeping a spaced fraction.

Step 7 [uses Steps 2,5,6]. If (1) fails, take thresholds tending to zero in exponent on a subsequence. Discretize the multiplier size and the amplitude, omitting each term $`<N^{-2}`$ and truncating $`|F|`$ at one at subpower cost. Thus for $`\gtrsim\sigma A`$ integrated pairs there are $`\gtrsim L`$ nonexceptional multipliers $`m\asymp_* M_0`$ with $`|F(my)|\gtrsim 1/L`$, for common scales $`1\le M_0\lesssim M`$, $`1\le L\lesssim M_0`$. Step 6 gives support of measure $`\lesssim M_0/N`$ and (2) forces $`M_0\asymp_*M`$. Apply Step 5 to obtain $`\asymp_* K`$ spaced images $`y`$ with the assignment bound.

Step 8 [uses Step 7]. Each selected $`m`$ now has some divisor $`d`$ with

```math
N^\delta\le d\le\sqrt m.
```

If the largest prime exceeds $`\sqrt m`$, use its complementary divisor. Otherwise use any prime in that interval, or multiply prime factors below $`N^\delta`$ until first crossing $`N^\delta`$ (then $`N^{2\delta}<\sqrt m`$). Choose one $`d`$ per selected multiplier. Keep common dyadic $`d\sim D`$ on $`\gtrsim\sigma A`$ integrated pairs and $`\gtrsim L`$ choices per pair **before** extracting the images in Step 7.

Step 9 [uses Step 6, Step 8]. For each cell at mesh $`D/(YM)`$ intersecting a used $`dy`$, count all $`b\asymp_* M/D`$ mapping its representative within a suitable subpower number of cells of the target set at scale $`1/Y`$ of Step 6. Here $`b=m/d`$ for the original edges and the target threshold is $`\gtrsim 1/L`$. Take a common dyadic count $`L_2`$ retaining $`\gtrsim\sigma A`$ integrated pairs each with $`\gtrsim L`$ retained $`m`$, by the same selection as Step 8. Put $`L_1=L/L_2`$, so $`L_1\lesssim D`$. With $`J`$ used intermediate cells and the same projection square,

```math
J L_2\lesssim h L^2(M/D)J/Y +\sqrt{hJ}\,L M/D.
```

The ratio of the first term to the left is $`\lesssim L L_1 M/(DN)\lesssim M^2/N`$. Consequently

```math
J\lesssim K (L_1/D)^2. \tag{3}
```

Step 10 [uses THM_TERMINAL_FLOW, Step 9]. If $`L_1\lesssim1`$, every retained pair supplies a multiplier $`rd\asymp_*AD`$ with $`rdt`$ in a common set of measure $`\lesssim J D/(YM)\lesssim M/(D N)`$. Each integer $`rd`$ costs subpower multiplicity per $`t`$. This gives $`\gtrsim\sigma A`$ integrated marks for Terminal Flow with dyadic scale $`P\asymp_*AD`$, $`A'=1`$, contradicting minimality since $`P/A`$ grows by a fixed power. This step needs only a common target set, regardless of the intermediate counts within its cells.

Step 11 [uses THM_DENSE_GRAPH_INPUT, Steps 5,7–10]. Otherwise $`L_1`$ grows by a fixed power on a subsequence. Apply Step 5 to the retained pairs. Each chosen $`y`$ has $`\gtrsim L_1`$ distinct $`d`$ mapping it to the cells of (3), since for one $`d`$ at most $`\lesssim L_2`$ multipliers $`m`$ are used. Set

```math
N'=YM D/K=N D/M,\qquad h'=K/D^2,\qquad P=D.
```

Both $`N',h'`$ grow by powers as $`D^2\lesssim M`$. We have $`P^3/N'\lesssim M^2/N`$ and the required resolution $`N'h'P=YM`$. Dense Completion gives $`L_1\lesssim1`$, a contradiction. One may cap $`L_1`$ at $`D`$ within subpowers. This proves (1).

Step 12 [uses Steps 1,2]. In particular choose $`B=V`$, $`c_w=1`$ and a sufficiently slowly growing subpower $`H\to\infty`$ so both the lower hit count and upper radius at Step 1 hold with losses $`H`$ (enlarge to dominate the given losses). For $`A/(2H^5)\le r\le A/H^5`$, every original hit contributes to $`\|vrt\|\le1/(MH^4)`$. The Fejér kernel of integral one and order $`\lfloor MH^2\rfloor`$ is nonnegative and $`\gg MH^2`$ on that interval. Thus its average over $`v\in V`$ with denominator $`N`$ at $`rt`$ is $`\gg H`$, with constant term at most one. By (1) with $`C=2H^5`$, outside an exceptional set of pairs of integrated count $`\le\sigma A N^{-c}`$, its nonconstant sum still has real part $`\gg H`$ after keeping **only** positive exceptional multipliers and their negatives. This conclusion works for every fixed sufficiently small $`\delta`$, or as a subpower restriction $`m=p a,\ p\asymp_*M,\ a\lesssim1`$ by diagonal selection allowing an $`o(1)`$ relative exception.
