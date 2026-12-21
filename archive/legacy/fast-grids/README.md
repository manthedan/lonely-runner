# When three sparse grids leave a fast progression list

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

When two intervals cover a change from one type of hit to another, we can look just beyond the other end of one of them. Coverage there can require a third hit. This gives an obstruction to almost coverage by three sparse grids together with speeds selected from arbitrary progressions of bounded rank.

## 1. Result

For a list $`V`$ of at most $`N`$ distinct positive integer speeds let

```math
p_N(V)=\Pr_{\theta\bmod 1}(\|v\theta\|>1/N\text{ for all }v\in V),
```

where $`\theta`$ is uniform and $`\|\cdot\|`$ measures distance to the nearest integer. An almost cover has $`p_N(V)\to0`$. A grid of length $`L`$ has the form $`g[L]=\{gj:1\le j\le L,\ j\in\mathbb Z\}`$ with a positive integral step. A list is tight in progressions if for every $`\epsilon>0`$ there is a fixed $`C`$ such that eventually all but $`\epsilon N`$ labels are in a union of at most $`C`$ generalized arithmetic progressions of rank at most $`C`$ and volume at most $`CN`$. Volume counts the parameter tuples. Offsets and steps are arbitrary integers.

**Theorem.** Suppose $`V=W\sqcup R`$ has the following properties.

* $`W`$ lies on three grids of length $`N^{4/3+o(1)}`$, with arbitrary steps and overlaps. It is sparse, meaning that its ordered additive energy $`\#\{(a,b,c,d)\in W^4:a+b=c+d\}`$ is $`o(N^3)`$.
* $`R`$ is tight in progressions. Write $`R=L\sqcup D`$, where $`L`$ is tight in rank-one progressions, including translates. Either part can be empty.
* For some $`\tau=\tau_N\ge0`$ we have

```math
\frac{2|R|}{N}+\sum_{v\in W}\min(\tau v,2/N)\le\frac25+o(1),
  \qquad \sum_{v\in D}(2/N-\tau v)_+=o(1). \tag{1}
```

Then $`\liminf_N p_N(V)>0`$. There is no bound on the maximum speed.

Each hit interval for speed $`v`$ has length $`2/(Nv)`$, and $`(2/N-\tau v)_+`$ is the total length remaining after shortening each by $`\tau`$. When $`L`$ is empty, one can take the displacement where the sum of the losses $`\min(\tau v,2/N)`$ over **all** labels is $`2/5`$. If almost coverage holds, a positive amount of the progression list must then survive this shortening. For example, if every speed in $`D`$ is at least $`B`$, it suffices for exclusion that $`2|R|/N+2\sum_{v\in W}v/(NB)\le2/5+o(1)`$, by using $`\tau=2/(NB)`$.

The [result for two grids](../palm-exterior/README.md#2-application-to-almost-covers) needs no speed condition and gives a single-grid conclusion. For three sparse grids the [translated case](../relative-affine/conclusion.md#4-three-sparse-grids) also works without this condition. Here $`D`$ can have positive density and genuinely higher horizontal dimension. The theorem leaves open what happens when the higher-dimensional intervals persist at this scale.

## 2. Argument

1. [The limiting counts](counts.md) give conditional pair estimates and two different mixed third moments. We need no third moment for three separate sparse grids.
2. [Charging changes of interval](changes.md) uses the other endpoint for a transition involving both lists. For two progression intervals we condition by a departure and use a square involving the sparse count.
3. [The probability comparison](balance.md) uses different estimates according to how much of the loss the progression list pays.

## 3. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_small.py
python3 -IB check_tree.py
```

The [small-loss script](check_small.py) verifies a subdivision with 5,628 leaves including discarded cells. The [tree script](check_tree.py) checks three parameter intervals and two rational integral bounds. See [the certificate](balance.md#3-exact-verification) for the connection to the probability estimates. These checks do not formalize the limiting arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
