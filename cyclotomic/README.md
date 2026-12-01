# Cyclotomic Observer Suite

Twelve reproducible experiments on finite observations in cyclotomic rings. They cover quadratic-phase discrimination, special linear congruence towers, relative norms and Fourier shell ranks, class numbers, golden-map overlaps, modular Gram recovery, Stickelberger indices, lag acquisition from simulated spectra, the maximal real subfield tower, Fourier entropy, phase kickback, and confluence primes.

## Run the experiments

Install [uv](https://docs.astral.sh/uv/) and run from this `cyclotomic/` directory.

```sh
uv run --locked python run_all.py
```

The runner writes twelve JSON receipts and regenerates the [results summary](receipts/SUMMARY.md). The [original specification results](receipts/original-specification/SUMMARY.md) record the initial tests and the three predictions that failed.

## Papers and evidence

- [Cyclotomic Lattice Readout](MANUSCRIPT.md) is the current response to Anthropic’s first lattice paper. It contains the comparison, experiment analysis, and scope of the Lean checks.
- [Precision-Filtered Symmetries, Ultrametric Metaplectic Clocks, and the Quadratic Linearization Trichotomy](../linearization-boundary-paper.md) is the main theory paper. It proves the congruence, metaplectic fidelity, polarization, entropy, and continuum results cited by the response.
- [Extension summary](EXTENSION_SUMMARY.md) provides the full entropy and phase-kickback tables, confluence-prime lists, and Lean statement audit.
- [Seeing What Single Measurements Miss in Post-Quantum Rings](2026-11-30-cyclotomic-observer-geometry-blog.md) introduces the initial experiments.
- [Earlier cyclotomic manuscript](Multi-Copy_Phase_Linearization__Congruence-Tower_Obstructions__and_Iwasawa_Boundaries_in_Power-of-Two_Cyclotomic_Rings.md) and its [TeX version](cyclotomic_observer_geometry.tex) preserve the earlier nine-experiment account.

The parameter-ring calculations concern specified phase ensembles. The spectral acquisition results are finite simulations with explicit access assumptions and resource limits.
