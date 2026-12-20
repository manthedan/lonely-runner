# FALSE_ACTIVE_SPLIT

[FALSE_ACTIVE_SPLIT](../claims.jsonl) · AI-assisted proof for independent review.

1. [EX_ACTIVE_SPLIT] Use the five columns in $`\mathbb Z^3`$

```math
(-1,-2,8),\quad(-10,-19,85),\quad(-13,-25,111),\quad e_1,\quad e_2.
```

   These generate the full lattice. Their matrix M has connected kernel parametrized on the torus by the rows

```math
V=((-5,-13),(7,-4),(-5,4),(0,-1),(-2,-2)).
```

   Indeed $`MV=0`$ and the rank is two. The first three columns sum to $`B=(-24,-46,204)`$.
2. [1] Clearance is $`73/204`$, attained only at $`\pm(29,120)/204`$. All phases at a half are impossible by the odd coefficient sum in row one of M. Thus at each top vertex in a lifted unit cell three signed phases agree modulo one with two independent differences. Test all such vertices by the determinant method of [Ray Redundancy Step 2](FALSE_RAY_REDUNDANCY.md). The exact check verify_active_split gives the two opposite points, with no optimal segments by reversed active signs. At the negative point phases in units $`1/204`$ are $`73,73,73,120,94`$. Thus in the dual zonotope the two tangent generators are $`e_1,e_2`$, while the other three are saturated in the same sign.
3. [2] Keep the tangent generators. Replace the three saturated columns by integral $`u=(x,y,h)`$ and $`B-u`$ with $`0<h<204`$. The new columns generate exactly when $`\gcd(h,204)=1`$. The resulting connected kernel then has absolute speeds

```math
(204-h,h,|r|,|s|),\qquad r=204x+24h,\quad s=204y+46h.
```

4. [3] Every such list has *larger* clearance. For $`|r|,|s|<204`$, check the 256 choices by testing denominators equal to sums of two speeds, sufficient by opposite slopes at maxima.
5. [3] For $`R=\max(|r|,|s|)\ge204`$, choose $`u_0`$ from $`r,s`$ of absolute value R. Use time
   $`t=j/204+q/(204u_0)`$, prescribing $`hj\bmod204`$ equal to 113 or 90. In units $`1/204`$, the first two phases stay strictly inside $`(73,131)`$ for $`0\le q\le16`$, by the initial margin of at least 17.
   * For $`u_0=r`$, use 113 and $`q=16`$. The signed tangent phases become $`(76,98+16s/r)`$, both interior.
   * For $`u_0=s`$ with $`r/s>5/6`$, the same prescription gives $`(60+16r/s,114)`$.
   * Otherwise use 90 and $`q=131/10`$, giving $`(120+qr/s,60+q)`$, again both interior.
6. [4–5] This obstructs the direct analogue in codimension three of replacing saturated generators by two while preserving their sum and the tangent generators. It leaves [Giri–Kravitz Problem 1.6](https://arxiv.org/pdf/2304.01462#page=4) open in this codimension. Indeed verify_active_split also gives $`L(5,199,14,38)=73/204`$, allowing the tangent data to change.
