# THM_SPECTRAL_RENEWAL

[THM_SPECTRAL_RENEWAL](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_SPECTRAL_RENEWAL]. Use $`N\to\infty`$, uniform subpower comparisons $`\lesssim,\gtrsim,\asymp_*`$ and limiting exponents $`[Q]=\lim\log_N Q`$ after subsequence selection. For fixed $`\epsilon>0`$ let

```math
h\ge1,\quad Y=Nh,\quad A\ge N^\epsilon,\quad M\ge1,\quad
W=AM,\quad W,M^2,hM\le N^{1-\epsilon},\quad T=N/M,\quad \sigma=M/(NA^2).
```

Take at most $`N`$ distinct integer labels $`V\subset[Y/2,Y]`$. On $`E`$ assume $`\gtrsim T`$ hits $`|vt-n|\lesssim1/W`$ remain after deleting **one most populated center**, allowing repetitions elsewhere. For arbitrary distinct positive integers $`B\subset[1,Y]`$, $`|B|\le N`$, subpower coefficients $`c_w`$ and fixed subpower allowance $`C\ge1`$ put

```math
F(t)=N^{-1}\sum_{w\in B} c_w e^{2\pi i wt},\qquad
S_Q(t)=\sum_{\substack{1\le m\le C Q\\ P^+(m)\le D}} |F(mt)|.
```

Here $`P^+`$ is largest prime factor, $`P^+(1)=1`$, and the cutoff $`D`$ is specified below.

Step 2 [uses Step 1]. If no centered integral progression of rank two and volume $`\lesssim N`$ carries $`\gtrsim N`$ labels of $`V`$ along a subsequence, there are constants $`\theta,c>0`$ such that at $`D=N^\theta`$

```math
\int_E S_W(t)\,dt\le \sigma A N^{-c}. \tag{1}
```

We do **not** assume any lower bound on $`|E|`$, any structural condition on $`B`$, or minimality. The implication also holds for the reflected $`F(-t)`$. We prove that failure implies a progression on a subsequence. In the proof allow $`C`$ to increase by subpowers.

Step 3 [uses THM_LIFT_TAIL, THM_LOW_HITS_INPUT]. If (1) fails, pass to a diagonal with $`D=N^{o(1)}`$ and integral $`\gtrsim\sigma A`$. Keep the lists, tests, $`D`$ and excess exponent $`[A]`$ fixed. Minimize $`[W]`$ over all subsequences with this lower bound, the indicated surviving counts on $`E`$ and possibly new scales $`A,W`$ and events $`E`$. Allow the power bounds in Step 1 with subpower losses. The minimum exists by diagonal selection, bounding the losses along each selected system by powers tending to zero. The raw tail gives $`|E|\lesssim\sigma`$. If $`[M]=0`$, then $`S_W\lesssim W\asymp_*A`$, so $`|E|\gtrsim\sigma`$ and Low Hits gives the forbidden progression (take smaller fixed slack). Thus $`[M]>0`$.

Step 4 [uses THM_SMOOTH_SPECTRUM Steps 3–5, THM_ROUGH_TRANSFER Step 6]. Use the stopping argument there without the minimality hypothesis. It uses only $`|E|\lesssim\sigma`$, the integral lower bound, $`W<N`$ and subpower $`D`$. We obtain a dyadic $`A\lesssim P\lesssim W`$ and measurable marked pairs $`(t,d)`$ with $`t\in E`$, $`d\in[P,2P)`$, $`P^+(d)\le D`$, their integrated count

```math
I\gtrsim\sigma A,\qquad S_{W/P}(dt)\gtrsim1. \tag{2}
```

The common target $`Z`$ for $`dt`$ has measure $`\lesssim W/(NP)`$ by Rough Transfer Step 6 applied to dyadic terms with multipliers $`\lesssim W/P\lesssim M`$ as in Smooth Spectrum Step 6. We first reduce (2) to many distinct centers.

Step 5 [uses THM_LIFT_TAIL, Step 4]. Partition centers surviving deletion by dyadic multiplicity $`b`$, keeping one band giving $`\gtrsim T`$ surviving hits on rows retaining (2). A reduced denominator $`q`$ in it satisfies

```math
c_q=\#\{v\in V:q\mid v\}\ge b,\qquad q\le Y/b,
  \qquad\|qt\|\lesssim1/(bW).
```

Indeed at least $`b`$ distinct multiples hit at this center, one at least $`bq`$. Use the same bounds for the deleted center of multiplicity $`\ge b`$. There are $`\lesssim N/b`$ such denominators by summing label divisor counts.

