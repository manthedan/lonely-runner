# Turnover of the structural intervals

[Main results and proof index](README.md)

## 1. A lower bound for a structural miss

Use the structural midpoint count $`D`$ of [the displacement argument](basic.md), with mean $`t`$. We use the [pair estimate for the structural classes](crossing.md) in the following form. Except for $`o(N^2)`$ ordered pairs of structural labels $`a,b`$, we have $`H(a,b)\ge N^{1+\eta}`$ for some fixed $`\eta>0`$. Call these pairs high.

We have

```math
\Pr(D=0)\ \ge\ \frac58-\frac t2. \tag{1}
```

To see this let $`D_N`$ be the actual count at the midpoint, a uniform time modulo one. Each speed $`v`$ uses a deterministic centered width in $`[0,2/(Nv)]`$, with a winner mask computed within its class. The proof works for any such widths and winner masks if the means converge to the mean $`t`$ of the limiting count.

For $`t\le1/2`$ the inequality follows from $`\Pr(D=0)\ge1-t`$. Otherwise choose a second displacement $`x\in(0,2/N]`$ giving mean $`1/2`$ for the number of intervals lost from $`D_N`$. Such $`x`$ exists for large $`N`$ since this mean is continuous and reaches $`\mathbb E D_N`$ at $`2/N`$. Use real lifts of the centers.

Fix $`0<\epsilon<1`$. Take $`u`$ independently uniform on $`[x,(1+\epsilon)x]`$. At displacement $`u`$ let $`D'_N`$ denote the new count, and $`E,F`$ the numbers of departures and arrivals. For fixed $`u`$ their common mean $`v(u)`$ lies in $`[1/2,(1+\epsilon)/2]`$ by concavity, since the contribution of each elected interval is the minimum of $`u`$ and its length. We claim

```math
\mathbb E EF\le\mathbb E v(u)^2+o(1). \tag{2}
```

For a high pair $`a,b`$ of speeds, apply the [winner mask pair computation](../coupled-mass/shift.md#3-the-six-counts) at fixed $`u`$. The error per ordered pair is $`O(N^{o(1)}/(N H(a,b)))`$, with $`H(a,b)=\max(a,b)/\gcd(a,b)`$. No bound is needed on $`N a u`$ or $`N b u`$. After expansion of the masks into divisor tests there are $`N^{o(1)}`$ ordinary pairs of combs, by polynomial height. Indeed the mask at a numerator depends only on its gcd with the speed. Möbius inversion gives at most as many terms as divisors, with coefficients bounded by the same number. Each departure or arrival interval is a single translate of an interval of length at most the original length. The overlap function on each difference mesh has variation at most twice the smaller original length, independently of the translates. Each mesh multiplicity is at most $`\gcd(a,b)`$. Thus the summed error tends to zero, and the main terms sum to at most $`v(u)^2`$.

The remaining pairs contribute $`o(1)`$ at fixed $`\epsilon`$ by §2, proving (2).

Stationarity and $`|E-F|\ge E+F-2EF`$ give

```math
2\mathbb E|D_N-1|\ge\mathbb E|D_N-D'_N|
  \ge 2\mathbb E[v(u)-v(u)^2]-o(1)\ge(1-\epsilon^2)/2-o(1).
```

Now $`\mathbb E|D_N-1|=\mathbb E D_N-1+2\Pr(D_N=0)`$. Passing to the limit, then taking $`\epsilon`$ down to zero, proves (1).

## 2. The averaged interval bound

For any two speeds $`a,b`$ with either order of departure and arrival, including $`a=b`$, use the [averaged interval estimate](../uniform-turnover/departures.md#1-pairs-of-intervals). In detail let $`L\ge l`$ be the two original lengths $`2/(Na),2/(Nb)`$ in decreasing order, $`g=\gcd(a,b)`$ and $`\delta=g/(ab)`$. Center differences form $`\delta\mathbb Z`$ with multiplicity $`g`$ per period. A departure and an arrival cannot be based at the same center since the two intervals there are nested. If $`x\le L`$ at most $`6L/\delta`$ nonzero differences can contribute, with overlap at most $`l`$. If $`x>L`$ at most $`6x/\delta`$ nonzero differences contribute, each with average overlap at most $`Ll/(\epsilon x)`$ by integrating over the shift of the two original intervals. Thus the average contribution is $`O(1/(\epsilon N^2))`$ in either case. The bound only requires the centered intervals with the stated upper lengths. One may omit any intervals or restrict the counted events further.
