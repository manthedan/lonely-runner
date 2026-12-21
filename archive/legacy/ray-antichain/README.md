# Which selections are possible on a progression in a minimal almost cover?

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

A speed on a translated progression may be absent while its double, half or some other rational multiple is present. We keep track of all fixed ratios simultaneously. In an almost cover that cannot lose a positive fraction of its speeds, the conditional patterns on these ratios form an antichain. This will force the presence of at least one multiple to be structured. We also give a local replacement theorem for comparing sizes. We place no sparsity or height hypothesis on the speeds outside the progression.

## 1. Index windows

Use at most $`N`$ distinct positive integer speeds $`V=V_N`$ and uniform time $`t`$ modulo one. Write

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for every }v\in V).
```

An almost cover has $`p_N(V)\to0`$. Assume throughout that $`V`$ almost covers. We distinguish two possible additional assumptions.

* **Minimal under deletion.** On every subsequence, every almost-covering sublist has size $`|V|-o(N)`$.
* **Minimal in size.** On every subsequence, every almost cover by positive integers at the same $`N`$ has size at least $`|V|-o(N)`$.

Use one [presentation of Colored factors](../colored-factors/README.md#1-presentations), with the hypotheses there. In particular $`B`$ is a reduced horizontal basis with column lengths $`1/L_l`$ and determinant $`1/N`$. Fix a layer $`k\in\mathbb Z^r`$ and $`C>0`$. Write

```math
v_j=aBj+h^Tk,\qquad
|j_l|\le C L_l,\qquad j\in\mathbb Z^d.
```

Use the following index set $`J_N`$ within the box.

* If $`k\ne0`$, use every $`j`$ with $`v_j>0`$.
* If $`k=0`$, take $`d\ge2`$ and use every $`j`$ with $`v_j>0`$ and $`\gcd(j_1,\ldots,j_d)=1`$.

For example, we can take $`d=1`$, $`v_j=h+gj`$, $`|j|\le CN`$, for any integers $`g>0,h`$ with

```math
\max\left(\frac{g}{\gcd(g,h)},\frac{|h|}{N\gcd(g,h)}\right)\to\infty.
```

This includes arbitrary steps on moving intervals sufficiently far out, for instance $`v_j=g(H+j)`$ with $`H/N\to\infty`$.

Let $`\mathcal R`$ be the positive rationals. On $`J_N`$ record the subset

```math
Y_N(j)=\{r\in\mathcal R:r v_j\in V\}.
```

Use mass $`1/N`$ per index. A bounded function of $`j`$ is **structured** if it is approximable in $`L^2`$ on the box, to every fixed accuracy for all sufficiently large $`N`$, by functions of fixed nilmanifold complexity as in [the horizontal decomposition](../colored-factors/one.md#1-splitting-a-horizontal-test). Extend indicators by zero off $`J_N`$.

## 2. The pattern theorem

Start from any subsequence. Use [the index extraction](patterns.md#1-the-index-measure) to take a further subsequence on which the pattern $`Y_N`$ and the structured approximations to all its cylinder indicators have a joint limit on the index measure. A cylinder specifies membership on finitely many fixed rationals. Write $`Y`$ for the limiting random set and $`\mathcal S`$ for the information from the structured approximations and the deterministic tests in that extraction. All assertions are almost everywhere on this finite measure space, normalized for probabilities when it has positive mass. If $`|J_N|=o(N)`$ they are vacuous.

At finite $`N`$ every $`Y_N(j)`$ has size $`|V|`$. The limiting set $`Y`$ keeps only the fixed ratios, and is almost surely finite. We use the conditional law of $`Y`$ given $`\mathcal S`$. Its support below means its **atoms of positive conditional probability** among finite subsets of $`\mathcal R`$.

**Theorem 1.** If $`V`$ is minimal under deletion, the conditional support is an antichain. That is, it cannot contain two patterns $`A,B`$ with $`A\subsetneq B`$. If $`V`$ is minimal in size, all patterns in the conditional support have the same cardinality.

Here are consequences, using any nested finite sets $`R_m\uparrow\mathcal R`$ containing $`1`$.

1. Under minimality by deletion the indicators

```math
1_{\{Y_N(j)\cap R_{m_N}\ne\varnothing\}}
```

are structured for $`m_N\to\infty`$ sufficiently slowly along the extraction. In particular, if

```math
|\{j\in J_N : r v_j\in V\}|=o_r(N)
  \qquad\text{for every fixed }r\in\mathcal R\setminus\{1\},
```

then $`1_{\{v_j\in V\}}`$ is structured there.
2. Under minimality in size the functions $`|Y_N(j)\cap R_{m_N}|`$ are approximable to every fixed accuracy in $`L^1`$ by functions of fixed nilmanifold complexity, again for sufficiently slowly growing $`m_N`$. No second moment assumption on the multiplicities is made.

The proof uses the following [local operation](patterns.md#3-a-replacement). Fix a finite pattern $`A`$ and let $`p_A=\Pr(Y=A\mid\mathcal S)`$. Fix finite $`B`$ with $`|B|>|A|`$. Suppose that on a set of positive index measure $`Y\supseteq B`$ and $`p_A>0`$. Then on the extracted subsequence there are $`\gg N`$ distinct indices where one can simultaneously remove the speeds with ratios in $`B`$ and insert the speeds with ratios in $`A`$, omitting duplicates, and still almost cover. If $`A\subset B`$ the operation uses deletions only.

The key is [conditioning on outside counts](../dilation-events/README.md#1-observations). We first include the labels in every fixed rational window of the chosen presentation, so its local sparsity hypothesis on the leftover list is automatic. We then compare all candidate hits on their lines.

## 3. A homogeneous grid

Take $`v_j=g_N j`$ for any positive integer step $`g_N`$, on $`J_N=\{j\in\mathbb Z:1\le j\le CN\}`$. Define $`Y_N,Y,\mathcal S`$ as before, using the corresponding extraction in [the grid proof](linear.md#1-a-coupling-criterion). In this setting $`Y`$ can be infinite and need not have atoms given $`\mathcal S`$. Write $`s`$ for the list of variables generating $`\mathcal S`$.

**Theorem 2.** There is a Borel set of full index measure in the space of $`(s,Y)`$ on which the following conclusions hold for **every** two points $`(s,Y),(s,Y')`$ with the same $`s`$.

* Under minimality by deletion neither pattern is properly contained in the other.
* Under minimality in size,

```math
|Y\setminus Y'|=|Y'\setminus Y|.
```

Both sides may be infinite.

In particular, for every finite block of rational ratios, conditional on $`\mathcal S`$ and the pattern outside the block, the possible patterns on the block form an antichain in the first case and all have equal size in the second. This follows by disintegration since the Borel set above has full conditional probability. For a singleton the selection is determined almost surely by these data under either minimality hypothesis.

The [proof](linear.md) makes changes at many indices even though different ratios can now produce the same label. To keep the last hit on each line it suffices to forbid conflicts on bounded initial segments of the multiples of each integer. A finite matching argument gives the common full-measure set.

## 4. Finite checks

Run the [ratio](check_patterns.py) and [grid](check_linear.py) checks with Python 3.10 or later.

```sh
python3 -IB check_patterns.py
python3 -IB check_linear.py
```

They check the replacement of one pattern by another for all 65,535 nonempty families of patterns on four positions, and the rational index and vertical tests in one translated and one homogeneous example. The grid check covers 242,877 independent choices of operations and tests the matching criterion on every family of subsets of a three-element set. The limiting assertions use the proofs above.
