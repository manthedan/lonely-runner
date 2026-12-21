# THM_EIGHT_STRANDS

[THM_EIGHT_STRANDS](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_EIGHT_STRANDS].** For any integer $`q=4n+3\ge7`$ and unit $`u\bmod q`$ let

```math
C_u=\{d\ne0\bmod4q:d\bmod q\in u[-n,n]\}.
```

Choose one positive integer from each opposite pair of $`C_u`$, including one for the singleton $`2q`$, with arbitrary lifts. Then there is a proper $`q`$-coloring of $`\mathbb Z`$ for these distances of period $`8q`$ omitting some unit increment. For $`q\ge11`$ at most eight distinct unit increments suffice. No proper $`q`$-coloring has period $`4q`$, since an independent set there projects injectively modulo $`q`$ with circular gaps at least $`n+1`$ after division by $`u`$, hence has size at most three.

**Step 2 [uses 1].** Use coordinates $`x=s/u\bmod q`$, $`i=v s\bmod8`$ at site $`s`$, where $`v`$ is an odd unit. At column difference zero the forbidden row differences are $`\pm2`$ and one opposite pair of odd residues. Select $`v`$ to make these $`\pm1,\pm2`$. For each column difference $`1\le d\le n`$ there is exactly one forbidden row difference lifting each residue modulo four. Encode this by a mask $`M_d\in[0,15]`$ with forbidden values

```math
j+4\operatorname{bit}_j(M_d),\qquad 0\le j<4,
```

using the low bit first. The reverse differences are negatives. All column differences between $`n+1`$ and $`3n+2`$ are unrestricted. These statements follow from the Chinese remainder theorem and the single representative choice.

**Step 3 [uses 2].** Seek columns $`z_i`$ such that the eight positions $`(z_i,i)`$ are independent. Then $`c(x,i)=x-z_i\bmod q`$ is proper by translation. Its increments under a unit step $`(u^{-1},v)`$ depend only on $`i`$.

**Step 4 [uses 2–3].** Suppose $`n\ge2`$. Restrict each $`z_i`$ to the twelve choices

```math
t(n+1)+j,\qquad t=0,1,2,3,\quad j=0,1,2.
```

At a pair of rows order the choices with $`t`$ nondecreasing and write $`b`$ for the second $`j`$ minus the first. The following rule suffices, using just four masks indexed $`n,1,n-1,2`$.

* At equal $`t`$, check the ordinary zero difference or the mask at $`|b|`$ with orientation according to sign.
* At increase one, $`n+1+b`$ is unrestricted for $`b\ge0`$. Otherwise use the mask at $`n`$ or $`n-1`$.
* At increase two, $`2(n+1)+b`$ is always unrestricted.
* At increase three, reverse orientation for difference $`n-b`$. Disallow $`b=2`$ outright, use the masks for $`b=0,1`$, and allow $`b<0`$ freely.

In particular the test is identical to the one at $`n=5,\ q=23`$ with differences $`\pm3`$ disallowed and the four masks copied in the indicated order. Coincident mask indices at smaller $`n`$ merely constrain the four choices to agree there. The rule for increase three excludes the wrap to zero when $`n=2,b=2`$.

**Step 5 [uses 4].** In verify_eight_strands start with all differences of absolute value $`1,\dots,5`$ disallowed and expose masks one at a time at $`5,1,4,2`$. For each unresolved partial assignment branch over all sixteen masks and look for the eight positions by fixing $`z_0=0`$ and pruning each unplaced row against every chosen position. Check every pair of the returned tuple directly. A success stays valid for every completion, since exposing a mask can only permit more differences. The successive unresolved counts are $`10,4,4,0`$ on $`16,160,64,64`$ tests. This proves the conclusion for $`n\ge2`$.

**Step 6 [uses 2–3].** For $`q=7`$, $`n=1`$, the checker searches all columns with $`z_0=0`$ and requires also

```math
|\{z_{i+v}-z_i:i\bmod8\}|<7.
```

It finds a tuple for each of the fourteen masks $`M_1\notin\{1,15\}`$ and four odd $`v`$. The other two masks are interchanged by row negation, so take $`M_1=1`$. Its forbidden forward row differences are $`1,2,3,4`$.

**Step 7 [uses 6].** For this last case use the four words below supplied by the Adversary search, indexed by $`8x+i`$ from zero. Each gives a proper coloring on the torus in Step 2, checked on the six forward differences $`(0,1),(0,2),(1,1),(1,2),(1,3),(1,4)`$.
~~~text
02165423061543210653406134532162051021643213246532065465
03416032145160251406204315623153046230562312305623456456
06546543265432136504321065432610543206105462164321021543
06546543265432136541321065432654321326543210650432106541
~~~

For each step $`(a,v)`$ with $`1\le a\le3`$ and odd $`v\bmod8`$, the checker finds a word and a permutation of its seven colors fixing zero that omits some increment modulo seven on that step. Negating a step negates its increments. These twelve tests thus cover every possible unit step, proving Step 1.

**Step 8 [uses 1, THM_CYLINDER_NECESSITY].** Consequently at a prime $`p\ge5`$, every set $`V`$ of $`p-1`$ positive integers avoiding $`1`$ with no multiple of $`4p`$ admits a proper $`p`$-coloring omitting some unit increment, as in OPEN_W14C_UNIVERSAL_RUNG. Indeed any failure forces $`p=4n+3`$ and signed residues exactly $`C_u`$ by [Punctured Period](THM_PUNCTURED_PERIOD.md) Step 11. Since $`C_u`$ has precisely $`p-1`$ opposite pairs, Step 1 applies directly.
