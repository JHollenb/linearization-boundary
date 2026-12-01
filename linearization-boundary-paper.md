# The Linearization Boundary: Congruence Towers and Metaplectic Measurement

Jacob Hollenbeck

November 30, 2026

## Abstract

Finite precision identifies distinct inputs. We give exact criteria for when a second observation can distinguish them through congruence lifting, phase polarization, or conditional Fourier measurement. For an infinite-order integral matrix, the powers hidden at each precision form a cyclic congruence tower. At odd primes, a suitable stabilizer preparation turns the principal returns of any infinite-order element of $\mathrm{SL}_2(\mathbb Z)$ into quantum states with an exact ultrametric fidelity law. The first nontrivial return layer is a quadratic-phase family, and the second is the first at which equal position distributions can coexist with different fidelities between distinct return classes.

The ideal $(2\iota)$ controls invertibility of the polarization map, and the involution determines whether its bilinear measurement uses ordinary or conjugate copies. For the invertible odd-modulus two-copy circuit, we characterize zero conditional Fourier entropy by flat amplitudes and a compatible quadratic phase. The same calculation gives exact Gram graph-state measurement and lower bounds for nonuniform and labelled rows. For the golden matrix, we prove the phase-aligned finite-to-continuum limit on a centered grid. Strong convergence holds on compact time intervals with a specified interpolation. A centered Gaussian has a logarithmic approximation window, while the finite prime-power maps have much longer exact revivals.

## 1. Introduction

### 1.1 Congruence-Filtered Observability and the Two Regimes

An observation is a map $q\colon X\to Y$ from a structured state space to a record. Its kernel is $K=\ker q$ for a homomorphism, and its fibers are $\mathcal F_q(x)=\{x':q(x')=q(x)\}$ for a general map. For homomorphisms with abelian domain, a second observation $c\colon X\to Z$ recovers $K/(K\cap\ker c)\cong\operatorname{im}(c|_K)$. An ordered family of refinements produces a filtration whose successive quotients record what each new observation resolves. Section 2 applies this construction to reductions of integral lattice symmetries.

### 1.2 Overview

The guiding question is whether a second observation resolves the variables identified by the first. The algebraic input is the polarization identity of Lemma 4.1, where the ideal $(2\iota)$ controls invertibility and the involution controls the sign. The entropy statement is Theorem 4.4, where exact conditional Fourier recovery is equivalent to a compatible quadratic preparation and sparse labelled rows force a quantitative entropy gap. The place-by-place comparison follows from the same golden action on two different state spaces. Its finite return law gives an ultrametric, and its centered real-line limit gives a controlled time window for hyperbolic stretching.

Sections 2 and 3 prove the congruence and fidelity laws. Section 4 proves the two-copy and displaced-polarization identities and the entropy characterization. Section 5 develops the continuum limit and the theta comparison.

### 1.3 Prior work and what is new

The group-theoretic half of Sections 2 and 3 is classical. The finite-order case is Minkowski's lemma (Minkowski 1887; Serre 2007, Lemma 1), the infinite-order order law is the lifting-the-exponent computation behind uniform pro-$p$ groups (Dixon, du Sautoy, Mann and Segal 1999), the three reduction types are the conjugacy classes of $\mathrm{SL}_2(\mathbb F_p)$ (Dornhoff 1971), the position law is the stabilizer-overlap formula (Gross 2006; Kueng and Gross 2015), and the optimal measurement of a cyclic family is the square-root measurement for geometrically uniform states (Ban, Kurokawa, Momose and Hirota 1997; Eldar and Forney 2001). The refocusing of returns is known in substance, since the quantum period equals the classical one for odd $N$ (Hannay and Berry 1980; Faure, Nonnenmacher and De Bièvre 2003). We did not find the fidelity law of Theorem 3.2 for every infinite-order element, its ultrametric form in Corollary 3.3, or the level at which position distributions and fidelities decouple, in what we read. The law follows in a few lines from the position law and Proposition 2.2, so it may be folklore, and we did not read Olofsson 2009, the most likely place for prior statements about prime-power return structure.

The two-copy measurement of Section 4 is an instance of a known technique. Cancelling a quadratic phase by combining copies goes back to Decker, Høyer, Ivanyos and Santha 2014, and Regime I of Theorem 4.2 is known in substance: Allcock, Doriguello, Ivanyos and Santha 2024 and 2025 use a square root of $-1$ to conjugate a qudit stabilizer state before Bell sampling (Montanaro 2017; Gross, Nezami and Walter 2021). In Section 5 the finite approximation of Weyl systems (Digernes, Varadarajan and Varadhan 1994), the Ehrenfest time scale (Bonechi and De Bièvre 2000) and Hecke's theta unfolding (Hecke 1917; Yamamoto 2008) are also known. What this paper adds is the ring form with the non-scalar $\zeta_4=X^{n/2}$ and the criterion $(2\iota)=R$, the exact coherent graph-state identity, the closed forms for the quadratic-phase family, the dyadic kernel, the entropy converse with its compatibility condition with $\zeta_4$, and the golden continuum statement with its phase alignment, a strongly convergent interpolation, and the comparison with the exact finite revival. For the continuum literature we read only abstracts and secondary descriptions, so a closer statement of the golden case may exist.

## 2. Congruence Filtrations of Symmetries

For $\Gamma\le\mathrm{GL}_n(\mathbb Z)$, let

$$
\Gamma=K_0(\Gamma)\supseteq K_1(\Gamma)\supseteq K_2(\Gamma)\supseteq\cdots,
\qquad
K_m(\Gamma)=\Gamma\cap\ker\!\left(
\mathrm{GL}_n(\mathbb Z)\longrightarrow\mathrm{GL}_n(\mathbb Z/p^m\mathbb Z)
\right).
$$

The $m$th digit exposes the layer $K_{m-1}(\Gamma)/K_m(\Gamma)$.

**Proposition 2.1 (Finite-order symmetries).** If $M=I+p^kD$ with $D\not\equiv0\pmod p$, then $M^u\equiv I+up^kD\pmod{p^{k+1}}$ for $p\nmid u$. Also $M^p\equiv I+p^{k+1}D\pmod{p^{k+2}}$ for odd $p$ and $k\ge1$, or for $p=2$ and $k\ge2$. These binomial identities apply to negative powers by inversion. They rule out prime-order torsion in $K_1$ at odd $p$ and in $K_2$ at $p=2$. An element of finite order has a prime-order power if it is nontrivial, so these kernels are torsion-free (Minkowski 1887; Serre 2007, Lemma 1). At the first dyadic digit $(I+2D)^2\equiv I\pmod 4$, so a finite-order element of $K_1$ squares to $I$. The kernel in a finite subgroup is therefore abelian of exponent two. Simultaneous diagonalization over $\mathbb Q$ embeds it in $\{\pm1\}^n$. The integral isometry group of a positive-definite form is finite by discreteness and compactness. The condition distinguishing the two cases is the order of the symmetry.

**Proposition 2.2 (Order law).** For $\gamma$ of infinite order, set $m_0=1$ at odd $p$ and $m_0=2$ at $p=2$, let $h=\operatorname{ord}_{p^{m_0}}(\gamma)$, and put $k=v_p(\gamma^h-I)$. Iterating the power congruence gives $\operatorname{ord}_{p^m}(\gamma)=h\,p^{\max(0,m-k)}$ for $m\ge m_0$, as for uniform pro-$p$ congruence subgroups (Dixon, du Sautoy, Mann and Segal 1999; for split and non-split elements of $\mathrm{SL}_2(\mathbb Z)$, Chandra 2026, Lemma 4.3). Thus $K_m(\langle\gamma\rangle)$ is infinite cyclic at every finite precision, and $K_m/K_{m+1}\cong\mathbb Z/p\mathbb Z$ for $m\ge k$.

