# Spatial-tail intensities restrict exactly to every finite-prime ball

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

The [disclosure theorem](../forecast/disclosure.md) gives conditional independence of distinct real times in a marked return process once its spatial tail is supplied. Here we show that on any ball for a normalized finite coordinate the entire conditional intensity can be recovered from the tail **of that ball alone**. The proof compares squared atom masses. No entropy bound is required.

## 1. The hypotheses

Take the stationary cluster process $`X`$ of [Entropy §1](../entropy/README.md#1-the-process), with the exact factorial pair measure at distinct times and domination of the raw root intensity by $`ds\,\sigma(d\ell)\,da`$. It is invariant under the positive rational dilations multiplying real time $`s`$ and finite coordinates $`a`$ by the same scalar. Fix a prime $`p`$ as there, with speed label $`u\in\mathbb Z_p\setminus\{0\}`$ and a common value

```math
\lambda(C)=a_p/u
```

over all roots $`(\ell,a)`$ in a cluster $`C`$. The law is invariant under finite shears changing $`a_p`$ to $`a_p+b u`$ for any $`b\in\mathbb Q_p`$. Thus each shear translates $`\lambda`$ by $`b`$. We impose **none** of the entropy assumptions of [the earlier theorem](../entropy/README.md#2-the-entropy-theorem).

For a nonempty $`p`$-adic ball $`B`$ of finite Haar measure let $`X_B`$ be the process restricted to $`\lambda\in B`$, retaining the entire marks. Use also $`B=\mathbb Q_p`$ for the full process. Let $`\mathcal T_B`$ be its spatial tail, the intersection of the completed sigma fields outside increasing bounded real time and finite mark windows exhausting the space. Set

```math
\Theta_B=\mathbb E[X_B\mid\mathcal T_B].
```

In particular $`\Theta_{\mathbb Q_p}`$ is the conditional intensity given the full spatial tail.

## 2. Result

**Theorem.** Simultaneously for every ball $`B`$,

```math
\boxed{\qquad
  \Theta_{\mathbb Q_p}(ds,dC)\,\mathbf1_{\{\lambda(C)\in B\}}
  =\Theta_B(ds,dC)\quad\text{almost surely}.
  \qquad}
```

At each time atom of the full conditional intensity all possible cluster marks have a single common value of $`\lambda`$, up to the conditional null set. Given the full spatial tail, disjoint $`\lambda`$-balls carry independent processes. For a fixed ball its conditional law given that field equals its conditional law given its own tail. In particular, for any countable partition of the finite-prime line into balls, the join of their spatial tails is the entire spatial tail modulo null sets.

No conclusion that the different balls' tails are unconditionally independent is intended. The question whether this spatial tail always equals the remote real past remains separate.

## 3. Proof and consequences

* [Squared time atoms](squares.md) proves the equality for every finite nesting and identifies the value at the full process.
* [Separated valuations](separated.md) gives a conditional independence consequence for an additional process fixed by finite shears. In particular a lower valuation class needs no information from any class of much larger valuations once its own tail is known.

## 4. Checks

Run the following finite checks with Python 3.10 or later and assertions enabled.

```sh
for f in check_*.py
do
    echo "$f"
    python3 -IB "$f" || exit 1
done
```
