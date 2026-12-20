# BARRIER_SOLENOID_FLOW

[BARRIER_SOLENOID_FLOW](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_SOLENOID_STRICT, OBJ_SOLENOID_FLOW].** Work with a single bounded open interval list $`E\subset(0,C)`$ shared by all residue classes, containing an initial interval. Along vertical shearing of a determinant-one real frame, each positive primitive column $`(X,Y)`$ gives at most one effective hit interval. Its center is $`-Y/X`$ and its half length is $`1/x`$ where $`x=aX`$ for the least integer $`a>0`$ with $`aX\in E`$. Discard the column if none exists. Thus $`x\in E_a=\{x\in E: m x/a\notin E,\ 1\le m<a\}`$.
2. **Step 2 [uses 1].** The following inequalities are necessary for strict coverage. They fail as a test for proving the $`3/4`$ lower bound, even if one takes them **all together**. There are windows of mass strictly below $`3/4`$ satisfying every one of them. The inequalities use arbitrary nonnegative measurable prices $`P_a(x)`$ on the separate primitive types. Write $`\zeta=\zeta(2)`$ and $`[u]_+=\max(0,u)`$. Require

```math
\begin{split}
1\ \le\ U(P)
  ={}&\frac2\zeta\sum_a\int_{E_a} \frac{xP_a(x)}{a^2}\,dx\\
&+\frac1\zeta\sum_{a,b,h\ge1}\frac{\varphi(h)}{a b h}
\iint_{\substack{x\in E_a,\ z\in E_b\\|x-z|<a b h<x+z}}
  \left[\frac{a b h}{x z}-P_a(x)-P_b(z)\right]_+\,dx\,dz.
\end{split}\tag{1}
```

These are flow bounds: each selected vertex in a covering chain supplies at most one incoming and one outgoing edge, and every edge uses an available pair. Allowing separate incoming and outgoing prices also depending arbitrarily on both original profinite entries at the primitive column does not avoid this barrier, as detailed in Step 5.
3. **Step 3 [uses 1, LEM_ADELIC_ROW].** For a Haar frame the vertex intensity per unit of shear time and $`dx`$ at type $`a`$ is $`x/(\zeta a^2)`$, since a primitive column has intensity $`dX\,dY/\zeta`$ by [Row](LEM_ADELIC_ROW.md) Step 1. An ordered pair with center gap positive and determinant $`-h`$ at primitive level has intensity $`\varphi(h)\,dx\,dz/(\zeta a b h)`$ per unit of first center time and gap fixed at $`abh/(xz)`$. Indeed complete the first primitive column to a basis, with the ratio of horizontal entries (second over first) uniform modulo one. The second primitive direction of the pair uses coefficients $`(m,-h)`$ with $`(m,h)=1`$. Integrating the ratio and summing over $`m`$ gives Lebesgue density $`\varphi(h)/(hX)`$ in its positive horizontal coordinate $`z/b`$.
4. **Step 4 [uses 2,3].** Under strict coverage cover $`[-T,T]`$ by a minimal finite subfamily, for a Haar frame without vertical columns. Centers are strictly ordered, consecutive intervals overlap and neither contains the other, giving the range of gaps in (1). Count the sum of consecutive gaps between centers inside $`[-T,T]`$. Its shortfall from $`2T`$ has expectation $`o(T)`$. Indeed at each boundary allow the truncated lengths (at most $`2T`$) of all intervals containing it, plus the largest half length of an interval centered inside. This suffices since at most one member with exterior center can be needed at either boundary, and it must overlap the next one. Step 3 gives expected truncated sum $`O_C(1+\log(2+T))`$ by integrating $`\min(2T,2/x)`$ against bounded density on $`(0,C)`$. The maximum has tail bounded by $`\min(1,O(T/u^2))`$ at $`u>0`$, hence mean $`O(\sqrt T)`$. Charge each counted gap to its two vertex prices and the positive excess. Bound by all vertices and pairs starting inside (even if unused), take expectations and divide by $`2T`$. Step 3 gives (1) on taking the limit.
5. **Step 5 [uses 3,4].** For two separate prices replace $`2P_a`$ by their sum and the edge prices by the outgoing price at the first column and incoming at the second. For dependence on profinite entries, average the respective terms over an independent Haar profinite frame, using the prescribed primitive columns in the pair. Each of the two marginals in any pair is the same Haar primitive pair as in the vertex term by integral transitivity. Jensen gives a bound at least as large as using the prices averaged over the marks, with no independence of the two marks needed. Then by pair symmetry and convexity replace both prices by their common average for a further lower bound. Infinite vertex term needs no argument.
6. **Step 6 [uses 2].** Let $`K`$ be a large even integer, $`\mu=3/4-2/K`$ and

```math
E=(0,1/K)\cup(K/2,K/2+\mu).
```

The high interval is in $`E_a`$ for every $`a\le K/2`$: smaller positive multiples of $`x/a`$ are at least one and at most $`x-x/a<K/2`$. Restrict both terms in (1) to this interval and these types. Retain all $`a b h\le K`$, since $`|x-z|<1`$ and $`x+z>K`$. Put $`w=(K/2+\mu)^2`$, and let $`p_a`$ be the interval average of $`wP_a/K`$. Using $`x\ge K/2,\ xz\le w`$ then Jensen,