Step 6 [uses Steps 4–5]. If $`b\gtrsim T`$, two distinct centers as in Step 5 imply $`|E_b|\lesssim(N/(W b^2))^2\lesssim\sigma/T`$ for these times. To see this, the measure for two denominators $`q,q'`$ and distinct centers at common hit width $`\rho`$ is $`O(\rho^2)`$. A nonzero displacement $`q n'-q'n`$ is a multiple of $`(q,q')`$ of size $`O(\rho\max(q,q'))`$, with $`\le(q,q')`$ solutions per period for each displacement and length $`O(\rho/\max(q,q'))`$ each. Therefore $`I\lesssim P\sigma/T\lesssim\sigma A M^2/N`$, contradicting (2).

Step 7 [uses THM_MARKED_FLOW Steps 5–7]. Otherwise $`T/b`$ grows by a power. View the retained centers as $`\gtrsim T/b`$ hits at distinct centers on the denominator list in Step 5. At scale $`bW`$ and dilation size $`P`$, put $`\mu=NP/W`$. The projected mean parameter for this shorter list is $`\lesssim\mu/b^2`$. By (3) there at cutoff one, with the common target $`|Z|\lesssim1/\mu`$,

```math
P(T/b)^2 I\lesssim |Z|(\mu/b^2)^2+|Z|^{1/3}(\mu/b^2)^{4/3}
  \lesssim\mu b^{-8/3}.
```

That argument uses just the distinct count, polynomial sizes, and raw tail above the mean on each divided list (list size grows by a power whenever its surviving count can reach the threshold). The ratio $`P/(bW)\lesssim1`$ permits the subpower multiplicities as in Terminal Flow Step 3. Since $`\mu=P T^2\sigma A`$, comparison with (2) gives $`b\lesssim1`$. Hence on retained rows the **original** list has $`\gtrsim T`$ hits on distinct centers.

Step 8 [uses THM_TERMINAL_FLOW Steps 2–4, THM_DIVISOR_FLOW Steps 14–16]. We now establish a rule for **any** marks satisfying (2) on rows with these distinct centers. Set $`R=P/A`$. Use Terminal Flow with $`A'=1`$. Its smooth case applies: all $`d`$ are subpower-smooth and $`hW/P\lesssim hM`$ saves a power against $`N`$, as do $`W`$ and $`N/T`$. Retain the actual inverse construction of Divisor Flow Steps 14–16 used there. On a subset of $`Z`$ of measure $`\gtrsim\sigma A^2/R`$ each $`y`$ supplies integers $`e\asymp_*A,\ 0\le i<e`$ such that

```math
z=(y+i)/e\ \text{ has }\ \gtrsim TR\text{ distinct-center hits of }V
\ \text{ at width }\lesssim R/W,\qquad e\mid d
```

for some marked preimage $`(t,d)`$ of $`y`$. In particular $`P^+(e)\le D`$. All choices are measurable, using $`y\in[0,1)`$ and ordering allowed witnesses. We have $`TR\lesssim N`$, so $`W'=W/R\gtrsim A`$.

Step 9 [uses Steps 4,8, THM_LIFT_TAIL]. Select one such $`(e,i)`$ per $`y`$. For the resulting $`z`$ record all different $`e`$ supplied. For fixed $`e`$, $`z`$ determines $`y=ez\bmod1`$ and $`i`$, and the inverse image selection scales measure by $`1/e`$. Thus

```math
\int \#\{e\text{ recorded at }z\}\,dz\gtrsim \sigma A/R.
```

The image set $`E'`$ has measure $`\lesssim\sigma/R`$ by the raw tail at $`W'`$, and so also has measure $`\gtrsim\sigma/R`$ since the count is $`\lesssim A`$. For each recorded $`e`$, (2) gives $`\gtrsim1`$ from smooth terms $`|F(be z)|`$ with $`be\lesssim W'`$. All have $`P^+(be)\le D`$. The same product occurs at most subpower times by divisors. Hence

```math
\int_{E'} S_{W'}(z)\,dz\gtrsim \sigma A/R.
```

This is the identical hypothesis at $`W'`$ with the same spectral cutoff. Cap $`A`$ at $`W'`$ if needed at subpower cost. Distinct centers allow one deletion. By minimality in Step 3, $`R\lesssim1`$.

