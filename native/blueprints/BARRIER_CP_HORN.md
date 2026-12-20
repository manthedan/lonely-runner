# BARRIER_CP_HORN

[BARRIER_CP_HORN](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_HORN_DEFECT].** There exists a stationary simple point process $`X`$ on $`\mathbb R`$ with gaps $`<2`$ almost surely, intensity $`m=44`$, and ordered factorial density $`g(y-x)\le m^2`$. Its continuous compactly supported defect $`h=m^2-g`$ is positive semidefinite, yet on five disjoint intervals $`B_i`$ the matrix

```math
\left(\int_{B_i\times B_j}h(y-x)\,dx\,dy\right)_{ij}
```

is not completely positive (a sum of $`zz^t`$ for $`z\ge0`$). Every independent stationary addition giving ordered factorial density equal to the square of the combined intensity requires intensity $`\eta>1/7`$. The same strict lower bound applies to the lower limit of such intensities under vague convergence of the discrepancy from that same density to zero. This example concerns the criterion for an individual process, leaving the optimization over processes open.

**Step 2 [1].** Let $`c(k)`$ repeat $`(5,3,0,0,3)`$ for residues $`0,\ldots,4`$ modulo five. Independently on each block of twenty consecutive unit cells, make a multigraph on the cells with $`c(i-j)`$ edges between $`i\ne j`$. Each cell starts with 44 points. On each edge independently, choose a fair direction and transfer one point in that direction. Put the resulting points independently uniformly inside their cells. Finally apply an independent common translation uniform modulo 20.

**Step 3 [2].** Every degree is 39, hence every cell has at least five points. This gives simplicity and the gap bound almost surely. The random phase gives stationarity by block stationarity. Within a block the counts $`N_i`$ have mean 44 and covariance

```math
\operatorname{Cov}(N_i,N_j)=44\,1_{i=j}-c(i-j)
```

by the signed contributions on shared edges. For pairs in cell $`i`$ use $`\mathbb E N_i(N_i-1)`$, so throughout a common block the conditional pair density given the phase is $`44^2-c(i-j)`$. On different blocks it is $`44^2`$.

**Step 4 [3].** The five by five matrix $`c(i-j)`$ has eigenvalues $`5+6\cos(2\pi k/5)`$ by the Fourier basis. Its minimum $`(7-3\sqrt5)/2`$ is positive. The conditional defect kernel is therefore positive semidefinite on every finite set of positions, by pulling back this matrix along the cell classes in each block separately. Averaging preserves this property. At integer separations the fraction in a common block gives

```math
h(k)=(1-|k|/20)_+\,c(k).
```

At intermediate distances the uniform phase interpolates linearly between consecutive knots, since the left point's fractional part and its cell number within the block are independent uniforms.

**Step 5 [1].** Use the five by five matrix $`U_{ij}=1-2\,1_{i-j\equiv\pm1\bmod5}`$. For $`z\ge0`$,

```math
z^tUz=\Big(\sum z_i\Big)^2-4\sum_{i\bmod5}z_i z_{i+1}\ge0.
```

Indeed if two nonadjacent entries are positive, move their combined mass to the one with larger sum of neighbors. This cannot decrease the edge sum and reduces the support. The remaining entries lie on at most one edge, giving the bound. Thus every completely positive matrix has nonnegative entrywise pairing with $`U`$.

**Step 6 [4,5].** Take $`d=3/5`$ and $`B_i=[i,i+d)`$ for $`0\le i\le4`$. The normalized integral in Step 1 divided by $`d^2`$ is

```math
A_{ij}=(1-d/3)h(k)+\tfrac d6\big(h(k-1)+h(k+1)\big),\qquad k=i-j.
```

This follows by interpolation since the mean positive part of the difference of two independent uniforms on $`[0,d]`$ is $`d/6`$. The [oracle](../oracle.py) checks the exact pairing $`\sum U_{ij}A_{ij}=-131/100`$. This proves failure of complete positivity.

**Step 7 [3,5,6].** For an independent stationary addition $`Y`$ of intensity $`\eta`$, constant ordered factorial density $`(44+\eta)^2`$ of the sum requires density $`\eta^2+h(y-x)`$ for the pairs of $`Y`$, by subtracting the independent cross terms. Apply Step 5 to $`z_i=Y(B_i)/d`$ and take expectations, including the single-point diagonal:

```math
0\le -131/100+5\eta^2+5\eta/d.
```

At $`\eta=1/7`$ the right side is $`-257/14700`$, giving the strict bound. For a sequence tending to zero discrepancy, pass to the finite lower limit of the intensities if it exists. The limiting factorial measure of the additions then has the stated density, so the five rectangles in each row have null boundaries. The same inequality follows by convergence of their measures.