```math
U(P)\ \ge\ \frac{K^2}{w\zeta}\Phi_K(p),
  \quad
\Phi_K(p)=\mu\sum_{a\le K/2}\frac{p_a}{a^2}
  +\frac{\mu^2}K\sum_{\substack{a,b\le K/2\\abh\le K}}
  \frac{\varphi(h)}{a b h}\left[\frac{a b h}K-p_a-p_b\right]_+ .\tag{2}
```

Truncating $`p_a`$ at one cannot increase this functional.
7. **Step 7 [uses 6].** Uniformly over $`p`$ one has

```math
\Phi_K(p)\ge\Phi_K(p^0)-O(1/K),\qquad p^0_a=1/6.\tag{3}
```

Take $`0\le p_a\le1`$. The subgradient at $`p^0`$ using zero derivative at the kink satisfies

```math
g_a=\frac{\mu}{a^2}-
  \frac{2\mu^2}{aK}\sum_{K/(3a)<r\le K/a}
\sum_{\substack{b\mid r\\b\le K/2}}\frac{\varphi(r/b)}r
  =O(1/(aK)).
```

Indeed the inner sum without cutoff is one. The discarded terms have $`a=1,b=r>K/2`$ and sum to $`O(1)`$. Use $`\mu-4\mu^2/3=O(1/K)`$.
8. **Step 8 [uses 7].** Bound the convex remainder above this tangent from below using just the ordered terms with $`b=1`$. Put $`\Delta_a=p_a-p^0_a`$, $`u_a=\Delta_a+\Delta_1`$, $`R=K/a`$. When $`R|u_a|\ge8`$, take the integers with $`h/R`$ strictly between $`1/3`$ and $`1/3+u_a/4`$. This gives $`\gg R|u_a|`$ integers in $`[1,R]`$ even for the largest allowed $`u_a`$. On each the hinge remainder is at least $`3|u_a|/4`$. Also $`\varphi(h)/h\gg1/\log(2R)`$ by $`h/\varphi(h)\le\zeta\sum_{d\mid h}1/d`$. The resulting total lower bound for the remainder is

```math
c\sum_{a\le K/2}\frac{u_a^2}{a^2\log(2K/a)}-O(1/K)
```

for some absolute $`c>0`$, since omitted small $`u_a`$ cost $`O(K^{-2})`$ each. The subgradient contribution is bounded in absolute value by

```math
\frac{C_0}{K}\left(\sum_a |u_a|/a+\log K\,|u_1|\right).
```

Completing squares proves (3) since $`\sum_a\log(2K/a)+\log^3 K=O(K)`$.
9. **Step 9 [uses 6–8].** Define $`\sigma_{-1}(r)=\sum_{d\mid r}1/d`$. Dropping the $`a,b\le K/2`$ cuts in the second term at $`p^0`$ costs $`O(1/K)`$ since again only terms with two factors one are lost. Summing first over $`bh`$ as in Step 7 gives

```math
\Phi_K(p^0)=\frac{\mu\zeta}6+
  \frac{\mu^2}{K^2}\sum_{K/3<r\le K}
\sigma_{-1}(r)(r-K/3)+O(1/K).
```

Write $`\psi(x)=1/2-\{x\}`$. For each $`d\le K`$, put $`X=K/d`$. The sum of $`\ell-X/3`$ over $`X/3<\ell\le X`$ equals $`2X^2/9+(2X/3)\psi(X)+O(1)`$ by summing the consecutive integers. Thus

```math
\Phi_K(p^0)=\frac\zeta4+
  \frac{2\mu^2}{3K}\Psi(K)+O(1/K),\qquad
\Psi(K)=\sum_{d\le K}\psi(K/d)/d .\tag{4}
```

Here the leading constant is $`(3/4)/6+2(3/4)^2/9=1/4`$.
10. **Step 10 [uses 9].** $`\Psi(K)`$ is unbounded above on even arguments. Fix an even $`L`$ and average over multiples $`K`$ of $`L`$ in $`[H,2H]`$ as $`H\to\infty`$. For $`d\le\sqrt H`$ the average of $`\psi(K/d)`$ equals $`(L,d)/(2d)+O_L(d/H)`$ by period summation. Their weighted sum has lower limit at least $`\frac12\sum_{d\mid L}1/d`$. The remaining part is bounded absolutely **as a sum** by a constant independent of $`L,H`$: compare it with

```math
\int_{\sqrt H}^{K} \psi(K/u)\,du/u
  =\int_1^{K/\sqrt H} \psi(t)\,dt/t = O(1)
```

by the bounded primitive. On each part with $`\lfloor K/u\rfloor=j`$, supremum and total variation of the integrand in $`u`$ are $`O(j/K)`$, summing to $`O(1)`$. Take $`L`$ through factorials.
11. **Step 11 [uses 3–10].** Choose $`K`$ along even arguments with $`\Psi(K)\to\infty`$. Then (2)–(4) imply $`\inf_P U(P)>1`$ for all sufficiently late choices, since $`K^2/w=4+O(1/K)`$. This proves the claimed barrier. The examples satisfy only this family of bounds, with no strict coverage asserted. In particular the argument does not test the individual contact conditions in [Purification](THM_SOLENOID_PURIFICATION.md).
