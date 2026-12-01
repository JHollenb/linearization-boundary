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
- [The Linearization Boundary](../linearization-boundary-paper.md) is the standalone theory paper. It proves the congruence, metaplectic fidelity, polarization, entropy, and continuum results cited by the response.
- [109 and the Confluence Primes](../109-and-the-confluence-primes.md) explains the golden prime example and proves the two uniqueness results.
- [Extension summary](EXTENSION_SUMMARY.md) provides the full entropy and phase-kickback tables, confluence-prime lists, and Lean statement audit.

The parameter-ring calculations concern specified phase ensembles. The spectral acquisition results are finite simulations with explicit access assumptions and resource limits.
