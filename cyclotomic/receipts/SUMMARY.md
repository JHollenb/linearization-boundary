# Cyclotomic Observer-Geometry and Iwasawa-Obstruction Suite

## Bridge results at a glance

**Gram readout.** Exact modular matrix and kernel recovery in 7 of 7 fixtures. The largest replay used 43,046,721 coordinates. The maximum graph residual was 4.3e-16. The input is a supplied quadratic-phase state.

**Stickelberger obstruction.** The minus index is 17 at conductor 64 and 37 at conductor 37. These are exact class-relation indices in the group-ring coefficient lattice. Rank three removes the central projective ambiguity and retains a noncentral Gram collision.

**Lag acquisition.** Factor-revealing masses for two independent spectral draws were 11.47%, 14.47%, 8.60% at moduli 403, 493, 697, respectively. The finite replay measures spectral witness recovery. Unread position dephasing changed the tick spectrum by at most 5.2e-17.

| Receipt | Mechanics | Failed specification checks |
| --- | --- | --- |
| [exp1_two_copy_phase](exp1_two_copy_phase.json) | PASS | 0 |
| [exp2_slr_congruence_tower](exp2_slr_congruence_tower.json) | PASS | 0 |
| [exp3_dyadic_descent](exp3_dyadic_descent.json) | PASS | 0 |
| [exp4_iwasawa_obstruction](exp4_iwasawa_obstruction.json) | PASS | 0 |
| [exp5_relative_overlap](exp5_relative_overlap.json) | PASS | 0 |
| [exp6_bridge1_gram_linearization](exp6_bridge1_gram_linearization.json) | PASS | 0 |
| [exp7_bridge2_cdw_obstructions](exp7_bridge2_cdw_obstructions.json) | PASS | 0 |
| [exp8_bridge3_qpe_lag_acquisition](exp8_bridge3_qpe_lag_acquisition.json) | PASS | 0 |
| [exp9_maximal_real_tower](exp9_maximal_real_tower.json) | PASS | 0 |
| [exp10_entropy_barrier](exp10_entropy_barrier.json) | PASS | 0 |
| [exp11_phase_kickback_audit](exp11_phase_kickback_audit.json) | PASS | 0 |
| [exp12_confluence_primes](exp12_confluence_primes.json) | PASS | 0 |

The [original specification results](original-specification/SUMMARY.md) preserve the first run and its three discrepancies.

## Specification checks

| Assertion | Status |
| --- | --- |
| Paper 1 adjoint involutory subgroup contains 4 and 8 elements including identity | PASS |
| For m >= d+1, squaring identifies Gamma_m/Gamma_(m+1) with Gamma_(m+d)/Gamma_(m+d+1) | PASS |
| Two displaced reads at (h, Xh) recover the signed scalar x exactly | PASS |
| Paper 1 non-semistable control has a unique shortest line that is not ring invariant | PASS |
| disc(X^p-X-1) equals (-1)^(p(p-1)/2) times (p^p-(p-1)^(p-1)) | PASS |
| all requested Frobenius witnesses found for every degree | PASS |
| full conductor-108 Stickelberger element has a unique zero character | PASS |
| image and exact Gram and kernel recovery/symmetric/5/2/2 | PASS |
| image and exact Gram and kernel recovery/singular/5/2/2 | PASS |
| image and exact Gram and kernel recovery/symmetric/3/4/1 | PASS |
| image and exact Gram and kernel recovery/symmetric/3/4/2 | PASS |
| image and exact Gram and kernel recovery/symmetric/3/2/2 | PASS |
| identical Hermitian copies fail to give the graph/hermitian/3/2/2 | PASS |
| image and exact Gram and kernel recovery/hermitian/3/2/2 | PASS |
| identical Hermitian copies fail to give the graph/hermitian/5/2/2 | PASS |
| image and exact Gram and kernel recovery/hermitian/5/2/2 | PASS |
| real Gaussian-like amplitudes retain conditional spread | PASS |
| Paper 1 class-state toy has conditional spread while phase controls have zero entropy | PASS |
| Iwasawa index/8 | PASS |
| Iwasawa index/16 | PASS |
| Iwasawa index/32 | PASS |
| Iwasawa index/64 | PASS |
| Iwasawa index/7 | PASS |
| Iwasawa index/11 | PASS |
| Iwasawa index/23 | PASS |
| Iwasawa index/37 | PASS |
| fiber and scalar Gram invariance/2/2 | PASS |
| fiber and scalar Gram invariance/3/2 | PASS |
| fiber and scalar Gram invariance/4/2 | PASS |
| fiber and scalar Gram invariance/2/3 | PASS |
| fiber and scalar Gram invariance/3/3 | PASS |
| fiber and scalar Gram invariance/4/3 | PASS |
| fiber and scalar Gram invariance/2/4 | PASS |
| fiber and scalar Gram invariance/3/4 | PASS |
| fiber and scalar Gram invariance/4/4 | PASS |
| fiber and scalar Gram invariance/2/5 | PASS |
| fiber and scalar Gram invariance/3/5 | PASS |
| fiber and scalar Gram invariance/4/5 | PASS |
| proper gcd from peak differences/403 | PASS |
| unread position dephasing leaves tick spectrum invariant/403 | PASS |
| probability-amplitude surrogate peaks at DC/403 | PASS |
| proper gcd from peak differences/493 | PASS |
| unread position dephasing leaves tick spectrum invariant/493 | PASS |
| probability-amplitude surrogate peaks at DC/493 | PASS |
| proper gcd from peak differences/697 | PASS |
| unread position dephasing leaves tick spectrum invariant/697 | PASS |
| probability-amplitude surrogate peaks at DC/697 | PASS |
| normalized trace and dual lattice/2 | PASS |
| prime above two/2 | PASS |
| fixed-offset kernel and two-offset recovery/2 | PASS |
| normalized trace and dual lattice/4 | PASS |
| prime above two/4 | PASS |
| fixed-offset kernel and two-offset recovery/4 | PASS |
| normalized trace and dual lattice/8 | PASS |
| prime above two/8 | PASS |
| fixed-offset kernel and two-offset recovery/8 | PASS |
| quadratic phases give point masses and Gaussian tags preserve uncertainty/3/1 | PASS |
| quadratic phases give point masses and Gaussian tags preserve uncertainty/3/2 | PASS |
| quadratic phases give point masses and Gaussian tags preserve uncertainty/5/1 | PASS |
| quadratic phases give point masses and Gaussian tags preserve uncertainty/5/2 | PASS |
| quadratic phases give point masses and Gaussian tags preserve uncertainty/13/1 | PASS |
| quadratic phases give point masses and Gaussian tags preserve uncertainty/13/2 | PASS |
| quadratic phases give point masses and Gaussian tags preserve uncertainty/17/1 | PASS |
| quadratic phases give point masses and Gaussian tags preserve uncertainty/17/2 | PASS |
| dyadic transform fails to be a permutation/4/1 | PASS |
| dyadic transform fails to be a permutation/4/2 | PASS |
| dyadic transform fails to be a permutation/8/1 | PASS |
| dyadic transform fails to be a permutation/8/2 | PASS |
| constant magnitudes alone permit nonzero entropy | PASS |
| two-query graph/3/1 | PASS |
| tag controls and envelope limit/3/1 | PASS |
| two-query graph/3/2 | PASS |
| tag controls and envelope limit/3/2 | PASS |
| two-query graph/5/1 | PASS |
| tag controls and envelope limit/5/1 | PASS |
| two-query graph/5/2 | PASS |
| tag controls and envelope limit/5/2 | PASS |
| 109 satisfies all four traits and the rigid identity | PASS |
| bounded Trait 4 search covers its entire possible prime range | PASS |

