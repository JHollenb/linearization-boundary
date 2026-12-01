The Linearization Boundary: Congruence Towers, Metaplectic Clocks, and Quantum Lattice Readout
Jacob Hollenbeck
November 30, 2026
Abstract
Reading an integral lattice or dynamical state modulo p^m induces a congruence filtration of hidden symmetries whose structure splits sharply by signature: positive-definite lattice isometries can hide exclusively at (p,m) = (2,1) as elementary abelian 2-groups of commuting involutions, whereas infinite-order units of indefinite forms survive at every precision of every prime as a graded abelian tower. Quantizing any infinite-order \gamma \in \mathrm{SL}_2(\mathbb{Z}) at an odd prime p via the finite Weil representation on \mathbb{C}^{p^e} forces negative log-fidelity between principal return states—read from an adapted stabilizer start state U_g|x\rangle (and directly from |x\rangle whenever \gamma_{12} \not\equiv 0 \pmod p)—to become an exact p-adic ultrametric tree distance d_F(j,j') = \max(0, e - k - v_p(j'-j))\ln p. This single ultrametric law governs all three \mathrm{SL}_2(\mathbb{F}_p) clock types (split, non-split, and null), pairs with depth-invariant half-period parity U_\gamma^{N_e/2} = c\,\Pi and conserved origin Wigner negativity W(0,0) = \pm p^{-e} whenever the mod-p period h is even, explains single-stratum quadratic-phase delocalization at e = k+1, and identifies e = k+2 as the exact threshold where positional entropy decouples from quantum overlap.
Across odd-modulus power-of-two cyclotomic rings R_q = \mathbb{Z}_q[X]/(X^{2^k}+1) (underpinning ML-KEM, ML-DSA, and Falcon), continuous Fresnel/Collins chirps over \mathbb{R}, maximal real subfield towers \mathcal{O}_N = \mathbb{Z}[\zeta_{4N} + \zeta_{4N}^{-1}], and dyadic quotients R_{2^e}, recovery from quadratic phase or norm blindness is governed by a single polarization Jacobian ideal (2\iota) \subseteq R. When (2\zeta_4) = R_q, an invertible two-copy change of variables lifts single-copy optimal clock recovery from exponential collapse 2^{-m} to >0.992 on Falcon-512 and >0.99999 on ML-KEM and ML-DSA, and collapses flat single-copy rank-r modular Gram phase states |\Psi_Q\rangle^{\otimes 2} to exact linear graph states |a\rangle|Qa\rangle (verified to residual 4.30 \times 10^{-16} on a 43{,}046{,}721-coordinate state). Over formally real rings (\mathbb{R} and \mathcal{O}_N), ordinary two-copy rotations preserve sums of squares and fail, forcing either antiunitary conjugate pairs (the Wigner transform and Hermitian Gram collapse) or two-offset bilinear quadrature (shearing interferometry, p-adic displaced isometries, and (h, \theta_1 h) descent across 68 zero-residual cases on \mathcal{O}_N). At p=2 and on real-amplitude states, (2\zeta_4) fails to be the unit ideal—leaving a 2^n-element kernel on R_{2^e}—and we prove a sharp if-and-only-if entropy characterization establishing why real-amplitude Regev Gaussians (2.958 bits) and an odd-modulus tagged real-Gaussian toy modeling Definition 3.4 of Anthropic's November 2026 lattice paper (4.383 bits vs. 1.82 \times 10^{-30} bits for the phase control) retain strictly positive post-QFT conditional entropy. Finally, we evaluate the entire framework at the confluence specimen p = 109—connecting fixed-time phase-aligned continuum convergence on a logarithmic approximation window to exponentially long p-adic revivals, proving binary icosahedral generation of \mathrm{SL}_2(\mathbb{Z}/109^e\mathbb{Z}), and auditing our theorems directly against Anthropic's Lean-formalized lattice release.
1. Introduction
1.1 Precision-Filtered Observability and the Two Programs
An observation is a map q : X \to Y from a structured state space to a record, and its blind spot is its kernel K = \ker q (or, for nonlinear maps, its fibers \mathcal{F}_q(x) = \{x' : q(x') = q(x)\}). Adding a companion readout c : X \to Z recovers the subquotient R = K/(K \cap \ker c) \cong \operatorname{im}(c|_K), while an ordered family of refinements produces a visibility ladder K_{-1} \supseteq K_0 \supseteq \cdots \supseteq K_d with associated-graded layers L_j = K_{j-1}/K_j. When states carry integral lattice structure and an observer reads them at finite precision p^m, the hidden symmetries form the principal congruence filtration
\Gamma = K_0(\Gamma) \supseteq K_1(\Gamma) \supseteq K_2(\Gamma) \supseteq \cdots,
\qquad
K_m(\Gamma) = \Gamma \cap \ker!\bigl(\mathrm{GL}_n(\mathbb{Z}) \to \mathrm{GL}_n(\mathbb{Z}/p^m\mathbb{Z})\bigr),
(I + 2A)^2 \equiv I + 4\bigl(A + \det(A)I\bigr) \pmod 8,
\qquad
(I + 4A)^2 \equiv I + 8A \pmod{16}.
\Gamma_r(\varpi_k^m)/\Gamma_r(\varpi_k^{m+1}) \xrightarrow{;\sim;} \Gamma_r(\varpi_k^{m+d_k})/\Gamma_r(\varpi_k^{m+d_k+1})
D(q,m)|z\rangle = \omega^{m(z+q/2)}|z+q\rangle,
\qquad
X = D(1,0),
\qquad
Z = D(0,1),
|\langle z|U_G|x\rangle|^2 = \begin{cases} g/N, & z \equiv ax \pmod g, \ 0, & \text{otherwise.} \end{cases}
F(j,j') := |\langle\psi_j|\psi_{j'}\rangle|^2 = p^{-(e - s(j,j'))},
\qquad
s(j,j') = \min{e,; k + v_p(j' - j)}. \tag{3.1}
d_F(j_1, j_3) \le \max!\bigl(d_F(j_1, j_2),; d_F(j_2, j_3)\bigr)
\quad\Longleftrightarrow\quad
F(j_1, j_3) \ge \min!\bigl(F(j_1, j_2),; F(j_2, j_3)\bigr),
P_1 = \frac{\bigl(1 + (p-1)/\sqrt{2}\bigr)^2}{p^2},
\qquad
P_2 = \frac{\bigl(\sqrt{p + \varepsilon(p-1)} + (p-1)\sqrt{p - \varepsilon}\bigr)^2}{p^3},
P_{2r} = \frac{\Bigl(\sqrt{1 + (p-1)(\varepsilon/p)^r} + (p-1)\sqrt{1 - (\varepsilon/p)^r}\Bigr)^2}{p^2},
\qquad
1 - P_{2r} = \frac{p-1}{4},p^{-2r} + O(p^{-3r}).
P_{2r}(R_q) = \left[\frac{\bigl(\sqrt{1 + (Q-1)Q^{-r}} + (Q-1)\sqrt{1 - Q^{-r}}\bigr)^2}{Q^2}\right]^m.
$$
2. For rank-r symmetric Gram phase states |\Psi_Q\rangle = |R_q|^{-r/2}\sum_{u \in R_q^r}\chi(u^{\mathsf T} Q u)|u\rangle, a single-copy QFT is flat (\vert{}R_q\vert{}^{-r}) whenever Q \in \mathrm{GL}_r(R_q), whereas
$$
\bigl(I \otimes \mathcal{F}{R_q^r}^\dagger\bigr),T{\zeta_4},|\Psi_Q\rangle^{\otimes 2} = |R_q|^{-r/2}\sum_{a \in R_q^r} |a\rangle,|Qa\rangle
$$
reconstructs Q (or exposes \ker Q) with probability 1 from r independent draws.
 * Regime II (Formally real and \zeta_4-free: \mathbb{R}, \mathcal{O}_N, and Hermitian Q): When -1 \notin R^{\times 2} or Q = Q^\dagger is Hermitian:
   * Over \mathbb{R}, any ordinary orthogonal two-copy beam splitter preserves x^2 + y^2 = u^2 + v^2 on Gaussian chirps \psi_{A,B}(x) = g_\sigma(x)\exp[i(Ax^2/2 - Bx)/\hbar], hiding \operatorname{sgn}(A) and B.
   * Flipping \epsilon = -1 via an antiunitary conjugate partner collapses Hermitian Gram states |\Psi_Q\rangle \otimes |\Psi_Q^*\rangle via T_1(u,v) = (u+v, u-v) and I \otimes \mathcal{F}_{\mathrm{Herm}}^\dagger to |a\rangle|Qa\rangle, and maps continuous conjugate chirps to the Wigner amplitude \sqrt{\pi\hbar}\,W_\psi(u/\sqrt{2}, p_v/\sqrt{2}) with affine conditional momentum mean p_v = Au - \sqrt{2}B.
   * Without conjugation or \zeta_4, bilinearization requires a displaced offset or two-offset quadrature pair: shearing interferometry over \mathbb{R}, baseline-subtracted isometry B_h(R) over \mathbb{Z}_p, or (h, Xh) in K_k/K_{k-1} and (h, \theta_1 h) in the maximal real subfield tower \mathcal{O}_N.
 * Regime III (Dyadic ideal (2\zeta_4) = (2) \subsetneq R_{2^e} and real-amplitude boundary): Over R_{2^e} = \mathbb{Z}_{2^e}[X]/(X^n+1) (n = 2^k \ge 2, e \ge 2), T_{\zeta_4} is non-invertible with exact kernel \ker(T_{\zeta_4}) = \{(-\zeta_4 v, v) : v \in 2^{e-1}R_{2^e}\} of order 2^n; and on real-amplitude or norm-tagged states, two-copy QFT obeys the sharp entropy barrier of Theorem 4.5.
4.2 Regime I: Proof, PQC Parameter Benchmarks, and Rank-r Graph Collapse
Proof of Theorem 4.2 (Regime I). Since q is odd and \zeta_4^4 = 1, (2\zeta_4) = R_q, so T_{\zeta_4} is unitary by Lemma 4.1(2). (1) Orthogonality of the trace pairing across the m CRT slots \mathbb{F}_Q gives P_c(R_q) = P_c(\mathbb{F}_Q)^m, and Corollary 3.14 (\varepsilon = +1, size Q) gives P_1 and P_{2r}. (2) For symmetric Q \in \mathrm{GL}_r(R_q), completing the square in \sum_u \chi(u^{\mathsf T} Q u - y^{\mathsf T} u) yields a y-independent Gauss-sum modulus, making single-copy QFT flat (\vert{}R_q\vert{}^{-r}). On two copies, Lemma 4.1(1) gives a^{\mathsf T} Q b = u^{\mathsf T} Q u + v^{\mathsf T} Q v, so applying I \otimes \mathcal{F}_{R_q^r}^\dagger yields |R_q|^{-3r/2}\sum_{a,y}(\sum_b \chi((Qa - y)^{\mathsf T} b))|a\rangle|y\rangle = |R_q|^{-r/2}\sum_a |a\rangle|Qa\rangle. \square
Benchmarking across NIST standardized post-quantum cyclotomic rings (exp1) exposes the sharp transition from exponential single-copy collapse to two-copy near-certainty:
| Ring / Parameter Set | (n, q) | CRT Slots m | P_1(R_q) | P_2(R_q) | P_4(R_q) |
|---|---|---|---|---|---|
| \mathbb{F}_{109} (specimen) | (1, 109) | 1 | 0.5038073449 | 0.9984301922 | 1 - 1.9042 \times 10^{-7} |
| Small split ring | (4, 5) | 2 | 0.2669848846 | 0.9864852828 | --- |
| Fully split ring | (4, 17) | 4 | 0.0757738887 | 0.9609389242 | 0.9998132519 |
| ML-KEM | (256, 3329) | 128 | 2.9388 \times 10^{-39} | 0.9999980183 | 1 - 2.35 \times 10^{-20} |
| ML-DSA | (256, 8380417) | 256 | 8.6364 \times 10^{-78} | 0.9999947589 | 1 - 1.09 \times 10^{-19} |
| Falcon-512 | (512, 12289) | 512 | 7.7203 \times 10^{-155} | 0.9928773198 | 1 - 6.90 \times 10^{-11} |
In exp6, rank-r graph collapse recovered every tested invertible Gram matrix and singular kernel across all 7 fixtures in \mathbb{Z}_3[X]/(X^2+1), \mathbb{Z}_5[i], and \mathbb{Z}_3[X]/(X^4+1), attaining maximum full-state graph residual 4.30 \times 10^{-16} on a 43{,}046{,}721-coordinate state. Over \mathbb{F}_7 (-1 nonsquare), u^2 + v^2 remains surjective (P_2 = 0.941519 via Corollary 3.14, \varepsilon = -1) without linear factorization.
4.3 Regime II: Formally Real and \zeta_4-Free Recovery
Over \mathbb{R}, the continuous golden flow C^t = \cosh(s_0 t)I + \frac{\sinh(s_0 t)}{\sqrt{5}}(2C - 3I) = \left(\begin{smallmatrix} a_t & b_t \\ c_t & d_t \end{smallmatrix}\right) (s_0 = 2\ln\varphi, b_t = \frac{2}{\sqrt{5}}\sinh(s_0 t)) lifts to the squeeze S_t = e^{-i s_0 t \hat{D}/\hbar} (\hat{D} = \frac{1}{2}(\hat{X}\hat{P} + \hat{P}\hat{X})), diagonalized on each half-axis (0,\infty) by the unitary Mellin transform \mathcal{M}f(s) = \int_0^\infty f(x) x^s \frac{dx}{x} along \operatorname{Re} s = 1/2. In original position coordinates, U(t) is the exact Fresnel/Collins chirp integral for t \ne 0:
c_a(b) := \frac{\Psi!\bigl(\tfrac{a+b}{2}\bigr),\Psi!\bigl(\tfrac{a-b}{2\zeta_4}\bigr)}{\sqrt{\Pr(A = a)}}
H_1(Y \mid A = a) \ge H_2(Y \mid A = a) \ge H_\infty(Y \mid A = a) \ge \log_2 M - 2\log_2|c_a|_1.
H_1(Y \mid A = a) \ge \sum_{t_1, t_2} w_a(t_1, t_2),\log_2!\left(\frac{M}{|\operatorname{supp}(c_{a, t_1, t_2})|}\right),