Step 10 [uses THM_ROUGH_TRANSFER Steps 3–8, THM_RAW_COLLAPSE, Steps 4,7–9]. We therefore have $`P\asymp_* A`$. Apply Rough Transfer Steps 3–7 with the marked pairs at (2). Its assignment argument uses the raw bound, $`W<N`$ by a power and Raw Collapse Step 1, with no need of $`hW\le N^{1-\epsilon}`$. In its Step 4 stop at the translated progression, already a centered rank-two progression of the required volume by adding the translate as a generator with coefficient in $`[-1,1]`$. In its Step 6 the projection absorption uses just $`M^2/N`$ power small. We may thus retain $`\gtrsim\sigma A`$ integrated pairs with

```math
y=dt,\qquad |F(my)|\gtrsim1/L
```

for $`\gtrsim L`$ distinct $`m\asymp_*M`$ with $`P^+(m)\le D`$ per pair and a common $`1\lesssim L\lesssim M`$. The occupied cells at mesh $`1/(YM)`$ number $`\lesssim K=h M^2`$. Any further selection of integrated order $`\gtrsim\sigma A`$ gives $`\asymp_*K`$ spaced images with power-small rational assignment ratio at this mesh. Indeed (2) of Rough Transfer rules out concentration on a power-smaller union of cells and its Steps 3–4 exclude the assignments.

Step 11 [uses THM_ROUGH_TRANSFER Steps 8–9, Step 10]. Pick $`0<\delta<[M]/10`$. By multiplying factors to first cross $`N^\delta`$ give each retained $`m`$ a divisor $`a`$ between $`N^\delta`$ and $`\sqrt m`$. Select a common dyadic scale $`a\asymp Q`$. At each retained pair and $`a`$ count the **actual** retained $`m`$ given that divisor, selecting a common dyadic count $`L_2`$. Both selections keep $`\gtrsim\sigma A`$ integrated pairs each with $`\gtrsim L`$ retained $`m`$ by dyadic pigeonholing. Put $`L_1=L/L_2`$, so $`1\lesssim L_1\lesssim Q`$ and each pair uses $`\gtrsim L_1`$ distinct $`a`$. The $`J`$ cells of mesh $`Q/(YM)`$ meeting these $`ay`$ satisfy

```math
J\lesssim K(L_1/Q)^2.
```

In fact each cell still has at least $`\gtrsim L_2`$ possible continuations $`m/a`$ as in the projection estimate of Rough Transfer Step 9, since one actual incidence in a cell furnishes that many continuations. This estimate needs only a lower bound on the possible count.

Step 12 [uses THM_DENSE_GRAPH_INPUT, Steps 10–11]. On the spaced images $`y`$ the graph by the labels $`a`$ has parameters $`N'=NQ/M,\ h'=h M^2/Q^2`$ with $`Q^3/N'\lesssim M^2/N`$, polynomial sizes and $`h'`$ growing by a power. Each image reaches the $`J`$ cells by $`\gtrsim L_1`$ labels. The assignment estimate of Step 10 therefore gives $`L_1\lesssim1`$.

Step 13 [uses Steps 8–12]. Each retained pair supplies some $`a`$ with $`\gtrsim L`$ actual continuations $`m/a`$, each smooth and each giving $`\gtrsim1/L`$ at $`ay`$. Thus $`d'=da`$ is a smooth marked multiplier with $`S_{W/P'}(d't)\gtrsim1`$ at dyadic size $`P'\asymp_*A Q`$, allowing subpower enlargement as before. A product $`d'`$ costs subpowers by divisors. Select one common dyadic band with integrated count $`\gtrsim\sigma A`$. These are precisely the marks of Step 8 on rows with distinct centers. Step 9 now forces $`P'/A\lesssim1`$, contradicting $`Q\gtrsim N^\delta`$. This proves (1).

Step 14 [uses Steps 1–2,13]. In particular let $`U_1,U_2`$ be any two measurable functions of polynomial size $`\lesssim W`$ such that on levels $`|U_i|\ge A\ge N^\epsilon`$ the corresponding hit hypothesis of Step 1 holds with a list $`V_i`$ having the same exclusions. If $`W^2,hW,W`$ are below $`N`$ by fixed powers and $`W\ge N^\epsilon`$, then for some $`\theta,c>0`$

```math
\int_{\max |U_i|\ge N^\epsilon} |U_1 U_2| S_W
  \le (W/N)N^{-c}.
```

Use dyadic levels of the larger function, capping the level at $`W`$ within subpowers, and (1) on its list, since $`\sigma A^3=W/N`$. A common choice of constants follows by the same subsequence contradiction including the choice of larger role and dyadic level. No comparison input is required at the smaller role on that band.
