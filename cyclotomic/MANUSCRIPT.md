# Cyclotomic Lattice Readout: A Response to Anthropic’s Integral and Module Lattice Algorithms

Jacob Hollenbeck

November 30, 2026

## Abstract

Anthropic’s *Galactic quasi-polynomial quantum algorithms for integral and module lattices* uses hidden isometries at dyadic precision and a recursion through maximal real cyclotomic subfields. We examine three points of contact with finite readout. Exact fixtures reproduce the adjoint involutions in the rank-two example and distinguish a trivial scalar center from a trivial Gram fiber in rank three. In the maximal real tower, two displaced norm reads recover the relative coordinates hidden by one read. Finally, a two-copy Fourier circuit reads an exact Gram graph from supplied odd-modulus quadratic phases, while Gaussian models of the class state retain positive conditional entropy even after two tag postselections. The resulting comparison isolates the missing input conversion between the class-state procedure and a quadratic-phase readout.

## 1. The Comparison

We compare with Anthropic’s first lattice paper. Its input is a lattice and its algorithmic resources include preparation of the class state. Our inputs are explicit congruence matrices, relative norm probes, or stipulated quantum preparations. The general polarization, graph, and entropy theorems are proved in the main paper of this repository, *Congruence Filtrations, Ultrametric Return Fidelity, and the Quadratic Linearization Trichotomy*. Here we identify which hypotheses hold on the published constructions and record the resulting finite tests. [Anthropic Paper 1](https://github.com/anthropics/formal-math/blob/44431b0b294e191241f480adc840c811fda1f44e/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf) · [Main paper, Section 5](../linearization-boundary-paper.md#5-the-quadratic-linearization-trichotomy)

| Paper 1 construction | Extension or control in this paper |
|---|---|
| Proposition 2.1, Definition 2.4, Lemma 2.5, and Example 2.7 | Verify the hidden dyadic involutions and compare scalar and noncentral Gram fibers across ranks. |
| Definition 3.4, Construction 4.3, and Theorem 4.11 | Distinguish the class state, an odd-modulus tagged Gaussian model, and supplied access to a quadratic form. |
| Definition 15.1, Lemmas 15.2–15.3, and §23 | Verify the real-field trace and prime structure and add a two-offset relative-norm read in the same fields. |
| §§9.6 and 10.3 | Certify finite non-Galois controls and the non-semistable canonical-filtration example. |

## 2. Hidden Involutions and Gram Fibers

Paper 1 writes the adjoint group law as $`x*y=x+y+2xGy`$ on matrices modulo $`2^{\kappa-1}`$, where $`G`$ is the chosen Gram matrix. This law comes from composing endomorphisms of the form $`I+2X`$. Their squares are congruent to $`I`$ modulo 4. For finite integral isometries, Minkowski’s torsion obstruction makes the square the identity. The resulting subgroup can be elementary abelian inside a nonabelian ambient group. Our rank-two fixture uses the matrix from Example 2.7 and reproduces its four classes, including the identity. The rank-three case is an additional control. [Paper 1, §2](https://github.com/anthropics/formal-math/blob/44431b0b294e191241f480adc840c811fda1f44e/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf) · [Adjoint-group receipt](receipts/exp2_slr_congruence_tower.json)

| Fixture | Ambient group order | Integral isometries | Hidden subgroup order | Elements of order two |
|---|---:|---:|---:|---:|
| Paper 1, Example 2.7 | 256 | 8 | 4 | 3 |
| Rank-three unimodular control | 262,144 | 48 | 8 | 7 |

A center calculation explains which ambiguities disappear when rank changes. Commuting with the elementary transvections forces a central matrix in $`\mathrm{SL}_r(\mathbb Z/2^e\mathbb Z)`$ to be scalar, so the center consists of $`uI_r`$ with $`u^r=1`$. For $`e\ge3`$ the unit group is $`C_2\times C_{2^{e-2}}`$. The rank-two center has size four, the rank-three center is trivial, and the rank-four center has size eight for $`e\ge4`$. Central scalars preserve $`B^{\mathsf T}B`$ for invertible $`B`$ exactly when $`u^2=1`$. At rank three, a noncentral orthogonal multiplier still preserves the Gram matrix. The exact fixtures give a direct distinction between projective ambiguity and Gram ambiguity. [Scalar lift and Gram-fiber receipt](receipts/exp7_bridge2_cdw_obstructions.json)

For the golden matrix $`C=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)`$, $`C^3=8C-3I`$ gives order three modulo 2 and a first scalar return $`(1+2^{e-1})I`$ at $`3\cdot2^{e-3}`$ for $`e\ge3`$. To see the depth dependence, write $`C^{3j}=aI+bC`$. Squaring changes $`b`$ to $`b(2a+3b)`$ and raises its valuation by one when $`a`$ is odd and $`8\mid b`$. Odd powers preserve this valuation, since their leading off-diagonal coefficient is multiplied by an odd integer. Thus the scalar return first occurs when $`v_2(b)\ge e`$. It is the indicated half-turn because $`C^3=I+4D`$ with $`D\equiv I\pmod2`$, so each successive square raises its leading level by one. The first identity return is twice as late. [Depth and matrix-order checks](receipts/SUMMARY.md#2-special-linear-congruence-towers)

A related threshold occurs in the local cyclotomic tower. Let $`\pi=1-\zeta_{2^k}`$ and $`d=v_\pi(2)=2^{k-1}`$. For principal congruence subgroups of $`\mathrm{SL}_r`$ in the completion at $`\pi`$, $`\Gamma_m/\Gamma_{m+1}`$ identifies with $`\mathfrak{sl}_r(\mathbb F_2)`$ through the leading coefficient. A trace-zero residue lifts by correcting one row of its lift by the inverse determinant at level $`m+1`$. In

```math
(I+\pi^m A)^2=I+2\pi^m A+\pi^{2m}A^2
```

the last term lies above the first nonzero linear layer for $`m\ge d+1`$. Squaring then sends $`\Gamma_m/\Gamma_{m+1}`$ isomorphically to $`\Gamma_{m+d}/\Gamma_{m+d+1}`$ by multiplication by the residue of $`2/\pi^d`$. At $`m=d`$ both terms contribute to the same layer. The checked thresholds for $`k=2,3,4`$ are $`3,5,9`$. The quotient $`\Gamma_m/\Gamma_{m+d}`$ contains $`d`$ adjacent layers and has order $`2^{d(r^2-1)}`$. [Ramified lifting receipt](receipts/exp2_slr_congruence_tower.json)

## 3. Two Relative Norm Reads in the Maximal Real Tower

Paper 1 develops the maximal real tower $`\mathcal O_N=\mathbb Z[\zeta_{4N}+\zeta_{4N}^{-1}]`$ in §15 and uses restriction of scalars for the recursive lattice step in §23. Put $`\theta_j=\zeta_{4N}^{\,j}+\zeta_{4N}^{-j}`$ for $`j\ge1`$ and $`\theta_0=1`$. The fixtures at $`N=2,4,8`$ reproduce the normalized trace diagonal $`(1,2,\ldots,2)`$, its dual basis, and the norm-two prime $`(2-\theta_1)`$. They also check the minimal polynomials of $`\theta_1`$ by the Chebyshev identity used in Lemma 15.3. [Paper 1, §§15 and 23](https://github.com/anthropics/formal-math/blob/44431b0b294e191241f480adc840c811fda1f44e/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf) · [Exact trace and prime checks](receipts/exp9_maximal_real_tower.json)

The extension is an extra read in the same fields. Write $`\tau`$ for the involution of the relative step, so $`\tau(\theta_1)=-\theta_1`$ and $`\theta_1^2=2+\theta_2`$. A nonzero known offset $`h`$ gives the displaced norm read

```math
B_h(x)=N_{\mathrm{rel}}(x+h)-N_{\mathrm{rel}}(x)-N_{\mathrm{rel}}(h)
      =\operatorname{Tr}_{\mathrm{rel}}(x\tau(h)).
```

If $`x\tau(h)=a+\theta_1b`$, the pair $`(h,\theta_1 h)`$ returns $`(2a,-2(2+\theta_2)b)`$. Both relative coordinates are determined in the fraction field, and a single read has integral kernel $`\mathcal O_N\cap h\,E_{N/2}\theta_1`$, where $`E_{N/2}`$ is the lower fraction field. This is the concrete displaced polarization law of the main paper (Lemma 5.1 and Section 5.3). All 68 scalar cases in the three real fields reconstruct exactly. [Displaced polarization proof](../linearization-boundary-paper.md#53-conjugate-pairs-and-displaced-quadrature) · [Maximal real fixtures](receipts/SUMMARY.md#9-maximal-real-subfield-tower)

The relative cyclotomic extension with trace-zero coordinate $`X`$ gives the analogous pair $`(h,Xh)`$. The first read vanishes in 36 of 192 scalar fixtures, and the pair reconstructs all 192. The trace-dual lattice of the relative different gives the precision bound used for the modular Gram checks. The associated Fourier-shell experiment gives a concrete comparison between refining one embedding and adding a conjugate read. On the chosen 80-mode octic shell modulo $`17^e`$, one embedding at $`e=3`$ has rank 72 and two embeddings at $`e=2`$ have rank 80. These ranks concern the selected finite modes. The two-offset recovery is a statement about explicit norm reads, while the recursive lattice algorithm in Paper 1 uses the canonical filtration. [Relative descent and shell receipts](receipts/exp3_dyadic_descent.json)

## 4. The Class-State Interface

Definition 3.4 superposes dual-lattice bases $`B`$ and full-rank Hermite-normal-form matrices $`T`$, with truncated real weights determined by the Gram form and $`T`$. Its orthogonal labels record the basis class $`B\bmod 2^\kappa J`$, the full $`\operatorname{Gram}(B)`$, and $`T`$. Construction 4.3 uses copies in subgroup-state conversion. Theorem 4.11 bounds applications of the preparation circuit by $`N=2\mu w^{\kappa-2}`$. In the numerical example of §8 with $`m=1024`$, the paper gives $`N\approx2^{841}`$ and estimates about $`N/2\approx2^{840}`$ class-state preparations per execution of the indicated decoder circuit. [Paper 1, Definition 3.4, §§4 and 8](https://github.com/anthropics/formal-math/blob/44431b0b294e191241f480adc840c811fda1f44e/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf)

Our finite tests compare three inputs. A supplied quadratic phase has uniform magnitudes and encodes a symmetric matrix in relative phase. An odd-modulus Gaussian has an amplitude envelope and can carry explicit squared-norm tags. The native class state has dyadic precision and the basis, Gram, and auxiliary labels above. The first two permit a controlled test of the same odd-modulus circuit. A mapping from the third input to the first would need to be supplied as a separate reduction. [Scope of the conversion controls](EXTENSION_SUMMARY.md#5-scope-of-the-conclusions)

### 4.1 Prepared Phase and Oracle Controls

With a supplied flat quadratic phase and perfect additive pairing, the two-copy change $`T_{\zeta_4}`$ followed by a partial inverse Fourier transform gives the graph of the modular Gram form. Independent graph shots identify it when their first coordinates span in every CRT factor. For instance, two shots at rank two over $`\mathbb F_5\times\mathbb F_5`$ span with probability $`9216/15625`$. Each shot costs two preparations. All seven replay fixtures recover the tested modular matrices or singular kernels, with largest graph-vector residual $`4.30\times10^{-16}`$ on a $`43{,}046{,}721`$-coordinate two-copy state. The Hermitian fixtures use conjugate copies. Identical-copy Hermitian controls have distances $`1.33333`$ and $`1.38564`$ from the target graphs. [Gram sampling law](../linearization-boundary-paper.md#52-odd-modulus-recovery) · [Gram replay](receipts/exp6_bridge1_gram_linearization.json)

The scalar discrimination benchmarks evaluate the optimal measurement on **specified phase ensembles** with the given ring parameters. The second copy changes the ensemble’s distinguishability. The invertible change of variables exposes the product counts used in the calculation. [Scalar quadratic-phase receipt](receipts/exp1_two_copy_phase.json)

| Ring parameters | CRT slots | One-copy success | Two-copy success |
|---|---:|---:|---:|
| $`(n,q)=(256,3329)`$, ML-KEM | 128 | $`2.9388\times10^{-39}`$ | $`0.9999980183`$ |
| $`(256,8380417)`$, ML-DSA | 256 | $`8.6364\times10^{-78}`$ | $`0.9999947589`$ |
| $`(512,12289)`$, Falcon-512 | 512 | $`7.7203\times10^{-155}`$ | $`0.9928773198`$ |

The positive access control supplies the additive oracle for $`u\mapsto u^{\mathsf T} S u`$ directly. A character eigenstate on its target leaves the ancilla factored and inserts the quadratic phase in one query. The subsequent two-copy read passes the graph test. This query count assumes the oracle as input. The cost of obtaining such access to a Gram form from a class state is the unresolved step. [Oracle and graph receipt](receipts/exp11_phase_kickback_audit.json)

### 4.2 Gaussian Amplitudes and Tag Removal

The Gaussian control in exp6 retains $`2.958112`$ bits of conditional entropy. A separate $`q=5`$ squared-norm-tagged toy retains $`4.383282`$ bits, compared with $`1.82\times10^{-30}`$ bits for its matched phase control. One active tag sector of the toy has four occupied entries in a pre-Fourier row of length 25. The support bound alone gives that normalized sector a positive entropy, and the tag weight enters the conditional mixture bound. [Conditional entropy theorem](../linearization-boundary-paper.md#54-the-conditional-entropy-boundary) · [Tagged row and phase control](receipts/SUMMARY.md#class-state-style-control)

Exp10 sweeps $`q\in\{3,5,13,17\}`$ and $`r\in\{1,2\}`$. Tagged rank-two panels at $`q=13,17`$ report the exact $`A=0`$ slice. The other tagged panels cover all outcomes using symmetry orbits. Gaussian support and modulus determine how much of the gap the analytic bounds capture. A constant-modulus phase perturbation also gives positive entropy, as expected from the phase compatibility condition. These controls separate amplitude variation, tag sparsity, and phase mismatch. [Entropy sweep and scope](receipts/exp10_entropy_barrier.json) · [Full entropy and bound tables](EXTENSION_SUMMARY.md#1-conditional-fourier-entropy)

Exp11 applies equal-tag postselection and coherent tag erasure to the odd-modulus toy. A tag-only unitary preserves the unread data marginal by invariance of partial trace. Measuring a Fourier-zero tag and conditioning on it does erase the label, but the resulting data state retains the Gaussian magnitude envelope. For a normalized envelope $`f`$ on $`M`$ points, its squared overlap with any flat-amplitude state is at most $`M^{-1}(\sum_u |f(u)|)^2`$ by the triangle inequality. This bound explains why changing the phase alone can leave a gap even in the successful erasure branch. [Tag-erasure derivation](EXTENSION_SUMMARY.md#2-kickback-and-class-state-conversion-controls)

| $`(q,r)`$ | Equal-tag success | Equal-tag entropy in bits | Fourier-zero tag success | Postselected entropy in bits |
|---|---:|---:|---:|---:|
| $`(3,1)`$ | 0.3810 | 3.0218 | 0.3333 | 3.0818 |
| $`(3,2)`$ | 0.2771 | 5.6203 | 0.2000 | 6.1635 |
| $`(5,1)`$ | 0.3513 | 4.4614 | 0.1667 | 4.3456 |
| $`(5,2)`$ | 0.2373 | 8.8150 | 0.0714 | 8.6913 |

The four-copy variant uses two independent pairs. Requiring both equal-tag tests to pass squares the single-pair success probability, and the conditional entropies add. The positive entropies characterize these postselected reads and preparations. [Complete tag and oracle receipt](receipts/SUMMARY.md#11-gram-oracle-kickback-and-gaussian-tags)

### 4.3 What Remains Open

The comparison leaves an input conversion question. Can copies of the actual dyadic class state, with its native basis-class and Gram labels, provide the coherent access required for an odd-modulus quadratic-phase readout at a cost below the stated subgroup-state preparation scale? A positive result would specify the reduction and account for class-state preparations, success probability, and the remaining decoder resources. A lower bound would need a declared access model and an argument covering the allowed conversions. The entropy and kernel theorems give exact criteria for the circuit studied here, and the controls measure plausible tag-only operations on the toy.

## 5. Arithmetic and Spectral Controls

The finite Stickelberger calculations measure class-relation indices in a group-ring coefficient lattice. For the tested prime-power conductors the minus indices agree with the relative class numbers, including $`17`$ at conductor 64 and $`37`$ at conductor 37. The dyadic class numbers illustrate Weber’s all-level oddness theorem. These controls track the class-relation algebra used in separate ideal-lattice pipelines. Paper 1’s maximal-real recursion uses restriction of scalars and the canonical filtration. [Class-number computation](receipts/exp4_iwasawa_obstruction.json) · [Exact indices and pipeline scope](receipts/SUMMARY.md#7-stickelberger-indices-and-scalar-lift-fibers)

For the four tested polynomials $`X^p-X-1`$, $`p=7,11,13,17`$, exact discriminants and Frobenius cycle types certify full symmetric Galois groups. The corresponding odd-degree root fields lack quadratic subfields. These are finite controls for the scope of the power-of-two tower, beside Paper 1’s discussion of excluded rings in §9.6. The $`\mathbb Z[\sqrt{-5}]`$ control in §10.3 is a distinct issue. Its canonical embedding has basis squared norms $`2,10`$, and multiplication by $`\sqrt{-5}`$ takes the generator of the shortest line outside that line. [Paper 1, §§9.6 and 10.3](https://github.com/anthropics/formal-math/blob/44431b0b294e191241f480adc840c811fda1f44e/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf) · [Exact arithmetic fixtures](receipts/SUMMARY.md#4-iwasawa-and-non-galois-controls)

The composite-quotient overlaps provide a control on what a coherent relative read can reveal when endpoint position marginals are flat. The simulated spectral lag acquisition obtains witnesses on three small fixtures. Its unconditional two-draw hit rates of $`11.47\%,14.47\%,8.60\%`$ are below the respective uniform-random-lag hit rates of $`19.05\%,22.22\%,18.89\%`$. The trial costs differ, and the simulation records no end-to-end quantum speedup. [Overlap and spectral receipts](receipts/SUMMARY.md#5-relative-return-overlap) · [Relative-lag comparison](receipts/SUMMARY.md#8-metaplectic-history-peak-differences)

## 6. Reproducibility and Formal Scope

The suite stores every fixture and receipt, including the original specification outcomes. The replay guide covers twelve experiments. Exp12 records the auxiliary golden-prime enumeration. It finds seven three-trait hits through $`10^7`$ and fourteen within the Pierpont search through $`10^{15}`$. Its bounded fourth-trait search has the sole hit $`(p,B)=(109,6)`$ for $`B\le20`$. The uniqueness comes from the bound: without it the trait holds whenever $`-2`$ is a cube modulo $`p`$, which happens at 103 of the first 148 members of the three-trait family, and the exact relation $`B^3=2(p-1)`$ holds at 22 of them, the first after 109 being $`5038849=216^3/2+1`$. The traits under which 109 is unique for every prime are proved in [109 and the confluence primes](../109-and-the-confluence-primes.md). The general return law and continuum theorem of the main paper (Theorem 3.3 and Theorem 6.2) apply without the census. [Replay guide](README.md) · [Original specification outcomes](receipts/original-specification/SUMMARY.md) · [Prime traits, bounds, and lists](EXTENSION_SUMMARY.md#3-confluence-prime-enumeration)

The local Lean 4.26.0 project checks six algebraic components. It covers the symmetric Gram expansion, the inverse and scalar surjectivity tests, the dyadic kernel and coefficient count, the ramified exponent threshold, the clipped-divisibility ultrametric, and the maximal-real quadrature identity. The audit records zero admitted proofs and zero custom axioms. The written proofs of Weil fidelity, conditional Fourier entropy, and continuum convergence are in the companion theory paper. Anthropic’s Lean project certifies its own lattice results and has its own assumptions and machine model. [Local Lean scope](EXTENSION_SUMMARY.md#4-lean-formalization) · [Local proof source](lean/LinearizationBoundary.lean) · [Anthropic formalization](https://github.com/anthropics/formal-math/tree/44431b0b294e191241f480adc840c811fda1f44e/lattices)
