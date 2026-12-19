# Finite checks

[Main results and proof index](README.md)

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_centers.py
python3 -IB check_conditional.py
```

These computations test finite identities and estimates. They do not prove the limiting process assertions.

## Shared centers

[The center check](check_centers.py) uses the two slow labels $`1,2`$ and all 254 ordered nonempty bipartitions of the eight labels $`3,4,6,8,9,10,12,15`$. It computes ordinary elected lengths on each sublist and integrates distinct hit counts over the circle using a common exact mesh of all interval endpoints. In all 254 cases the gain when adding $`H`$ is strictly less than its internal total. On 191 partitions the presence of the slow labels strictly lowers the gain. An ordinary miss and a miss by the original winners differ strictly on 202 partitions. All 32,766 cells check the necessary event from [the proof of (3)](election.md#3-keeping-the-original-winners).

For $`d=1,\ldots,7`$ it checks 7,420 marks at times assigned to the first list by the reduced numerator and gcd rule, including 840 times carrying a mark from the second list too. The final test checks the permutations of child balls under division and their action on 4,650 omitted children.

## Information conditional on another observation

[The conditional information check](check_conditional.py) uses independent binary red and green words, an independent conditioning bit, a word-dependent common bit and up to three further observation words. It checks conditional independence of the colors and three finite-word inequalities from [the proof of (6)](entropy.md#3-a-red-point-in-one-child) in 144 finite laws. For the first inequality it sums the single-position terms even when they have different laws. It uses exact rational arithmetic by exponentiating each entropy multiplied by the sample size.
