# Removing the orbit 01331

**Proposition.** Let $`E`$ have density $`x>16/25`$ in a power of five and meet all five first classes. Write $`5f_i=a_i+\phi_i`$ where $`f_i`$ is the fraction of the $`i`$th first class omitted, $`a_i`$ integral and $`0\le\phi_i<1`$. Then the [finite test](../README.md#a-finite-question) accepts mass $`4/15`$ on multiples of five, uniformly there and uniformly on units, except possibly if $`a`$ is a rotation of $`01223`$ under multiplying the indices by a unit.

Only $`a=01331`$ remains to show this by the [paired progression theorem](pair-history.md). Here $`\sum\phi_i<1`$. Apply the [alternating transfer](../five-counts/) with the usual two or five groups from [order 25](../order25/). Its two omission words at $`0<s<1/2`$ are

```math
P_i=a_i+\mathbf 1_{\phi_i\ge\kappa(s)},\qquad
Q_i=a_i+\mathbf 1_{\phi_i\ge\kappa(1-s)}.
```

The even-digit lower neighbor satisfies $`\kappa(1-s)\ge1/2`$ and $`2\kappa(s)+\kappa(1-s)\ge1`$ as in [the count argument](../five-counts/#5-coverage-of-the-theorem). Therefore either $`Q=a`$ or just one position $`i`$ is increased in $`Q`$. In the latter case at most one additional position can be increased in $`P`$. Thus the following checks suffice, all at $`(z,v)=(16,11)`$.

* For $`Q=a`$, use $`(12442,01331)`$ and five groups.
* Otherwise it suffices to test $`(a+\mathbf 1_{\{i,j\}},a+\mathbf 1_{\{i\}})`$ for every $`i,j`$. Under multiplication of indices by a common unit, these 25 pairs give ten maximal tests. Two groups suffice for every one.

Run `python3 -IB check_01331.py --replay` for the [coverage and replay](check_01331.py) using the [ordinary integer count checker](../five-counts/count5.cpp). These jobs take no additional projection inequalities. The five-group job closes at pass 5 and the others at passes 3 through 5, numbering the first pass zero.

The [descent argument](descent/) treats the remaining orbit.
