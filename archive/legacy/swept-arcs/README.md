# An averaged displacement test for progression components

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

## 1. A positive miss probability

Take $`|V|\le N`$ distinct positive integer speeds and write $`V=G\sqcup W`$. Suppose there are fixed $`\mu>8/3`$ and $`\kappa>0`$ with

```math
v=N^{\mu+o(1)},\qquad (v,v')\le N^{o(1)}
  \quad(v,v'\in V,\ v\ne v')
```

uniformly, after division by a common integer if desired. Parentheses denote gcd. For the ordered additive energy $`E(S)=\#\{a+b=c+d:\ a,b,c,d\in S\}`$ assume

```math
E(W)\le N^{3-\kappa},\qquad E(G)=o(N^3).
```

Suppose $`G`$ lies in a union of $`N^{o(1)}`$ generalized arithmetic progressions, each of bounded rank and volume at most $`N^{1+o(1)}`$ uniformly. These can be translated and need not be proper.

Give each label an arc $`A_v`$ of the circle, of length $`m_v`$, with $`\sum_v m_v\le2`$. For $`v\in W`$ allow arbitrary positions and $`m_v\le N^{-1+o(1)}`$ uniformly. For $`v\in G`$ require the arcs to be contained in $`[-K/N,K/N]`$ modulo one for a fixed $`K>0`$.

**Theorem 1.** For uniform time modulo one,

```math
\liminf_{N\to\infty}\Pr(vt\notin A_v\text{ for all }v\in V)
  >10^{-16}.
```

If $`W`$ is empty, the same conclusion holds for every fixed finite $`\mu>2`$.

In particular the result applies to the original target $`\|vt\|\le1/N`$ and makes no restriction on how fast the progression speeds are relative to the rest beyond the common exponent hypothesis. A common translation of time is also immaterial. The hypotheses on additive energy, representation by progressions and pair gcds remain substantial restrictions.

## 2. Proof and checks

The [two-list calculation](../color-prices/README.md) isolates the possibility of a large contribution from nonzero integer levels in simultaneous hits with displaced target arcs. We average one multiplier of all time displacements. Nonzero levels at relation height $`M`$ can now be charged at average cost $`O(1/N^3)`$ per triple even when $`M/N`$ is small. The [linear-size progression inverse](../planar-density/README.md#1-integer-labels) makes their total negligible.

1. [A shift for finitely many tests](levels.md) gives a product bound for scores on triples of progression labels. Its arithmetic range is $`\mu>2`$.
2. [The perturbed mesh](mesh.md) applies this bound to the [quadratic certificate](../color-prices/prices.md#1-the-test-and-the-prices). The mixed moment estimates are needed only if $`W`$ is present.

Run [the check](check.py) with Python 3.10 or newer and assertions enabled.

```sh
python3 -IB check.py
```

It integrates a finite family of interval sweeps in rational arithmetic, tests the last-departure charge on all four-label contiguous hit patterns at five mesh times with both list assignments, and checks the final comparison. These finite tests complement the mathematical arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
