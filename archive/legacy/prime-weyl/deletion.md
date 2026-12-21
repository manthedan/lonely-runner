# A spectral requirement for every block of a minimizing cover

[Results](README.md) · [Phase dichotomy](phases.md)

## 1. Deleting an invisible block

Take the [interval covering problem](../prime-removal/README.md#1-result) with lengths $`2/x`$ from a compact positive speed set, and mean $`m\le2`$. Work on [the full extension with ordered cosets](phases.md#2-ordering-on-the-full-extension). A block is a group of [linked classes](../prime-decoding/setting.md#1-the-component-data). Index each block by the least index of a coset in it.

For one such index let $`\mathcal D`$ consist of the real component and the whole remaining process after omitting this block, throughout the full extension. We need only the observed positions and extra marks there, with no index of the remaining cosets. The field is invariant under the affine action since the block is equivariant and real components are carried to real components.

On the event that the block is present and

```math
H_A\cap S_\omega=\{0\}
  \quad\text{for every coset }A
\text{ of the block}, \tag{13}
```

the remaining process alone covers in the ordinary cell, almost surely. Here the groups use this observation, as in [the phase dichotomy](phases.md#1-a-dichotomy-in-real-components).

Indeed the contribution $`w`$ of the block to the mean coverage in its component is at most $`m-1\le1`$ by [the single-block inequality](../prime-ratios/coverage.md#1-the-classes-to-be-removed). In the ordinary cell the remaining process is locally finite, and its union of closed intervals is closed by the uniform upper bound on the lengths. Condition on $`\mathcal D`$. On (13), the conditional first intensity of the omitted block is its original component first intensity, including the speeds. This follows by the dichotomy separately on each coset and summation. In particular at each fixed time its conditional expected hit count is $`w`$.

Suppose the remaining process misses an open interval. Choose rational $`t<t'`$ with $`[t,t']`$ missed, using a countable list. It is enough to work on this observation event for a fixed pair $`t,t'`$. Then every rational time in the segment must have at least one hit of the omitted block almost surely. This forces $`w=1`$ and exactly one hit at each such time. In the full original process, almost surely no two distinct intervals have coincident endpoints, by the product pair law including speeds. Since there are only finitely many intervals meeting the segment, the same single interval must cover the entire segment. Otherwise two intervals would overlap on an interval of positive length there or meet at an endpoint.

In particular there are no hits at $`t`$ from the omitted block which fail to hit $`t'`$. But by its conditional first intensity their conditional expected count is

```math
\int\min(t'-t,2/x)\,d\alpha_{\mathrm{block}}(x)>0,
```

where $`\alpha_{\mathrm{block}}`$ is the component speed intensity on the block and positivity follows from $`w=1`$. This contradiction proves the deletion assertion. The argument includes the endpoint case $`w=1`$.

## 2. Minimality

Suppose the mean is the [minimum for the prescribed compact speed set](../prime-removal/README.md#1-result). Then almost surely **every block present has a coset $`A`$ whose frequency space meets the real eigenfrequency group of the entire remainder in full rational rank**, within the component.

Indeed if this fails with positive probability then it fails at some fixed index with positive probability. By the phase dichotomy the event is (13) with the block present. The event is equivariant, since simultaneous dilation changes the frequency group of the observation by a rational multiple and preserves the rational spaces. Remove this block on that event. The resulting law still covers in the ordinary cell by §1, and the mean has strictly decreased, since the omitted block has positive rate on the event.

The selected process in the full space is stationary and invariant under rational dilations. Its ordinary restriction thus satisfies all the prime projection laws. To obtain projection to residue $`j\bmod p`$, translate the finite coordinates by $`-j`$ and divide all coordinates by $`p`$, then take the ordinary cell. The original product bound on its factorial pairs still holds as an upper bound since the process was obtained by deletion. The [pair recovery argument](../prime-removal/transfer.md#1-two-facts-about-projection-laws) therefore gives covering processes with the exact product law after conditioning on the speed intensity, preserving the average of the new means. This contradicts minimality.

The requirement is on the full eigenfrequency group of the remaining observation. It allows an eigenfrequency which never occurs in any linear count of that observation. Also, it need only hold for some coset in a block. The proof does not identify all lattice rotations of different classes within one block.
