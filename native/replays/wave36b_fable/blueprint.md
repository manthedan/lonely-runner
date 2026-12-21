# Wave 36B — marginal left saturation and the parity survivor

AI-assisted proof for independent review. **Verdict.** Path A holds for the Wave 34B survivor
at the level of its odd strip marginals, with an explicit neighbourhood, at every height
$`2<C\le 9/4`$. `OPEN_W34B_HIGH_CELLS` stays open: the method provably stops in $`t\in[3/10,1/3)`$.

Step 1 [uses THM_UNIT_PRESSURE]. Fix $`2<C<3`$, $`V_n\subset[1,Cn]`$, $`|V_n|\le n+o(n)`$,
$`p_n(V_n)\to0`$, with Case 1 weak limit $`f(z,s)\in[0,1]`$ on $`(0,C)\times\widehat{\mathbb Z}`$
(Lebesgue times Haar probability $`m`$). Put

```math
a=(3-C)/3,\qquad M=\int_0^C\!\!\int f\,dm\,dz\le 1,\qquad \rho(r)=\prod_{p\mid r}(1-1/p),
  \qquad Q(r)=\rho(r)^{-1}\int_{(r,s)=1}\int_0^C f(z,s)\,dz\,dm(s).
```

`THM_UNIT_PRESSURE` Step 6, equation (5), verbatim: for almost every $`(y,r)`$ with
$`2-a<y<2`$, $`r`$ odd and $`f(y,r)<1`$,

```math
Q(r)-1\ \ge\ \tfrac18\int_{2y-2}^{2}\mathbb E[f(z,s)\mid (s,r)=1,\ s\equiv r\bmod 4]\,dz. \tag{1}
```

Step 2 [mass split]. Fix such $`(y,r)`$ and let $`j\in\{1,3\}`$ be the class of $`r`$ modulo 4.
For odd $`r`$ the event $`(s,r)=1`$ depends only on odd places of $`s`$, so it is independent of
$`s\bmod 4`$ and has probability $`\rho(r)`$. Write

```math
f_j(z)=\mathbb E[f(z,s)\mid s\equiv j\bmod 4],\qquad \mu_j(y)=\int_{2y-2}^{2}f_j(z)\,dz,
```

```math
I=\int_{2y-2}^{2}\mathbb E[f\,1_{(s,r)=1}1_{s\equiv j}]\,dz,\qquad
b=\int_{2y-2}^{2}\mathbb E[f\,1_{(s,r)\ne1}1_{s\equiv j}]\,dz,\qquad I+b=\mu_j(y)/4.
```

Multiply (1) by $`\rho(r)>0`$. The right side becomes $`I/2`$, because the conditioning event
has probability $`\rho(r)/4`$. Since $`0<2y-2`$ and $`2<C`$, the window lies in $`(0,C)`$, so the
mass that is not coprime to $`r`$ is at least $`b`$ and $`\rho(r)Q(r)\le M-b`$. Therefore

```math
M-b-\rho(r)\ \ge\ \tfrac12\big(\mu_j(y)/4-b\big)
  \quad\Longrightarrow\quad \mu_j(y)+4b\ \le\ 8\,(M-\rho(r))\ \le\ 8\,(1-\rho(r)). \tag{2}
```

Step 3 [closed inequality; defines OBJ_W36B_UNIT_LAW]. By (2), for almost every
$`y\in(2-a,2)`$ and almost every odd $`r\equiv j\bmod 4`$ with $`8(1-\rho(r))<\mu_j(y)`$ one has
$`f(y,r)=1`$. Let

```math
G(\tau)=m\{\,r:\ 1-\rho(r)<\tau\ \mid\ r\ \text{odd}\,\},
```

which is the same in both odd classes modulo 4, nondecreasing and left-continuous. Then

```math
f_j(y)\ \ge\ G\big(\mu_j(y)/8\big)\qquad\text{for almost every } y\in(2-a,2),\ j\in\{1,3\}. \tag{3}
```

This is `THM_W36B_MARGINAL_SATURATION`: mod-4 marginals only, no frame, no right saturation,
no mass above 2, no unspecified constant.

