# The Linearization Boundary extension

## 1. Conditional Fourier entropy

Let $`G=R_q^r`$, $`M=|G|`$, and use the unitary additive Fourier transform. For odd $`q`$, $`T_{\zeta_4}`$ is a permutation. For every first-register outcome $`a`$ of positive probability, the normalized second-register slice is proportional to
```math
c_a(b)\ \propto\ \Psi((a+b)/2)\,\Psi((a-b)/(2\zeta_4)).
```
Set $`p_a(y)=|\widehat c_a(y)|^2`$. Shannon entropy dominates collision entropy by Jensen's inequality for $`-\log_2`$, and $`\sum_y p_a(y)^2\le\max_y p_a(y)`$. The triangle inequality bounds each Fourier amplitude by $`\|c_a\|_1/\sqrt M`$. Therefore
```math
H_1(p_a)\ge H_2(p_a)\ge H_\infty(p_a)\ge
\log_2 M-2\log_2\|c_a\|_1 .
```

For $`C_a(d)=\sum_b c_a(b+d)\overline{c_a(b)}`$, the Fourier transform of the periodic autocorrelation is the squared Fourier magnitude, with the unitary normalization factor $`\sqrt M`$. Plancherel gives
```math
\sum_y p_a(y)^2=M^{-1}\sum_d |C_a(d)|^2.
```
Writing this as a four-index sum requires conjugating the second correlation factor, or using opposite differences for the two factors. The absolute-square form is real and nonnegative for arbitrary complex slices.

**Sharp zero-entropy condition.** $`H_1(Y\mid A)=0`$ if and only if every positive-mass slice is, up to global phase, a normalized additive character. A point mass in the Fourier basis has exactly this inverse image. Constant magnitude alone permits positive entropy, as the one-sign-flip control shows. For tagged mixtures, zero entropy requires all positive-weight sectors of each slice to give the same Fourier point mass.

**Orthogonal tags.** For normalized sectors $`c_{a,t}`$ with posterior weights $`w_t`$, write $`S_t=|\operatorname{supp}c_{a,t}|`$. The marginal distribution is the mixture $`p_a=\sum_t w_t|\widehat c_{a,t}|^2`$. Shannon concavity and Cauchy–Schwarz give
```math
H_1(p_a)\ge\sum_t w_t H_1(|\widehat c_{a,t}|^2)\ge
\sum_t w_t\bigl(\log_2 M-2\log_2\|c_{a,t}\|_1\bigr)
\ge\sum_t w_t\log_2(M/S_t).
```
The corresponding bound valid at the end of the full entropy chain for a mixture is
```math
H_\infty(p_a)\ge-\log_2\!\left(M^{-1}\sum_t w_t\|c_{a,t}\|_1^2\right).
```
The Gaussian envelopes used here have constant magnitude within each squared-norm sector, giving $`\|c_{a,t}\|_1^2=S_t`$.

