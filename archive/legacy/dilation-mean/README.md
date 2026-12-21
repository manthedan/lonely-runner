# A strict lower bound on sparse winning mass

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

At radius $`1/N`$ the return intervals of at most $`N`$ speeds have total length at most two. At shared centers only the longest interval is needed. Suppose the speeds almost cover, with few speeds on each short grid. We show that under pair and energy hypotheses on the sparse remainder, **more than one unit of winning length must come from that remainder**. The other speeds may be arbitrary selections in generalized arithmetic progressions.

## 1. The theorem

Let $`N\to\infty`$ and let $`V=S\sqcup W`$ contain at most $`N`$ distinct positive integers of size at most $`N^C`$ for some fixed $`C`$. Assume that at uniform time $`t`$ modulo one,

```math
p_N(V)=\Pr_t(\|vt\|>1/N\text{ for every }v\in V)\longrightarrow0.
```

Here $`\|x\|`$ is distance to an integer. Suppose that for every fixed $`A>0`$,

```math
\sup_{g\in\mathbb Z_{>0}}|V\cap g[AN]|=o_A(N),
```

where $`g[L]`$ consists of $`gi`$ for integers $`1\le i\le L`$.

* For each $`\epsilon>0`$ all but at most $`\epsilon N`$ labels in $`S`$ lie in boundedly many generalized arithmetic progressions of bounded rank and volume $`O(N)`$, with constants depending on $`\epsilon`$. We allow repeated representations as in [Progressions](../progressions/README.md#results). It suffices to have these approximations on a further subsequence of every subsequence.
* On $`W`$ alone assume

```math
\begin{aligned}
  E_+(W)&=\#\{(a,b,c,d)\in W^4:a+b=c+d\}=o(N^3),\\
  \#\{(v,w)\in W^2:H(v,w)<N^{b-\eta_N}\}&=o(N^2),
    \qquad H(v,w)=\max(v,w)/\gcd(v,w),
\end{aligned}
```

for some $`\eta_N\to0`$. Here $`b=2.709974204\ldots`$ is the [fourth-stage exponent](../fourth-stage/README.md#1-weighted-triples).

At a rational center $`n/v`$ the least speed in a list $`U`$ having that center wins. Its interval has radius $`1/(Nv)`$. Write $`\omega_v(U)`$ for the fraction of numerators modulo $`v`$ won at $`v`$ in $`U`$, and put

```math
M_U(D)=\frac2N\sum_{v\in D}\omega_v(U)
  \qquad (D\subseteq U).
```

**Theorem.** Under these assumptions,

```math
\boxed{\liminf_N M_V(W)=\liminf_N M_W(W)>1.}
```

In particular $`\liminf_N|W|/N>1/2`$. Along every subsequence with $`M_V(W)\to m`$, every limiting winning mass $`t_0`$ of $`S`$, whether elected in $`S`$ or in $`V`$, satisfies

```math
t_0\le2-m<1.
```

Indeed $`M_S(S)\le2|S|/N\le2-M_W(W)`$. This bound holds for every admissible structural selection $`S`$. The strict margin may depend on the sequence.

## 2. Proof map

* [Prime dilations](mean.md) proves the lower bound one and the equality of the two lower limits. Choose many fixed primes with little loss from coincident centers when their dilates of $`W`$ are combined. The [conditional moment theorem](../joint-moments/README.md#1-statement), with [the fourth-stage threshold](../fourth-stage/applications.md#2-conditional-moments), then gives a small conditional mean absolute deviation for the average sparse count. A [horizontal lattice test](../progressions/horizontal.md) gives positive probability that every dilated time misses $`S`$. On this event almost coverage forces every sparse count to be positive.
* [A second observation](strict.md) rules out equality. A small shift creates sparse departures of positive limiting mean. On the common absence event either there are excess hits already or the departures need replacements. We bound the replacement terms by conditional second moments and the [mixed first moment](../level-pairs/two.md#2-the-mixed-input-in-a-translated-layer). Using two finite collections of structural labels lets us fix the shift before choosing the number of dilations.

## 3. Finite checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_dilations.py
```

The [script](check_dilations.py) checks 257 speed lists, 2,570 prime pairs, 41,216 common centers and 514 merged elections. The horizontal test checks cover 20,120 vertical residues and 2,268 error bounds. The final check covers 83,581 departure inequalities. These finite checks are separate from the limiting arguments.
