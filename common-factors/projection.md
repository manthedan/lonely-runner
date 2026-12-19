# Projection of selected returns

[Main results and proof index](README.md)

## 1. Windows and pair integrals

For $`0<s\le T`$ use the returns of the [problem](README.md) with $`s`$ in place of $`T`$. Write $`Y_s(t)`$ for this configuration, $`R_s`$ for its number of individual returns and $`X_s`$ for the number of different centers. For a function $`f`$ of a configuration with two distinguished centers put

```math
\mathcal E_s f=s^{-2}\int_0^1
\sum_{x\ne y\text{ in }Y_s(t)} f(Y_s(t),x,y)\,dt. \tag{1}
```

The sum uses ordered pairs of centers. These integrals need not have mass one. All constants may depend on $`T,C`$.

Two specified speeds contribute at most $`(2s/N)^2`$ to the expected number of ordered returns at different centers, by [the grid of differences](../distinct-tails/projection.md#2-truncating-the-new-centers-at-each-step). The same proof with widths $`s_1/N,s_2/N`$ gives $`4s_1s_2/N^2`$. Consequently $`\mathcal E_s1\ll1`$ and

```math
\mathcal E_s(R_s/X_s)\ll1, \tag{2}
```

since $`(X_s-1)R_s`$ is bounded by the number of ordered individual pairs at different centers whenever $`X_s\ge1`$. In (1) we only evaluate functions on $`X_s\ge2`$.

Call a return divisible at $`p`$ if $`p`$ divides **both** $`v`$ and $`n`$. Such a return is a return of speed $`v/p`$ at width $`s/p`$ in our notation. The expected number of ordered individual pairs at different centers with the first divisible is $`O(s^2/p)`$, and with both divisible is $`O(s^2/p^2)`$.

## 2. The choice at a prime

Write $`a(v)=\nu_p(v)`$. Two individual returns agree at $`p`$ if $`p\mid D_{ij}`$. Equivalently, with $`e=\min(a(v_i),a(v_j))`$, there is a unique digit $`0\le r<p`$ such that

```math
n_\ell+r v_\ell/p^e\equiv0\pmod p
  \qquad(\ell=i,j). \tag{3}
```

Indeed at least one $`v_\ell/p^e`$ is a unit. For a fixed center the normalized quantities in (3) are proportional as rationals across all its returns. Hence if one of its returns passes (3), all its returns of at least as high a level pass. In particular any individual agreement implies agreement of representatives of largest level at the two centers. If both representatives have levels strictly above the old cut $`e`$, both of their numerators are divisible by $`p`$ and they agree with digit zero at their new cut.

At each distinguished center take its largest active level and put $`e`$ equal to the lesser of these two maxima. Test (3) on such maximal representatives, independently of ties. Denote success by $`I_p(Y,x,y)=1`$. On success keep every return with level at least $`e`$ satisfying (3) with the same digit, retaining both distinguished centers. Denote the selected configuration **before** changing coordinates by $`Y^{[p]}`$. On failure use the empty configuration and interpret all tests of a selected pair as zero.

Any pair of individual returns from different centers in the selected configuration agrees. When their levels are both higher than $`e`$ their numerators are divisible by $`p`$, and otherwise (3) works directly. Conversely the following rule will be useful. If three designated returns agree pairwise at $`p`$ and no two different centers have divisible returns, then all three survive the selection using **any** two of their centers. The selected configuration is the same for all three choices. Indeed at the least designated level $`m`$ there is one common digit from (3). Every designated return above $`m`$ is divisible. At a center of a designated return at $`m`$, every higher return there is also divisible. Thus at most one of the three centers has any return above $`m`$, and all the indicated cuts and digits coincide.

## 3. Exact change of variables

For the selected returns replace

```math
t\longmapsto t'=(t+r/p^e)/p,\qquad
(v,n)\longmapsto (v,n')=(v,(n+r v/p^e)/p). \tag{4}
```

This sends centers by the same affine map as $`t`$. It preserves distinctness and takes a return at $`s`$ to one at $`s/p`$. At any other prime $`q`$ it preserves the agreement tests on those returns since $`D_{ij}`$ is divided by $`p`$.

In the new window at $`s/p`$ use any ordered pair of centers. Compute $`e`$ as the minimum of their two largest levels there. Write $`Y_{\ge e}`$ for the restriction to all returns of level at least $`e`$. For every digit $`r`$ the inverse map gives precisely a successful selection from the original window. In detail, all returns of $`Y_{\ge e}`$ give original returns passing (3), and every passing original return arises this way. Any original return above one of the new maxima at the corresponding center would have passed (3) too by proportionality. Thus both maxima are recovered exactly. This argument also applies in the forward direction.

For tests $`f`$ of the transformed selected configuration and distinguished pair that are unchanged by a simultaneous translation of time and centers by $`1/p^e`$, with numerators translated accordingly, the identity is

```math
\mathcal E_s\!\left[I_p f(\text{image of }Y^{[p]})\right]
  =\frac1p\mathcal E_{s/p} f(Y_{\ge e}). \tag{5}
```

A test may use $`e`$ and, on $`e\ge1`$, the successful digit as extra arguments. On those levels the right side uses a uniform digit. To justify (5), sum over $`e,r`$ and use (4) with Jacobian $`p`$. For $`e\ge1`$ the new time spans an interval of length $`1/p`$, a union in measure of full periods $`1/p^e`$. The calculation of $`e`$ on the new pair can use just levels at least $`e`$, so it respects those periods. For $`e=0`$ the intervals $`[r/p,(r+1)/p)`$ partition $`[0,1)`$ and give the identity for tests independent of $`r`$. In this case the digit need not be uniform given the new configuration. We will **only use digit restrictions for $`e\ge1`$**. The ratio of normalizing constants contributes $`1/p^2`$, leaving $`1/p`$ in (5).

In particular

```math
\mathcal E_s I_p=\mathcal E_{s/p}1/p. \tag{6}
```

All tests below on transformed selections depend on the levels, speeds, coincidences, number of centers and agreement at other primes. These respect the required translations. If $`e\ge1`$ and $`r\ne0`$, a lifted return of exact level $`e`$ has unit numerator. Consequently it precludes any return of lower level at its lifted center. At $`e=0`$ the latter conclusion is automatic for every digit.
