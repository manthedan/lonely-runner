# Choosing the direction of the rows

[Main results and proof index](../README.md)

Keep the notation of [the progression argument](marker.md), including the conditional reciprocal sum $`\gamma'_x`$ which omits seven. Put

```math
Y=\{x:|B_x|\ge k+1\},\qquad
D=\mathbb E(k-|B_x|)_+,\qquad
T_1=\mathbb E(|B_x|-k-1)_+.
```

We have $`T_1<10^{-5}`$ and $`\mu Y\ge1/3+D-T_1`$. In the sequential setup use subsequential limits for the non-strict bounds. Each strict estimate below then holds eventually wherever used with slack.

## 1. Choosing signs

For each pair $`d,-d`$ of differences of progressions from zero of length $`k+1`$, discard one of those types of rows from $`Y`$, choosing either orientation. For repeated $`p`$ discard nothing. Write $`X`$ for the remainder. Thus

```math
Y=X\cup(-X).
```

There is no primitive difference of two elements of $`X`$ in $`Y`$. In fact the three sizes would be exactly $`k+1`$ and $`p`$ simple, with the two inputs progressions from zero in opposite directions by [the equality case](marker.md#1-partner-cycles). Those directions are unique.

Write $`x_i,y_i`$ for the conditional densities of $`X,Y`$ modulo seven. We have

```math
x_i\le y_i=y_{-i}\le x_i+x_{-i},\qquad
L_{13}(x_i)+L_{13}(x_j)+L_{13}(y_{i-j})\le1\quad ((i,j)\ne(0,0)).
```

The latter is rank averaging as in [the profile proof](profile.md#2-a-rank-estimate-through-seven). It follows that

```math
\mu Y\le15/26,\qquad D<.244. \tag{1}
```

For an exact check run `python3 -IB orientation.py` with [orientation.dat](orientation.dat). The [checker](orientation.py) uses eleven variables $`z=L_{13}(f)`$ for the seven $`x_i`$ and four folded $`y_i`$. Partition by their signs subject to the order above, reducing by multiplying the labels by a unit. It suffices to take the first sign pattern for the $`x_i`$ under this action, then all matching $`y_i`$ patterns. Use $`f=(1+dz)/13`$ with $`d=12`$ on the nonnegative side and $`1`$ on the other. For each case the file lists the signs as bits, followed by indices of the displayed linear constraints and nonnegative rational weights. Subtract their weighted left minus right sides from $`13\sum y_i`$. The remaining expression is bounded by $`91\cdot15/26`$ using only the signed boxes.

## 2. Most large rows have a common difference

For the probability of $`\gamma_x\ge t`$ use the upper bound

```math
R(t)=\frac{6F(t)+F(t-1/7)}7
```

with no omission in [the arithmetic tail](marker.md#3-arithmetic-tails). The function `common` of [tail.py](tail.py) checks

```math
\begin{array}{c|cccccccc}
  t&.025&.089&.1&.16&.17&.20&.23&.27\\
  R(t)<&.311&.157&.152&.033&.027&.014&.0027&.001.
\end{array}
```

Put $`P_0`$ equal to the density of progression rows of size $`k+1`$. For any $`x`$ of size $`k+1`$ with $`\gamma_x<\mu Y-2D`$, choose $`y\in Y`$ a partner with $`|B_{x\pm y}|\ge k`$. The argument in [§5 of the progression proof](marker.md#5-finding-a-progression) gives a progression row over $`x`$. Thus

```math
P_0>
\begin{cases}
  .330+D & D\le .10,\\
  .300+D & .10<D\le .17,\\
  .176+D & D>.17.
\end{cases}
```

Indeed use $`\mu Y-2D\ge1/3-D-T_1`$ and the bounds at $`.23,.16,.089`$, respectively, also excluding at most $`T_1`$ for rows larger than $`k+1`$.

Two progressions of length $`k+1`$ of different steps up to sign have sumset all of $`\mathbf F_p`$. To see this, normalize one step to one and the other to $`2\le d\le3k/2`$. A missing sum would place the second progression inside $`2k`$ consecutive positions, say $`[0,2k-1]`$. For $`d\le k+1`$ no wrap is possible, but the span is at least $`2k`$. Otherwise the step across two terms is $`-t`$ with $`t=p-2d`$ between one and $`k-3`$. This step cannot wrap. The even and odd subsequences descend from initial positions $`s,s'`$ with $`s'=s+d`$ or $`s'=s+d-p`$. Their combined span is at least $`d+kt/2`$ in the first case and $`p-d+(k/2-1)t`$ in the second. Both are at least $`2k`$, impossible.

Choose a progression row of size $`k+1`$ with $`\gamma_x\le.025`$ and fix its step up to sign. Write $`P'`$ for the density of progression rows of this size with any different step. The sumset result shows that whenever such a row is a partner of $`x`$, the output row has at most one entry. Thus

```math
P'\le.025+D/(k-1).
```

Taking any row at $`y`$ counted in $`P'`$ as marker in turn gives

```math
\gamma_y\ge P_0-P'-D/(k-1)\ge P_0-.025-2D/3>.20.
```

Hence $`P'<.014`$. Substituting this gives $`\gamma_y>.27`$, so $`P'<.001`$.

Normalize coordinates so the common step is one. Write $`J`$ for the labels carrying progressions of length $`k+1`$ of this step. In particular

```math
\mu J>.174+D,\qquad \mu J>.25+D/2. \tag{2}
```

## 3. Arcs at a typical label

From now on suppose $`k\ge10`$. Call a label $`x\in H`$ admissible if

```math
\gamma'_x\le
\begin{cases}
  .145&7\nmid x,\\
  .087&7\mid x.
\end{cases}
```

Thus $`\gamma_x<.23`$. Inadmissible labels have density less than $`.0032`$, by `common` of [tail.py](tail.py). Write

```math
S=\{x\text{ admissible}: k-2\le |B_x|\le k+1\},\qquad
\delta=\mu(H\setminus S),\qquad D_S=\mathbb E 1_S(k-|B_x|)_+.
```

Then

```math
\delta < .0033+(D-D_S)/3 < .085. \tag{3}
```

This follows from $`T_1<10^{-5}`$ and (1).

For any $`x\in S`$, (2) shows that some partner $`y\in J`$ gives $`|B_{x+y}|\ge k-1`$. Thus

```math
|B_x+[0,k]|\le p+1-(k-1)=2k+3.
```

There is a unique gap of at least $`k`$ missing residues in $`B_x`$. With none the sumset would fill the group, and two would give growth at least $`2k`$, more than allowed since $`|B_x|\ge k-2`$. Write $`w_x`$ for the span between the two occupied endpoints outside the gap, so that $`|B_x+[0,k]|=w_x+1+k`$. Hence

```math
w_x\le k+2,\qquad
h_x=w_x+1-|B_x|\le5,
```

where $`h_x`$ counts holes in this interval. If $`\gamma_x\le .17`$, the first inequality of (2) allows us to require $`|B_{x+y}|\ge k`$ instead. Then $`w_x\le k+1`$. We conclude

```math
\mu\{x\in S:w_x=k+2\}<.027. \tag{4}
```
