# A 5.5 percent gain in the Lonely Runner problem

**Computational preprint for independent review** · 16 December 2026

For $`n\ge2`$ runners with distinct positive integer speeds starting beside a stationary observer, we propose that all runners are simultaneously farther than $`0.5275/n`$ from the observer for more than $`10^{-14}`$ of a unit period. That is a 5.5 percent gain over the elementary separation bound. The conjecture asks for $`1/(n+1)`$.

Two implementations pass the numerical checks. The [Lean proof](lean/) establishes the measure bound for every $`n\ge2`$. [Comparison.lean](lean/Gain55/Comparison.lean) proves (34) and the unconditional theorem `LonelyRunner.Gain55.general`. The full argument awaits independent review. AI systems generated the work under human direction.

[PDF](gain55.pdf) · [Source](gain55.md) · [Machine-readable manifest](manifest.json) · [Referee guide](docs/referee-guide.md)

```bash
python3 scripts/check_package.py
bash gain55/verify.sh --check --jobs 8
```

For CUDA, add `--gpu`. To compare the CPU and GPU totals, add `--gpu-audit`.

[Primary checks](gain55/README.md) · [Second implementation](review/README.md) · [Lean proof](lean/README.md) · [Credit](docs/provenance.md) · [MIT for code only](LICENSE)
