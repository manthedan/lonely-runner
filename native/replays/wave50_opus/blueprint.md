# Wave 50-Opus · First-arrival laps

Put $`d=1/(k+1)`$, and call $`t`$ good for $`v`$ if $`\|vt\|\ge d`$. The bad set of $`v`$ is a union of open arcs of length $`2d/v`$ centred at $`m/v`$. $`T(V)`$ is the least $`t>0`$ good for all of $`V`$, and $`\tau(V)=v_1T(V)`$. Speeds are positive reals (integers after scaling for rational sets). Normalize $`v_1=1`$, so $`T=\tau`$.

## 1. Two general facts · `THM_W50O_GAP`

Step 1 [threshold]: $`\tau(V)\ge d`$ since the slowest runner is bad on $`(0,d)`$. Equality holds iff $`v_i/v_1\bmod(k+1)\in[1,k]`$ for every $`i`$, by evaluating at $`t=d`$. In particular $`v_k\le kv_1`$ forces $`\tau(V)=1/(k+1)`$. A late first arrival therefore needs $`v_k>kv_1`$.

Step 2 [lacunary bound]: Let $`k\ge2`$ and $`v_{i+1}\ge\frac{2k}{k-1}v_i`$ for all $`i`$. A closed interval of length $`(1+(1-2d))/v_{i+1}`$ contains a complete good interval of $`v_{i+1}`$. A good interval of $`v_i`$ has length $`(1-2d)/v_i=\frac{k-1}{(k+1)v_i}\ge\frac{2k}{(k+1)v_{i+1}}`$, so it contains one. Nesting from $`[d,1-d]`$ gives $`\tau(V)\le k/(k+1)`$.

## 2. Lower bounds · `THM_W50O_LOWER`

Step 1 [linear certificate]: Take $`v(\varepsilon)=a+b\varepsilon`$ and a chain of bad arcs $`(i_1,m_1),\dots,(i_n,m_n)`$ with $`m_1=0`$. Consecutive arcs overlap iff $`(m+d)v_j-(m'-d)v_i>0`$, which is linear in $`\varepsilon`$. If each such form is $`\ge0`$ at $`0`$ and $`>0`$ at $`\varepsilon_0`$, it is positive on $`(0,\varepsilon_0]`$. The same endpoint test applies to the weak inequalities stating that the last endpoint $`(m_n+d)/v_{i_n}`$ is good for all runners. Hence $`T`$ equals that endpoint for all $`0<\varepsilon\le\varepsilon_0`$.

Step 2 [$`k=4`$]: For $`V=(1,\frac94,\frac{33}{10},9+\varepsilon)`$ and $`0<\varepsilon\le10^{-3}`$, the replay checks Step 1 with last contact $`6+\frac15`$ of the fastest runner. Thus

```math
\tau(V)=\frac{31}{5(9+\varepsilon)}\longrightarrow\frac{31}{45}>\frac{77}{120}.
```

Step 3 [$`k=5`$]: For $`V=(1,\frac{12}5,\frac{55}{19}+\varepsilon,\frac{19}5,5+\varepsilon)`$ and $`0<\varepsilon\le10^{-3}`$ the last contact is $`4+\frac16`$ of the third runner. Thus

```math
\tau(V)=\frac{25/6}{55/19+\varepsilon}\longrightarrow\frac{95}{66}>\frac{39083}{32088}.
```

Step 4 [larger $`k`$]: The replay certifies the following by a strictly overlapping chain covering $`(0,T)`$ and exact attainment at $`T`$. The integer sets are in the replay.

| $`k`$ | 7 | 8 | 9 | 10 | 11 | 12 | 14 | 16 |
|---|---|---|---|---|---|---|---|---|
| $`\tau`$ | $`\frac{11125}{7439}`$ | $`\frac{56875}{41787}`$ | $`\frac{5050}{3077}`$ | $`\frac{277500}{170357}`$ | $`\frac{10625}{6486}`$ | $`\frac{236000}{161681}`$ | $`\frac{728}{543}`$ | $`\frac{410000}{301597}`$ |

The largest is $`5050/3077>1.641`$, at $`k=9`$ with $`V=(2000,4596,5642,6479,8056,10239,12308,15043,18006)`$.

## 3. Sharp bound for four speeds · `THM_W50O_FOUR`