The phase and untagged Gaussian calculations factor exactly into one-coordinate transforms. The tagged sweeps at rank one and at rank two for $`q=3,5`$ cover every $`a`$ using signed-permutation orbits. The tagged rank-two panels for $`q=13,17`$ report the exact $`a=0`$ slice. In particular, $`q=17,r=2`$ has $`M=83{,}521`$ and $`6{,}975{,}757{,}441`$ two-copy coordinates, so the central-slice table entry is a conditional observation. In the odd split cases, $`\mathbb F_q[i]`$ denotes a quotient algebra, and the two names supplied for modulus 5 denote the same ring. At dyadic moduli the nontrivial kernel obstructs the proposed basis permutation, independently of the input amplitudes. [Full entropy and residual tables](receipts/SUMMARY.md#10-conditional-fourier-entropy) · [Receipt](receipts/exp10_entropy_barrier.json)

### Copy-ready entropy tables

Metrics shown here are weighted slice averages unless marked $`A=0`$. For $`H_2,H_\infty`$, these averages conventionally differ from other definitions of conditional Rényi entropy. Numbers in the tables are double-precision evaluations. See the linked receipt for full precision and all widths.

The two long tables use the LaTeX `longtable` package.

```latex
\begin{tabular}{lr}
\hline
$(q,r)$ & Maximum $|H_1|$ across phase controls \\ \hline
$(13,1)$ & $8.8710272\times10^{-16}$ \\
$(13,2)$ & $1.7742054\times10^{-15}$ \\
$(17,1)$ & $6.0299793\times10^{-16}$ \\
$(17,2)$ & $1.2059959\times10^{-15}$ \\
$(3,1)$ & $4.2712353\times10^{-16}$ \\
$(3,2)$ & $8.5424707\times10^{-16}$ \\
$(5,1)$ & $5.1254824\times10^{-16}$ \\
$(5,2)$ & $1.0250965\times10^{-15}$ \\
\hline
\end{tabular}
```

**Untagged Gaussian.** $`L=\log_2 M-2\log_2\|c_a\|_1`$.

```latex
\begin{longtable}{lrrrrr}
\hline
$(q,r)$ & $s$ & $H_1$ & $H_2$ & $H_\infty$ & $L$ \\ \hline
\endhead
$(13,1)$ & $0.5$ & $7.3370085$ & $7.3138334$ & $7.0727399$ & $7.0727399$ \\
$(13,1)$ & $1$ & $6.1716752$ & $5.749908$ & $4.7502614$ & $4.7502614$ \\
$(13,1)$ & $2$ & $4.1862925$ & $3.7372326$ & $2.728059$ & $2.728059$ \\
$(13,1)$ & $4$ & $1.795134$ & $1.1552998$ & $0.62754434$ & $0.62754434$ \\
$(13,2)$ & $0.5$ & $14.674017$ & $14.627667$ & $14.14548$ & $14.14548$ \\
$(13,2)$ & $1$ & $12.34335$ & $11.499816$ & $9.5005229$ & $9.5005229$ \\
$(13,2)$ & $2$ & $8.372585$ & $7.4744653$ & $5.456118$ & $5.456118$ \\
$(13,2)$ & $4$ & $3.5902679$ & $2.3105996$ & $1.2550887$ & $1.2550887$ \\
$(17,1)$ & $0.5$ & $8.1109649$ & $8.0878796$ & $7.8467861$ & $7.8467861$ \\
$(17,1)$ & $1$ & $6.9454996$ & $6.5239542$ & $5.5243077$ & $5.5243077$ \\
$(17,1)$ & $2$ & $4.9660265$ & $4.5232515$ & $3.5228311$ & $3.5228311$ \\
$(17,1)$ & $4$ & $2.8004963$ & $2.2058043$ & $1.3313489$ & $1.3313489$ \\
$(17,2)$ & $0.5$ & $16.22193$ & $16.175759$ & $15.693572$ & $15.693572$ \\
$(17,2)$ & $1$ & $13.890999$ & $13.047908$ & $11.048615$ & $11.048615$ \\
$(17,2)$ & $2$ & $9.932053$ & $9.046503$ & $7.0456621$ & $7.0456621$ \\
$(17,2)$ & $4$ & $5.6009925$ & $4.4116085$ & $2.6626978$ & $2.6626978$ \\
$(3,1)$ & $0.5$ & $3.0931527$ & $3.0467209$ & $2.8166116$ & $2.8166116$ \\
$(3,1)$ & $1$ & $1.1510681$ & $0.67751265$ & $0.36065868$ & $0.36065868$ \\
$(3,1)$ & $2$ & $0.13174324$ & $0.041540661$ & $0.020830217$ & $0.020830217$ \\
$(3,1)$ & $4$ & $0.011617093$ & $0.002530011$ & $0.0012652165$ & $0.0012652165$ \\
$(3,2)$ & $0.5$ & $6.1863055$ & $6.0934417$ & $5.6332232$ & $5.6332232$ \\
$(3,2)$ & $1$ & $2.3021361$ & $1.3550253$ & $0.72131735$ & $0.72131735$ \\
$(3,2)$ & $2$ & $0.26348648$ & $0.083081321$ & $0.041660434$ & $0.041660434$ \\
$(3,2)$ & $4$ & $0.023234186$ & $0.0050600219$ & $0.002530433$ & $0.002530433$ \\
$(5,1)$ & $0.5$ & $4.582781$ & $4.55681$ & $4.3156993$ & $4.3156993$ \\
$(5,1)$ & $1$ & $3.3524926$ & $2.8346081$ & $1.8484501$ & $1.8484501$ \\
$(5,1)$ & $2$ & $0.89502713$ & $0.44676741$ & $0.23013926$ & $0.23013926$ \\
$(5,1)$ & $4$ & $0.10405429$ & $0.031009734$ & $0.015535003$ & $0.015535003$ \\
$(5,2)$ & $0.5$ & $9.1655621$ & $9.11362$ & $8.6313987$ & $8.6313987$ \\
$(5,2)$ & $1$ & $6.7049852$ & $5.6692161$ & $3.6969002$ & $3.6969002$ \\
$(5,2)$ & $2$ & $1.7900543$ & $0.89353482$ & $0.46027851$ & $0.46027851$ \\
$(5,2)$ & $4$ & $0.20810859$ & $0.062019468$ & $0.031070007$ & $0.031070007$ \\
\hline
\end{longtable}
```

**Gaussian with orthogonal norm tags.** $`L_{\rm mix}`$ is the min-entropy lower bound. The last column gives the Shannon shell bound.

```latex
\begin{longtable}{lrlrrrrr}
\hline
$(q,r)$ & $s$ & Scope & $H_1$ & $H_2$ & $H_\infty$ & $L_{\rm mix}$ & Shell bound \\ \hline
\endhead
$(13,1)$ & $0.5$ & All & $7.4004446$ & $7.4000868$ & $7.3930158$ & $7.3930158$ & $7.3961447$ \\
$(13,1)$ & $1$ & All & $7.3547254$ & $7.3110039$ & $6.9438783$ & $6.9438783$ & $7.0510329$ \\
$(13,1)$ & $2$ & All & $7.345556$ & $7.2906707$ & $6.9263426$ & $6.9263426$ & $6.9775398$ \\
$(13,1)$ & $4$ & All & $7.3792194$ & $7.3529645$ & $7.0410214$ & $7.0410214$ & $7.0691894$ \\
$(13,2)$ & $0.5$ & $A=0$ & $14.80175$ & $14.801742$ & $14.774891$ & $14.774891$ & $14.793717$ \\
$(13,2)$ & $1$ & $A=0$ & $14.418747$ & $13.931077$ & $11.656867$ & $11.656867$ & $12.614776$ \\
$(13,2)$ & $2$ & $A=0$ & $13.979308$ & $12.742792$ & $9.3255841$ & $9.3255841$ & $9.8449833$ \\
$(13,2)$ & $4$ & $A=0$ & $14.159383$ & $12.356094$ & $7.3042494$ & $7.3042494$ & $7.775676$ \\
$(17,1)$ & $0.5$ & All & $8.1744908$ & $8.174133$ & $8.167062$ & $8.167062$ & $8.170191$ \\
$(17,1)$ & $1$ & All & $8.1287717$ & $8.0850501$ & $7.7179246$ & $7.7179246$ & $7.8250792$ \\
$(17,1)$ & $2$ & All & $8.1196015$ & $8.0647158$ & $7.7004081$ & $7.7004081$ & $7.7516037$ \\
$(17,1)$ & $4$ & All & $8.1543735$ & $8.129796$ & $7.8395991$ & $7.8395991$ & $7.8663549$ \\
$(17,2)$ & $0.5$ & $A=0$ & $16.349843$ & $16.349835$ & $16.322984$ & $16.322984$ & $16.341809$ \\
$(17,2)$ & $1$ & $A=0$ & $15.966839$ & $15.47917$ & $13.20496$ & $13.20496$ & $14.162868$ \\
$(17,2)$ & $2$ & $A=0$ & $15.5274$ & $14.290884$ & $10.873677$ & $10.873677$ & $11.393076$ \\
$(17,2)$ & $4$ & $A=0$ & $15.711099$ & $13.919672$ & $8.8208001$ & $8.8208001$ & $9.309678$ \\
$(3,1)$ & $0.5$ & All & $3.1695072$ & $3.1690904$ & $3.1619707$ & $3.1619707$ & $3.1651052$ \\
$(3,1)$ & $1$ & All & $3.100991$ & $3.028485$ & $2.6060984$ & $2.6060984$ & $2.7235816$ \\
$(3,1)$ & $2$ & All & $3.0198608$ & $2.8649326$ & $2.3650939$ & $2.3650939$ & $2.4523029$ \\
$(3,1)$ & $4$ & All & $2.9979276$ & $2.8237024$ & $2.3200611$ & $2.3200611$ & $2.396689$ \\
$(3,2)$ & $0.5$ & All & $6.3373519$ & $6.3349141$ & $6.2999552$ & $6.2999552$ & $6.3185209$ \\
$(3,2)$ & $1$ & All & $6.0241057$ & $5.6172149$ & $4.1653444$ & $4.1653444$ & $4.6038867$ \\
$(3,2)$ & $2$ & All & $5.7846803$ & $5.009914$ & $3.5326829$ & $3.5326829$ & $3.7863935$ \\
$(3,2)$ & $4$ & All & $5.7425097$ & $4.9146417$ & $3.4575778$ & $3.4575778$ & $3.6721634$ \\
$(5,1)$ & $0.5$ & All & $4.6434221$ & $4.6430635$ & $4.6359925$ & $4.6359925$ & $4.6391215$ \\
$(5,1)$ & $1$ & All & $4.5976959$ & $4.5538189$ & $4.1841846$ & $4.1841846$ & $4.2916981$ \\
$(5,1)$ & $2$ & All & $4.5696697$ & $4.4915736$ & $4.0140879$ & $4.0140879$ & $4.0883435$ \\
$(5,1)$ & $4$ & All & $4.5683064$ & $4.4769409$ & $3.9342304$ & $3.9342304$ & $4.0086277$ \\
$(5,2)$ & $0.5$ & All & $9.2851381$ & $9.2830225$ & $9.2483856$ & $9.2483856$ & $9.2668896$ \\
$(5,2)$ & $1$ & All & $9.0808207$ & $8.8787495$ & $7.6386854$ & $7.6386854$ & $8.0076548$ \\
$(5,2)$ & $2$ & All & $9.00789$ & $8.6297177$ & $6.5933617$ & $6.5933617$ & $6.9337073$ \\
$(5,2)$ & $4$ & All & $8.990472$ & $8.4999153$ & $6.2499447$ & $6.2499447$ & $6.5414714$ \\
\hline
\end{longtable}
```

## 2. Kickback and class-state conversion controls

For the supplied additive oracle $`O_Q|u,z\rangle=|u,z+f_Q(u)\rangle`$, with $`f_Q(u)=u^TQu`$, the ancilla state $`|-\chi\rangle=|R_q|^{-1/2}\sum_z\chi(-z)|z\rangle`$ is a translation eigenstate. Substituting $`z'=z+f_Q(u)`$ gives the multiplier $`\chi(f_Q(u))`$ and leaves the ancilla factored. One query prepares the phase state. Two preparations yield the two-copy graph, and a sampled module basis gives an exact linear reconstruction of $`Q`$.

A unitary on an unread tag register preserves the reduced data state. This includes a tag-dependent phase followed by a Fourier transform on the tag. Postselecting the Fourier-zero tag output erases the label coherently in this toy and retains the Gaussian magnitude envelope $`f`$. For a normalized envelope and a flat target,
```math
F\le M^{-1}\bigl(\sum_u |f(u)|\bigr)^2.
```
The inequality follows by aligning all phases in the overlap. The observed postselected fidelity can be lower because the toy tag phase and the target Gram phase differ. Fidelity uses the squared-overlap convention. Trace distance is half the trace norm of the density-matrix difference.

The four-copy controls use two independent pairs. Conditioning on both pairs passing the equal-tag test squares the single-pair success probability and adds their conditional entropies. The toy has explicit squared-norm labels, so this model supplies enough structure to compute its own tag function. The oracle query count concerns input access to $`f_Q`$, not circuit synthesis or a generic coset-to-phase transformation. [Kickback receipt](receipts/exp11_phase_kickback_audit.json)

### Copy-ready kickback tables

```latex
\begin{tabular}{lrrrrrr}
\hline
$(q,r)$ & $F_{\rm oracle}$ & Graph residual & Direct $H_1$ & Equal-tag $P$ & Equal-tag $H_1$ & Both pairs $P$ \\ \hline
$(3,1)$ & $1$ & $6.3259746\times10^{-16}$ & $3.100991$ & $0.38099519$ & $3.0218058$ & $0.14515733$ \\
$(3,2)$ & $1$ & $6.0330725\times10^{-16}$ & $6.0241057$ & $0.27713616$ & $5.6203058$ & $0.076804453$ \\
$(5,1)$ & $1$ & $4.1238119\times10^{-16}$ & $4.5976959$ & $0.35129958$ & $4.4613699$ & $0.12341139$ \\
$(5,2)$ & $1$ & $3.6689037\times10^{-16}$ & $9.0808207$ & $0.23729033$ & $8.8150019$ & $0.0563067$ \\
\hline
\end{tabular}
```

```latex
\begin{tabular}{lrrrrrr}
\hline
$(q,r)$ & Unread $F$ & Unread $D$ & Erase $P$ & Erase $F$ & Erase $D$ & Erase $H_1$ \\ \hline
$(3,1)$ & $0.11111111$ & $0.91340947$ & $0.33333333$ & $0.15006634$ & $0.92191847$ & $3.0817587$ \\
$(3,2)$ & $0.011469683$ & $0.99101237$ & $0.2$ & $0.0049822997$ & $0.99750574$ & $6.1635175$ \\
$(5,1)$ & $0.067213106$ & $0.95016604$ & $0.16666667$ & $0.13074261$ & $0.93233974$ & $4.3456304$ \\
$(5,2)$ & $0.00031772434$ & $0.99971033$ & $0.071428571$ & $0.00027497894$ & $0.9998625$ & $8.6912608$ \\
\hline
\end{tabular}
```

## 3. Confluence-prime enumeration

The prime sieve checks the full interval up to $`10^7`$. The independent Pierpont candidate enumeration covers every $`p=1+2^a3^b\le10^{15}`$ with $`a\ge2`$. For a split prime, use the exact roots $`(1\pm\sqrt5)/2`$. A root $`u`$ is primitive if $`u^{(p-1)/\ell}\ne 1\bmod p`$ for every prime divisor $`\ell`$ of $`p-1`$. SymPy's primality test is deterministic on the bounded numbers used here.

**Complete list up to $`10^7`$.** $`109,3889,10369,139969,839809,1179649,5038849`$.

**Complete Pierpont list up to $`10^{15}`$.** $`109,3889,10369,139969,839809,1179649,5038849,57395629,10871635969,77309411329,880602513409,2783138807809,44530220924929,578415690713089`$.

The smallest three-trait and Pierpont hit is $`109`$. Neither search leaves smaller primes unchecked. For $`1\le B\le20`$, the requirement $`(p-1)\mid B^3`$ bounds the search by $`p\le8001`$. The only four-trait hit is $`109`$, with $`B=6`$, and it also satisfies $`p=1+B^3/2`$. The roots at 109 are 11 and 99.

The comparison $`A_{\mathrm{Artin}}^2`$ treats the two primitive events as independent within the recorded eligible population. It is a heuristic baseline. The roots have product $`-1`$, and conditioning on splitting and on a smooth $`p-1`$ changes the population. [Enumeration receipt](receipts/exp12_confluence_primes.json)

```latex
\begin{tabular}{lrrrrr}
\hline
Population & Primes & Traits 1--3 & Eligible both-root & Both-root rate & Artin$^2$ \\ \hline
$p\le10^7$ & 664579 & $7/664579$ & $58847/165940$ & 35.463\% & 13.984\% \\
$\mathrm{Pierpont}\ p\le10^{15}$ & 103 & $14/103$ & $14/32$ & 43.750\% & 13.984\% \\
\hline
\end{tabular}
```

## 4. Lean formalization

The dependency-free [Lean project](lean/lakefile.toml) built with Lean 4.26.0 and `lake build`. A `#print axioms` audit of the exported theorems showed only Lean's foundational `propext`, `Classical.choice`, and `Quot.sound` where applicable. The [proof source](lean/LinearizationBoundary.lean) contains zero `sorry` and zero custom axioms.

| Theorem | Verified statement |
| --- | --- |
| `two_copy_gram_identity` | Over a commutative ring, the symmetric finite matrix sum cancels both cross terms. Taking the full index list gives the rank-$`r`$ form. |
| `two_copy_map_invertible_iff_unit` | The scalar block determinant is $`-2\zeta_4`$ and a supplied inverse of 2 gives the two-sided coordinatewise inverse. The scalar surjectivity converse is proved separately. |
| `dyadic_kernel_characterization` | $`T_{\zeta_4}(u,v)=0`$ exactly when $`2v=0`$ and $`u=-\zeta_4v`$. The coefficient-choice theorem and exact duplicate-free enumeration give $`2^n`$ choices for $`n`$ coefficients. |
| `ramified_squaring_threshold` | $`2m>d+m`$ is equivalent to $`m\ge d+1`$. |
| `ultrametric_log_fidelity` | At depth $`e-k`$, the clipped-divisibility distance is symmetric, has zero diagonal, and satisfies the strong triangle inequality. Its valuation recognizes every divisibility cut up to the depth. |
| `maximal_real_quadrature_identity` | A ring involution fixing $`a,b`$ and negating $`\theta_1`$ yields reads $`2a`$ and $`-2(2+\theta_2)b`$. |

## 5. Scope of the conclusions

The entropy theorem concerns the specified two-copy permutation and conditional Fourier readout. The Gaussian controls are finite odd-modulus toys with orthogonal norm tags. The Lean proofs certify the listed algebraic statements. The finite simulations and the algebra leave the cost of preparing arbitrary phase states from Paper 1's actual class states open, including its $`2^{841}`$-scale copy estimate. A comparison of end-to-end costs would require a reduction between the input models.

The prime lists are exhaustive within the stated bounds, and the four-trait list is exhaustive for bases through 20. The hit rates describe those populations.

Two consecutive `uv run python run_all.py` executions exited 0. All 12 JSON receipts and `receipts/SUMMARY.md` matched byte for byte. The original nine receipts also matched the pre-extension commit. The verified summary SHA-256 is `a30094396f6409b8fca9f83d3a97d3bc978a7fedd5c81f1eb016af9add3e2bba`.
