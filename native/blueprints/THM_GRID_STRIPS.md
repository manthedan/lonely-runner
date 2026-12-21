# THM_GRID_STRIPS

[THM_GRID_STRIPS](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_GRID_STRIP]. Along $`N\to\infty`$ let $`q\ge1`$ be any integer, $`b\mid q`$, $`h,U,M\ge1`$, $`h/M\ge N^\epsilon`$ for fixed $`\epsilon>0`$, all scales polynomial. Write $`\lesssim`$ for upper bounds up to $`N^{o(1)}`$, uniformly over the parameters. Put $`Y=Nh`$, $`X=Yh`$. Take at most $`N`$ distinct integers $`v\in[Y/2,Y]`$ with $`(v,q)=b`$. For a fixed $`D=N^{o(1)}\ge1`$ let

```math
S_b=\sum_{a\bmod q}\int_{-U}^{U}
{\mathbf{1}}\{\#\{v:\|v(a/q+u/X)\|\le D/h\}\ge N/(MD)\}\,du.
```

Here $`\|t\|`$ is distance from an integer. For every fixed integer $`k\ge1`$,

```math
S_b\lesssim M^2(h+qU/N)^{1-1/k}(b+qU/h^k)^{1/k}. \tag{1}
```

Step 2 [uses Step 1 data]. Put $`s=\lfloor h/(2D)\rfloor`$. Each hit contributes at least $`4/\pi^2`$ to the sum over $`v`$ of $`s^{-2}|\sum_{j=1}^s e(jvt)|^2`$ at $`t=a/q+u/X`$, $`e(t)=\exp(2\pi i t)`$. Subtract the constant at cost $`\le N/s=o(N/(MD))`$. The two halves are conjugate, with positive frequencies $`mv`$, $`0<m<s`$, coefficients $`\le1/s`$ per pair. Split these into $`N^{o(1)}`$ groups by $`L/2<m\le L`$ with dyadic endpoints descending from $`h`$, and by $`d=(m,q/b)`$.

Step 3 [uses Step 2]. Bound the squared sum by the number of groups times the sum of squares. Majorize the $`u`$ interval by $`O(1)(\sin(\pi u/(2U))/(\pi u/(2U)))^2`$ with transform supported on $`[-1/(2U),1/(2U)]`$ of size $`O(U)`$. Orthogonality in $`a`$ gives

```math
S_b\lesssim \frac{M^2qU}{N^2h^2}
\max_{L,d}\#\{(m,v),(n,w): m v\equiv n w\bmod q,\ |m v-n w|\le X/U\}. \tag{2}
```

Both pairs in each count belong to the same group.

Step 4 [uses Step 3]. Put $`r=q/(bd)`$ and $`W=\max(1,UL/h)`$. Map $`v/b`$ and $`m/d`$ to $`(x\bmod r,\lfloor W\log_2 x\rfloor)`$ for $`x`$ the corresponding integer. The values are in $`(\mathbb Z/r)^\times\times\mathbb Z`$, allowing $`r=1`$. Write $`B,I`$ for the counting functions respectively. The two products in (2) agree in the finite coordinate and their summed real indices differ by $`O(1)`$ since $`mv,nw\in[LY/4,LY]`$. Cauchy on each translated sum bounds the count by $`O(1)\|B*I\|_2^2`$ in counting measure.

Step 5 [uses Step 4]. By Plancherel, Hölder with exponents $`k/(k-1),k`$ on the dual with probability Haar, and $`|\widehat B|\le N`$,

```math
\|B*I\|_2^{2k}\le N^2\|B\|_2^{2k-2}\|I^{*k}\|_2^2,\quad
\|B\|_2^2\ll N(1+Y/(brW)),\quad
\|I^{*k}\|_2^2\lesssim (L/d)^k(1+(L/d)^k/(rW)).
```

Use the supremum directly when $`k=1`$. For the latter bounds a fixed cell restricts inputs or products to one residue and an interval of length $`O_k(Y/(bW))`$ or $`O_k((L/d)^k/W)`$, respectively. Product multiplicities are subpower by the divisor bound.

Step 6 [uses Steps 3–5]. Substitution gives