All recorded checks passed.

## 1. Two-copy quadratic phase

| Ring | Copies | Success (50 significant digits) | PGM residual |
| --- | --- | --- | --- |
| F₁₀₉ | 1 | `0.50380734489826565653316912568088943628360614111108` | 1.11e-16 |
| F₁₀₉ | 2 | `0.99843019216640909746499563369724001571908740106045` | 9.99e-16 |
| Z₅[X]/(X⁴+1) | 1 | `0.26698488457533331076346118651452654526955132993339` | 5.55e-17 |
| Z₅[X]/(X⁴+1) | 2 | `0.98648528279548765795309567641814078767644419748847` | 2.66e-15 |
| Z₁₇[X]/(X⁴+1) | 1 | `0.075773888741689167058298715774206068846871374800772` | CRT product |
| Z₁₇[X]/(X⁴+1) | 2 | `0.96093892417628876013144877930369074239346781059063` | CRT product |
| Z₁₇[X]/(X⁴+1) | 4 | `0.99981325186042785747684270166364737947739920054205` | CRT product |

The two CRT slots verify all 390,625 pairs in the product ring. The map has 390,625 distinct outputs.

| Ring | CRT slots | Slot size | P₁ | P₂ | P₄ |
| --- | --- | --- | --- | --- | --- |
| ML-KEM | 128 | 11082241 | `2.9387639960196258948761385901873286732107572764606e-39` | `0.99999801833348850203638007610240955794545828602527` | `0.99999999999999999997648921399299721060441879139038` |
| ML-DSA | 256 | 8380417 | `8.6363871073238344487888017129402533404665651121303e-78` | `0.99999475890759635716012785115473149977936603019111` | `0.99999999999999999989126158238840980957852589756910` |
| Falcon-512 | 512 | 12289 | `7.7202548391451906682421535193039656394893625123435e-155` | `0.99287731979262032799934116106134065468542472267970` | `0.99999999993103840005584382311505592472175552770916` |

The dyadic map has kernel size **16**. The determinant reduces to zero modulo 2.

| q in Zq[X]/(X²+1) | Copies | Native trace success (exact) | Faithful character success (exact) |
| --- | --- | --- | --- |
| 4 | 1 | 1/8 | 1/4 |
| 4 | 2 | 1/8 | (8 + 24*sqrt(2))**2/4096 |
| 8 | 1 | 1/16 | 1/8 |
| 8 | 2 | (32 + 96*sqrt(2))**2/262144 | (16 + 224*sqrt(2))**2/262144 |

The F₇ two-copy counts are `[1, 8, 8, 8, 8, 8, 8]` and P₂ is `(1 + 12*sqrt(2))**2/343`. The quadratic sum is onto over F₇ and its homogeneous form has no linear factor there.

## 2. Special linear congruence towers

| p | r | Center sizes at e=1…6 | Scalar generating sets at e=1…6 |
| --- | --- | --- | --- |
| 2 | 2 | 1, 2, 4, 4, 4, 4 | ∅ / 3 / 7, 5 / 15, 9 / 31, 17 / 63, 33 |
| 2 | 3 | 1, 1, 1, 1, 1, 1 | ∅ / ∅ / ∅ / ∅ / ∅ / ∅ |
| 2 | 4 | 1, 2, 4, 8, 8, 8 | ∅ / 3 / 7, 3 / 15, 3 / 31, 7 / 63, 15 |
| 109 | 2 | 2, 2, 2, 2, 2, 2 | 108 / 11880 / 1295028 / 141158160 / 15386239548 / 1677100110840 |
| 109 | 3 | 3, 3, 3, 3, 3, 3 | 63 / 499 / 202476 / 83084332 / 4317829162 / 604381171573 |
| 109 | 4 | 4, 4, 4, 4, 4, 4 | 33 / 6137 / 1122951 / 100840184 / 12805074674 / 1505270310927 |

