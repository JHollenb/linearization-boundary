# The Linearization Boundary

This branch (`tower-paper`) carries the proofs paper with the congruence-tower results integrated, a companion note on the prime 109, and the scripts that check both.

| File | Contents |
|---|---|
| [linearization-boundary-paper.md](linearization-boundary-paper.md) | The main paper: congruence filtrations of symmetries (Section 2), the fidelity law, reduction types and the half-period identity (Section 3), the tower theorem with the trace coordinate, hidden two-dimensional sectors and two phenomena beyond the cyclic subgroup (Section 4), the quadratic linearization trichotomy and entropy characterization (Section 5), the golden map at the real and finite places with the finite-to-continuum limit (Section 6), literature (Section 7), and a concordance with the proof note (Appendix A) |
| [109-and-the-confluence-primes.md](109-and-the-confluence-primes.md) | Why 109 is the running example: the traits T1–T5, the structural family, the search results, and two uniqueness theorems proved for every prime |
| [verification/](verification/) | Exact-arithmetic and dense-operator checks for Sections 2–4, 6.1 and 6.3 of the paper and for the confluence note; the three confluence scripts write JSON receipts to `verification/results/`, and the other four print their checks |
| [cyclotomic/](cyclotomic/) | The cyclotomic companion, from `master` with the manuscript and README of the `standalone-papers` branch (cross-references retargeted to this paper's numbering): the ML-KEM, ML-DSA and Falcon evaluations of Theorem 5.2, Gram and entropy replays, the comparison with Anthropic's first lattice paper, and the Lean formalization |
| [linearization-boundary-outline.md](linearization-boundary-outline.md) | The original outline of the paper, kept as a record |

The paper is a rewrite of the draft at commit `c2b9822`, and it includes the two results added on the `standalone-papers` branch (the continuum limit, Theorem 6.2, and the graph-mass remark, Remark 5.4); Appendix A maps that branch's numbering to this one. The general results of Sections 2–4 are proved in full in the long-form proof note in the research repository (`research/papers/mathematics-of-hidden-information/golden-clock-fidelity-and-sl2-generation.md`), and Appendix A of the paper maps each result to it.

To rerun the checks:

```bash
cd verification
python3 symmetry_survival_check.py
python3 golden_clock_fidelity_check.py
python3 tower_extensions_check.py
python3 continuum_limit_check.py
python3 confluence_prime_search.py
python3 confluence_family_growth.py
python3 confluence_clock_data.py   # reads the receipt written by confluence_family_growth.py
```

Each script needs only `numpy` and `sympy` and finishes in about a minute on a laptop.
