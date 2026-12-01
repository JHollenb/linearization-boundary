# The Linearization Boundary: Congruence Towers, Metaplectic Clocks, and Quantum Lattice Readout

Jacob Hollenbeck

November 30, 2026

## Abstract

Reading an integral symmetry modulo $p^m$ induces a congruence filtration. A nontrivial finite-order symmetry can be invisible only at $(p,m)=(2,1)$, where the invisible part of a finite group is elementary abelian. This applies to the finite isometry groups of positive-definite lattices. Every infinite-order integral symmetry has nontrivial powers in the kernel at every precision, with one cyclic order-$p$ layer per digit past a threshold $k$. For any infinite-order $\gamma\in\mathrm{SL}_2(\mathbb Z)$ at odd $p$, an adapted stabilizer start in the finite Weil representation gives the exact ultrametric $d_F(j,j')=-\ln F(j,j')=\max(0,e-k-v_p(j'-j))\ln p$ on distinct principal return classes in $\mathbb C^{p^e}$. The position start suffices when $\gamma_{12}\not\equiv0\pmod p$. The law applies to split, non-split, and null clocks. An even first-period $h$ gives half-period parity at every depth. The first nontrivial layer $e=k+1$ delocalizes position within one digit, and $e=k+2$ is the first depth where identical position distributions can accompany different mutual fidelities between distinct return classes.

For quadratic-phase reads, the ideal $(2\iota)$ controls the invertibility of a two-copy change of coordinates. In odd-modulus cyclotomic rings, $\zeta_4^2=-1$ polarizes ordinary copies. For the specified clock ensembles this takes optimal recovery from order $2^{-m}$ in the number of CRT factors to above $0.992$ at the Falcon-512 parameters and above $0.99999$ at the ML-KEM and ML-DSA parameters. The same transformation sends symmetric Gram phases to exact linear graph states. The largest replay has $43{,}046{,}721$ coordinates and graph residual $4.30\times10^{-16}$. Conjugate pairs and displaced reads give the real and Hermitian counterparts. In dyadic quotients the coordinate map has a kernel of size $2^n$ per coordinate. For the invertible odd-modulus read we characterize exactly which inputs give zero conditional Fourier entropy, bound the entropy of amplitude and tag controls, and give a sampling law for reconstructing the linear graph. The golden unit links the real Mellin and theta transforms to the finite clock at 109. We report bounded confluence-prime searches and identify the six algebraic components checked in Lean.

## 1. Introduction

### 1.1 Precision-Filtered Observability and the Two Regimes

An observation is a map $q\colon X\to Y$ from a structured state space to a record. Its blind spot is the kernel $K=\ker q$ for a homomorphism, or the fibers $\mathcal F_q(x)=\{x':q(x')=q(x)\}$ for a general map. For homomorphisms with abelian domain, a companion readout $c\colon X\to Z$ recovers $K/(K\cap\ker c)\cong\operatorname{im}(c|_K)$. An ordered family of refinements produces a filtration whose successive quotients record what each new read resolves. Section 2 applies this construction to reductions of integral lattice symmetries.

### 1.2 Governing Principles

Three conditions enter at different stages. The ideal $(2\iota)\subseteq R$ determines whether the coordinate map is invertible. The sign $-\iota\sigma(\iota)$ determines which pair of phases the map polarizes. Fourier concentration then depends on the prepared amplitudes and phases, and exact reconstruction of a Gram matrix requires observations that span its input module. The displaced-read variant depends on the pairing with its chosen offsets. These conditions give separate tests using the same observer framework. [Observer diagrams and the recovery formula](../research/papers/mathematics-of-hidden-information/paper.md#proposition-32-universal-recovery-formula)

- Sections 2 and 3 establish the precision–symmetry dichotomy and the metaplectic return law.
- Section 4 derives the two-copy and displaced reads, the conditional-entropy boundary, and the exact Gram sampling law.
- Sections 5 and 6 compare the real and finite golden maps, give the bounded prime census, and identify the verification attached to each result.

## 2. Precision-Filtered Symmetries

For $\Gamma\le\mathrm{GL}_n(\mathbb Z)$, let
$$
\Gamma=K_0(\Gamma)\supseteq K_1(\Gamma)\supseteq K_2(\Gamma)\supseteq\cdots,
\qquad
K_m(\Gamma)=\Gamma\cap\ker\!\left(
\mathrm{GL}_n(\mathbb Z)\longrightarrow\mathrm{GL}_n(\mathbb Z/p^m\mathbb Z)
\right).
$$
The $m$th digit exposes the layer $K_{m-1}(\Gamma)/K_m(\Gamma)$.

If $M=I+p^kD$ with $D\not\equiv0\pmod p$, then $M^u\equiv I+up^kD\pmod{p^{k+1}}$ for $p\nmid u$. Also $M^p\equiv I+p^{k+1}D\pmod{p^{k+2}}$ for odd $p$ and $k\ge1$, or for $p=2$ and $k\ge2$. These binomial identities apply to negative powers by inversion. They rule out prime-order torsion in $K_1$ at odd $p$ and in $K_2$ at $p=2$. An element of finite order has a prime-order power if it is nontrivial, so these kernels are torsion-free. At the first dyadic digit $(I+2D)^2\equiv I\pmod 4$, so a finite-order element of $K_1$ squares to $I$. The kernel in a finite subgroup is therefore abelian of exponent two. Simultaneous diagonalization over $\mathbb Q$ embeds it in $\{\pm1\}^n$. The integral isometry group of a positive-definite form is finite by discreteness and compactness. The condition distinguishing the two cases is the order of the symmetry. [Minkowski torsion and the power lift](../research/papers/mathematics-of-hidden-information/golden-clock-fidelity-and-sl2-generation.md#6-which-symmetries-survive-a-precision-reading)

For $\gamma$ of infinite order, set $m_0=1$ at odd $p$ and $m_0=2$ at $p=2$, let $h=\operatorname{ord}_{p^{m_0}}(\gamma)$, and put $k=v_p(\gamma^h-I)$. Iterating the power congruence gives $\operatorname{ord}_{p^m}(\gamma)=h\,p^{\max(0,m-k)}$ for $m\ge m_0$. Thus $K_m(\langle\gamma\rangle)$ is infinite cyclic at every finite precision, and $K_m/K_{m+1}\cong\mathbb Z/p\mathbb Z$ for $m\ge k$.

For $2\times2$ determinant-one matrices the dyadic squaring identities take the form
$$
(I+2D)^2\equiv I+4\bigl(D+\det(D)I\bigr)\pmod 8,
\qquad
(I+4D)^2\equiv I+8D\pmod{16}.
$$
For the first identity, determinant one gives $\operatorname{tr}(D)\equiv0\pmod2$ and Cayley–Hamilton gives $D^2\equiv\det(D)I\pmod2$. In the ramified tower $\mathbb Z[\zeta_{2^k}]$, set $\varpi_k=1-\zeta_{2^k}$ and $d_k=v_{\varpi_k}(2)=2^{k-1}$. Write $\Gamma_r(\varpi_k^m)$ for the principal congruence subgroup in $\mathrm{SL}_r$ over the local completion at $\varpi_k$. Its associated-graded layer consists of the traceless leading coefficients over the residue field. Every traceless residue lifts, since a lift $I+\varpi_k^mD$ with determinant $1$ modulo $\varpi_k^{m+1}$ can be corrected by multiplying one row by the inverse determinant. The correction leaves the leading coefficient fixed. For $m>d_k$, the square term in $(I+\varpi_k^mD)^2$ has higher valuation than $2\varpi_k^mD$. On the graded layers, the square map multiplies the leading coefficient by the residue of the unit $2/\varpi_k^{d_k}$ and induces
$$
\Gamma_r(\varpi_k^m)/\Gamma_r(\varpi_k^{m+1})
\xrightarrow{\ \sim\ }
\Gamma_r(\varpi_k^{m+d_k})/\Gamma_r(\varpi_k^{m+d_k+1}).
$$

The two terms have equal valuation at $m=d_k$, so their residues can cancel. The Lean threshold lemma checks the exponent comparison $2m>m+d_k$ used in this calculation. [Congruence-tower receipts](cyclotomic/receipts/exp2_slr_congruence_tower.json)

## 3. Metaplectic Return Clocks and Ultrametric Fidelity

### 3.1 The Position Law

Let $N=p^e$ for odd $p$, $\omega=e^{2\pi i/N}$, and $D(q,m)|z\rangle=\omega^{m(z+q/2)}|z+q\rangle$. Write $X=D(1,0)$ and $Z=D(0,1)$. A Weil operator $U_G$ implements $U_GD(v)U_G^\dagger=D(Gv)$ for $G\in\mathrm{SL}_2(\mathbb Z/N\mathbb Z)$ and is unique up to phase. [Finite Weyl conventions and covariance](../research/papers/mathematics-of-hidden-information/golden-clock-fidelity-and-sl2-generation.md#13-the-golden-unitary)

For $G=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ and $g=\gcd(b,N)$, the position law is
$$
|\langle z|U_G|x\rangle|^2=
\begin{cases}
g/N,&z\equiv ax\pmod g,\\
0,&\text{otherwise}.
\end{cases}
$$
Indeed $|x\rangle\langle x|=N^{-1}\sum_m\omega^{-mx}D(0,m)$. After covariance, its $z$ diagonal entry receives contributions only from $m$ with $bm=0$ modulo $N$. Summing over these $g$ values gives $g/N$ when $dz\equiv x\pmod g$ and zero otherwise. Since $ad\equiv1\pmod g$, the condition is $z\equiv ax\pmod g$. Hannay and Berry give the corresponding row spacing and squared moduli for their quantizable torus maps. [Hannay and Berry, §2(iii)](https://michaelberryphysics.wordpress.com/wp-content/uploads/2013/07/berry095.pdf#page=7)

### 3.2 Principal Returns

For an infinite-order $\gamma\in\mathrm{SL}_2(\mathbb Z)$ let $h=\operatorname{ord}_p(\gamma)$ and write $\gamma^h=I+p^kD$ with $k=v_p(\gamma^h-I)$. With $m=p^vu$ and $p\nmid u$, Section 2 gives
$$
\gamma^{hm}\equiv I+p^{k+v}uD\pmod{p^{k+v+1}}. \tag{3.1}
$$
Assume $D_{12}\not\equiv0\pmod p$. This holds whenever $\gamma_{12}\not\equiv0\pmod p$. Indeed $D\bmod p$ is nonzero and traceless and commutes with $\gamma\bmod p$. If $D_{12}\equiv0$, the second coordinate line is its eigenspace for the second diagonal entry, so $\gamma$ must preserve that line. More generally, $D\bmod p$ is nonscalar at odd $p$. Choose a non-eigenvector as the second column of a determinant-one basis and lift the basis to $g\in\mathrm{SL}_2(\mathbb Z)$. Then $(g^{-1}Dg)_{12}\not\equiv0\pmod p$. The adapted preparation is $U_g|x\rangle$ and the adapted position read uses the basis $U_g|z\rangle$. Unitary conjugation transfers the fidelity calculation below, and the adapted position read gives the same position law. [General return-time theorem and start-state controls](../research/papers/mathematics-of-hidden-information/golden-clock-fidelity-and-sl2-generation.md#64-the-fidelity-law-for-every-unit-clock)

For $|\psi_j\rangle=U_\gamma^{hj}|x\rangle$, the position law and (3.1) give a uniform distribution on the $p^{e-s_j}$ sites $z\equiv x\pmod{p^{s_j}}$, where $s_j=\min(e,k+v_p(j))$ and $v_p(0)=+\infty$. Hence $H_{\mathrm{pos}}(\psi_j)=(e-s_j)\ln p$. By unitarity the overlap for $j,j'$ is the position probability at $x$ for the return $j'-j$. Thus
$$
F(j,j')=|\langle\psi_j|\psi_{j'}\rangle|^2=p^{-(e-s(j,j'))},
\qquad s(j,j')=\min(e,k+v_p(j'-j)).
$$

**Corollary 3.7 (Ultrametric fidelity and refocusing).** The distance
$$
d_F(j,j')=-\ln F(j,j')=\max(0,e-k-v_p(j'-j))\ln p
$$
descends to an ultrametric on $\mathbb Z/p^{\max(0,e-k)}\mathbb Z$. The valuation inequality for $(j_1-j_2)+(j_2-j_3)$ gives
$$
d_F(j_1,j_3)\le\max\bigl(d_F(j_1,j_2),d_F(j_2,j_3)\bigr),
$$
with equality when the two distances on the right differ. Equivalently, $F(j_1,j_3)\ge\min(F(j_1,j_2),F(j_2,j_3))$. Returns refocus to $|x\rangle$ up to phase exactly when $j\equiv0\pmod{p^{\max(0,e-k)}}$.

At $e\le k$, all returns refocus. At $e=k+1$, each nonzero tick modulo $p$ has position entropy $\ln p$ and each distinct pair of ticks modulo $p$ has fidelity $1/p$. At $e\ge k+2$, ticks $1$, $1+p$, and $2$ share the same position distribution and have fidelities $F(1,1+p)=p^{-(e-k-1)}$ and $F(1,2)=p^{-(e-k)}$. This gives the sharp depth for decoupling position distributions from fidelities between distinct return classes.

**Clock types and parity.** With $\Delta=(\operatorname{tr}\gamma)^2-4$, a nonzero square $\Delta\bmod p$ gives a split clock with $h\mid p-1$. A nonsquare gives reciprocal eigenvalues in $\mathbb F_{p^2}$ interchanged by Frobenius, so $h\mid p+1$. In the null case $\Delta\equiv0$, write $\gamma=\epsilon(I+J)$ modulo $p$ with $\epsilon\in\{\pm1\}$ and $J^2=0$. If $J\ne0$, then $h=p$ for $\epsilon=1$ and $h=2p$ for $\epsilon=-1$. The scalar cases have $h=1,2$. These period types all use the same adapted-start calculation.

The full order is $N_e=h p^{\max(0,e-k)}$. If $h$ is even, the half-power modulo $p$ is the unique nonidentity involution $-I$ of $\mathrm{SL}_2(\mathbb F_p)$. The half-power at depth $e$ is also $-I$. Indeed the negative of the half-power is an involution in the odd-order kernel of reduction to the first digit. Its Weil lift gives $U_\gamma^{N_e/2}=c\Pi$ for a phase $c$, with $\Pi|z\rangle=|-z\rangle$. Parity commutes with the shear and Fourier generators, so for any state $\rho$ the origin Wigner value $W(0,0)=\operatorname{tr}(\rho\Pi)/p^e$ is conserved. It equals $\pm p^{-e}$ for states of definite parity. [Sign, Wigner normalization, and clock types](../research/papers/mathematics-of-hidden-information/golden-clock-fidelity-and-sl2-generation.md#66-the-sign-level)

### 3.3 Top-Digit Clock and Copy Recovery

At depth $e\ge k+1$ the time $t_e=hp^{e-k-1}$ isolates the top-digit fiber because $\gamma^{t_e}\equiv I+p^{e-1}D\pmod{p^e}$. On the fiber spanned by $|x+p^{e-1}a\rangle$ for $a\in\mathbb F_p$, the Weyl shift by $p^{e-1}$ commutes with $U_\gamma^{t_e}$. In its Fourier eigenbasis with shift eigenvalue $\zeta^m$, $\zeta=e^{2\pi i/p}$, covariance of $Z$ gives the eigenvalue ratios $u_{m-1}/u_m=\zeta^{D_{12}(m-1/2)+D_{22}x}$. Thus, with a common phase $c$,
$$
u_m=c\,\zeta^{f(m)},\qquad
f(m)=-\tfrac{D_{12}}2m^2-D_{22}xm=\alpha(m-m_0)^2+f_0.
$$

For $p$ equally likely ticks, let $w_\ell$ denote the probability weight in the $\ell$th Fourier character of the clock. Averaging a POVM over the clock makes it covariant without changing its success probability. In the normalized character components of the starting state, covariance fixes each diagonal element of the measurement seed at $1/p$, and positivity bounds each off-diagonal element by $1/p$ in modulus. The aligned rank-one seed attains these bounds, giving
$$
P_{\mathrm{opt}}=\frac1p\left(\sum_\ell\sqrt{w_\ell}\right)^2.
$$

**Corollary 3.11 (Quadratic clock).** Up to an affine relabeling, the weights for one copy are the square-value distribution, and multiple copies convolve it. Let $\varepsilon=\left(\frac{-1}{p}\right)$. The sum of two squares has $p+\varepsilon(p-1)$ representations at zero and $p-\varepsilon$ at every other value. Its weight is $\mu+(\varepsilon/p)(\delta_0-\mu)$ with $\mu$ uniform. Convolving gives
$$
P_1=\frac{(1+(p-1)/\sqrt2)^2}{p^2},\qquad
P_{2r}=\frac{\bigl(\sqrt{1+(p-1)(\varepsilon/p)^r}+(p-1)\sqrt{1-(\varepsilon/p)^r}\bigr)^2}{p^2}.
$$
In particular,
$$
P_2=\frac{\bigl(\sqrt{p+\varepsilon(p-1)}+(p-1)\sqrt{p-\varepsilon}\bigr)^2}{p^3},
\qquad
1-P_{2r}=\frac{p-1}{4}p^{-2r}+O(p^{-3r})
$$
as $r\to\infty$ for fixed $p$.

For the real golden sampling kernel $K_{ij}=\rho^{|t_i-t_j|}$ with $\rho=\varphi^{-1}$ and gaps $t_i-t_{i-1}\ge g>0$, the adjacent-difference inverse and geometric row-sum bounds give
$$
\frac{1-r_*}{1+r_*}\le\lambda_{\min}(K)\le\lambda_{\max}(K)\le
\frac{1+r_*}{1-r_*},\qquad r_*=\rho^g .
$$
Here the row sums of both $K$ and the absolute tridiagonal inverse are bounded by $(1+r_*)/(1-r_*)$. For positive integer gaps this gives $\kappa_2(K)\le\varphi^6$. [Golden-transform conditioning](../research/papers/mathematics-of-hidden-information/quantum-information-and-geometry.md#sharp-real-bounds-and-the-best-place-to-repair-a-gap)

## 4. The Quadratic Linearization Trichotomy

### 4.1 The Polarization Map

**Lemma 4.1 (Universal Polarization Jacobian).** Let $R$ be a commutative ring with involution $\sigma$, let $r\ge1$, and let $B$ on $R^r$ be Hermitian, with the convention that it is $\sigma$-linear in its first argument and linear in its second. This includes symmetric bilinear forms when $\sigma=\mathrm{id}$. Write $Q(u)=B(u,u)$ and define
$$
T_\iota(u,v)=(a,b)=(u+\iota v,u-\iota v),\qquad \epsilon=-\iota\sigma(\iota).
$$

1. The identity
   $$
   B(a,b)=Q(u)+\epsilon Q(v)+\sigma(\iota)B(v,u)-\iota B(u,v)
   $$
   holds over $R$. The last two terms cancel for symmetric $B$ and trivial $\sigma$. For Hermitian $B$, their sum has the form $\sigma(z)-z$ and vanishes after an additive trace $\tau$ with $\tau\circ\sigma=\tau$, in particular in a phase read through that trace.
2. The scalar block $\left(\begin{smallmatrix}1&\iota\\1&-\iota\end{smallmatrix}\right)$ has determinant $-2\iota$. On $R^r\times R^r$ the determinant is $(-2\iota)^r$, and the map is invertible exactly when $(2\iota)=R$.
3. This map polarizes an ordinary pair of quadratic phases or reads when one can choose $\iota$ with $(2\iota)=R$ and $\iota\sigma(\iota)=-1$. For a conjugate pair one can take $\iota=1$ and $\epsilon=-1$, with invertibility controlled by $(2)$, because conjugation reverses the phase on the second copy. A displaced read instead gives
   $$
   B_h(x)=Q(x+h)-Q(x)-Q(h)=B(x,h)+\sigma(B(x,h)).
   $$
   For a scalar square and trivial $\sigma$, this is multiplication by $2h$ and its image ideal is $(2h)$. For a general form, the recovery condition depends on the pairing with the chosen offsets.

*Proof.* Expanding $B(u+\iota v,u-\iota v)$ gives the first identity. For the second, subtracting and adding the output coordinates yields $a-b=2\iota v$ and $a+b=2u$. A bijection forces multiplication by $2\iota$ to be surjective on each coordinate, hence $2\iota$ is a unit. Conversely a unit $2\iota$ gives the inverse $u=(a+b)/2$ and $v=(a-b)/(2\iota)$. Substituting $\epsilon=\pm1$ and expanding $Q(x+h)$ proves the remaining identities.

**Theorem 4.2 (Quadratic Linearization Trichotomy).** The polarization of quadratic phase or norm reads has the following regimes.

- **I. Odd-modulus cyclotomic rings.** Let $R_q=(\mathbb Z/q\mathbb Z)[X]/(X^n+1)$ with $q$ odd and $n=2^k\ge2$, and put $\zeta_4=X^{n/2}$. The same assertions apply over an odd finite field with a square root $\zeta_4$ of $-1$. The map $T_{\zeta_4}$ polarizes ordinary copies. When $R_q\cong\prod_{\ell=1}^m\mathbb F_Q$, a scalar quadratic clock with unit coefficient has
  $$
  P_1(R_q)=
  \left[\frac{(1+(Q-1)/\sqrt2)^2}{Q^2}\right]^m,\qquad
  P_{2r}(R_q)=
  \left[\frac{\bigl(\sqrt{1+(Q-1)Q^{-r}}+(Q-1)\sqrt{1-Q^{-r}}\bigr)^2}{Q^2}\right]^m.
  $$
  For a symmetric matrix $S$ of size $r$, the flat phase state $|\Psi_S\rangle=|R_q|^{-r/2}\sum_u\chi(u^{\mathsf T}Su)|u\rangle$ has uniform single-copy Fourier probabilities when $S$ is invertible. Two ordinary copies give the exact graph state
  $$
  (I\otimes\mathcal F_{R_q^r}^\dagger)\,T_{\zeta_4}|\Psi_S\rangle^{\otimes2}
  =|R_q|^{-r/2}\sum_{a\in R_q^r}|a\rangle|Sa\rangle .
  $$
  Measurements determine $S$, including its kernel, once the sampled inputs span $R_q^r$.
- **II. Formally real rings and Hermitian forms.** With trivial involution, $\iota^2=-1$ has no solution in $\mathbb R$ or $\mathcal O_N$. Conjugate pairs give the Wigner amplitude for continuous chirps and an exact graph state for finite Hermitian Gram phases when $2$ is a unit and the trace pairing is perfect. Displaced reads give shearing interferometry over $\mathbb R$, signed recovery over $\mathbb Z_p$ under the hypotheses in Section 4.3, and two-offset quadrature for a quadratic extension.
- **III. Dyadic and real-amplitude boundaries.** Over $R_{2^e}=(\mathbb Z/2^e\mathbb Z)[X]/(X^n+1)$ with $e\ge2$ and $n=2^k\ge2$, the kernel of $T_{\zeta_4}$ is
  $$
  \ker T_{\zeta_4}=\{(-\zeta_4 v,v):v\in 2^{e-1}R_{2^e}\}
  $$
  on one coordinate, with order $2^n$. Even when the circuit exists over an odd modulus, a nonuniform real-amplitude slice or a sparse tagged slice has positive conditional Fourier entropy, as quantified by Theorem 4.4.

*Proof of the regime split.* In Regime I, $(2\zeta_4)=R_q$ and $\zeta_4^2=-1$, so Lemma 4.1 gives the ordinary-copy transformation. In Regime II, formal reality obstructs the required square root for the symmetric ordinary-copy transformation. With $\iota=1$ the Jacobian is a unit whenever $2$ is a unit, and the sign is appropriate for a conjugate copy. Over the real subfield tower the displaced pairing supplies the two components directly, as shown in Section 4.3. In Regime III, $\zeta_4$ remains a unit but $(2\zeta_4)=(2)\subsetneq R_{2^e}$. The two output coordinates vanish exactly when $u=-\zeta_4 v$ and $2v=0$. Since $R_{2^e}$ is free of rank $n$ over $\mathbb Z_{2^e}$, there are $2^n$ such values of $v$. The entropy statement is Theorem 4.4.

### 4.2 Odd-Modulus Recovery and Parameter Benchmarks

For the cyclotomic ring, use $\chi(z)=\exp(2\pi i\,\operatorname{Tr}_{R_q/(\mathbb Z/q\mathbb Z)}(z)/q)$. The trace pairing is perfect because the cyclotomic polynomial $X^n+1$ is separable modulo each prime dividing the odd modulus $q$. For the field case use a nontrivial additive character. With $G=R_q^r$ and $M=|G|$, our convention is $\mathcal F_G|y\rangle=M^{-1/2}\sum_{b\in G}\chi(y^{\mathsf T}b)|b\rangle$, so the measured Fourier transform $\mathcal F_G^\dagger$ uses the conjugate character. Over each field factor of size $Q$, $a b$ takes the value zero on $2Q-1$ pairs and any nonzero value on $Q-1$ pairs. Corollary 3.11 therefore gives the scalar-clock formula in Theorem 4.2. The tensor product across the $m$ CRT factors multiplies the optimal probabilities, by applying the same covariant measurement formula to their product character weights. The precise single-copy scaling at large $Q$ is $P_1(R_q)=2^{-m}(1+O(Q^{-1}))^m$.

For single-copy Gram phases with invertible $S$, completing the square shifts $u$ by $\tfrac12 S^{-1}y$ and leaves a Fourier modulus independent of $y$. Normalization then makes every probability $|R_q|^{-r}$. On two copies, Lemma 4.1 with $B(a,b)=a^{\mathsf T}Sb$ gives $u^{\mathsf T}Su+v^{\mathsf T}Sv=a^{\mathsf T}Sb$, so
$$
T_{\zeta_4}|\Psi_S\rangle^{\otimes2}
=|R_q|^{-r}\sum_{a,b}\chi(a^{\mathsf T}Sb)|a\rangle|b\rangle .
$$
In the inverse Fourier transform of the second register, character orthogonality leaves just the term $y=Sa$, proving the graph formula.

**Gram sampling law.** Suppose $R_q=\prod_{\ell=1}^s\mathbb F_{Q_\ell}$ and the graph is prepared afresh for each shot. With $m\ge r$ independent shots, the probability that the observations determine an arbitrary symmetric $S$ is

$$
\Pr(\text{all sample matrices have rank }r)
=\prod_{\ell=1}^s\prod_{j=0}^{r-1}(1-Q_\ell^{\,j-m}).
$$

Each measured first coordinate is uniform in $R_q^r$. In factor $\ell$ the $m$ inputs form the rows of a uniform $m\times r$ matrix. After $j$ independent columns, exactly $Q_\ell^j$ of the $Q_\ell^m$ possible next columns would fail to extend their span. The CRT factors are independent. A spanning set fixes $S$ and hence its kernel. Conversely, if the inputs miss a span in one factor, choose a nonzero vector $w$ orthogonal to that span in that factor. The nonzero symmetric update $ww^{\mathsf T}$ annihilates every sampled input there, and setting the update to zero in all other factors gives a second matrix with the same record. Thus reconstruction with certainty is conditional on spanning. For $r=m=2$ over $\mathbb F_5\times\mathbb F_5$, the probability is $9216/15625=0.589824$. Each graph shot uses two phase-state preparations.

The parameter benchmarks for Theorem 4.2, Regime I, use supplied phase ensembles at the listed ring parameters. [Scalar-clock benchmark receipt](cyclotomic/receipts/exp1_two_copy_phase.json)

| Ring / parameter set | $(n,q)$ | CRT slots $m$ | $P_1(R_q)$ | $P_2(R_q)$ | $P_4(R_q)$ |
|---|---|---|---|---|---|
| $\mathbb F_{109}$ (specimen) | $(1,109)$ | 1 | 0.5038073449 | 0.9984301922 | $1-1.9042\times10^{-7}$ |
| Small split ring | $(4,5)$ | 2 | 0.2669848846 | 0.9864852828 |  |
| Fully split ring | $(4,17)$ | 4 | 0.0757738887 | 0.9609389242 | 0.9998132519 |
| ML-KEM | $(256,3329)$ | 128 | $2.9388\times10^{-39}$ | 0.9999980183 | $1-2.35\times10^{-20}$ |
| ML-DSA | $(256,8380417)$ | 256 | $8.6364\times10^{-78}$ | 0.9999947589 | $1-1.09\times10^{-19}$ |
| Falcon-512 | $(512,12289)$ | 512 | $7.7203\times10^{-155}$ | 0.9928773198 | $1-6.90\times10^{-11}$ |

Over $\mathbb F_7$, where $-1$ is nonsquare, $u^2+v^2$ is still surjective and Corollary 3.11 gives $P_2=0.941519$ with $\varepsilon=-1$. This control separates the probability of distinguishing clock states from the existence of the displayed linear factorization.

### 4.3 Conjugate Pairs and Displaced Quadrature

For a finite Hermitian matrix $S=S^\dagger$, take $\iota=1$ and use a $\sigma$-invariant additive character $\chi$ with a perfect pairing $(y,b)\mapsto\chi(y^\dagger b)$. Lemma 4.1 sends the difference of the two quadratic phases to $\chi(a^\dagger Sb)=\chi((Sa)^\dagger b)$. The inverse Fourier transform again gives the graph state, now from $|\Psi_S\rangle\otimes|\Psi_S^*\rangle$.

For the real Gaussian chirp $\psi_{A,B}(x)=g_\sigma(x)e^{i(Ax^2/2-Bx)/\hbar}$, let $g_\sigma$ be a normalized centered Gaussian amplitude with position variance $\sigma^2$. Two ordinary copies under the orthogonal rotation $u=(x+y)/\sqrt2$, $v=(x-y)/\sqrt2$ have a separable phase in $u$ and $v$. The Fourier read of $v$ has mean zero and variance $\hbar^2/(4\sigma^2)+A^2\sigma^2$, a record that loses the sign of $A$ and all of $B$. A prepared conjugate partner replaces the phase by $(Au-\sqrt2B)v/\hbar$. The negative-phase partial Fourier transform is the Wigner amplitude $\sqrt{\pi\hbar}\,W_\psi(u/\sqrt2,p_v/\sqrt2)$, whose conditional momentum mean is $Au-\sqrt2B$ and variance is $\hbar^2/(4\sigma^2)$. The partner is an additional preparation resource because complex conjugation is antiunitary.

A displaced read $J_h(x)=\psi_{A,B}(x+h)\overline{\psi_{A,B}(x)}$ has spatial frequency peak at $Ah/\hbar$ and phase $(Ah^2/2-Bh)/\hbar$ modulo $2\pi$. One calibrated shear leaves $B$ modulo $2\pi\hbar/|h|$. Two incommensurate shears make the exact record injective on $(A,B)$. Alternatively, the means of $P\pm\kappa X$ are both $-B$ and the variance difference is $4A\kappa\sigma^2$. For a generalized position input the conditional momentum has delta support on the affine line. Normalized Gaussian preparations have the finite variance above. [Real kernel, two-copy control, and displaced recovery](../research/papers/mathematics-of-hidden-information/gaussian-and-golden-observer-geometry109.md#a2-the-real-metaplectic-kernel-and-phase-recovery)

For an even series $F(R)=C_0+C_2R^2+C_4R^4+\cdots$ with integral coefficients, $C_2$ a unit and $p$ odd, set $R=p^e u$ and $h=p^s b$ with $e,s\ge1$ and $b$ a unit. Its displaced read $B_h(R)=F(R+h)-F(R)-F(h)+F(0)$ satisfies
$$
p^{-e-s} B_h(p^e u)=2C_2bu+p^{2\min(e,s)}E(u).
$$
Each mixed monomial beyond the quadratic term has at least two additional factors of $R$ or $h$, so $E$ is a convergent integral power series on $\mathbb Z_p$. The difference quotient of $E$ is integral. The normalized read therefore preserves every $p$-adic distance because $2C_2b$ is a unit. It is bijective on each finite quotient and hence on $\mathbb Z_p$.

For $\mathcal O_N=\mathbb Z[\zeta_{4N}+\zeta_{4N}^{-1}]$ and the maximal real quadratic subfield step, let $E_N$ and $E_{N/2}$ be the fraction fields of $\mathcal O_N$ and $\mathcal O_{N/2}$, and let $\tau$ be the relative involution. For nonzero $h$ and $\tau(\theta_1)=-\theta_1$, $\theta_1^2=2+\theta_2$, the displaced norm read is $\operatorname{Tr}_{E_N/E_{N/2}}(x\tau(h))$. Its integral kernel is $\mathcal O_N\cap h E_{N/2}\theta_1$. Writing $x\tau(h)=a+\theta_1 b$ over $E_{N/2}$, the offsets $h,\theta_1 h$ give $2a$ and $-2(2+\theta_2)b$ and so determine $x$. In the relative cyclotomic field step $K_k/K_{k-1}$ the same calculation uses the trace-zero element $X$ in place of $\theta_1$. The reported maximal-real checks used $N=2,4,8$, with zero residual across 68 cases. [Maximal-real quadrature receipt](cyclotomic/receipts/exp9_maximal_real_tower.json)

### 4.4 The Conditional Entropy Boundary

**Theorem 4.4 (Sharp Entropy Characterization of the Linearization Boundary).** Let $R_q$ be a finite commutative ring of odd characteristic $q$ with $\zeta_4^2=-1$. Set $G=(R_q^r,+)$, $M=|G|$, and $J u=\zeta_4 u$. The Fourier transform uses the additive characters of $G$, indexed by $y\in G$ when the Fourier pairing is perfect. For a normalized pure state $|\Psi\rangle=\sum_{u\in G}\Psi(u)|u\rangle$, let $(A,Y)$ be the measurement outcomes after $(I\otimes\mathcal F^\dagger)T_{\zeta_4}$ acts on two ordinary copies. For $\Pr(A=a)>0$ put
$$
c_a(b)=
\frac{\Psi\!\left(\tfrac{a+b}{2}\right)\Psi\!\left(\tfrac{a-b}{2\zeta_4}\right)}
     {\sqrt{\Pr(A=a)}}.
$$

1. **Zero-entropy criterion.** The conditional Shannon entropy $H_1(Y\mid A)$ is zero exactly when every active slice is a Fourier character up to a constant phase and normalization:
   $$
   c_a(b)=M^{-1/2}e^{i\phi_a}\chi_{y_a}(b).
   $$
   This holds exactly when $|\Psi(u)|=M^{-1/2}$ for all $u$, and up to a constant phase the phase function is
   $$
   f(u)=\lambda(u)\,\beta(u,u/2),\qquad
   \beta(Jh,Jk)=\beta(h,k)^{-1}\quad(h,k\in G),
   $$
   where $\lambda$ is an additive character and $\beta$ is a symmetric bicharacter, meaning it is an additive character in each argument. For cyclotomic $R_q$, the phases are quadratic polynomials modulo $q$ in $\mathbb Z_q$ coordinates, with polarization satisfying the displayed compatibility. In particular, the phases $\chi(u^{\mathsf T}Su)$ of Theorem 4.2 and their products with any additive character meet the criterion.
2. **Quantitative amplitude and tag bounds.** With entropies in bits, every active slice satisfies
   $$
   H_1(Y\mid A=a)\ge H_2(Y\mid A=a)\ge H_\infty(Y\mid A=a)
   \ge \log_2 M-2\log_2\|c_a\|_1.
   $$
   If each copy carries an orthogonal label, write $w_a(t_1,t_2)$ for the conditional probability of the two labels and $c_{a,t_1,t_2}$ for the normalized slice in that label pair. Tracing out the labels gives
   $$
   H_1(Y\mid A=a)\ge
   \sum_{t_1,t_2}w_a(t_1,t_2)\log_2
   \left(\frac{M}{|\operatorname{supp}(c_{a,t_1,t_2})|}\right),
   $$
   where the sum ranges over label pairs of positive weight. In particular, any positively weighted sparse slice forces positive entropy. The exact tagged zero-entropy condition is that all active slices for each $a$ Fourier-transform to the same point mass.

*Proof.* The average $H_1(Y\mid A)$ vanishes exactly when each active conditional distribution is a point mass. Inverting the unitary Fourier transform gives the character criterion. A single active row of constant nonzero modulus already forces full support of $\Psi$, because $b\mapsto(a+b)/2$ runs over $G$. Write $\ell(u)=\ln|\Psi(u)|$. Holding $a=u+Jv$ fixed while $b$ changes by $2h$ takes $(u,v)$ to $(u+h,v+Jh)$. Constant row modulus gives
$$
\ell(u+h)-\ell(u)+\ell(v+Jh)-\ell(v)=0
\qquad(u,v,h\in G).
$$
For fixed $h$, the first difference is independent of $u$. Summing over $u$ makes it zero. Thus the modulus is constant, and normalization gives $M^{-1/2}$.

For the phase, normalize $f(0)=1$ and write $\Delta_h f(u)=f(u+h)/f(u)$. The character criterion makes each second multiplicative difference in $b$ equal to $1$. In $(u,v)$ coordinates this says
$$
\Delta_h\Delta_k f(u)\,\Delta_{Jh}\Delta_{Jk}f(v)=1
\qquad(u,v,h,k\in G).
$$
Since $u$ and $v$ are independent, the first factor is independent of $u$ and defines $\beta(h,k)$, and the identity gives the compatibility condition. The difference operators commute, and the identity $\Delta_{h+h'} f(u)=\Delta_h f(u+h')\Delta_{h'} f(u)$ makes $\beta$ multiplicative in both arguments. The function $u\mapsto\beta(u,u/2)$ has second difference $\beta(h,k)$. Dividing $f$ by it gives a function with trivial second differences and value $1$ at zero, hence the character $\lambda$. Conversely, the compatibility makes every row's second differences trivial. Dividing a row by its value at zero then makes it an additive character. In coordinates for the cyclotomic ring, a bicharacter has the form $e^{2\pi i h^{\mathsf T}Bk/q}$ for a symmetric $\mathbb Z_q$-matrix $B$, so the phase in the theorem has an ordinary quadratic exponent. For $R_q$-bilinear Gram polarizations, compatibility follows from $J^2=-I$. A general quadratic exponent can fail this condition. For example, over $\mathbb F_5\times\mathbb F_5$ with $\zeta_4=(2,-2)$, the cross term $u_1u_2$ is preserved by $J$, so its polarization is preserved instead of inverted.

For the quantitative bound, each Fourier probability is at most $M^{-1}\|c_a\|_1^2$ by the triangle inequality in the Fourier sum. This bounds the min-entropy, and Rényi monotonicity gives the other inequalities. Writing $p_a(y)=|\widehat c_a(y)|^2$ and $C_a(d)=\sum_b c_a(b+d)\overline{c_a(b)}$, the unitary Fourier transform of $C_a$ is $\sqrt M\,p_a$. Hence $\sum_y p_a(y)^2=M^{-1}\sum_d|C_a(d)|^2$ by Plancherel. By Cauchy–Schwarz a normalized slice $c$ has $\|c\|_1^2\le|\operatorname{supp}(c)|$, and $\|c\|_1^2<M$ whenever its modulus is nonuniform on $G$. Tracing out orthogonal labels mixes the normalized slice distributions with posterior weights $w_t$, where $t$ ranges over label pairs. At a fixed $a$ the explicit Shannon and min-entropy bounds are

$$
\begin{aligned}
H_1(p_a)&\ge \sum_t w_t H_1(|\widehat c_{a,t}|^2)
\ge \sum_t w_t\bigl(\log_2 M-2\log_2\|c_{a,t}\|_1\bigr)
\ge \sum_t w_t\log_2(M/S_t),\\
H_\infty(p_a)&\ge -\log_2\!\left(M^{-1}\sum_t w_t\|c_{a,t}\|_1^2\right),
\qquad S_t=|\operatorname{supp}(c_{a,t})|.
\end{aligned}
$$

For the first bound use Shannon concavity. For the second bound use the upper bound on the largest probability in a mixture. The mixture is a point mass precisely when each positive-weight component is that same point mass.

For nonnegative untagged amplitudes, the only zero-entropy input is the uniform state. For a norm-tagged model, the lower bound applies whenever an active tag restricts the row support. The squared-norm-tagged Gaussian fixtures use odd moduli and model the magnitude envelope and orthogonal tags of Definition 3.4 of Anthropic's first lattice paper. That definition uses a class state at dyadic precision. The dyadic kernel theorem here concerns the specified cyclotomic coordinate map, and the entropy theorem concerns the invertible odd-modulus read. Applying the read to the native class state requires an explicit conversion to its input model. [Anthropic, *Galactic quasi-polynomial quantum algorithms for integral and module lattices*, Definition 3.4](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf) · [Model and access assumptions](cyclotomic/EXTENSION_SUMMARY.md#5-scope-of-the-conclusions)

### 4.5 Graph probability and the scope of the controls

Let $w_a=\Pr(A=a)$ and $p_a(y)=\Pr(Y=y\mid A=a)$. For a proposed linear map $S$, the probability of the specified read landing on its graph is

$$
P_{\mathrm{graph}}(S)=\sum_a w_a p_a(Sa)
\ \le\ \sum_a w_a\max_y p_a(y).
$$

The upper bound allows a separate predicted value in every row. The mass on one linear graph is one exactly when every active row is concentrated at $Sa$. For a general joint state, rows supported at $y=a^2$ with uniform $a\in\mathbb F_5$ give zero conditional entropy. A linear map $a\mapsto sa$ agrees only at $a=0$ and $a=s$, so the best linear graph has mass $2/5$. This is a control on the graph criterion for general joint states.

For the two identical copies in Theorem 4.4, the zero-entropy condition has more structure. Write $J=\zeta_4$ acting by multiplication. Then $u=(a+b)/2$ and $v=-J(a-b)/2$. Substitution of $f(u)=\lambda(u)\beta(u,u/2)$ gives the row phase

$$
f(u)f(v)=
\lambda((I-J)a/2)\,\lambda((I+J)b/2)\,\beta(a,b/2).
$$

The last two factors define an affine additive Fourier label as a function of $a$. For example, multiplying a quadratic Gram phase over $\mathbb F_5$ by the linear phase $\chi(u)$ with $J=2$ shifts the graph to $y=Sa+4$. The additive part can also fail to be linear over the coefficient ring. In $\mathbb F_{25}$ with $J=2$ and $\chi$ the field-trace character to $\mathbb F_5$, the phase $f(u)=\chi(uu^5)$ gives $y=a^5$. The trace pairing makes Frobenius self-adjoint, so the row phase is $\chi(a^5 b)$. The resulting graph is linear over $\mathbb F_5$ and nonlinear over $\mathbb F_{25}$. The homogeneous $R_q$-linear Gram graph has zero intercept and an $R_q$-linear label map. Once the graph law is known, §4.2 gives the probability that the sampled inputs determine the map.

| Existing numerical control | Reported result |
|---|---|
| exp6, rank-$r$ Gram graph collapse | All seven fixtures recovered the tested invertible Gram matrices or singular kernels, with maximum full-state residual $4.30\times10^{-16}$ on a $43{,}046{,}721$-coordinate state. |
| Regev Gaussian | $2.958$ bits of conditional entropy. |
| Odd-modulus squared-norm-tagged Gaussian model | $4.383$ bits of conditional entropy, compared with $1.82\times10^{-30}$ bits for the phase control. |

The exp6 fixtures used $\mathbb Z_3[X]/(X^2+1)$, $\mathbb Z_5[i]$, and $\mathbb Z_3[X]/(X^4+1)$.

The broader entropy sweep covers $q\in\{3,5,13,17\}$ and $r\in\{1,2\}$. Its tagged rank-two entries at $q=13,17$ use the $A=0$ slice. The separate conversion controls at $q\in\{3,5\}$ and $r\in\{1,2\}$ retain $3.02$–$8.82$ bits following equal-tag postselection and $3.08$–$8.69$ bits following coherent tag erasure. The success probabilities of these postselections are reported separately from the conditional entropies. For the supplied quadratic oracle, phase kickback prepares the Gram phase in one query and supplies the positive control for the same output test. [Gram replay](cyclotomic/receipts/exp6_bridge1_gram_linearization.json) · [Entropy sweep](cyclotomic/receipts/exp10_entropy_barrier.json) · [Tag and oracle controls](cyclotomic/receipts/exp11_phase_kickback_audit.json)

## 5. The Golden Map at Real and Finite Places

### 5.1 The Golden Return Clock

Let $\varphi=(1+\sqrt5)/2$ and $C=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)$. In the basis $(\varphi,1)$, $C$ is multiplication by $\varphi^2$ on $\mathbb Z[\varphi]$. For each odd $p$ put $h_p=\operatorname{ord}_p(C)$ and $k_p=v_p(C^{h_p}-I)$. The upper-right entry of $C$ is $1$, so Corollary 3.7 applies at every odd prime without changing the position start state. At $p=109$, $h_{109}=54$ and $k_{109}=1$, giving period $54\cdot109^{e-1}$ at precision $109^e$. The half-period satisfies $C^{27\cdot109^{e-1}}\equiv-I\pmod{109^e}$, whose Weil lift acts as spatial parity up to phase. The two golden reductions of the binary icosahedral group generate $\mathrm{SL}_2(\mathbb Z/109^e\mathbb Z)$ at every $e\ge1$. [Golden-clock proof note](../research/papers/mathematics-of-hidden-information/golden-clock-fidelity-and-sl2-generation.md)

### 5.2 Real Metaplectic Flow and Mellin Diagonalization

Set $s_0=2\ln\varphi$ and write
$$
C^t=\cosh(s_0t)I+\frac{\sinh(s_0t)}{\sqrt5}(2C-3I)
=\begin{pmatrix}a_t&b_t\\c_t&d_t\end{pmatrix},\qquad
b_t=\frac{2}{\sqrt5}\sinh(s_0t).
$$
In canonical eigencoordinates the lift is the squeeze $S_t=e^{-is_0t\widehat D/\hbar}$ with $\widehat D=(\widehat X\widehat P+\widehat P\widehat X)/2$. In the Heisenberg convention $S_t^\dagger\widehat X S_t=e^{s_0t}\widehat X$ and $S_t^\dagger\widehat P S_t=e^{-s_0t}\widehat P$. On either half-axis the Mellin transform is

$$
\mathcal M f(s)=\int_0^\infty f(x)x^s\,\frac{dx}{x},\qquad
f(x)=\frac{1}{2\pi i}\int_{c-i\infty}^{c+i\infty}\mathcal M f(s)x^{-s}\,ds
$$

on a line of convergence and Fourier inversion, for example for smooth compactly supported inputs. The transform on $s=1/2+i\omega$ is unitary with spectral measure $d\omega/(2\pi)$. It diagonalizes $(S_t\psi)(x)=e^{-s_0t/2}\psi(e^{-s_0t}x)$ with multiplier $e^{i\omega s_0t}$. Log-stride sampling $x_j=x_0\varphi^{2gj}$ aliases Mellin frequencies separated by $\pi/(g\ln\varphi)$. A second comb shifted in $\ln x$ distinguishes a specified pair when it gives the aliases different phases. [Mellin inversion and shifted-comb calculation](../research/papers/mathematics-of-hidden-information/gaussian-and-golden-observer-geometry109.md#a1-logarithmic-sampling-and-mellin-inversion)

Conjugating back to position coordinates gives the Fresnel branch of the linear canonical transform for $t\ne0$,
$$
(U(t)\psi)(x)=
\frac{e^{-i\pi\operatorname{sgn}(b_t)/4}}{\sqrt{2\pi\hbar|b_t|}}
\int_{\mathbb R}
e^{i(d_t x^2-2xy+a_t y^2)/(2\hbar b_t)}\psi(y)\,dy .
$$

For $t=0$, $U(0)=I$. The formal position kernel for an input $\delta_{x_0}$ has $A=d_t/b_t$ and $B=x_0/b_t$ in the phase of §4.3. Its flat squared modulus is a kernel intensity for a generalized state. For normalized localized inputs the envelope can carry position information. The finite Weyl map and the real Fresnel kernel quantize the same canonical map in their respective models. The existing centered-grid comparison gives strong convergence over fixed time windows. [Collins's diffraction kernel](https://doi.org/10.1364/JOSA.60.001168) · [Centered-grid alignment and convergence](../research/papers/mathematics-of-hidden-information/golden-bridge-continuum-gradiometer.md#6-the-real-line-continuum-limit)

### 5.3 Golden Theta Unfolding

Let $K=\mathbb Q(\sqrt5)$, with $\bar\alpha$ the other embedding of $\alpha\in K$, and define
$$
\Theta(r,u)=\sum_{\alpha\in\mathcal O_K}
e^{-\pi r(e^u\alpha^2+e^{-u}\bar\alpha^2)},\qquad r>0.
$$
Multiplication by $\varphi$ permutes the lattice and makes $\Theta$ periodic in $u$ with period $s_0$. Since $K$ has class number one, choose a generator for each nonzero ideal and unfold its full unit orbit over the $u$-axis. The two signs of each generator cancel the factor of two from the logarithmic Jacobian for $(re^u,re^{-u})$. The two resulting gamma integrals give
$$
\int_0^\infty r^s\frac{dr}{r}\int_0^{s_0}\bigl(\Theta(r,u)-1\bigr)\,du
=\pi^{-s}\Gamma(s/2)^2\zeta_{\mathbb Q(\sqrt5)}(s)
\qquad(\operatorname{Re}s>1).
$$

**Remark 5.2 (Archimedean vs. $p$-Adic Complexity Duality).** The same matrix $C=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)$ has the following two place-by-place readings.

| Place | State space and transform | Dynamics of $C$ | Observable structure |
|---|---|---|---|
| **Archimedean** $(\mathbb R)$ | $L^2(\mathbb R_+)$ in Mellin coordinates and the theta series of $\mathcal O_K=\mathbb Z[\varphi]$ | Hyperbolic stretching with exponent $s_0=2\ln\varphi$, giving a chaotic automorphism on the torus | Continuous Fresnel chirp and a theta average unfolding to $\pi^{-s}\Gamma(s/2)^2\zeta_{\mathbb Q(\sqrt5)}(s)$ |
| **Non-Archimedean** $(\mathbb Q_p,\ p\text{ odd})$ | Finite Weil representation on $\mathbb C^{p^e}$ | Graded congruence tower with exact refocusing after $h_p p^{\max(0,e-k_p)}$ steps | The ultrametric of Corollary 3.7, $d_F(j,j')=\max(0,e-k_p-v_p(j'-j))\ln p$ |

At a finite place the logarithm of the state-space dimension is $\ln(p^e)=e\ln p=-\ln|p^e|_p$. Each additional resolved congruence digit contributes one $\ln p$ to the corresponding fidelity distance. Over $\mathbb R$, $s_0$ sets the logarithmic stretching per step and the period of the squared-embedding theta profile. These are place-specific readings of the same unit action.

The angular integral keeps the zeroth Fourier coefficient in $u$. A cosine-weighted read accesses a nonconstant angular coefficient because the theta profile is even under exchange of embeddings. The finite clock comes from reducing multiplication by the squared unit $\varphi^2$ on the integral coefficient lattice. [Theta unfolding and algebraic unit action](../research/papers/mathematics-of-hidden-information/gaussian-and-golden-observer-geometry109.md#a3-the-golden-lattice-and-the-angular-average)

## 6. The 109 specimen and verification

A prime qualifies for the three-trait census if it is $1$ modulo $4$, both roots of $T^2-T-1$ are primitive modulo $p$, and $p-1=2^a3^b$ with $a\ge2$, $b\ge0$. For each split prime the primitivity test raises both roots to $(p-1)/\ell$ for prime factors $\ell$ of $p-1$. The sieve through $10^7$ gives seven hits, and the enumeration of Pierpont candidates through $10^{15}$ gives fourteen. The least hit is 109. The fourth trait in the bounded search is $(p-1)\mid B^3$ and $B^3\equiv-2\pmod p$ for an integer base $1\le B\le20$. The divisibility bounds $p$ by $8001$, and the only hit is $(p,B)=(109,6)$. [Prime enumeration and complete lists](cyclotomic/EXTENSION_SUMMARY.md#3-confluence-prime-enumeration) · [Enumeration receipt](cyclotomic/receipts/exp12_confluence_primes.json)

At $109$ the golden root lifts give $h=54$ and $k=1$. These values determine the numerical instance of the fidelity law. The maximal first-level split, null, and non-split periods are $108$, $109$ (or $218$ with the sign), and $110$. The distinct golden branches fill the entire determinant-one group at every depth by the separate generation argument. [Clock-type and generation proofs](../research/papers/mathematics-of-hidden-information/golden-clock-fidelity-and-sl2-generation.md)

The dependency-free Lean 4.26.0 source checks six algebraic components. These cover the symmetric Gram identity, the two-copy inverse with a supplied inverse of $2$ and its scalar surjectivity converse, the dyadic kernel and its coefficient count, the ramified exponent threshold, the clipped-valuation ultrametric, and the maximal-real quadrature identity. The archived audit reports zero admitted proofs and zero custom axioms. The Weil, Fourier, and entropy derivations are given in the paper, and the simulations and enumeration have separate receipts. [Lean proof source](cyclotomic/lean/LinearizationBoundary.lean) · [Exact scope of each checked statement](cyclotomic/EXTENSION_SUMMARY.md#4-lean-formalization) · [Replay guide](cyclotomic/README.md)
