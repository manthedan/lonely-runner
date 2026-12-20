# BARRIER_JITTER_REPAIR

[BARRIER_JITTER_REPAIR](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_JITTER_REPAIR].** Take a stationary sequence of uniform jitters $`U_i\in[0,1)`$, $`i\in\mathbb Z`$, with $`U_i,U_j`$ independent at each separation $`|i-j|\ge2`$. Shift the points $`i+U_i`$ by one independent uniform phase modulo one to get $`X`$. Assume gaps $`\le15/8`$ almost surely and ordered factorial density $`\le1`$. This includes THM_ADJACENT_JITTER before its final compression. No bin structure or adjacent joint density is required.

If an independent stationary point process $`Y`$ of intensity $`\eta`$ gives $`X+Y`$ constant ordered factorial density $`(1+\eta)^2`$, then

```math
\eta>1/1500.
```

The same strict bound holds for the lower limit of intensities in any sequence of such inputs with the difference of the factorial measure and $`(1+\eta)^2\,dx\,dy`$ tending vaguely to zero. In particular the vanishing-intensity Poisson-cluster repair of BARRIER_G2_EQ_1 cannot work for these smaller-gap jitters, even with arbitrary independent additions. This does not exclude exact-density constructions of other kinds.

**Step 2 [1].** Summing the common-phase integrals over all integer translates gives stationarity and intensity one. For separation $`t>0`$, the ordered factorial density is

```math
g(t)=f(t)+\min(1,(t-1)_+).
```

Here $`f`$ is the density of $`1+U_1-U_0`$, supported on $`[0,15/8]`$. Indeed the contribution of index distance $`j`$ is the law of $`j+U_j-U_0`$, since integrating the first position over the shifted cells tiles the real line. Hence the $`j=1`$ law has a density by domination. The sum for $`j\ge2`$ is the indicated sum of translates of $`(1-|t|)_+`$ by independence.

**Step 3 [2].** Extend $`h=1-g`$ evenly. It is between zero and one, vanishes outside $`[-2,2]`$, and equals $`2-t`$ on $`(15/8,2)`$. Since $`f`$ has mass and mean one, integration gives

```math
\int_{\mathbb R}h=1,\qquad \int_{0}^\infty t h(t)\,dt=1/6.
```

Put $`u_j=64\int_{\mathbb R}(1-|8t-j|)_+ h(t)\,dt`$ for integer $`j`$. The hat functions sum to one and reproduce linear functions on each mesh interval. Thus

```math
u_0+2\sum_{j=1}^{16}u_j=64,\qquad
\sum_{j=1}^{16}j u_j=256/3.
```

All coefficients are nonnegative, $`u_0\le8`$, $`u_{15}\ge1/3`$, $`u_{16}=1/6`$, and $`u_j=0`$ if $`|j|>16`$. For the two end values integrate just over $`15/8<t<2`$ with variable $`8t-15`$.

**Step 4 [1–3].** At exact equality the ordered factorial measure of $`Y`$ equals $`(\eta^2+h(y-x))\,dx\,dy`$ by subtracting the two independent cross terms and the measure of $`X`$. Thus $`512`$ times the covariance of its counts in $`[0,1/8)`$ and $`[j/8,(j+1)/8)`$ is $`u_j+64\eta 1_{\{j=0\}}`$. The triangular factor is the length of the intersection of the two cells after translation, times eight.

For the limit assertion pass to a subsequence with $`\eta`$ tending to its finite lower limit (otherwise done) and $`h`$ weak-star converging on $`[-2,2]`$. Step 3 persists in the limit. Independence gives the same limiting measure of $`Y`$ pairs. Rectangles of bounded cells have null boundary for that limit, so Step 4's covariance formula holds in the limit as well.

**Step 5 [4].** Each finite covariance matrix, also in the limit, is positive semidefinite. Test consecutive cells indexed $`0,\ldots,m-1`$ with $`e^{i\theta j}`$ and divide by $`m`$. Let $`m\to\infty`$. Each fixed lag has relative frequency tending to one and only finitely many lags contribute. With $`T_j(\cos\theta)=\cos(j\theta)`$,

```math
P(x)=u_0+64\eta+2\sum_{j=1}^{16}u_j T_j(x)\ge0
  \qquad (-1\le x\le1).
```

**Step 6 [exact oracle].** Use

```math
a=153,\quad b=(46,73,84,71,78,102),\quad
x=(-1,-9/10,-2/3,-27/100,2/25,29/50).
```

For $`1\le j\le16`$ put $`c_j=64j-2a-2\sum_i b_i T_j(x_i)`$, and $`B=\sum_i b_i`$. The oracle verifies $`c_j\ge0`$ by the recurrence $`T_0=1,\ T_1=x,\ T_{j+1}=2xT_j-T_{j-1}`$ and checks

```math
64a-8(a+B)+c_{15}/3+c_{16}/6-64\cdot256/3>64B/1500.
```

**Step 7 [3,5,6].** Expanding gives

```math
64\cdot256/3
  =64a-(a+B)u_0-64\eta B+\sum_i b_iP(x_i)+\sum_{j=1}^{16} c_j u_j.
```

Bounding the positive terms below and using $`u_0\le8`$ proves the strict intensity cost, including in the limit.