## 3. Metaplectic Return Orbits and Ultrametric Fidelity

### 3.1 The Position Law

Let $N=p^e$ for odd $p$, $\omega=e^{2\pi i/N}$, and $D(q,m)|z\rangle=\omega^{m(z+q/2)}|z+q\rangle$. Write $X=D(1,0)$ and $Z=D(0,1)$. A Weil operator $U_G$ implements $U_GD(v)U_G^\dagger=D(Gv)$ for $G\in\mathrm{SL}_2(\mathbb Z/N\mathbb Z)$ and is unique up to phase (Weil 1964; Hannay and Berry 1980; Kurlberg and Rudnick 2000).

The diagonal phase $\omega^{s z^2/2}$, with division by $2$ in $\mathbb Z/N\mathbb Z$, implements the lower shear of coefficient $s$. The Fourier transform of negative sign implements $\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$, giving upper shears by conjugation. These matrices generate the determinant-one group over $\mathbb Z/p^e\mathbb Z$. A unimodular column contains a unit, so a swap and a shear reduce it to a coordinate axis, and a diagonal unit pair is a product of shears and swaps. Explicitly $E_{12}(u)E_{21}(-u^{-1})E_{12}(u)=\left(\begin{smallmatrix}0&u\\-u^{-1}&0\end{smallmatrix}\right)$ for a unit $u$. The covariance checks on $X$ and $Z$ extend to the Weyl operators by their product law. An operator commuting with both $Z$ and $X$ is diagonal and constant on the coordinate shifts, hence scalar.

**Lemma 3.1 (Position law).** For $G=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ and $g=\gcd(b,N)$, the position law is

$$
|\langle z|U_G|x\rangle|^2=
\begin{cases}
g/N,&z\equiv ax\pmod g,\\
0,&\text{otherwise}.
\end{cases}
$$

Here $|x\rangle\langle x|=N^{-1}\sum_m\omega^{-mx}D(0,m)$. After conjugating by $U_G$, its $z$ diagonal entry receives contributions only from $m$ with $bm=0$ modulo $N$. Summing over these $g$ values gives $g/N$ when $dz\equiv x\pmod g$ and zero otherwise. Since $ad\equiv1\pmod g$, the condition is $z\equiv ax\pmod g$. This is the stabilizer-overlap formula (Gross 2006; Kueng and Gross 2015). Hannay and Berry 1980 give the corresponding row spacing and squared moduli for their quantizable torus maps. [Hannay and Berry, §2(iii)](https://michaelberryphysics.wordpress.com/wp-content/uploads/2013/07/berry095.pdf#page=7)

### 3.2 Principal Returns

**Theorem 3.2 (Principal-return fidelity).** Let $\gamma\in\mathrm{SL}_2(\mathbb Z)$ have infinite order, let $h=\operatorname{ord}_p(\gamma)$ for an odd prime $p$, and set $k=v_p(\gamma^h-I)$. There is a determinant-one change of basis $g$ over $\mathbb Z$ such that the state $U_\gamma^{hj}U_g|x\rangle$, written in the basis $U_g|z\rangle$, is uniform on the sites $z\equiv x\pmod{p^{s_j}}$, where $s_j=\min(e,k+v_p(j))$. The squared mutual overlap at steps $j,j'$ is $p^{-(e-s_{j'-j})}$. The standard position basis works when $\gamma_{12}\not\equiv0\pmod p$.

*Proof.*
For an infinite-order $\gamma\in\mathrm{SL}_2(\mathbb Z)$ let $h=\operatorname{ord}_p(\gamma)$ and write $\gamma^h=I+p^kD$ with $k=v_p(\gamma^h-I)$. With $m=p^vu$ and $p\nmid u$, Section 2 gives

$$
\gamma^{hm}\equiv I+p^{k+v}uD\pmod{p^{k+v+1}}. \tag{3.1}
$$

Assume $D_{12}\not\equiv0\pmod p$. This holds whenever $\gamma_{12}\not\equiv0\pmod p$. Here $D\bmod p$ is nonzero and traceless and commutes with $\gamma\bmod p$. If $D_{12}\equiv0$, the second coordinate line is its eigenspace for the second diagonal entry, so $\gamma$ must preserve that line. More generally, $D\bmod p$ is nonscalar at odd $p$. Choose a non-eigenvector as the second column of a determinant-one basis and lift the basis to $g\in\mathrm{SL}_2(\mathbb Z)$. Then $(g^{-1}Dg)_{12}\not\equiv0\pmod p$. The adapted preparation is $U_g|x\rangle$ and the adapted position measurement uses the basis $U_g|z\rangle$. Unitary conjugation transfers the fidelity calculation below, and the adapted position measurement gives the same position law.

For $|\psi_j\rangle=U_\gamma^{hj}|x\rangle$, the position law and (3.1) give a uniform distribution on the $p^{e-s_j}$ sites $z\equiv x\pmod{p^{s_j}}$, where $s_j=\min(e,k+v_p(j))$ and $v_p(0)=+\infty$. Hence $H_{\mathrm{pos}}(\psi_j)=(e-s_j)\ln p$. By unitarity the overlap for $j,j'$ is the position probability at $x$ for the return $j'-j$. Thus