Step 4 [oracle-first sanity]. For the exact covers $`[1,n]`$ and $`2[1,n]`$ (`oracle.exact_p_N`
gives miss $`0`$ at $`n=12`$) the odd strip mass is zero and (3) reads $`0\ge G(0)=0`$. For
`EX_W34B_PARITY` itself $`f<1`$ at every odd mark, so (2) fails wherever $`8(1-\rho(r))<\mu_j(y)`$.
`verify.py algebra` replays (2) on 9828 rational cases and the split identities modulo 420.

Step 5 [exact bounds for $`G`$]. The events $`p\mid r`$, $`p`$ odd, are independent with probability $`1/p`$.

* Lower bound. $`\prod(1-x_i)\ge1-\sum x_i`$, so $`\sum_{p\mid r}1/p<\tau`$ suffices. Up to a
  cutoff $`P_2`$ use weights $`\lceil K/p\rceil`$ and a dynamic program with floors at scale
  $`10^{40}`$; beyond it Markov with $`\sum_{p>P_2}p^{-2}`$ (integer ceilings to $`10^6`$, plus $`1/999983`$).
* Upper bound. $`\prod(1-x_i)\le e^{-\sum x_i}`$ and $`-\log(1-\tau)\le\tau/(1-\tau)`$, so
  $`\sum_{p\mid r,\ p\le P_2}1/p<\tau/(1-\tau)`$ is necessary. Use $`\lfloor K/p\rfloor`$ and ceilings.
* Small $`\tau`$. For odd $`P\ge1/\tau`$ no odd prime up to $`P`$ divides $`r`$ with probability at
  least $`\prod_{k\le (P-1)/2}\tfrac{2k}{2k+1}\ge P^{-1/2}`$, by $`(2k)^2\ge(2k-1)(2k+1)`$, and the
  tail fails with probability at most $`1/(2P\tau)\le1/2`$. Hence $`G(\tau)\ge 1/(2\sqrt P)`$.

Certified by `verify.py` (exact `int`/`Fraction`):

```math
G(\tfrac1{65})>\tfrac{51}{200},\quad G(\tfrac3{200})>\tfrac{63}{250},\quad
G(\tfrac{11}{800})>\tfrac6{25},\quad G(\tfrac9{800})>\tfrac{11}{50},\quad
G(\tfrac3{400})>\tfrac9{50},\quad G(\tfrac1{1040})>\tfrac3{25},
```

together with

```math
\tfrac{2555}{10000}<G(\tfrac1{64})<\tfrac{2564}{10000},\qquad
G(\tfrac1{40})<\tfrac3{10},\qquad G(\tfrac{27}{1600})<\tfrac{27}{100}.
```

Step 6 [uses THM_W36B_MARGINAL_SATURATION; proves THM_W36B_STRIP_KILL]. Let $`2<C\le9/4`$,
so $`a\ge1/4`$, and let $`0<t_1\le t_2`$ with $`G(t_1/16)>t_2`$. Suppose $`f_j\ge t_1`$ almost
everywhere on $`(2-2a,2)`$. For $`y\in(2-a,2)`$ the window $`(2y-2,2)`$ lies in that strip, so
$`\mu_j(y)\ge t_1(4-2y)`$ and by (3)

```math
f_j(y)\ \ge\ G\big(t_1(2-y)/4\big).
```

As $`y\downarrow2-a`$ the argument increases to $`t_1a/4\ge t_1/16`$, and by left-continuity
the right side tends to $`G(t_1a/4)\ge G(t_1/16)>t_2`$. So $`f_j>t_2`$ on a right neighbourhood
of $`2-a`$. Consequently no actual Case 1 profile has $`f_j\ge t_1`$ on $`(2-2a,2)`$ and
$`f_j\le t_2`$ on $`(2-a,2-a+\delta)`$, for any $`\delta>0`$. By Step 5 this holds for the bands

```math
[t_1,t_2]\in\Big\{[\tfrac6{25},\tfrac{63}{250}],\ [\tfrac{11}{50},\tfrac6{25}],\
[\tfrac9{50},\tfrac{11}{50}],\ [\tfrac3{25},\tfrac9{50}],\ [\tfrac1{65},\tfrac3{25}]\Big\}.
```