```math
S_b\lesssim M^2\frac{UL}{hW}
  \left(h+\frac{q W}{dN}\right)^{1-1/k}
  \left(\frac{q W}{d h^k}+b\left(\frac L{dh}\right)^k\right)^{1/k}.
```

Now $`UL\le hW`$, $`W\le U`$, $`d\ge1`$ and $`L\le h`$ give (1).

## Saturation on strips

Step 7 [uses OBJ_GRID_STRIP]. Suppose $`A=h/M\ge N^\epsilon`$, $`h\le\sqrt N`$. Let $`V\subset[Y/2,Y]`$ be any set of at most $`N`$ positive integers. Suppose on a set of times modulo one of measure $`\gtrsim \sigma=M^3/X`$ there remain $`\gtrsim N/M`$ hits of $`V`$ at width $`\lesssim 1/h`$ after deleting all hits of one most populated center $`n/v`$. Suppose this set is covered by $`N^{o(1)}`$ strips

```math
\bigcup_{a\bmod q}\{t:\|t-a/q\|\le U/X\},
  \qquad q,U\ge1,\quad \Delta=qU\lesssim \min(M^{7/2},X/M).
```

Then $`V`$ has the progression in [Inverse Hits (2)](../../archive/legacy/inverse-hits/README.md#1-the-characterization), including injectivity after enlarging both lengths by some $`R_0\asymp_*A`$. Thus the single-grid masks causing the cubic obstruction, even with composite moduli and continuous shifts in these strips, require genuine label structure.

Step 8 [uses Step 7, THM_GRID_INPUT]. Keep one strip with the same lower order of measure. By [pruning](../../archive/legacy/inverse-hits/lifts.md#1-few-hits-at-each-remaining-center) keep $`\gtrsim N/M`$ distinct centers on measure $`\gtrsim\sigma`$. Fix $`b=(v,q)`$ by pigeonholing first among surviving hits and then among times. There are subpower many choices. The selected $`V_b`$ retains the same bounds even after deleting one more center, and $`S_b\gtrsim X\sigma=M^3`$ by the change of variables.

Step 9 [uses Step 8, THM_GRID_INPUT]. If $`\mu=\lim\log_N M\le1/3`$, apply Inverse Hits directly with multiplier length $`h`$, amplitude $`A`$ and height parameter $`h`$. All limiting exponents can be taken on subsequences, since failure up to subpowers gives a fixed power failure on some subsequence. Otherwise $`\mu>1/3`$. Write $`a=\lim\log_N A`$ and $`R=\max(1,\Delta/Y)\lesssim A`$.

Step 10 [uses Steps 6,8,9]. By (1) with $`k=3`$,

```math
M^3\lesssim h^2 R^2(b+\Delta/h^3),\qquad
  \frac{\Delta R^2}{hM^3}\lesssim\frac A{\sqrt M}\le N^{1/2-3\mu/2+o(1)}.
```

Thus $`h/(b A)\lesssim A^2R^2`$. For $`a\le1/14`$ the right side is $`\lesssim N^{2/7}`$. Otherwise $`R\lesssim\max(1,M^{5/2}/(NA))\le\max(1,N^{1/4}/A^{7/2})\lesssim1`$, so $`A^2 R^2\lesssim N^{1/3}`$.

Step 11 [uses Steps 8,10, THM_GRID_INPUT]. The raw tail on $`V_b`$ gives $`\sigma\lesssim(|V_b|/h)^2(M/N)^3`$, hence $`|V_b|\gtrsim N`$. Replace $`v,t`$ by $`v/b,bt`$ and $`N,h`$ as height parameters by $`N'=\min(N,\lfloor Y/b\rfloor)`$, $`h'=Y/(bN')`$. Then $`|V_b|\le N'\asymp_* N`$, $`1\le h'\lesssim\sqrt N`$ and $`h'/A\lesssim N^{1/3}`$. The good-time set for the new list has at least the old measure by Haar invariance. In real lifts the centers are multiplied by $`b`$ and all errors are unchanged. Inverse Hits applies with the same multiplier length $`h`$, amplitude $`A`$ and height parameter $`h'`$, since $`1/3<6/17`$. Multiply both progression steps by $`b`$ to finish.