**Claim.** For real $`v_1<v_2<v_3<v_4`$, $`\tau(V)\le31/45`$ if $`v_2\le20v_1`$, or if $`v_2>20v_1`$ and $`v_3>\frac{20}3v_2`$. The constant is sharp in the first range by Section 2, Step 2.

Write $`V=(1,x,y,z)`$, $`B=31/45`$.

Step 1 [tails]: A closed interval of length $`\ge2/(5z)`$ contains a good time of $`z`$. In an interval of length $`\ell`$, a runner of speed $`v\ge y`$ is bad on measure at most $`\frac25\ell+\frac2{5v}`$. So $`y`$ and $`z`$ together cannot block it if $`\ell>4/y`$.

Step 2 [second range]: For $`x>20`$ the window $`[\frac15,B]`$ has length $`\frac{22}{45}\ge\frac8{5x}`$, so it contains a complete good interval of $`x`$, of length $`\frac3{5x}`$. It exceeds $`4/y`$ when $`y>\frac{20}3x`$, and Step 1 applies.

Step 3 [boxes, $`1\le x\le20`$]: Bisect in $`x`$, then in $`y`$. For an $`x`$-box let $`\ell`$ be the longest interval in $`[\frac15,B]`$ good for $`1`$ and all $`x`$ in the box. Step 1 disposes of $`y>4/\ell`$. For an $`(x,y)`$-box the analogous common interval disposes of $`z\ge2/(5\ell)`$. This leaves bounded boxes. A box closes if one rising contact $`t=(n+\frac15)/v_i\le B`$, moving with $`v_i`$, is good for the other three runners throughout the box.

Step 4 [ratio tree]: Small boxes on which no single contact works are handled as regions $`\{v_j\le U_{ij}v_i\}`$ closed under multiplication of bounds. A contact $`c/(5v_i)`$ with $`c\equiv1\pmod5`$ fails exactly when $`v_i/v_1<c/(5B)`$ or some $`cv_j/v_i`$ lies in $`(5n-1,5n+1)`$. Split into the closures of these pieces and recurse with this contact removed. A region with no remaining piece is done.

Step 5 [discarded faces]: Regions with empty interior are dropped. This is legitimate because $`\{V:T(V)\le B\}`$ is closed: along $`V_n\to V`$ the times lie in $`[1/(5v_4),B]`$ up to $`o(1)`$, and a limit time is positive and good. The remaining points are dense in the closed domain.

Step 6 [replay]: The tree terminates on every slab $`a\le x\le a+1`$, $`1\le a\le19`$, using 34075 $`(x,y)`$-boxes, 65571 $`z`$-boxes and 1279 ratio nodes, in integer and rational arithmetic.

## 4. Ceiling of the consecutive base · `BARRIER_W50O_CONSECUTIVE` [uses `THM_W44C_PEAK`]

Let $`D=k+1\ge3`$, let $`h`$ be the least unit residue above $`D/2`$, and $`V_q=(qi+e_i)_{i\le k}`$ with $`e`$ fixed. Then $`\limsup_q\tau(V_q)\le h/D<1`$.

Step 1: The peaks $`r/D`$ and $`(D-r)/D`$ have contacts $`(R,F)=(\{c\},\{D-c\})`$ and $`(\{D-c\},\{c\})`$ with $`c\equiv r^{-1}`$. Blocking them needs $`x_{D-c}>x_c`$ and $`x_c>x_{D-c}`$ respectively, where $`x_i=e_i/i`$. At most one is blocked.

Step 2: Take $`r`$ the largest unit below $`D/2`$, so $`D-r=h`$. One of the two survives for all large $`q`$, at slowest-runner lap count tending to at most $`h/D`$. Together with `THM_W44C_LAPS` the ceiling is attained. Every value above one in Section 2 therefore comes from outside this construction.

## 5. What remains open

- `OPEN_W50O_GROWTH`: whether $`\sup_{|V|=k}\tau(V)`$ is unbounded in $`k`$. No growth is proved here. A short numerical search over $`4\le k\le14`$ and $`k=16`$ found nothing above $`1.65`$, and its best values are not monotone in $`k`$. This is search evidence only.
- `OPEN_W50O_FOURTAIL`: $`\tau\le31/45`$ for four speeds when $`v_2>20v_1`$ and $`v_3\le\frac{20}3v_2`$. It would follow from a common good time at radius $`1/5`$ for three runners with arbitrary phases in every window of $`\frac{22}{45}\cdot20`$ laps of the slowest.
