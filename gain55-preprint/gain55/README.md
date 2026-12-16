# Primary verification programs

This directory contains the finite calculations for the [5.5 percent computational preprint](../gain55.md). They certify explicit inequalities under the reductions in the paper. They do not search over proposed counterexamples or verify the full theorem in a proof assistant.

## Run

From the directory containing the paper, use

```bash
bash gain55/verify.sh --check
```

Without `--check`, the same script writes the complete transcript to standard output. With `--check`, any difference from [results.txt](results.txt) fails the command. The script builds in a temporary directory. It needs Bash, Python 3.10 or later and a C++ compiler with signed 128-bit integer support and the `-ftrapv` flag. We tested GCC 13.3 and Clang 22.1 on Linux. The script uses four workers by default.

```bash
bash gain55/verify.sh --check --jobs 8
CXX=clang++ OPENMP=0 bash gain55/verify.sh --check --jobs 8
```

With `--jobs N`, [parallel.py](parallel.py) shares up to N workers across the profile, lattice and rectangle checks. Each compiled task uses one thread. The collector checks each size from 9 through 2215 in each lattice calculation and every rectangle exactly once, then restores transcript order. With `--check`, it also compares the [SHA-256](lattice.sha256) of all 13,242 unrounded lattice totals. This works with `OPENMP=0`. The parallel build uses inline signed overflow traps where supported.

Without `--jobs`, the stages run in sequence. `OMP_NUM_THREADS` sets the OpenMP and Python pool sizes. `OPENMP=0` omits OpenMP at compile time. The standard run uses no third-party Python libraries or network access. Run with assertions enabled. Python optimization and C++ builds with `NDEBUG` are rejected by the individual checkers.

### Optional NVIDIA GPU

```bash
bash gain55/verify.sh --check --jobs 12 --gpu
bash gain55/verify.sh --check --jobs 12 --gpu-audit
```

`--gpu` uses [lattice.cu](lattice.cu) for the finite sums in (20a,b). `--gpu-audit` also recomputes them on the CPU and checks equality before rounding. Every other check stays on the CPU. Both commands require an NVIDIA GPU and `nvcc` with `-arch=native` support. Set `NVCC` to select an executable. Failure to compile or run CUDA stops the check.

Each row of the hash input consists of the size, five mixed sums and the low numerator in decimal, separated by single spaces and terminated by LF. The GPU counts the admissible divisors per mixed pair and uses integer rank selection for the first low maximization. The host sorts the low row totals for the second. The source gives range bounds for the device operations. Python checks the final inequalities with unbounded integers.

## Read the calculations

| Input or program | Role in the paper |
|---|---|
| [data.py](data.py) | Gives the profile ordinates and constants for (6), (7), (16) and (18) in millionths. It emits both lattice profiles in hundred-thousandths and checks divisibility before rescaling. |
| [profiles.py](profiles.py) | Proves the exterior comparisons of §9 using exact rational bounds on the quantiles and their integrals. Supplies 19 tests to the compiled checker. |
| [profiles.cpp](profiles.cpp) | Subdivides each bounded region into cells. Checks vertex residuals and the interiors of rising edges by rational comparisons. |
| [grids.cpp](grids.cpp) | Checks (20b) in five columns, including the continuous transport over residues modulo six. |
| [low.cpp](low.cpp) | Checks (20a) by optimizing first over partner weights and then over primary weights. |
| [boxes.txt](boxes.txt) | Supplies the 472 rectangles and the parameters in §8. The first ten integers have the units specified there. The remaining entries are the small-prime exponents in thousandths, ordered by prime. Geometry alone excludes nine rows. |
| [scalar.py](scalar.py) | Checks the charge and slope bounds, prime caps, mass restrictions, rectangle coverage and Euler product estimates in §§5–8. All transcendental bounds use directed integer arithmetic. |

The script uses signed overflow traps in C++ and arbitrary-size Python integers. No search for good parameters needs to be rerun. Every supplied choice must pass its inequalities. Each line in the final table of [results.txt](results.txt) corresponds to one line of [boxes.txt](boxes.txt), in order.

### Reading the transcript

In the profile section, `type 0` and `type 1` are the joint tests with the two payment rules, `type 2` is the shifted test for primes 11 through 47, and `type 3` and `type 4` are the main and auxiliary profiles. The printed `knots` count is the number of equal subintervals between knots. The points count incidences with lines. One point can appear on more than one line.

The mixed-grid columns 0 through 3 use the four prices in the order of (20b). Column 4 uses the auxiliary profile. The lines marked `factor /N` give the required finite-size corrections, rounded up in hundred-thousandths. Each must be at most 5000 in those units. The continuous bounds are printed in millionths.

The final table gives the four rectangle endpoints, the lower comparison, the upper comparison and their difference, all in millionths. A dash marks a rectangle excluded by geometry. See [the second implementation](../review/README.md) for a separate way to check the computations.