For constant $`0<t<1/65`$ take odd $`P\le16/t+2`$ in Step 5: $`G(t/16)\ge1/(2\sqrt{16/t+2})>t`$
because $`64t+8t^2<1`$. Hence no constant odd strip marginal $`t\in(0,63/250]`$ occurs in either
odd class modulo 4. In particular:

* the strip marginals $`(1/4,1/4)`$ of `EX_W34B_PARITY` are excluded, as is every profile with
  $`6/25\le f_j\le63/250`$ on the strip, whatever it does above 2, on even marks or on $`(0,2-2a)`$;
* every member $`t\le1/4`$ of the `BARRIER_W34B_PARITY` family is excluded in the same way;
* at $`C=9/4`$, $`f_j\ge1/4`$ on $`(3/2,2)`$ forces $`f_j\ge G(1/65)>51/200`$ on $`(7/4,114/65)`$.

Step 7 [uses BARRIER_W34B_PARITY; proves BARRIER_W36B_SAT_WINDOW]. Take the constant odd strip
marginal $`t=3/10<1/3`$. For every $`2<C\le9/4`$ and $`y\in(2-a,2)`$,
$`\mu_j(y)/8=t(2-y)/4<ta/4<t/12=1/40`$, so $`G(\mu_j(y)/8)\le G(1/40)<3/10`$ and (3) holds. This
member passes every marginal row of `BARRIER_W34B_PARITY` and the new row (3). At $`C=9/4`$ the
constant family is cut at the fixed point of $`t=G(t/16)`$, which lies in $`(63/250,27/100)`$
by Step 5. So (3) cannot close $`t\in[3/10,1/3)`$. Every member of the family has mass exactly
one below 2, hence is still excluded by line 3 of `THM_UNIT_PRESSURE` (1), but only through its
unspecified $`c`$. The imbalanced strip marginal $`(f_1,f_3)=(1/2,0)`$, of parity mean $`1/4`$, also
passes: $`\mu_1(y)/8<1/24`$ and $`G(1/24)\le\prod_{3\le p\le23}(1-1/p)<1/2`$. Step 6 needs both classes.

Step 8 [uses THM_FOUR_RAYS; defines EX_W36B_NAIVE_SATURATION]. Fill a 3-coprime cylinder of
relative measure $`g<t`$ among odd marks, as (2) forces, and keep the odd mean $`t`$ by the
constant value $`u=(t-g)/(1-g)<t`$ elsewhere on odd marks. Odd means become $`u`$ on multiples
of 3 and $`t'=(3t-u)/2`$ off them. At the Wave 34B sharp frame $`(q,h,q-h,q+h)`$ with $`q,h`$
odd, $`q+h`$ above 2 and 3-adic inputs $`(0,c)`$, $`c\ne0`$, the four means are
$`u,\ t',\ 1-t,\ 0`$ with maximum $`1-t`$, so

```math
S+m=2-\tfrac{t-u}{2}<2,
```

contradicting `THM_FOUR_RAYS` (1), which applies after fixing primitive inputs at 2 and 3. Tests
conditioned only at 2 are blind to this. A saturated survivor must rebalance at primes at least 5.

Step 9 [verdict; OPEN_W36B_SATURATED_WINDOW]. Path A: the survivor's odd strip marginals and an
explicit neighbourhood are dead at every $`2<C\le9/4`$ by (3) alone. Path B: none; no $`V_n`$ is
constructed. Residual: strip marginals avoiding the bands of Step 6, for instance constant
$`t\in(63/250,1/3)`$. Closing it needs a joint use of the forced cylinder
$`\{8(1-\rho(r))<\mu_j(y)\}`$, coprime to every prime below $`8/\mu_j(y)`$, inside `THM_FOUR_RAYS`
frames conditioned at 3 and at primes at least 5, or an explicit $`c`$ in `THM_UNIT_PRESSURE` (1)
line 3. `OPEN_W34B_HIGH_CELLS` stays open; (3) is compatible with heavy even cells.
Replay: `bash reproduce.sh` (3 s), including `query_graph.py --validate --assurance` on a merged copy.
