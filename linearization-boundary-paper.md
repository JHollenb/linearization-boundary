Precision-Filtered Symmetries, Ultrametric Metaplectic Clocks, and the Quadratic Linearization Trichotomy
Jacob Hollenbeck
November 30, 2026
Abstract
Reading an integral lattice or dynamical state modulo p^m induces a congruence filtration of hidden symmetries whose structure splits sharply by signature: positive-definite lattice isometries can hide exclusively at (p,m) = (2,1) as elementary abelian 2-groups of commuting involutions, whereas infinite-order units of indefinite forms survive at every precision of every prime as a graded abelian tower. Quantizing any infinite-order \gamma \in \mathrm{SL}_2(\mathbb{Z}) with non-vanishing upper-right entry modulo an odd prime p via the finite Weil representation on \mathbb{C}^{p^e} forces negative log-fidelity between principal return states to become an exact p-adic ultrametric tree distance d_F(j,j') = \max(0, e - k - v_p(j'-j))\ln p. This single ultrametric law explains why precision e = k+1 exhibits single-stratum quadratic-phase delocalization locked to positional entropy, why refinement to precision e refocuses lower-stratum scrambling cleanly into a scale-invariant top-digit clock, and why e = k+2 is the exact threshold at which positional entropy decouples from quantum overlap.
Across odd-modulus power-of-two cyclotomic rings R_q = \mathbb{Z}_q[X]/(X^{2^k}+1) (underpinning ML-KEM, ML-DSA, and Falcon), continuous Fresnel/Collins chirps over \mathbb{R}, maximal real subfield towers \mathcal{O}_N = \mathbb{Z}[\zeta_{4N} + \zeta_{4N}^{-1}], and dyadic quotients R_{2^e}, recovery from quadratic phase or norm blindness is governed by a single ring-theoretic switch: whether -2\zeta_4 is a unit. When -2\zeta_4 \in R_q^\times, an invertible two-copy change of variables lifts single-copy optimal clock recovery from exponential collapse 2^{-m} to >0.992 on Falcon-512 and >0.99999 on ML-KEM and ML-DSA, and collapses flat single-copy rank-r modular Gram phase states |\Psi_Q\rangle^{\otimes 2} to exact linear graph states |a\rangle|Qa\rangle (verified to residual 4.30 \times 10^{-16} on a 43{,}046{,}721-coordinate state). Over formally real rings (\mathbb{R} and \mathcal{O}_N), ordinary two-copy rotations preserve sums of squares and fail, forcing either antiunitary conjugate pairs (the Wigner transform and Hermitian Gram collapse) or two-offset bilinear quadrature (shearing interferometry, p-adic displaced isometries, and (h,\theta_1 h) descent across 68 zero-residual cases on \mathcal{O}_N). At p=2 and on real-amplitude states, -2\zeta_4 becomes a zero-divisor with a 2^n-element kernel, while real-amplitude Regev Gaussians (2.958 bits) and an odd-modulus tagged real-Gaussian toy modeling Definition 3.4 of Anthropic's November 2026 lattice paper (4.383 bits vs. 1.82\times 10^{-30} bits for the phase control) retain strictly positive post-QFT conditional entropy. Finally, we evaluate the entire framework at the confluence specimen p = 109—including binary icosahedral generation of \mathrm{SL}_2(\mathbb{Z}/109^e\mathbb{Z}) and golden theta unfolding—and audit our theorems directly against Anthropic's Lean-formalized lattice release, isolating a sharp open problem on class-state to quadratic-phase conversion.
1. Introduction
1.1 Precision-Filtered Observability and the Two Regimes
An observation is a map q : X \to Y from a structured state space to a record, and its blind spot is its kernel K = \ker q (or, for nonlinear maps, its fibers \mathcal{F}_q(x) = \{x' : q(x') = q(x)\}). Adding a companion readout c : X \to Z recovers the subquotient R = K/(K \cap \ker c) \cong \operatorname{im}(c|_K), while an ordered family of refinements produces a visibility ladder K_{-1} \supseteq K_0 \supseteq \cdots \supseteq K_d with associated-graded layers L_j = K_{j-1}/K_j. When states carry integral arithmetic or lattice structure and an observer reads them at finite precision p^m, the hidden symmetries form the principal congruence filtration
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
U_\gamma D(v) U_\gamma^\dagger = D(\gamma v) \qquad \forall v \in R_e^2.
|\langle z|U_G|x\rangle|^2 = \begin{cases} g/N, & z \equiv ax \pmod g, \ 0, & \text{otherwise.} \end{cases}
F(j,j') := |\langle\psi_j|\psi_{j'}\rangle|^2 = p^{-(e - s(j,j'))}.
\gamma^{hm} \equiv I + p^{k+v} u A \pmod{p^{k+v+1}}. \tag{3.1}
d_F(j_1, j_3) \le \max!\bigl(d_F(j_1, j_2),; d_F(j_2, j_3)\bigr)
\quad\Longleftrightarrow\quad
F(j_1, j_3) \ge \min!\bigl(F(j_1, j_2),; F(j_2, j_3)\bigr),
u_m = c,\zeta^{f(m)},
\qquad
f(m) = -\tfrac{A_{12}}{2} m^2 - A_{22} x m = \alpha(m - m_0)^2 + f_0,
\frac{1}{p}\sum_{j} \langle\phi_j|E_j|\phi_j\rangle \le \frac{1}{p}\left(\sum_{\ell \in \mathcal{L}} \sqrt{w_\ell}\right)^2,
P_1 = \frac{\bigl(1 + (p-1)/\sqrt{2}\bigr)^2}{p^2},
\qquad
P_2 = \frac{\bigl(\sqrt{p + \varepsilon(p-1)} + (p-1)\sqrt{p - \varepsilon}\bigr)^2}{p^3},
P_{2r} = \frac{\Bigl(\sqrt{1 + (p-1)(\varepsilon/p)^r} + (p-1)\sqrt{1 - (\varepsilon/p)^r}\Bigr)^2}{p^2},
\qquad
1 - P_{2r} = \frac{p-1}{4},p^{-2r} + O(p^{-3r}).
\frac{1 - r}{1 + r} \le \lambda_{\min}(K) \le \lambda_{\max}(K) \le \frac{1 + r}{1 - r}, \qquad r_* = \rho^g,
P_{2r}(R_q) = \left[\frac{\bigl(\sqrt{1 + (Q-1)Q^{-r}} + (Q-1)\sqrt{1 - Q^{-r}}\bigr)^2}{Q^2}\right]^m.
$$
2. For rank-r symmetric Gram phase states |\Psi_Q\rangle = |R_q|^{-r/2}\sum_{u \in R_q^r}\chi(u^{\mathsf T} Q u)|u\rangle, a single-copy QFT is uniform (\vert{}R_q\vert{}^{-r}) whenever Q \in \mathrm{GL}_r(R_q), whereas
$$
\bigl(I \otimes \mathcal{F}{R_q^r}^\dagger\bigr),T{\zeta_4},|\Psi_Q\rangle^{\otimes 2} = |R_q|^{-r/2}\sum_{a \in R_q^r} |a\rangle,|Qa\rangle
$$
reconstructs Q (or exposes \ker Q) with probability 1 from r independent draws.
 * Regime II (Formally real and \zeta_4-free: \mathbb{R}, \mathcal{O}_N, and Hermitian Q): When -1 is not a square in the base ring or Q = Q^\dagger is Hermitian:
   * Over \mathbb{R}, an ordinary orthogonal two-copy rotation preserves x^2 + y^2 = u^2 + v^2 on Gaussian chirps \psi_{A,B}(x) = g_\sigma(x)\exp[i(Ax^2/2 - Bx)/\hbar], hiding \operatorname{sgn}(A) and B.
   * Supplying an antiunitary conjugate partner breaks u^2 + v^2 \mapsto u^2 - v^2, collapsing Hermitian Gram states |\Psi_Q\rangle \otimes |\Psi_Q^*\rangle via T_1(u,v)=(u+v,u-v) and I \otimes \mathcal{F}_{\mathrm{Herm}}^\dagger to |a\rangle|Qa\rangle, and mapping conjugate continuous chirps to the Wigner amplitude \sqrt{\pi\hbar}\,W_\psi(u/\sqrt{2}, p_v/\sqrt{2}) with affine conditional momentum mean p_v = Au - \sqrt{2}B.
   * Without conjugation or \zeta_4, bilinearization requires a displaced offset or two-offset quadrature pair: shearing interference over \mathbb{R}, baseline-subtracted isometry B_h(R) over \mathbb{Z}_p, or (h, Xh) in K_k/K_{k-1} and (h, \theta_1 h) in the maximal real subfield tower \mathcal{O}_N.
 * Regime III (Dyadic p = 2 and real-amplitude boundary):
   * Over R_{2^e} = \mathbb{Z}_{2^e}[X]/(X^n+1) (n = 2^k \ge 2, e \ge 2), \det(T_{\zeta_4}) = -2\zeta_4 is a zero-divisor and T_{\zeta_4} has exact non-trivial kernel \ker(T_{\zeta_4}) = \{(-\zeta_4 v, v) : v \in 2^{e-1} R_{2^e}\} of order 2^n.
   * On real-amplitude states |\Phi\rangle = \sum_u f(u)|u\rangle (f \ge 0, including Regev Gaussians and norm-tagged class states), T_{\zeta_4} fails to collapse the pre-Fourier row into a single Fourier character, leaving strictly positive conditional entropy in the QFT outcome.
4.2 Regime I: Proof, PQC Parameter Benchmarks, and Rank-r Graph Collapse
Proof of Theorem 4.1 (Regime I). Since q is odd and \zeta_4^4 = 1, both 2 and \zeta_4 are units in R_q, so \det\left(\begin{smallmatrix} 1 & \zeta_4 \\ 1 & -\zeta_4 \end{smallmatrix}\right) = -2\zeta_4 \in R_q^\times. Thus T_{\zeta_4} is bijective with inverse u = (a+b)/2, v = (a-b)/(2\zeta_4), hence unitary on \ell^2(R_q^r)^{\otimes 2}.
(1) For odd q, the trace pairing splits orthogonally across the m CRT slots \mathbb{F}_Q, so P_c(R_q) = P_c(\mathbb{F}_Q)^m. On each slot, \zeta_4 projects to a fourth root of unity in \mathbb{F}_Q, so u^2 + v^2 = ab maps onto 0 for 2Q-1 pairs and onto each nonzero element for Q-1 pairs. Applying Corollary 3.11 (with \varepsilon = +1 and field size Q) gives P_1(\mathbb{F}_Q) and P_{2r}(\mathbb{F}_Q) directly.
(2) For single-copy |\Psi_Q\rangle with symmetric Q \in \mathrm{GL}_r(R_q), completing the square in \sum_u \chi(u^{\mathsf T} Q u - y^{\mathsf T} u) shifts u by \frac{1}{2}Q^{-1}y and multiplies the quadratic Gauss sum by a pure phase \chi(-\frac{1}{4}y^{\mathsf T} Q^{-1} y), so |\langle y|\mathcal{F}^\dagger|\Psi_Q\rangle|^2 = |R_q|^{-r} is strictly uniform and leaks zero information about Q. On two copies, write a = u + \zeta_4 v and b = u - \zeta_4 v. Using \zeta_4^2 = -1 and Q = Q^{\mathsf T},
Hence T_{\zeta_4}|\Psi_Q\rangle^{\otimes 2} = |R_q|^{-r}\sum_{a,b} \chi(a^{\mathsf T} Q b)|a\rangle|b\rangle. Applying I \otimes \mathcal{F}_{R_q^r}^\dagger with \mathcal{F}_{R_q^r}^\dagger|b\rangle = |R_q|^{-r/2}\sum_y \chi(-y^{\mathsf T} b)|y\rangle gives
by nondegeneracy of the trace pairing on R_q^r. \square
Benchmarking Theorem 4.1(1) across standardized NIST post-quantum cyclotomic rings (exp1) illustrates the sharp phase transition from single-copy exponential collapse to two-copy near-certainty:
| Ring / Parameter Set | (n, q) | CRT Slots m | P_1(R_q) | P_2(R_q) | P_4(R_q) |
|---|---|---|---|---|---|
| \mathbb{F}_{109} (specimen) | (1, 109) | 1 | 0.5038073449 | 0.9984301922 | 1 - 1.9042 \times 10^{-7} |
| Small split ring | (4, 5) | 2 | 0.2669848846 | 0.9864852828 | --- |
| Fully split ring | (4, 17) | 4 | 0.0757738887 | 0.9609389242 | 0.9998132519 |
| ML-KEM | (256, 3329) | 128 | 2.9388 \times 10^{-39} | 0.9999980183 | 1 - 2.35 \times 10^{-20} |
| ML-DSA | (256, 8380417) | 256 | 8.6364 \times 10^{-78} | 0.9999947589 | 1 - 1.09 \times 10^{-19} |
| Falcon-512 | (512, 12289) | 512 | 7.7203 \times 10^{-155} | 0.9928773198 | 1 - 6.90 \times 10^{-11} |
In exp6, rank-r graph collapse recovered every tested invertible Gram matrix and singular kernel across all 7 fixtures in \mathbb{Z}_3[X]/(X^2+1), \mathbb{Z}_5[i], and \mathbb{Z}_3[X]/(X^4+1), attaining a maximum full-state graph residual of 4.30 \times 10^{-16} on a 43{,}046{,}721-coordinate state. Over \mathbb{F}_7 (-1 nonsquare), u^2 + v^2 remains surjective (P_2 = 0.941519 by Corollary 3.11 with \varepsilon = -1) without admitting linear factorization.
4.3 Regime II: Formally Real and \zeta_4-Free Recovery
Continuous Metaplectic Chirps, Mellin Diagonalization, and Wigner Conjugate Pairs
Over \mathbb{R}, the continuous golden flow C^t = \cosh(s_0 t)I + \frac{\sinh(s_0 t)}{\sqrt{5}}(2C - 3I) = \left(\begin{smallmatrix} a_t & b_t \\ c_t & d_t \end{smallmatrix}\right) (s_0 = 2\ln\varphi, b_t = \frac{2}{\sqrt{5}}\sinh(s_0 t)) lifts in canonical eigencoordinates to the squeeze S_t = e^{-i s_0 t \hat{D}/\hbar}, \hat{D} = \frac{1}{2}(\hat{X}\hat{P} + \hat{P}\hat{X}), which scales \hat{X} \mapsto \varphi^{2t}\hat{X} and \hat{P} \mapsto \varphi^{-2t}\hat{P}. On each half-axis (0,\infty), the unitary Mellin transform along \operatorname{Re} s = 1/2,
diagonalizes the dilation T_t f(x) = f(e^{s_0 t}x) into multiplication by e^{-s_0 t s}, while log-stride sampling x_n = x_0 \varphi^{2gn} aliases Mellin frequencies separated by \pi/(g\ln\varphi). Conjugating S_t back to position coordinates yields the exact linear canonical (Fresnel/Collins) integral kernel for t \ne 0:
p^{-e-s} B_h(p^e u) = 2C_2 b u + p^{2\min(e,s)} E(u),
\int_0^\infty r^s \frac{dr}{r} \int_0^{s_0} \bigl(\Theta(r,u) - 1\bigr),du = \pi^{-s}\Gamma(s/2)^2,\zeta_{\mathbb{Q}(\sqrt{5})}(s) \qquad (\operatorname{Re} s > 1),