| Matrix and prime | e | Projective orders | Matrix orders | Projective return scalars |
| --- | --- | --- | --- | --- |
| golden_2 | 3, 4, 5, 6, 7 | 3, 6, 12, 24, 48 | 6, 12, 24, 48, 96 | 5, 9, 17, 33, 65 |
| embedded_golden_2 | 1, 2, 3, 4, 5, 6 | 3, 3, 6, 12, 24, 48 | 3, 3, 6, 12, 24, 48 | 1, 1, 1, 1, 1, 1 |
| companion_2 | 1, 2, 3, 4, 5, 6 | 7, 14, 28, 56, 112, 224 | 7, 14, 28, 56, 112, 224 | 1, 1, 1, 1, 1, 1 |
| golden_109 | 1, 2, 3 | 27, 2943, 320787 | 54, 5886, 641574 | 108, 11880, 1295028 |
| embedded_golden_109 | 1, 2, 3 | 54, 5886, 641574 | 54, 5886, 641574 | 1, 1, 1 |
| companion_109 | 1, 2, 3 | 3997, 435673, 47488357 | 11991, 1307019, 142465071 | 63, 499, 202476 |

| k | r | Ramification degree d | Squaring threshold | One layer size | d-layer quotient size |
| --- | --- | --- | --- | --- | --- |
| 2 | 2 | 2 | 3 | 8 | 64 |
| 2 | 3 | 2 | 3 | 256 | 65536 |
| 3 | 2 | 4 | 5 | 8 | 4096 |
| 3 | 3 | 4 | 5 | 256 | 4294967296 |
| 4 | 2 | 8 | 9 | 8 | 16777216 |
| 4 | 3 | 8 | 9 | 256 | 18446744073709551616 |

All 8 trace-zero binary matrices obey both dyadic squaring formulas. The mod-8 check covers 64 determinant-one lifts.

From m=d+1 onward, squaring induces a linear isomorphism between **adjacent** graded layers at m and m+d. The quotient from level m to level m+d has d layers. Its order is 2^(d(r²−1)).

### Adjoint 2-group

| Fixture | Ambient Γ size | Integral isometries | Hidden subgroup size | Order-two elements | Maximum exact residual |
| --- | --- | --- | --- | --- | --- |
| rank2 | 256 | 8 | 4 | 3 | 0 |
| rank3 | 262144 | 48 | 8 | 7 | 0 |

