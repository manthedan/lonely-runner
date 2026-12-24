# Wave 73B

Both results are **AI-audited**. They concern a strict majority in the highest three 2-adic valuation levels.

* **Both endpoints close.** At k=19,20 neither outsider orbit covers through 1024. The proof tests coverage at 512 and necessary conditions at 1024 on the same binary lifts, then checks every surviving lift exactly. Continuous strict clearance follows for every even k≥16. The original two protected shells can still be covered at k=20. In fact any finite collection of rational times with dyadic denominator parts at most 512 admits a covering example.
* **Every odd k from 17 through 8,589,934,591 closes.** The replay checks 1,193 terminal integers between prefix refinements. Only nine of the 72 old prefixes have descendants at depth 32, where 117 cells survive. Whether those cells permit continuous failure remains open.

Run `python3 -OB native/replays/wave73b/verify.py` from the root. It uses up to 14 worker processes. Check `sha256sum -c manifest.sha256` in this directory.