$$
F(j,j')=|\langle\psi_j|\psi_{j'}\rangle|^2=p^{-(e-s(j,j'))},
\qquad s(j,j')=\min(e,k+v_p(j'-j)).
$$

This proves the theorem in the chosen basis. $\square$

**Corollary 3.3 (Ultrametric fidelity and refocusing).** The distance

$$
d_F(j,j')=-\ln F(j,j')=\max(0,e-k-v_p(j'-j))\ln p
$$

descends to an ultrametric on $\mathbb Z/p^{\max(0,e-k)}\mathbb Z$. The valuation inequality for $(j_1-j_2)+(j_2-j_3)$ gives

$$
d_F(j_1,j_3)\le\max\bigl(d_F(j_1,j_2),d_F(j_2,j_3)\bigr),
$$

with equality when the two distances on the right differ. Equivalently, $F(j_1,j_3)\ge\min(F(j_1,j_2),F(j_2,j_3))$. Returns refocus to their initial state up to phase exactly when $j\equiv0\pmod{p^{\max(0,e-k)}}$. That the quantum period equals the classical one for odd $N$ is known (Hannay and Berry 1980; Faure, Nonnenmacher and De Bièvre 2003, Lemma 4).

The balls are the congruence classes at the successive levels $0,\ldots,\max(0,e-k)$, so the return classes are the leaves of the corresponding rooted $p$-ary tree. At $e\le k$, all returns refocus. At $e=k+1$, each nonzero step modulo $p$ has position entropy $\ln p$ and each distinct pair of steps modulo $p$ has fidelity $1/p$. At $e\ge k+2$, steps $1$, $1+p$, and $2$ share the same position distribution and have fidelities $F(1,1+p)=p^{-(e-k-1)}$ and $F(1,2)=p^{-(e-k)}$. This gives the sharp level for decoupling position distributions from fidelities between distinct return classes.

**Proposition 3.4 (Reduction types and parity).** With $\Delta=(\operatorname{tr}\gamma)^2-4$, a nonzero square $\Delta\bmod p$ gives a split element with $h\mid p-1$. A nonsquare gives reciprocal eigenvalues in $\mathbb F_{p^2}$ interchanged by Frobenius, so $h\mid p+1$. In the null case $\Delta\equiv0$, write $\gamma=\epsilon(I+J)$ modulo $p$ with $\epsilon\in\{\pm1\}$ and $J^2=0$. If $J\ne0$, then $h=p$ for $\epsilon=1$ and $h=2p$ for $\epsilon=-1$. The scalar cases have $h=1,2$. These types are the conjugacy classes of $\mathrm{SL}_2(\mathbb F_p)$ (Dornhoff 1971). These period types all use the same adapted-initial-state calculation.

The full order is $N_e=h p^{\max(0,e-k)}$. If $h$ is even, the half-power modulo $p$ is $-I$. In odd characteristic an involution is diagonalizable with eigenvalues $\pm1$, and determinant one forces both eigenvalues equal. At level $e$ the negative of the half-power has order dividing two in the kernel of reduction to the first digit. This kernel has odd order since its successive congruence layers are additive $p$-groups. Thus the half-power is $-I$ at every level. The Weil lift gives $U_\gamma^{N_e/2}=c\Pi$ for a phase $c$, with $\Pi|z\rangle=|-z\rangle$. Parity realizes $-I$ (Mezzadri 2002) and commutes with the Weil representation over rings (Cliff, McNeilly and Szechtman 2000). In the Wigner normalization $N^{-2}\sum_{q,m}\operatorname{tr}(\rho D(q,m))$ at the origin, summing the Weyl phases gives $N^{-1}\sum_{q,m}D(q,m)=\Pi$. Parity commutes with the shear and Fourier generators, so $W(0,0)=\operatorname{tr}(\rho\Pi)/p^e$ is conserved and equals $\pm p^{-e}$ for states of definite parity.

### 3.3 Top-Digit Return Family and Copy Recovery

Work in the coordinates of Theorem 3.2, so $D_{12}$ is nonzero modulo $p$. At level $e\ge k+1$ the time $t_e=hp^{e-k-1}$ isolates the top-digit fiber because $\gamma^{t_e}\equiv I+p^{e-1}D\pmod{p^e}$. On the fiber spanned by $|x+p^{e-1}a\rangle$ for $a\in\mathbb F_p$, the Weyl shift by $p^{e-1}$ commutes with $U_\gamma^{t_e}$. In its Fourier eigenbasis with shift eigenvalue $\zeta^m$, $\zeta=e^{2\pi i/p}$, $Z$ lowers $m$ by one and multiplies by $\omega^x$. Its conjugate $D(p^{e-1}D_{12},1+p^{e-1}D_{22})$ acts with the additional phase $\zeta^{D_{12}(m-1/2)+D_{22}x}$. The eigenvalue ratio $u_{m-1}/u_m$ is therefore this phase, giving

$$
u_m=c\,\zeta^{f(m)},\qquad
f(m)=-\tfrac{D_{12}}2m^2-D_{22}xm=\alpha(m-m_0)^2+f_0.
$$

The starting position vector has uniform amplitudes in this Fourier basis. Shifting the Fourier label by $m_0$ and omitting the common phase identifies the ensemble with $p^{-1/2}\sum_m\zeta^{j\alpha m^2}|m\rangle$ at step $j$. This is the scalar phase preparation generalized to finite rings in Section 4. The explicit Weil formulas over $\mathbb Z/p^k$ are in Kurlberg and Rudnick 2000.

**Proposition 3.5 (Optimal covariant measurement).** The optimal measurement is the square-root measurement for geometrically uniform states (Ban, Kurokawa, Momose and Hirota 1997; Eldar and Forney 2001). For $p$ equally likely steps, let $w_\ell$ denote the probability weight in the $\ell$th Fourier character of the family. Averaging a POVM over the family makes it covariant without changing its success probability. In the normalized character components of the starting state, covariance fixes each diagonal element of the measurement seed at $1/p$, and positivity bounds each off-diagonal element by $1/p$ in modulus. The aligned rank-one seed attains these bounds, giving

$$
P_{\mathrm{opt}}=\frac1p\left(\sum_\ell\sqrt{w_\ell}\right)^2.
$$

**Corollary 3.6 (Quadratic-phase family).** Up to an affine relabeling, the weights for one copy are the square-value distribution, and multiple copies convolve it. Let $\varepsilon=\left(\frac{-1}{p}\right)$. The sum of two squares has $p+\varepsilon(p-1)$ representations at zero and $p-\varepsilon$ at every other value (Ireland and Rosen 1990). When $\varepsilon=1$, the invertible factorization into a product gives these counts. When $\varepsilon=-1$, the sum is the norm from $\mathbb F_{p^2}$. Its restriction to nonzero elements is onto with fibers of size $p+1$, and only the origin has zero norm. The two-copy distribution is $\mu+(\varepsilon/p)(\delta_0-\mu)$ with $\mu$ uniform. Using $\mu*(\delta_0-\mu)=0$ and $(\delta_0-\mu)^{*2}=\delta_0-\mu$ gives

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

   holds over $R$. The last two terms cancel for symmetric $B$ and trivial $\sigma$. For Hermitian $B$, their sum has the form $\sigma(z)-z$ and vanishes after an additive trace $\tau$ with $\tau\circ\sigma=\tau$, in particular in a phase measured through that trace.
2. The scalar block $\left(\begin{smallmatrix}1&\iota\\1&-\iota\end{smallmatrix}\right)$ has determinant $-2\iota$. On $R^r\times R^r$ the determinant is $(-2\iota)^r$, and the map is invertible exactly when $(2\iota)=R$.
3. This map polarizes an ordinary pair of quadratic phases or norms when one can choose $\iota$ with $(2\iota)=R$ and $\iota\sigma(\iota)=-1$. For a conjugate pair one can take $\iota=1$ and $\epsilon=-1$, with invertibility controlled by $(2)$, because conjugation reverses the phase on the second copy. A displaced polarization instead gives

   $$
   B_h(x)=Q(x+h)-Q(x)-Q(h)=B(x,h)+\sigma(B(x,h)).
   $$

   For a scalar square and trivial $\sigma$, this is multiplication by $2h$ and its image ideal is $(2h)$. For a general form, the recovery condition depends on the pairing with the chosen offsets.

*Proof.* Expanding $B(u+\iota v,u-\iota v)$ gives the first identity. For the second, subtracting and adding the output coordinates yields $a-b=2\iota v$ and $a+b=2u$. A bijection forces multiplication by $2\iota$ to be surjective on each coordinate, hence $2\iota$ is a unit. Conversely a unit $2\iota$ gives the inverse $u=(a+b)/2$ and $v=(a-b)/(2\iota)$. Substituting $\epsilon=\pm1$ and expanding $Q(x+h)$ proves the remaining identities.

Combining copies with coefficients whose squares sum to zero, so as to cancel a quadratic term, is the technique of Decker, Høyer, Ivanyos and Santha 2014.

**Theorem 4.2 (Quadratic Linearization Trichotomy).** The polarization of quadratic phase or norm measurements has the following regimes.

- **I. Odd-modulus cyclotomic rings.** Let $R_q=(\mathbb Z/q\mathbb Z)[X]/(X^n+1)$ with $q$ odd and $n=2^k\ge2$, and put $\zeta_4=X^{n/2}$. The same assertions apply over an odd finite field with a square root $\zeta_4$ of $-1$. The map $T_{\zeta_4}$ polarizes ordinary copies. When $R_q\cong\prod_{\ell=1}^m\mathbb F_Q$, a scalar quadratic-phase family with unit coefficient has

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
- **II. Formally real rings and Hermitian forms.** With trivial involution, $\iota^2=-1$ has no solution in $\mathbb R$ or $\mathcal O_N$. Conjugate pairs give the Wigner amplitude for continuous chirps and an exact graph state for finite Hermitian Gram phases when $2$ is a unit and the trace pairing is perfect. Displaced polarization gives shearing interferometry over $\mathbb R$, signed recovery over $\mathbb Z_p$ under the hypotheses in Section 4.3, and two-offset quadrature for a quadratic extension.
- **III. Dyadic and real-amplitude boundaries.** Over $R_{2^e}=(\mathbb Z/2^e\mathbb Z)[X]/(X^n+1)$ with $e\ge2$ and $n=2^k\ge2$, the kernel of $T_{\zeta_4}$ is

  $$
  \ker T_{\zeta_4}=\{(-\zeta_4 v,v):v\in 2^{e-1}R_{2^e}\}
  $$

  on one coordinate, with order $2^n$. Even when the circuit exists over an odd modulus, a nonuniform real-amplitude row or a sparse labelled row has positive conditional Fourier entropy, as quantified by Theorem 4.4.

*Proof of the regime split.* In Regime I, $(2\zeta_4)=R_q$ and $\zeta_4^2=-1$, so Lemma 4.1 gives the ordinary-copy transformation. In Regime II, formal reality obstructs the required square root for the symmetric ordinary-copy transformation. With $\iota=1$ the Jacobian is a unit whenever $2$ is a unit, and the sign is appropriate for a conjugate copy. Over the real subfield tower the displaced pairing supplies the two components directly, as shown in Section 4.3. In Regime III, $\zeta_4$ remains a unit but $(2\zeta_4)=(2)\subsetneq R_{2^e}$. The two output coordinates vanish exactly when $u=-\zeta_4 v$ and $2v=0$. Since $R_{2^e}$ is free of rank $n$ over $\mathbb Z_{2^e}$, there are $2^n$ such values of $v$. The entropy statement is Theorem 4.4.

Regime I is known in substance: a matrix $R$ with $R^{\mathsf T}R=-I$ conjugates stabilizer states before Bell sampling (Allcock, Doriguello, Ivanyos and Santha 2024 and 2025; Montanaro 2017; Gross, Nezami and Walter 2021). Regime II rests on the Wigner function (Wigner 1932) and on lateral shearing interferometry (Bates 1947). Regime III is consistent with the even-dimension obstruction, which is handled with phases modulo $2d$ (Gross, Nezami and Walter 2021; Allcock, Doriguello, Ivanyos and Santha 2024).

### 4.2 Odd-Modulus Graph Measurement

For the cyclotomic ring, use $\chi(z)=\exp(2\pi i\,\operatorname{Tr}_{R_q/(\mathbb Z/q\mathbb Z)}(z)/q)$. The trace pairing is perfect because the cyclotomic polynomial $X^n+1$ is separable modulo each prime dividing the odd modulus $q$. For the field case use a nontrivial additive character. With $G=R_q^r$ and $M=|G|$, our convention is $\mathcal F_G|y\rangle=M^{-1/2}\sum_{b\in G}\chi(y^{\mathsf T}b)|b\rangle$, so the measured Fourier transform $\mathcal F_G^\dagger$ uses the conjugate character. Over each field factor of size $Q$, $a b$ takes the value zero on $2Q-1$ pairs and any nonzero value on $Q-1$ pairs. Corollary 3.6 therefore gives the scalar quadratic-phase formula in Theorem 4.2. The tensor product across the $m$ CRT factors multiplies the optimal probabilities, by applying the same covariant measurement formula to their product character weights. The precise single-copy scaling at large $Q$ is $P_1(R_q)=2^{-m}(1+O(Q^{-1}))^m$.

For single-copy Gram phases with invertible $S$, completing the square shifts $u$ by $\tfrac12 S^{-1}y$ and leaves a Fourier modulus independent of $y$. Normalization then makes every probability $|R_q|^{-r}$. On two copies, Lemma 4.1 with $B(a,b)=a^{\mathsf T}Sb$ gives $u^{\mathsf T}Su+v^{\mathsf T}Sv=a^{\mathsf T}Sb$, so

$$
T_{\zeta_4}|\Psi_S\rangle^{\otimes2}
=|R_q|^{-r}\sum_{a,b}\chi(a^{\mathsf T}Sb)|a\rangle|b\rangle .
$$

In the inverse Fourier transform of the second register, character orthogonality leaves just the term $y=Sa$, proving the graph formula.

**Proposition 4.3 (Gram sampling law).** Suppose $R_q=\prod_{\ell=1}^s\mathbb F_{Q_\ell}$ and the graph is prepared afresh for each shot. With $m\ge r$ independent shots, the probability that the observations determine an arbitrary symmetric $S$ is

$$
\Pr(\text{all sample matrices have rank }r)
=\prod_{\ell=1}^s\prod_{j=0}^{r-1}(1-Q_\ell^{\,j-m}).
$$

The product is the rank law for uniform matrices over finite fields (Salmond, Grant, Grivell and Chan 2016, Lemma 1). Each measured first coordinate is uniform in $R_q^r$. In factor $\ell$ the $m$ inputs form the rows of a uniform $m\times r$ matrix. After $j$ independent columns, $Q_\ell^j$ of the $Q_\ell^m$ possible next columns would fail to extend their span. The CRT factors are independent. A spanning set fixes $S$ and hence its kernel. Conversely, if the inputs miss a span in one factor, choose a nonzero vector $w$ orthogonal to that span in that factor. The nonzero symmetric update $ww^{\mathsf T}$ annihilates every sampled input there, and setting the update to zero in all other factors gives a second matrix with the same record. Thus reconstruction with certainty is conditional on spanning. Each graph shot uses two phase-state preparations.

The $\mathbb F_7$ quadratic-phase family is an example where two-copy discrimination succeeds with probability $(1+12\sqrt2)^2/343$, although $-1$ is nonsquare and the sum of squares has no linear factorization. The change of coordinates explains the product counts when it exists. The optimal measurement need not use that factorization.

### 4.3 Conjugate Pairs and Displaced Quadrature

For a finite Hermitian matrix $S=S^\dagger$, take $\iota=1$ and use a $\sigma$-invariant additive character $\chi$ with a perfect pairing $(y,b)\mapsto\chi(y^\dagger b)$. Lemma 4.1 sends the difference of the two quadratic phases to $\chi(a^\dagger Sb)=\chi((Sa)^\dagger b)$. The inverse Fourier transform again gives the graph state, now from $|\Psi_S\rangle\otimes|\Psi_S^*\rangle$.

For the real Gaussian chirp $\psi_{A,B}(x)=g_\sigma(x)e^{i(Ax^2/2-Bx)/\hbar}$, let $g_\sigma$ be a normalized centered Gaussian amplitude with position variance $\sigma^2$. Two ordinary copies under the orthogonal rotation $u=(x+y)/\sqrt2$, $v=(x-y)/\sqrt2$ have a separable phase in $u$ and $v$. The Fourier measurement of $v$ has mean zero and variance $\hbar^2/(4\sigma^2)+A^2\sigma^2$, a record that loses the sign of $A$ and all of $B$. A prepared conjugate partner replaces the phase by $(Au-\sqrt2B)v/\hbar$. The negative-phase partial Fourier transform is the Wigner amplitude $\sqrt{\pi\hbar}\,W_\psi(u/\sqrt2,p_v/\sqrt2)$, whose conditional momentum mean is $Au-\sqrt2B$ and variance is $\hbar^2/(4\sigma^2)$. The partner is an additional preparation resource because complex conjugation is antiunitary.

A displaced polarization $J_h(x)=\psi_{A,B}(x+h)\overline{\psi_{A,B}(x)}$ has spatial frequency peak at $Ah/\hbar$ and phase $(Ah^2/2-Bh)/\hbar$ modulo $2\pi$. One calibrated shear leaves $B$ modulo $2\pi\hbar/|h|$. Two incommensurate shears make the exact record injective on $(A,B)$. Alternatively, the means of $P\pm\kappa X$ are both $-B$ and the variance difference is $4A\kappa\sigma^2$. For a generalized position input the conditional momentum has delta support on the affine line. Normalized Gaussian preparations have the finite variance above.

For an even series $F(R)=C_0+C_2R^2+C_4R^4+\cdots$ with integral coefficients, $C_2$ a unit and $p$ odd, set $R=p^e u$ and $h=p^s b$ with $e,s\ge1$ and $b$ a unit. Its displaced polarization $B_h(R)=F(R+h)-F(R)-F(h)+F(0)$ satisfies

$$
p^{-e-s} B_h(p^e u)=2C_2bu+p^{2\min(e,s)}E(u).
$$

Each mixed monomial beyond the quadratic term has at least two additional factors of $R$ or $h$, so $E$ is a convergent integral power series on $\mathbb Z_p$. The difference quotient of $E$ is integral. The normalized difference map therefore preserves every $p$-adic distance because $2C_2b$ is a unit. It is bijective on each finite quotient and hence on $\mathbb Z_p$.

For $\mathcal O_N=\mathbb Z[\zeta_{4N}+\zeta_{4N}^{-1}]$ and the maximal real quadratic subfield step, let $E_N$ and $E_{N/2}$ be the fraction fields of $\mathcal O_N$ and $\mathcal O_{N/2}$, and let $\tau$ be the relative involution. For nonzero $h$ and $\tau(\theta_1)=-\theta_1$, $\theta_1^2=2+\theta_2$, the displaced norm polarization is $\operatorname{Tr}_{E_N/E_{N/2}}(x\tau(h))$. Its integral kernel is $\mathcal O_N\cap h E_{N/2}\theta_1$. Writing $x\tau(h)=a+\theta_1 b$ over $E_{N/2}$, the offsets $h,\theta_1 h$ give $2a$ and $-2(2+\theta_2)b$ and so determine $x$. In the relative cyclotomic field step $K_k/K_{k-1}$ the same calculation uses the trace-zero element $X$ in place of $\theta_1$.

### 4.4 The Conditional Entropy Boundary

**Theorem 4.4 (Sharp Entropy Characterization of the Linearization Boundary).** Let $R_q$ be a finite commutative ring of odd characteristic $q$ with $\zeta_4^2=-1$. Set $G=(R_q^r,+)$, $M=|G|$, and $J u=\zeta_4 u$. The Fourier transform uses the additive characters of $G$, indexed by $y\in G$ when the Fourier pairing is perfect. For a normalized pure state $|\Psi\rangle=\sum_{u\in G}\Psi(u)|u\rangle$, let $(A,Y)$ be the measurement outcomes after $(I\otimes\mathcal F^\dagger)T_{\zeta_4}$ acts on two ordinary copies. For $\Pr(A=a)>0$ put

$$
c_a(b)=
\frac{\Psi\!\left(\tfrac{a+b}{2}\right)\Psi\!\left(\tfrac{a-b}{2\zeta_4}\right)}
     {\sqrt{\Pr(A=a)}}.
$$

1. **Zero-entropy criterion.** The conditional Shannon entropy $H_1(Y\mid A)$ is zero exactly when every active row is a Fourier character up to a constant phase and normalization:

   $$
   c_a(b)=M^{-1/2}e^{i\phi_a}\chi_{y_a}(b).
   $$

   This holds exactly when $|\Psi(u)|=M^{-1/2}$ for all $u$, and up to a constant phase the phase function is

   $$
   f(u)=\lambda(u)\,\beta(u,u/2),\qquad
   \beta(Jh,Jk)=\beta(h,k)^{-1}\quad(h,k\in G),
   $$

   where $\lambda$ is an additive character and $\beta$ is a symmetric bicharacter, meaning it is an additive character in each argument. For cyclotomic $R_q$, the phases are quadratic polynomials modulo $q$ in $\mathbb Z_q$ coordinates, with polarization satisfying the displayed compatibility. In particular, the phases $\chi(u^{\mathsf T}Su)$ of Theorem 4.2 and their products with any additive character meet the criterion.
2. **Quantitative amplitude and label bounds.** With entropies in bits, every active row satisfies

   $$
   H_1(Y\mid A=a)\ge H_2(Y\mid A=a)\ge H_\infty(Y\mid A=a)
   \ge \log_2 M-2\log_2\|c_a\|_1.
   $$

   If each copy carries an orthogonal label, write $w_a(t_1,t_2)$ for the conditional probability of the two labels and $c_{a,t_1,t_2}$ for the normalized row in that label pair. Tracing out the labels gives

   $$
   H_1(Y\mid A=a)\ge
   \sum_{t_1,t_2}w_a(t_1,t_2)\log_2
   \left(\frac{M}{|\operatorname{supp}(c_{a,t_1,t_2})|}\right),
   $$

   where the sum ranges over label pairs of positive weight. In particular, any positively weighted sparse row forces positive entropy. The exact labelled zero-entropy condition is that all active rows for each $a$ Fourier-transform to the same point mass.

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

For the quantitative bound, each Fourier probability is at most $M^{-1}\|c_a\|_1^2$ by the triangle inequality in the Fourier sum. This bounds the min-entropy, and Rényi monotonicity gives the other inequalities. Writing $p_a(y)=|\widehat c_a(y)|^2$ and $C_a(d)=\sum_b c_a(b+d)\overline{c_a(b)}$, the unitary Fourier transform of $C_a$ is $\sqrt M\,p_a$. Hence $\sum_y p_a(y)^2=M^{-1}\sum_d|C_a(d)|^2$ by Plancherel. By Cauchy–Schwarz a normalized row $c$ has $\|c\|_1^2\le|\operatorname{supp}(c)|$, and $\|c\|_1^2<M$ whenever its modulus is nonuniform on $G$. Tracing out orthogonal labels mixes the normalized row distributions with posterior weights $w_t$, where $t$ ranges over label pairs. At a fixed $a$ the explicit Shannon and min-entropy bounds are

$$
\begin{aligned}
H_1(p_a)&\ge \sum_t w_t H_1(|\widehat c_{a,t}|^2)
\ge \sum_t w_t\bigl(\log_2 M-2\log_2\|c_{a,t}\|_1\bigr)
\ge \sum_t w_t\log_2(M/S_t),\\
H_\infty(p_a)&\ge -\log_2\!\left(M^{-1}\sum_t w_t\|c_{a,t}\|_1^2\right),
\qquad S_t=|\operatorname{supp}(c_{a,t})|.
\end{aligned}
$$

For the first bound use Shannon concavity. For the second bound use the upper bound on the largest probability in a mixture. The mixture is a point mass exactly when each positive-weight component is that same point mass.

For nonnegative unlabelled amplitudes, the only zero-entropy input is the uniform state. For labelled mixtures, a positive-weight component with sparse support suffices for a positive bound in the indicated row.

The zero-entropy class consists of full-support stabilizer states (Gross 2006, Lemma 18), whose characteristic distribution is uniform on a Lagrangian subgroup (Allcock, Doriguello, Ivanyos and Santha 2024, Theorem 40).

### 4.5 Additive and Linear Graphs

**Remark 4.5 (Graph mass).** Let $w_a=\Pr(A=a)$ and $p_a(y)=\Pr(Y=y\mid A=a)$. For a proposed linear map $S$, the probability of the specified measurement landing on its graph is

$$
P_{\mathrm{graph}}(S)=\sum_a w_a p_a(Sa)
\ \le\ \sum_a w_a\max_y p_a(y).
$$

The upper bound allows a separate predicted value in every row. The mass on one linear graph is one exactly when every active row is concentrated at $Sa$. For a general joint state, rows supported at $y=a^2$ with uniform $a\in\mathbb F_5$ give zero conditional entropy. A linear map $a\mapsto sa$ agrees only at $a=0$ and $a=s$, so the best linear graph has mass $2/5$. Thus zero conditional entropy can hold for a deterministic measurement whose graph is nonlinear.

For the two identical copies in Theorem 4.4, the zero-entropy condition has more structure. Write $J=\zeta_4$ acting by multiplication. Then $u=(a+b)/2$ and $v=-J(a-b)/2$. Substitution of $f(u)=\lambda(u)\beta(u,u/2)$ gives the row phase

$$
f(u)f(v)=
\lambda((I-J)a/2)\,\lambda((I+J)b/2)\,\beta(a,b/2).
$$

The last two factors define an affine additive Fourier label as a function of $a$. For example, multiplying a quadratic Gram phase over $\mathbb F_5$ by the linear phase $\chi(u)$ with $J=2$ shifts the graph to $y=Sa+4$. The additive part can also fail to be linear over the coefficient ring. In $\mathbb F_{25}$ with $J=2$ and $\chi$ the field-trace character to $\mathbb F_5$, the phase $f(u)=\chi(uu^5)$ gives $y=a^5$. The trace pairing makes Frobenius self-adjoint, so the row phase is $\chi(a^5 b)$. The resulting graph is linear over $\mathbb F_5$ and nonlinear over $\mathbb F_{25}$. The homogeneous $R_q$-linear Gram graph has zero intercept and an $R_q$-linear label map. Once the graph law is known, Proposition 4.3 gives the probability that the sampled inputs determine the map.

## 5. The Golden Map at Real and Finite Places

### 5.1 The Golden Return Orbit

Let $\varphi=(1+\sqrt5)/2$ and $C=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)$. In the basis $(\varphi,1)$, $C$ is multiplication by $\varphi^2$ on $\mathbb Z[\varphi]$. For each odd $p$ put $h_p=\operatorname{ord}_p(C)$ and $k_p=v_p(C^{h_p}-I)$. The upper-right entry of $C$ is $1$, so Corollary 3.3 applies at every odd prime without changing the position start state. At $p=109$ the eigenvalues of $C$ are $12$ and $100=12^{-1}$ modulo $109$. Direct modular powering gives $12^{27}=-1$ and $12^{18}=45$, so the order is $54$. Also $(C^{54}-I)/109$ reduces modulo $109$ to $\left(\begin{smallmatrix}13&26\\26&96\end{smallmatrix}\right)$, giving $k_{109}=1$. These congruences can be obtained from $C^t=\left(\begin{smallmatrix}F_{2t+1}&F_{2t}\\F_{2t}&F_{2t-1}\end{smallmatrix}\right)$, where $F_0=0$ and $F_1=1$ are Fibonacci numbers. The resulting period is $54\cdot109^{e-1}$ at precision $109^e$, with parity at the half-period. The period law for the golden matrix is classical (Wall 1960; Chandra 2026, Remark 4.7).

The criteria for choosing 109 and the associated arithmetic results are developed in [109 and the Confluence Primes](109-and-the-confluence-primes.md).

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

on a line of convergence and Fourier inversion, for example for smooth compactly supported inputs. The transform on $s=1/2+i\omega$ is unitary with spectral measure $d\omega/(2\pi)$. It diagonalizes $(S_t\psi)(x)=e^{-s_0t/2}\psi(e^{-s_0t}x)$ with multiplier $e^{i\omega s_0t}$. Log-stride sampling $x_j=x_0\varphi^{2gj}$ aliases Mellin frequencies separated by $\pi/(g\ln\varphi)$. A second comb shifted in $\ln x$ distinguishes a specified pair when it gives the aliases different phases.

Conjugating back to position coordinates gives the Fresnel branch of the linear canonical transform for $t\ne0$,

$$
(U(t)\psi)(x)=
\frac{e^{-i\pi\operatorname{sgn}(b_t)/4}}{\sqrt{2\pi\hbar|b_t|}}
\int_{\mathbb R}
e^{i(d_t x^2-2xy+a_t y^2)/(2\hbar b_t)}\psi(y)\,dy .
$$

For $t=0$, $U(0)=I$. The formal position kernel for an input $\delta_{x_0}$ has $A=d_t/b_t$ and $B=x_0/b_t$ in the phase of §4.3. Its flat squared modulus is a kernel intensity for a generalized state. For normalized localized inputs the envelope can carry position information. The finite Weyl map and the real Fresnel kernel quantize the same canonical map in their respective models. The Fresnel branch is the linear canonical transform (Collins 1970; Moshinsky and Quesne 1971). [Collins's diffraction kernel](https://doi.org/10.1364/JOSA.60.001168)

### 5.3 Phase-Aligned Continuum Limit

Fix $\hbar>0$. For odd $N$ use the finite Fourier transform $\mathcal F_N$ with kernel $N^{-1/2}e^{-2\pi imj/N}$ and the modular lens

$$
(\widehat L_N)_{jj}=e^{2\pi i(2^{-1}\bmod N)j^2/N}.
$$

Then $U_N=\mathcal F_N^\dagger\widehat L_N^{-1}\mathcal F_N\widehat L_N$ implements $C$ in the convention of Section 3. Set

$$
\Delta_N=\sqrt{2\pi\hbar/N},\qquad
q_j=\Delta_N(j-N/2),\quad p_m=\Delta_N(m-N/2),\qquad
L_N=N\Delta_N .
$$

The spacing decreases while the centered box grows, with $\hbar$ fixed. Let $I_N$ embed a vector as its cellwise constant amplitude divided by $\sqrt{\Delta_N}$ on the cells centered at $q_j$ and as zero outside them. Its adjoint takes the scaled cell averages. Put $A_N=\operatorname{diag}((-1)^j)$ and $(F_{c,N})_{mj}=N^{-1/2}e^{-ip_mq_j/\hbar}$. Write $M_N(u)$ for multiplication by the sampled chirp $e^{iuq_j^2/(2\hbar)}$ or $e^{iup_m^2/(2\hbar)}$ in the relevant coordinate.

**Theorem 5.1 (Continuum convergence and finite revivals).** With $\widetilde U_N=A_N U_N A_N$, the following assertions hold.

1. For each fixed integer $t$, $I_N\widetilde U_N^t I_N^\dagger$ converges strongly to $U(t)$ as odd $N$ tends to infinity. On a fixed Schwartz input the aligned sampled evolution has error $O_{f,t,M}(N^{-M})$ for every $M$, and the reconstructed $L^2$ error is $O_{f,t}(N^{-1/2})$.
2. There is a continuous unitary interpolation $W_N(s)$ through all the integer steps for which $I_N W_N(s)I_N^\dagger f\to U(s)f$ uniformly on compact real-time intervals for every $f\in L^2(\mathbb R)$.
3. Let $\lambda=\varphi^2$ and take the centered, minimum-uncertainty Gaussian with position and momentum variances $\hbar/2$. Define $t_*(N)=\ln N/(2\ln\lambda)$. For each $0<\eta<1$, the sampled error at integer times $0\le t\le (1-\eta)t_*(N)$ is bounded by a polynomial in $N$ times $e^{-cN^\eta}$ for some $c>0$. The reconstructed error is $O(N^{-\eta/2})$ over this window. For $t\ge(1+\eta)t_*(N)$ the continuum state's position mass inside the box tends to zero as $N\to\infty$. Along $N=p^e$, the exact finite revival time is $h_p p^{\max(0,e-k_p)}$, while $U(t)$ has no nonzero projective period.

*Proof.* Expanding the centered phase gives $F_{c,N}=e^{-i\pi N/2}A_N\mathcal F_N A_N$. Since $2^{-1}\equiv(N+1)/2\pmod N$ and $(-1)^{j^2}=(-1)^j$, expanding the centered square also gives $\widehat L_N=e^{-i\pi N/4}M_N(1)$. The scalar phases cancel in the four factors, giving the exact equality

$$
\widetilde U_N=F_{c,N}^\dagger M_N(-1)F_{c,N}M_N(1).
$$

The real-line product of these same four operators with the $\hbar$-normalized Fourier transform $\mathcal F_\hbar$ implements $C$. Its integral kernel is the Fresnel kernel in Section 5.2 at $t=1$. For example, multiplying the two Fourier kernels with the intervening momentum chirp gives the free-propagation kernel $e^{-i\pi/4}(2\pi\hbar)^{-1/2}e^{i(x-y)^2/(2\hbar)}$. The position chirp supplies the extra $e^{iy^2/(2\hbar)}$.

For a Schwartz function let $(S_Nf)_j=\sqrt{\Delta_N}f(q_j)$. Each chirp commutes with sampling in its own coordinate. For a Fourier factor, extend the finite sum to the whole half-integer lattice and apply Poisson summation. The difference between the extended quadrature and $\mathcal F_\hbar f(p_m)$ is a sum of translated Fourier values at $p_m+\ell L_N$, $\ell\ne0$, with factors $(-1)^\ell$. On the retained grid, $|p_m+\ell L_N|\ge (|\ell|-1/2)L_N$. The omitted position samples satisfy the corresponding Schwartz tail bound. These two bounds, with arbitrarily many powers of decay and the factor $\sqrt{\Delta_N}$, give

$$
\|F_{c,N}S_Nf-S_N\mathcal F_\hbar f\|_{\ell^2}=O_{f,M}(N^{-M}).
$$

The adjoint Fourier step obeys the same estimate by the corresponding Poisson calculation. Chirps and Fourier transforms preserve the Schwartz class. Telescoping the finite number of unitary factors proves the fixed-step sampled estimate, including negative steps. On a fixed Schwartz input, replacing center samples by cell averages and reconstructing the continuum output each cost $O(\Delta_N)$ by the first-derivative bound and the Schwartz tail. Since $I_N W I_N^\dagger$ is a contraction for each finite unitary $W$, density gives the strong limit for all $L^2$ inputs. Each reconstructed finite operator has a nontrivial kernel, so its operator-norm distance from $U(t)$ is at least one.

For a fractional part $r\in[0,1]$, put

$$
b=b_r,\qquad x=\frac{\sqrt5\tanh(s_0r/2)-1}{2},
\qquad z=\frac{\sqrt5\tanh(s_0r/2)+1}{2}.
$$

The product of a lower shear of coefficient $x$, an upper shear of coefficient $b$, and a lower shear of coefficient $z$ equals $C^r$. For $r>0$ this follows from $x=(d_r-1)/b$ and $z=(a_r-1)/b$, with continuity at zero. Its finite implementation is

$$
V_N(r)=M_N(x)F_{c,N}^\dagger M_N(-b)F_{c,N}M_N(z).
$$

It has endpoints $I$ and $\widetilde U_N$. For $s=k+r$ with $k=\lfloor s\rfloor$ use $W_N(s)=\widetilde U_N^kV_N(r)$. The corresponding real product is the metaplectic path from the identity. Uniformly bounded chirp strengths give uniform Schwartz seminorm bounds for the intermediate states when $s$ ranges over a compact interval. The same Poisson and cell estimates are then uniform on that interval. The density argument applies again. The interpolation need only pass through the integer steps. Its limiting composition law follows from convergence and the continuum group law.

For the Gaussian, the covariance at step $t$ is $(\hbar/2)C^t(C^t)^{\mathsf T}$. Intermediate Fourier and chirp factors transform it by fixed canonical matrices. In every such frame the two marginal widths and their reciprocals are bounded by constants times $\lambda^t$, and the position width at integer step $t$ is bounded below by a positive constant times $\lambda^t$. Gaussian tails bound both the position truncation and the translated Fourier terms by polynomial factors times $e^{-cN/\lambda^{2t}}$. Telescoping over $O(\ln N)$ factors gives the claimed sampled bound before $(1-\eta)t_*$. For reconstruction, the position derivative norm is bounded by a constant times $\lambda^t$ via the momentum variance, giving cell error $O(\Delta_N\lambda^t)=O(N^{-\eta/2})$ in this window. Beyond $(1+\eta)t_*$, the ratio of box width to continuum position width is $O(N^{-\eta/2})$. The mass inside the box vanishes, and the outside mass alone forces the error of any reconstruction supported in the box to have limit inferior at least one. The finite revival follows from Corollary 3.3 and the scalar lift of the identity. A nonzero $t$ changes the unstable eigenvalue to $\lambda^t\ne1$, so covariance excludes a scalar real-line propagator. $\square$

Finite approximations of Weyl systems on the grid of spacing $\sqrt{2\pi\hbar/N}$ converge to the Schrödinger representation (Digernes, Varadarajan and Varadhan 1994). The window $t_*$ is the Ehrenfest time (Bonechi and De Bièvre 2000; Hagedorn and Joye 2000; Bouzouina and Robert 2002).

At $N=109^e$ the continuum approximation window has order $e$, with $t_*=e\ln109/(4\ln\varphi)$, while the exact finite revival time is $54\cdot109^{e-1}$. Both statements use the same golden map and describe different time scales for the indicated preparation.

### 5.4 Golden Theta Unfolding

Let $K=\mathbb Q(\sqrt5)$, with $\bar\alpha$ the other embedding of $\alpha\in K$, and define

$$
\Theta(r,u)=\sum_{\alpha\in\mathcal O_K}
e^{-\pi r(e^u\alpha^2+e^{-u}\bar\alpha^2)},\qquad r>0.
$$

Multiplication by $\varphi$ permutes the lattice and makes $\Theta$ periodic in $u$ with period $s_0$. The Minkowski bound $\sqrt5/2<2$ gives class number one. The unit group is generated by $\varphi$ and $-1$. No unit has first embedding strictly between $1$ and $\varphi$: its integral trace would lie either strictly between $2$ and $\sqrt5$ for norm $1$ or strictly between $0$ and $1$ for norm $-1$. Dividing any positive unit by a suitable power of $\varphi$ reduces it to this interval or its left endpoint. Choose a generator for each nonzero ideal and unfold its full unit orbit over the $u$-axis. The ideal sum is absolutely convergent for $\operatorname{Re}s>1$. The two signs of each generator cancel the factor of two from the logarithmic Jacobian for $(re^u,re^{-u})$. This is Hecke's unfolding (Hecke 1917, restated in Yamamoto 2008). The two resulting gamma integrals give

$$
\int_0^\infty r^s\frac{dr}{r}\int_0^{s_0}\bigl(\Theta(r,u)-1\bigr)\,du
=\pi^{-s}\Gamma(s/2)^2\zeta_{\mathbb Q(\sqrt5)}(s)
\qquad(\operatorname{Re}s>1).
$$

**Remark 5.2 (Archimedean and $p$-adic readings).** The same matrix $C=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)$ has the following two place-by-place readings.

| Place | State space and transform | Dynamics of $C$ | Observable structure |
|---|---|---|---|
| **Archimedean** $(\mathbb R)$ | $L^2(\mathbb R_+)$ in Mellin coordinates and the theta series of $\mathcal O_K=\mathbb Z[\varphi]$ | Hyperbolic stretching with exponent $s_0=2\ln\varphi$, giving a chaotic automorphism on the torus | Continuous Fresnel chirp and a theta average unfolding to $\pi^{-s}\Gamma(s/2)^2\zeta_{\mathbb Q(\sqrt5)}(s)$ |
| **Non-Archimedean** $(\mathbb Q_p,\ p\text{ odd})$ | Finite Weil representation on $\mathbb C^{p^e}$ | Graded congruence tower with exact refocusing after $h_p p^{\max(0,e-k_p)}$ steps | The ultrametric of Corollary 3.3, $d_F(j,j')=\max(0,e-k_p-v_p(j'-j))\ln p$ |

At a finite place the logarithm of the state-space dimension is $\ln(p^e)=e\ln p=-\ln|p^e|_p$. Each additional resolved congruence digit contributes one $\ln p$ to the corresponding fidelity distance. Over $\mathbb R$, $s_0$ sets the logarithmic stretching per step and the period of the squared-embedding theta profile. These are place-specific readings of the same unit action.

The angular integral keeps the zeroth Fourier coefficient in $u$. A cosine-weighted measurement accesses a nonconstant angular coefficient because the theta profile is even under exchange of embeddings. The finite return orbit comes from reducing multiplication by the squared unit $\varphi^2$ on the integral coefficient lattice.

The continuum and return estimates concern the same integral action. The centered-grid theorem compares a fixed preparation as the observation window expands, and the ultrametric theorem compares principal returns at the declared finite precision. The two results specify which observables are retained in their respective limits.

## References

- J. Allcock, J. F. Doriguello, G. Ivanyos, M. Santha, "Beyond Bell sampling: stabilizer state learning and quantum pseudorandomness lower bounds on qudits", arXiv:2405.06357 (2024), Theorems 40–41.
- J. Allcock, J. F. Doriguello, G. Ivanyos, M. Santha, "Reconquering Bell sampling on qudits: stabilizer learning and testing, quantum pseudorandomness bounds, and more", arXiv:2510.06848 (2025), Theorem 41 and Corollary 44.
- M. Ban, K. Kurokawa, R. Momose, O. Hirota, "Optimum measurements for discrimination among symmetric quantum states and parameter estimation", *Int. J. Theor. Phys.* 36 (1997) 1269–1288.
- W. J. Bates, "A wavefront shearing interferometer", *Proc. Phys. Soc.* 59 (1947) 940–950.
- F. Bonechi, S. De Bièvre, "Exponential mixing and $|\ln\hbar|$ time scales in quantized hyperbolic maps on the torus", *Comm. Math. Phys.* 211 (2000) 659–686, arXiv:chao-dyn/9910014.
- A. Bouzouina, D. Robert, "Uniform semiclassical estimates for the propagation of quantum observables", *Duke Math. J.* 111 (2002) 223–252.
- A. Chandra, "Arithmetic landscape functions for the discrete cat map", arXiv:2607.24857 (2026), Lemma 4.3 and Remark 4.7.
- G. Cliff, D. McNeilly, F. Szechtman, "Weil representations of symplectic groups over rings", *J. London Math. Soc.* (2) 62 (2000) 423–436.
- S. A. Collins, "Lens-system diffraction integral written in terms of matrix optics", *J. Opt. Soc. Am.* 60 (1970) 1168–1177.
- T. Decker, P. Høyer, G. Ivanyos, M. Santha, "Polynomial time quantum algorithms for certain bivariate hidden polynomial problems", *Quantum Inf. Comput.* 14 (2014) 790–806, arXiv:1305.1543.
- T. Digernes, V. S. Varadarajan, S. R. S. Varadhan, "Finite approximations to quantum systems", *Rev. Math. Phys.* 6 (1994) 621–648.
- J. D. Dixon, M. P. F. du Sautoy, A. Mann, D. Segal, *Analytic Pro-$p$ Groups*, 2nd ed., Cambridge University Press, 1999.
- L. Dornhoff, *Group Representation Theory, Part A*, Marcel Dekker, 1971, Theorem 38.1.
- Y. C. Eldar, G. D. Forney, "On quantum detection and the square-root measurement", *IEEE Trans. Inf. Theory* 47 (2001) 858–872.
- F. Faure, S. Nonnenmacher, S. De Bièvre, "Scarred eigenstates for quantum cat maps of minimal periods", *Comm. Math. Phys.* 239 (2003) 449–492.
- D. Gross, "Hudson's theorem for finite-dimensional quantum systems", *J. Math. Phys.* 47 (2006) 122107, arXiv:quant-ph/0602001.
- D. Gross, S. Nezami, M. Walter, "Schur–Weyl duality for the Clifford group with applications: property testing, a robust Hudson theorem, and de Finetti representations", *Comm. Math. Phys.* 385 (2021) 1325–1393.
- G. A. Hagedorn, A. Joye, "Exponentially accurate semiclassical dynamics: propagation, localization, Ehrenfest times, scattering, and more general states", *Ann. Henri Poincaré* 1 (2000) 837–883, arXiv:math-ph/9911036.
- J. H. Hannay, M. V. Berry, "Quantization of linear maps on a torus — Fresnel diffraction by a periodic grating", *Physica D* 1 (1980) 267–290.
- E. Hecke, "Über die Kroneckersche Grenzformel für reelle quadratische Körper und die Klassenzahl relativ-Abelscher Körper", 1917, in *Mathematische Werke*, 198–207.
- K. Ireland, M. Rosen, *A Classical Introduction to Modern Number Theory*, 2nd ed., Springer, 1990.
- R. Kueng, D. Gross, "Qubit stabilizer states are complex projective 3-designs", arXiv:1510.02767 (2015), Lemma 2.
- P. Kurlberg, Z. Rudnick, "Hecke theory and equidistribution for the quantization of linear maps of the torus", *Duke Math. J.* 103 (2000) 47–77.
- F. Mezzadri, "On the multiplicativity of quantum cat maps", arXiv:math-ph/0110028 (2002).
- H. Minkowski, "Zur Theorie der positiven quadratischen Formen", *J. reine angew. Math.* 101 (1887) 196–202.
- A. Montanaro, "Learning stabilizer states by Bell sampling", arXiv:1707.04012 (2017).
- M. Moshinsky, C. Quesne, "Linear canonical transformations and their unitary representations", *J. Math. Phys.* 12 (1971) 1772–1780.
- R. Olofsson, "Hecke eigenfunctions of quantized cat maps modulo prime powers", *Ann. Henri Poincaré* 10 (2009).
- D. Salmond, A. Grant, I. Grivell, T. Chan, "On the rank of random matrices over finite fields", arXiv:1404.3250 (2014; v2 2016), Lemma 1.
- J.-P. Serre, "Bounds for the orders of the finite subgroups of $G(k)$", in *Group Representation Theory*, EPFL Press, 2007, 405–450, Lemma 1; arXiv:1011.0346.
- D. D. Wall, "Fibonacci series modulo $m$", *Amer. Math. Monthly* 67 (1960) 525–532.
- A. Weil, "Sur certains groupes d'opérateurs unitaires", *Acta Math.* 111 (1964) 143–211.
- E. P. Wigner, "On the quantum correction for thermodynamic equilibrium", *Phys. Rev.* 40 (1932) 749–759.
- S. Yamamoto, "Hecke's integral formula for relative quadratic extensions of algebraic number fields", *Nagoya Math. J.* 189 (2008) 139–154, arXiv:math/0602618.