The rank-two residual compares the four x-classes modulo 4 with Example 2.7, including the identity. All integral h in the hidden subgroup square to I. The full ambient Γ is nonabelian in both fixtures. [Paper 1, Definitions and results in §2](https://github.com/anthropics/formal-math/blob/487d55985d80f85f6b749248c513ec43eae38336/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf)

## 3. Dyadic norm descent and shell ranks

| k | q | e | Modes | Ranks as embeddings are added | Nullities as embeddings are added |
| --- | --- | --- | --- | --- | --- |
| 2 | 109 | 1 | 12 | 5, 9 | 7, 3 |
| 2 | 109 | 2 | 12 | 9, 12 | 3, 0 |
| 2 | 109 | 3 | 12 | 12, 12 | 0, 0 |
| 2 | 17 | 1 | 12 | 5, 9 | 7, 3 |
| 2 | 17 | 2 | 12 | 9, 12 | 3, 0 |
| 2 | 17 | 3 | 12 | 12, 12 | 0, 0 |
| 3 | 17 | 1 | 80 | 17, 33, 49, 57 | 63, 47, 31, 23 |
| 3 | 17 | 2 | 80 | 57, 80, 80, 80 | 23, 0, 0, 0 |
| 3 | 17 | 3 | 80 | 72, 80, 80, 80 | 8, 0, 0, 0 |

| k | e | s | Trace ideal valuation downstairs | Observed finite valuations | Zero reads |
| --- | --- | --- | --- | --- | --- |
| 2 | 1 | 1 | 2 | 2 | 4 |
| 2 | 1 | 2 | 2 | 2 | 0 |
| 2 | 2 | 1 | 2 | 2 | 0 |
| 2 | 2 | 2 | 3 | 3 | 4 |
| 2 | 3 | 1 | 3 | 3 | 4 |
| 2 | 3 | 2 | 3 | 3 | 0 |
| 3 | 1 | 1 | 3 | 3 | 4 |
| 3 | 1 | 2 | 3 | 3 | 0 |
| 3 | 2 | 1 | 3 | 3 | 0 |
| 3 | 2 | 2 | 4 | 4 | 4 |
| 3 | 3 | 1 | 4 | 4, 5 | 0 |
| 3 | 3 | 2 | 4 | 4 | 0 |
| 4 | 1 | 1 | 5 | 5 | 4 |
| 4 | 1 | 2 | 5 | 5 | 0 |
| 4 | 2 | 1 | 5 | 5 | 0 |
| 4 | 2 | 2 | 6 | 6 | 4 |
| 4 | 3 | 1 | 6 | 6, 9 | 0 |
| 4 | 3 | 2 | 6 | 6 | 0 |
| 5 | 1 | 1 | 9 | 9 | 4 |
| 5 | 1 | 2 | 9 | 9 | 0 |
| 5 | 2 | 1 | 9 | 9 | 0 |
| 5 | 2 | 2 | 10 | 10 | 4 |
| 5 | 3 | 1 | 10 | 10, 17 | 0 |
| 5 | 3 | 2 | 10 | 10 | 0 |

The relative norm has valuation e downstairs. The displaced read has minimum valuation ⌊(e+s+d)/2⌋ downstairs across the tested units. The two offsets h and Xh recover the original signed input exactly.

For invertible square B, the entrywise Gram-read experiment uses offsets 1 and X. Two suffice at the declared finite precision, and the baseline plus the first offset fails on the reported conjugate twins. At k=2, r=1, the baseline alone recovers the invertible Gaussian Gram at the declared precision. The singular examples exhibit distinct unitary classes with the same Gram modulo the target ideal.

The ζ₈ experiment uses 80 chosen representatives (ten ideal products, each with eight torsion rotations). The field also has infinite-order units, so an unrestricted shell of elements of norm 17² is infinite.

## 4. Iwasawa and non-Galois controls

| Conductor | h⁻ | p | vₚ(h⁻) | Iwasawa or base-prime result |
| --- | --- | --- | --- | --- |
| 4 | 1 | 2 | 0 | λ₂=μ₂=0 by Weber |
| 8 | 1 | 2 | 0 | λ₂=μ₂=0 by Weber |
| 16 | 1 | 2 | 0 | λ₂=μ₂=0 by Weber |
| 32 | 1 | 2 | 0 | λ₂=μ₂=0 by Weber |
| 64 | 17 | 2 | 0 | λ₂=μ₂=0 by Weber |
| 37 | 37 | 37 | 1 | λ⁻≥1 |
| 59 | 41241 | 59 | 1 | λ⁻≥1 |
| 67 | 853513 | 67 | 1 | λ⁻≥1 |
| 108 | 19 | 19 | 1 | v₁₀₉(h⁻)=0 |

The dyadic all-level statement uses Weber's theorem. The five measured levels give exact finite checks. [Weber’s proof and all-level statement](https://web.math.princeton.edu/~kk2703/kallal_weber.pdf)

| p | Irregular index | ω exponent | Stickelberger eigenvalue mod p⁴ | vₚ |
| --- | --- | --- | --- | --- |
| 37 | 32 | -31 | 1169977 | 1 |
| 59 | 44 | -43 | 2935663 | 1 |
| 67 | 58 | -57 | 10879125 | 1 |

At conductor 108 the unique odd character with zero Stickelberger action modulo 19 has kernel {1, 53}. The receipt includes its values on all 36 units.

| Degree | Exact discriminant | First transposition witness prime | First p-cycle prime | First (p−1)-cycle prime | Primes where X²+1 divides the reduction |
| --- | --- | --- | --- | --- | --- |
| 7 | -776887 | 3 | 2 | 5 | ∅ |
| 11 | -275311670611 | 2 | 7 | 17 | ∅ |
| 13 | 293959006143997 | 19 | 3 | 11 | ∅ |
| 17 | 808793517812627212561 | 53 | 3 | 61 | ∅ |

The transposition is extracted by powering the sampled Frobenius when needed. Irreducibility and prime degree make the action primitive, so a transposition suffices to prove Sₚ. The root fields have no quadratic subfield and their only roots of unity are ±1. Each splitting field contains its quadratic discriminant subfield. [Osada’s Galois group result](https://tohoku.repo.nii.ac.jp/records/107899)

The exact odd-degree discriminant is (−1)^(p(p−1)/2) · (p^p − (p−1)^(p−1)).

### Non-semistable canonical embedding

The two basis norm squares are 2, 10. The whole lattice has normalized determinant sqrt(2)*5**(1/4) and the unique shortest line has normalized determinant sqrt(2). Multiplication by √−5 sends 1 outside that line. The cyclotomic controls have irreducible isometric generator actions. [Paper 1, §10.3](https://github.com/anthropics/formal-math/blob/487d55985d80f85f6b749248c513ec43eae38336/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf)

## 5. Relative-return overlap

| N | Ticks | Relative gcd | Exact overlap | Computed overlap | Overlap residual | Maximum endpoint marginal residual |
| --- | --- | --- | --- | --- | --- | --- |
| 403 | (1, 8) | 13 | 1/31 | 0.032258064516129087 | 5.55e-17 | 1.39e-17 |
| 493 | (1, 8) | 29 | 1/17 | 0.058823529411764545 | 1.6e-16 | 1.73e-17 |
| 697 | (2, 11) | 17 | 1/41 | 0.024390243902439147 | 1.21e-16 | 1.58e-17 |

At N=403 the dephased Hilbert–Schmidt overlap is `0.0024813895781637674` (exactly 1/403). The trace distance is `7.95e-16` (exactly 0).

## 6. Gram phase-state linearization

| Case (type/q/n/r) | Two-copy dimension | Image size | Kernel size | Single-copy probability residual | Graph vector residual | Exact matrix residual |
| --- | --- | --- | --- | --- | --- | --- |
| symmetric/5/2/2 | 390,625 | 625 | 1 | 2.17e-18 | 2.47e-16 | 0 |
| singular/5/2/2 | 390,625 | 25 | 25 | 2.08e-17 | 2.47e-16 | 0 |
| symmetric/3/4/1 | 6,561 | 81 | 1 | 1.39e-17 | 3.53e-16 | 0 |
| symmetric/3/4/2 | 43,046,721 | 6561 | 1 | 2.25e-18 | 4.3e-16 | 0 |
| symmetric/3/2/2 | 6,561 | 81 | 1 | 1.56e-17 | 3.53e-16 | 0 |
| hermitian/3/2/2 | 6,561 | 81 | 1 | 1.56e-17 | 3.53e-16 | 0 |
| hermitian/5/2/2 | 390,625 | 625 | 1 | 2.82e-18 | 2.47e-16 | 0 |

The two-copy simulation covers every coordinate in each case. It processes batches of fixed-output first-register rows.

| Hermitian control | Identical-copy distance from target graph |
| --- | --- |
| hermitian/3/2/2 | 1.33333 |
| hermitian/5/2/2 | 1.38564 |

The real-amplitude control retains 2.958112 bits of conditional entropy, with a weighted mean largest conditional probability of 0.368760.

The measured graph recovers modular phase-form coefficients. An application to lattice isomorphism requires an input reduction and its own resource analysis.

### Class-state-style control

The Gaussian toy retains 4.383282 bits of conditional entropy. The phase control has 1.82e-30 bits and a graph mass residual of 4.44e-16. The exact tagged witness has 4 nonzero amplitudes in a 25-entry pre-Fourier row, ruling out a single Fourier character. The odd-modulus toy retains a squared-norm tag and fixed auxiliary T. [Paper 1, Definition 3.4](https://github.com/anthropics/formal-math/blob/487d55985d80f85f6b749248c513ec43eae38336/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf)

## 7. Stickelberger indices and scalar lift fibers

| Conductor | Minus rank | Index | Tower-prime valuation | Nontrivial Smith factors | Shortest LLL basis vector squared | Hermite ratio |
| --- | --- | --- | --- | --- | --- | --- |
| 8 | 2 | 1 | 0 | trivial | 1 | 1.000000 |
| 16 | 4 | 1 | 0 | trivial | 1 | 1.000000 |
| 32 | 8 | 1 | 0 | trivial | 1 | 1.000000 |
| 64 | 16 | 17 | 0 | 17 | 2 | 1.184710 |
| 7 | 3 | 1 | 0 | trivial | 1 | 1.000000 |
| 11 | 5 | 1 | 0 | trivial | 1 | 1.000000 |
| 23 | 11 | 3 | 0 | 3 | 2 | 1.279795 |
| 37 | 18 | 37 | 1 | 37 | 3 | 1.417223 |

| Rank | Projective fiber sizes, e=2…5 | Gram-preserving central scalars, e=2…5 |
| --- | --- | --- |
| 2 | 2, 4, 4, 4 | 2, 4, 4, 4 |
| 3 | 1, 1, 1, 1 | 1, 1, 1, 1 |
| 4 | 2, 4, 8, 8 | 2, 4, 4, 4 |

Every rank-two projective point was checked against the explicit scalar lifts. The rank-three center is trivial, and an explicit noncentral orthogonal multiplier still gives a Gram collision.

The coefficient-lattice index benchmarks the class-relation algebra used in CDW. CDW uses short relations to obtain a close principal multiple. CDPR uses the log-unit lattice for generator shortening. PHS studies approximate Ideal-SVP with field-dependent preprocessing. The measured determinant and basis norms give no estimate of the log-unit covering radius, approximation factor, or pipeline cost. [CDW](https://ir.cwi.nl/pub/25520/885.pdf) · [CDPR](https://web.eecs.umich.edu/~cpeikert/pubs/logunit.pdf) · [PHS](https://eprint.iacr.org/2019/215)

## 8. Metaplectic history peak differences

| N | Exact matrix order | Recovered factors | Top-20 mass | Factor pair mass | Order-consistent pair mass | Nearest-only pair mass | Pair success given both in top 20 | Random-lag hit rate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 403 | 210 | 13, 31 | 0.419996 | 0.114669 | 0.109152 | 0.032604 | 0.650063 | 4/21 |
| 493 | 126 | 17, 29 | 0.483374 | 0.144700 | 0.138855 | 0.038941 | 0.619299 | 2/9 |
| 697 | 180 | 17, 41 | 0.403139 | 0.086050 | 0.071667 | 0.005515 | 0.529467 | 17/90 |

The acquisition function uses only the spectrum and N. It tries the nearest bounded denominator and continued-fraction convergents, plus quotients by the fixed trial primes 2, 3, 5, 7, and 11 when they divide a denominator. The verified gcd certifies each factor. The pair mass is unconditional for two independent spectral draws. Testing several denominator candidates per pair and testing a single random classical lag have different costs.

| N | Unread position dephasing max error | Probability-amplitude surrogate raw mass | Normalized surrogate DC probability |
| --- | --- | --- | --- |
| 403 | 2.08e-17 | 0.020496 | 0.171656 |
| 493 | 4.16e-17 | 0.028881 | 0.133359 |
| 697 | 5.2e-17 | 0.020523 | 0.118206 |

A trace-preserving channel on the unread position register leaves the tick statistics invariant. The FFT of position probabilities produces the distinct surrogate reported here. Sequential propagation and the finite peak search establish witness recovery on these fixtures. They measure no quantum circuit complexity or asymptotic success rate.

## 9. Maximal real subfield tower

| N | Chebyshev polynomial | Normalized trace diagonal | Uniformizer norm | Ideal Smith diagonal | Quadrature cases | Nonzero recovery residuals |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | `T**2 - 2` | 1, 2 | 2 | 1, 2 | 12 | 0 |
| 4 | `T**4 - 4*T**2 + 2` | 1, 2, 2, 2 | 2 | 1, 1, 1, 2 | 20 | 0 |
| 8 | `T**8 - 8*T**6 + 20*T**4 - 16*T**2 + 2` | 1, 2, 2, 2, 2, 2, 2, 2 | 2 | 1, 1, 1, 1, 1, 1, 1, 2 | 36 | 0 |

The normalized trace basis and its dual agree exactly. The quotient by (2−θ₁) is F₂, and multiplying two trace-dual elements by 4 gives an integral element.

The two real-field offsets h and θ₁h recover x exactly. A fixed-field h has the τ-odd line as its one-read kernel. For general h, the kernel is h times that line. These are displaced-norm checks on the real fields used in Part 3. [Paper 1, Definition 15.1, Lemmas 15.2–15.3, and §23](https://github.com/anthropics/formal-math/blob/487d55985d80f85f6b749248c513ec43eae38336/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf)

## 10. Conditional Fourier entropy

| q/r | Gaussian width | Protocol | H₁ | H₂ | H∞ | L¹ power bound | Average shell log bound |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3/1 | 0.5 | phase | -4.2712353e-16 | -8.5424707e-16 | -4.2712353e-16 | 0 | — |
| 3/1 | 0.5 | untagged | 3.0931527 | 3.0467209 | 2.8166116 | 2.8166116 | — |
| 3/1 | 0.5 | tagged all A by signed-permutation orbits | 3.1695072 | 3.1690904 | 3.1619707 | 3.1619707 | 3.1651052 |
| 3/1 | 1.0 | phase | -4.2712353e-16 | -8.5424707e-16 | -4.2712353e-16 | 0 | — |
| 3/1 | 1.0 | untagged | 1.1510681 | 0.67751265 | 0.36065868 | 0.36065868 | — |
| 3/1 | 1.0 | tagged all A by signed-permutation orbits | 3.100991 | 3.028485 | 2.6060984 | 2.6060984 | 2.7235816 |
| 3/1 | 2.0 | phase | -4.2712353e-16 | -8.5424707e-16 | -4.2712353e-16 | 0 | — |
| 3/1 | 2.0 | untagged | 0.13174324 | 0.041540661 | 0.020830217 | 0.020830217 | — |
| 3/1 | 2.0 | tagged all A by signed-permutation orbits | 3.0198608 | 2.8649326 | 2.3650939 | 2.3650939 | 2.4523029 |
| 3/1 | 4.0 | phase | -4.2712353e-16 | -8.5424707e-16 | -4.2712353e-16 | 0 | — |
| 3/1 | 4.0 | untagged | 0.011617093 | 0.002530011 | 0.0012652165 | 0.0012652165 | — |
| 3/1 | 4.0 | tagged all A by signed-permutation orbits | 2.9979276 | 2.8237024 | 2.3200611 | 2.3200611 | 2.396689 |
| 3/2 | 0.5 | phase | -8.5424707e-16 | -1.7084941e-15 | -8.5424707e-16 | 0 | — |
| 3/2 | 0.5 | untagged | 6.1863055 | 6.0934417 | 5.6332232 | 5.6332232 | — |
| 3/2 | 0.5 | tagged all A by signed-permutation orbits | 6.3373519 | 6.3349141 | 6.2999552 | 6.2999552 | 6.3185209 |
| 3/2 | 1.0 | phase | -8.5424707e-16 | -1.7084941e-15 | -8.5424707e-16 | 0 | — |
| 3/2 | 1.0 | untagged | 2.3021361 | 1.3550253 | 0.72131735 | 0.72131735 | — |
| 3/2 | 1.0 | tagged all A by signed-permutation orbits | 6.0241057 | 5.6172149 | 4.1653444 | 4.1653444 | 4.6038867 |
| 3/2 | 2.0 | phase | -8.5424707e-16 | -1.7084941e-15 | -8.5424707e-16 | 0 | — |
| 3/2 | 2.0 | untagged | 0.26348648 | 0.083081321 | 0.041660434 | 0.041660434 | — |
| 3/2 | 2.0 | tagged all A by signed-permutation orbits | 5.7846803 | 5.009914 | 3.5326829 | 3.5326829 | 3.7863935 |
| 3/2 | 4.0 | phase | -8.5424707e-16 | -1.7084941e-15 | -8.5424707e-16 | 0 | — |
| 3/2 | 4.0 | untagged | 0.023234186 | 0.0050600219 | 0.002530433 | 0.002530433 | — |
| 3/2 | 4.0 | tagged all A by signed-permutation orbits | 5.7425097 | 4.9146417 | 3.4575778 | 3.4575778 | 3.6721634 |
| 5/1 | 0.5 | phase | 5.1254824e-16 | 1.0250965e-15 | 5.1254824e-16 | 5.3290705e-16 | — |
| 5/1 | 0.5 | untagged | 4.582781 | 4.55681 | 4.3156993 | 4.3156993 | — |
| 5/1 | 0.5 | tagged all A by signed-permutation orbits | 4.6434221 | 4.6430635 | 4.6359925 | 4.6359925 | 4.6391215 |
| 5/1 | 1.0 | phase | 5.1254824e-16 | 1.0250965e-15 | 5.1254824e-16 | 5.3290705e-16 | — |
| 5/1 | 1.0 | untagged | 3.3524926 | 2.8346081 | 1.8484501 | 1.8484501 | — |
| 5/1 | 1.0 | tagged all A by signed-permutation orbits | 4.5976959 | 4.5538189 | 4.1841846 | 4.1841846 | 4.2916981 |
| 5/1 | 2.0 | phase | 5.1254824e-16 | 1.0250965e-15 | 5.1254824e-16 | 5.3290705e-16 | — |
| 5/1 | 2.0 | untagged | 0.89502713 | 0.44676741 | 0.23013926 | 0.23013926 | — |
| 5/1 | 2.0 | tagged all A by signed-permutation orbits | 4.5696697 | 4.4915736 | 4.0140879 | 4.0140879 | 4.0883435 |
| 5/1 | 4.0 | phase | 5.1254824e-16 | 1.0250965e-15 | 5.1254824e-16 | 5.3290705e-16 | — |
| 5/1 | 4.0 | untagged | 0.10405429 | 0.031009734 | 0.015535003 | 0.015535003 | — |
| 5/1 | 4.0 | tagged all A by signed-permutation orbits | 4.5683064 | 4.4769409 | 3.9342304 | 3.9342304 | 4.0086277 |
| 5/2 | 0.5 | phase | 1.0250965e-15 | 2.050193e-15 | 1.0250965e-15 | 1.0658141e-15 | — |
| 5/2 | 0.5 | untagged | 9.1655621 | 9.11362 | 8.6313987 | 8.6313987 | — |
| 5/2 | 0.5 | tagged all A by signed-permutation orbits | 9.2851381 | 9.2830225 | 9.2483856 | 9.2483856 | 9.2668896 |
| 5/2 | 1.0 | phase | 1.0250965e-15 | 2.050193e-15 | 1.0250965e-15 | 1.0658141e-15 | — |
| 5/2 | 1.0 | untagged | 6.7049852 | 5.6692161 | 3.6969002 | 3.6969002 | — |
| 5/2 | 1.0 | tagged all A by signed-permutation orbits | 9.0808207 | 8.8787495 | 7.6386854 | 7.6386854 | 8.0076548 |
| 5/2 | 2.0 | phase | 1.0250965e-15 | 2.050193e-15 | 1.0250965e-15 | 1.0658141e-15 | — |
| 5/2 | 2.0 | untagged | 1.7900543 | 0.89353482 | 0.46027851 | 0.46027851 | — |
| 5/2 | 2.0 | tagged all A by signed-permutation orbits | 9.00789 | 8.6297177 | 6.5933617 | 6.5933617 | 6.9337073 |
| 5/2 | 4.0 | phase | 1.0250965e-15 | 2.050193e-15 | 1.0250965e-15 | 1.0658141e-15 | — |
| 5/2 | 4.0 | untagged | 0.20810859 | 0.062019468 | 0.031070007 | 0.031070007 | — |
| 5/2 | 4.0 | tagged all A by signed-permutation orbits | 8.990472 | 8.4999153 | 6.2499447 | 6.2499447 | 6.5414714 |
| 13/1 | 0.5 | phase | -8.8710272e-16 | -1.7742054e-15 | -8.8710272e-16 | -1.0248213e-15 | — |
| 13/1 | 0.5 | untagged | 7.3370085 | 7.3138334 | 7.0727399 | 7.0727399 | — |
| 13/1 | 0.5 | tagged all A by signed-permutation orbits | 7.4004446 | 7.4000868 | 7.3930158 | 7.3930158 | 7.3961447 |
| 13/1 | 1.0 | phase | -8.8710272e-16 | -1.7742054e-15 | -8.8710272e-16 | -1.0248213e-15 | — |
| 13/1 | 1.0 | untagged | 6.1716752 | 5.749908 | 4.7502614 | 4.7502614 | — |
| 13/1 | 1.0 | tagged all A by signed-permutation orbits | 7.3547254 | 7.3110039 | 6.9438783 | 6.9438783 | 7.0510329 |
| 13/1 | 2.0 | phase | -8.8710272e-16 | -1.7742054e-15 | -8.8710272e-16 | -1.0248213e-15 | — |
| 13/1 | 2.0 | untagged | 4.1862925 | 3.7372326 | 2.728059 | 2.728059 | — |
| 13/1 | 2.0 | tagged all A by signed-permutation orbits | 7.345556 | 7.2906707 | 6.9263426 | 6.9263426 | 6.9775398 |
| 13/1 | 4.0 | phase | -8.8710272e-16 | -1.7742054e-15 | -8.8710272e-16 | -1.0248213e-15 | — |
| 13/1 | 4.0 | untagged | 1.795134 | 1.1552998 | 0.62754434 | 0.62754434 | — |
| 13/1 | 4.0 | tagged all A by signed-permutation orbits | 7.3792194 | 7.3529645 | 7.0410214 | 7.0410214 | 7.0691894 |
| 13/2 | 0.5 | phase | -1.7742054e-15 | -3.5484109e-15 | -1.7742054e-15 | -2.0496425e-15 | — |
| 13/2 | 0.5 | untagged | 14.674017 | 14.627667 | 14.14548 | 14.14548 | — |
| 13/2 | 0.5 | tagged central slice A=0 | 14.80175 | 14.801742 | 14.774891 | 14.774891 | 14.793717 |
| 13/2 | 1.0 | phase | -1.7742054e-15 | -3.5484109e-15 | -1.7742054e-15 | -2.0496425e-15 | — |
| 13/2 | 1.0 | untagged | 12.34335 | 11.499816 | 9.5005229 | 9.5005229 | — |
| 13/2 | 1.0 | tagged central slice A=0 | 14.418747 | 13.931077 | 11.656867 | 11.656867 | 12.614776 |
| 13/2 | 2.0 | phase | -1.7742054e-15 | -3.5484109e-15 | -1.7742054e-15 | -2.0496425e-15 | — |
| 13/2 | 2.0 | untagged | 8.372585 | 7.4744653 | 5.456118 | 5.456118 | — |
| 13/2 | 2.0 | tagged central slice A=0 | 13.979308 | 12.742792 | 9.3255841 | 9.3255841 | 9.8449833 |
| 13/2 | 4.0 | phase | -1.7742054e-15 | -3.5484109e-15 | -1.7742054e-15 | -2.0496425e-15 | — |
| 13/2 | 4.0 | untagged | 3.5902679 | 2.3105996 | 1.2550887 | 1.2550887 | — |
| 13/2 | 4.0 | tagged central slice A=0 | 14.159383 | 12.356094 | 7.3042494 | 7.3042494 | 7.775676 |
| 17/1 | 0.5 | phase | 6.0299793e-16 | 1.2059959e-15 | 6.0299793e-16 | 0 | — |
| 17/1 | 0.5 | untagged | 8.1109649 | 8.0878796 | 7.8467861 | 7.8467861 | — |
| 17/1 | 0.5 | tagged all A by signed-permutation orbits | 8.1744908 | 8.174133 | 8.167062 | 8.167062 | 8.170191 |
| 17/1 | 1.0 | phase | 6.0299793e-16 | 1.2059959e-15 | 6.0299793e-16 | 0 | — |
| 17/1 | 1.0 | untagged | 6.9454996 | 6.5239542 | 5.5243077 | 5.5243077 | — |
| 17/1 | 1.0 | tagged all A by signed-permutation orbits | 8.1287717 | 8.0850501 | 7.7179246 | 7.7179246 | 7.8250792 |
| 17/1 | 2.0 | phase | 6.0299793e-16 | 1.2059959e-15 | 6.0299793e-16 | 0 | — |
| 17/1 | 2.0 | untagged | 4.9660265 | 4.5232515 | 3.5228311 | 3.5228311 | — |
| 17/1 | 2.0 | tagged all A by signed-permutation orbits | 8.1196015 | 8.0647158 | 7.7004081 | 7.7004081 | 7.7516037 |
| 17/1 | 4.0 | phase | 6.0299793e-16 | 1.2059959e-15 | 6.0299793e-16 | 0 | — |
| 17/1 | 4.0 | untagged | 2.8004963 | 2.2058043 | 1.3313489 | 1.3313489 | — |
| 17/1 | 4.0 | tagged all A by signed-permutation orbits | 8.1543735 | 8.129796 | 7.8395991 | 7.8395991 | 7.8663549 |
| 17/2 | 0.5 | phase | 1.2059959e-15 | 2.4119917e-15 | 1.2059959e-15 | 0 | — |
| 17/2 | 0.5 | untagged | 16.22193 | 16.175759 | 15.693572 | 15.693572 | — |
| 17/2 | 0.5 | tagged central slice A=0 | 16.349843 | 16.349835 | 16.322984 | 16.322984 | 16.341809 |
| 17/2 | 1.0 | phase | 1.2059959e-15 | 2.4119917e-15 | 1.2059959e-15 | 0 | — |
| 17/2 | 1.0 | untagged | 13.890999 | 13.047908 | 11.048615 | 11.048615 | — |
| 17/2 | 1.0 | tagged central slice A=0 | 15.966839 | 15.47917 | 13.20496 | 13.20496 | 14.162868 |
| 17/2 | 2.0 | phase | 1.2059959e-15 | 2.4119917e-15 | 1.2059959e-15 | 0 | — |
| 17/2 | 2.0 | untagged | 9.932053 | 9.046503 | 7.0456621 | 7.0456621 | — |
| 17/2 | 2.0 | tagged central slice A=0 | 15.5274 | 14.290884 | 10.873677 | 10.873677 | 11.393076 |
| 17/2 | 4.0 | phase | 1.2059959e-15 | 2.4119917e-15 | 1.2059959e-15 | 0 | — |
| 17/2 | 4.0 | untagged | 5.6009925 | 4.4116085 | 2.6626978 | 2.6626978 | — |
| 17/2 | 4.0 | tagged central slice A=0 | 15.711099 | 13.919672 | 8.8208001 | 8.8208001 | 9.309678 |

Entries average slice entropies over the first-register distribution where the protocol covers all outcomes. The tagged rank-two cases at q=13 and q=17 report the central A=0 slice. The stronger average shell log bound applies to tagged Shannon entropy.

| Dyadic q/r | Exact kernel size | Exact image size |
| --- | --- | --- |
| dyadic/4/1 | 4 | 64 |
| dyadic/4/2 | 16 | 4096 |
| dyadic/8/1 | 4 | 1024 |
| dyadic/8/2 | 16 | 1048576 |

## 11. Gram-oracle kickback and Gaussian tags

| q/r | One-query fidelity | Graph residual | Direct entropy | Equal-tag success | Equal-tag entropy | Both filters (4 copies) |
| --- | --- | --- | --- | --- | --- | --- |
| 3/1 | 1 | 6.33e-16 | 3.100991 | 0.38099519 | 3.0218058 | 0.14515733 |
| 3/2 | 1 | 6.03e-16 | 6.0241057 | 0.27713616 | 5.6203058 | 0.076804453 |
| 5/1 | 1 | 4.12e-16 | 4.5976959 | 0.35129958 | 4.4613699 | 0.12341139 |
| 5/2 | 1 | 3.67e-16 | 9.0808207 | 0.23729033 | 8.8150019 | 0.0563067 |

| q/r | Unread-tag fidelity | Unread-tag trace distance | Tag Fourier-zero success | Fourier-zero fidelity | Fixed-envelope fidelity ceiling | Fourier-zero entropy |
| --- | --- | --- | --- | --- | --- | --- |
| 3/1 | 0.11111111 | 0.91340947 | 0.33333333 | 0.15006634 | 0.88461131 | 3.0817587 |
| 3/2 | 0.011469683 | 0.99101237 | 0.2 | 0.0049822997 | 0.78253717 | 6.1635175 |
| 5/1 | 0.067213106 | 0.95016604 | 0.16666667 | 0.13074261 | 0.48457408 | 4.3456304 |
| 5/2 | 0.00031772434 | 0.99971033 | 0.071428571 | 0.00027497894 | 0.23481204 | 8.6912608 |

The oracle is an additive translation on an explicitly supplied Gram register. Four copies use independent pairs. A tag-only unitary leaves the unread marginal invariant. Fourier-zero postselection preserves the Gaussian magnitude envelope.

## 12. Confluence primes

**Traits 1–3, primes ≤ 10⁷.** 109, 3889, 10369, 139969, 839809, 1179649, 5038849.

**Traits 1–3, Pierpont primes ≤ 10¹⁵.** 109, 3889, 10369, 139969, 839809, 1179649, 5038849, 57395629, 10871635969, 77309411329, 880602513409, 2783138807809, 44530220924929, 578415690713089.

The smallest prime meeting Traits 1–3 is 109. The sole four-trait hit for B≤20 is 109. The rigid conjunction first occurs at 109.

| Population | Split candidates p≡1 mod 4 | Both roots primitive | Conditional hit rate | Naive Artin² rate |
| --- | --- | --- | --- | --- |
| All primes ≤ 10⁷ | 165940 | 58847 | 35.462818% | 13.984295% |
| Pierpont primes ≤ 10¹⁵ | 32 | 14 | 43.750000% | 13.984295% |

The Artin² column is a heuristic independence comparator. The root product and population filters create dependencies.
