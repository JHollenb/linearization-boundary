# 109 and the Confluence Primes

Jacob Hollenbeck

November 30, 2026

Companion to [The Linearization Boundary](linearization-boundary-paper.md). Theorem and section numbers without a document name refer to that paper.

## Summary

The prime 109 is the running example of the main paper and of the program behind it. This note explains why, and states how much of that choice is mathematics and how much is selection. Five traits that 109 has are written as tests that make sense for any prime. The first three, a fourth root of unity in $\mathbb F_p$, a golden ratio whose two roots are both primitive, and $p-1=2^a3^b$, define the **structural family**. Its smallest member is 109, and it continues 3889, 10369, 139969, 839809, 1179649, 5038849, with 148 members below $10^{150}$ and no sign of thinning. The remaining two traits, a short base-6 power relation with 6 primitive and a tame kernel of order $p-1$, each hold together with the structural traits only at 109, and we prove this for every prime. Those two traits were taken from 109, so its uniqueness under them is partly built in. The structure that the main paper proves holds at every odd prime. 109 supplies the data on which it is evaluated: the smallest prime at which the golden matrix has the longest possible split period $(p-1)/2$, which is even, so that $-I$ is a power of it, with $k=1$ and with periods of split elements built only from 2s and 3s.

## 1. Why a Separate Note

Every theorem in Sections 2–4 of the main paper holds at every odd prime, and Theorem 4.1 depends on the prime only through the period data $h$, $k$ and the type. Nothing there requires 109. Yet the computations, the counts of hidden two-dimensional sectors and the examples are all at 109, and a reader is entitled to ask whether the prime was chosen because something special happens there. Two answers are possible. One is numerology, in which 109 is claimed to carry structure that other primes lack. The other is that 109 is a convenient example, the smallest prime at which several independently useful properties coincide. This note gives the evidence for the second answer and the precise sense in which 109 is distinguished.

## 2. Definitions

Let $p$ be an odd prime, $\varphi=(1+\sqrt5)/2$, and call the roots of $X^2-X-1$ modulo $p$ the *golden roots*. Write $C=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)$, whose eigenvalues modulo $p$ are the squares of the golden roots.

| Trait | Test at $p$ | At 109 |
|---|---|---|
| T1 | $p\equiv1\pmod4$ | $109=4\cdot27+1$ |
| T2 | $p\equiv\pm1\pmod5$ and both golden roots are primitive roots modulo $p$ | roots $11$ and $99$, both of order $108$ |
| T3 | $p-1=2^a3^b$ with $a\ge2$, $b\ge1$ | $108=2^2\cdot3^3$ |
| T4 | $6$ is a primitive root modulo $p$, and $6^j=c\,(p-1)$ with $j=\max(a,b)$ and $c\le3$ | $6^3=216=2\cdot108$, so $6^3\equiv-2\pmod{109}$ |
| T5 | $\lvert K_2(\mathcal O_{\mathbb Q(\sqrt p)})\rvert=p-1$ | $\lvert K_2\rvert=108$ |

T4 presupposes T3, since $j$ is defined from the exponents of $p-1$.

**Definition.** The *structural family* is the set of primes satisfying T1, T2 and T3. A *confluence prime* is a member of the structural family that also satisfies T4 or T5.

The name records that the traits are independently motivated and that the interest lies in their coincidence at one prime. None of the traits is new mathematics.

## 3. Elementary Facts About the Traits

**Lemma 3.1 (T2 implies T1).** Let $p\equiv\pm1\pmod5$ and let $g$ be one golden root, so the other is $-g^{-1}$. Both are primitive if and only if $g$ is primitive and $p\equiv1\pmod4$. Consequently T2 holds if and only if $p\equiv1\pmod4$ and $p\ne5$ has a Fibonacci primitive root, a primitive root $g$ with $g^2\equiv g+1$. This is due to Shanks (Section 9).

*Proof.* Let $g$ be primitive. Then $-1=g^{(p-1)/2}$ and $-g^{-1}=g^{(p-3)/2}$, which is primitive if and only if $\gcd((p-3)/2,p-1)=1$. Since $p-1-2\cdot\frac{p-3}2=2$, this gcd divides $2$, and it equals $1$ if and only if $(p-3)/2$ is odd, that is, $p\equiv1\pmod4$. $\square$

**Lemma 3.2 (Golden splitting on Pierpont primes).** Let $p=2^a3^b+1$ be prime with $b\ge1$. Then $p\not\equiv1\pmod5$, and the golden roots exist in $\mathbb F_p$ if and only if $a+3b\equiv3\pmod4$. If $b=0$, so that $p$ is a Fermat prime, the golden roots are never two distinct roots in $\mathbb F_p$. So requiring $b\ge1$ or $b\ge0$ in T3 defines the same family.

*Proof.* Modulo $5$, $3\equiv2^3$ and $2$ has order $4$, so $2^a3^b\equiv2^{a+3b}$ and $p\equiv2^{a+3b}+1$ takes the values $2,3,0,4$ for $a+3b\equiv0,1,2,3\pmod4$. The roots exist if and only if $p\equiv\pm1\pmod5$, and only $p\equiv4$ occurs. The class $a+3b\equiv2$ gives $5\mid p$. A Fermat prime has $a\in\{1,2\}$ or $a$ a power of $2$ at least $4$. These give $p=3$, $p=5$, or $p\equiv2\pmod5$, and none of them is $\pm1$ modulo $5$; at $p=5$ the polynomial $X^2-X-1\equiv(X-3)^2$ has a double root, which T2 excludes. $\square$

**Lemma 3.3 (Primitivity on Pierpont primes).** If $p-1=2^a3^b$ with $a,b\ge1$, then $g\in\mathbb F_p^\times$ is primitive if and only if it is neither a square nor a cube.

*Proof.* $g$ is primitive if and only if $g^{(p-1)/q}\ne1$ for each prime $q\mid p-1$, and here $q\in\{2,3\}$. $\square$

**Lemma 3.4 (What T1 and T2 give the golden matrix).** If T2 holds, then $C$ is a split element at $p$ with $h_p=(p-1)/2$, which is even by Lemma 3.1. Its half-period satisfies $C^{(p-1)/4\cdot p^{\max(0,e-k)}}\equiv-I\pmod{p^e}$ at every level, with Weil lift a phase times spatial parity (Theorem 3.6), and at $e=k+1$ it carries $p^{e-k}-1=p-1$ hidden eigenvalue pairs of multiplicity $(p-1)p^{k-1}/h_p=2p^{k-1}$ (Theorem 4.6(4)). When $k=1$ this is $2(p-1)$ hidden two-dimensional sectors at $p^2$.

*Proof.* The eigenvalues of $C$ modulo $p$ are the squares of the golden roots, each of order $(p-1)/2$ when the roots are primitive. The rest is Theorems 3.6 and 4.6 with this $h$. $\square$

At 109 this gives $h=54$, the half-period $C^{27\cdot109^{e-1}}\equiv-I$, and $216$ hidden two-dimensional sectors at $109^2$, the numbers quoted in Section 6.1 of the main paper. The threshold is $k_p=v_p(F_{2h_p})$ (Section 6.1), which is $1$ unless $p$ is a Wall–Sun–Sun prime; none is known.

## 4. What Each Trait Does in the Main Paper

The traits do not make the tower theorem true; Theorem 4.1 holds at every odd prime. They decide which optional features the running example exhibits.

| Trait | Where it is used | What happens without it |
|---|---|---|
| T1 | Regime I of Theorem 5.2 over $\mathbb F_p$ needs $\zeta_4\in\mathbb F_p$; Corollary 3.9 has $\epsilon_p=1$; reversors of null elements exist modulo $p^e$ only when $p\equiv1\pmod4$ (Theorem 4.6(1)) | the ordinary two-copy construction of Theorem 5.2 has no $\zeta_4$ in $\mathbb F_p$, though $u^2+v^2$ is still surjective and Corollary 3.9 still applies, with $\epsilon_p=-1$ ($P_2=0.9415$ at $p=7$) |
| T2 | the golden matrix has the longest possible split period $(p-1)/2$, which is even, so $-I$ is a power of $C$ (Lemma 3.4) | the period is a proper divisor, and it may be odd, in which case there is no half-period identity and half as many pairs of sectors |
| T3 | every split period divides $2^a3^b$, so all cyclic subgroups of the reduction have orders built from 2s and 3s | none of the theorems changes; the lattice of divisors of the period is different |
| T4 | the base-6 digit arithmetic of the [109 arithmetic paper](../research/papers/hidden-information-109/paper.md) | not used in the main paper |
| T5 | the $K$-theory side of the program | not used in the main paper |

So T1–T3 are the structural traits for the main paper's examples, and T4 and T5 connect the same prime to other parts of the program. Note one correction to earlier drafts: the three reduction types do not depend on T3. They exist at every prime $p\ge5$, with maximal lengths $p-1$, $p$ (and $2p$), and $p+1$ (Theorem 3.5). At 109 these are 108, 109 and 110.

## 5. Results of the Search

The [search script](verification/confluence_prime_search.py) tests every prime below $10^6$ and every prime $2^a3^b+1$ with $a\ge2$, $b\ge1$ below $10^{60}$, in exact integer arithmetic. Primitivity uses the standard test with $p-1$ factored, so every reported member of the structural family is certified prime by a golden root of full order (a Lucas certificate).

| Condition | Primes below $10^6$ | Smallest | Pierpont primes below $10^{60}$ |
|---|---|---|---|
| T1 | 39,175 | 5 | |
| T2 | 6,968 (8.9% of primes) | 41 | 51 of 446 |
| T3 | 30 | 13 | all 446 |
| T1 ∧ T2 ∧ T3 (structural family) | 5: 109, 3889, 10369, 139969, 839809 | **109** | 51 |
| T3 ∧ T4 | 2: 13, 109 | 13 | |
| T1 ∧ T2 ∧ T3 ∧ T4 | 1: 109 | **109** | only 109 |
| T5 | 3 among **all** primes: 5, 109, 197 | 5 | |
| T5 ∧ golden split | 1 among all primes: 109 | **109** | |

The search scans from 7, so its output counts 39,174 primes with T1; with 5 the count is 39,175. The primes below 400 with T2 are 41, 61, 109, 149, 241, 269 and 389. Without T3, the smallest primes with T1 and T2 are 41 and 61, where the golden periods are 20 and 30, both even, so these primes also have an even period, as 109 does. T3 is what puts 109 first, and it is a choice.

The golden-matrix data at the first members, computed by [confluence_clock_data.py](verification/confluence_clock_data.py):

| $p$ | $p-1$ | $h_p$ | $k_p$ | golden roots | order of 6 |
|---|---|---|---|---|---|
| 41 | $2^3\cdot5$ | 20 | 1 | 7, 35 | 40 |
| 61 | $2^2\cdot3\cdot5$ | 30 | 1 | 18, 44 | 60 |
| **109** | $2^2\cdot3^3$ | **54** | **1** | **11, 99** | **108** |
| 3889 | $2^4\cdot3^5$ | 1944 | 1 | 1451, 2439 | 648 |
| 10369 | $2^7\cdot3^4$ | 5184 | 1 | 993, 9377 | 1728 |
| 139969 | $2^6\cdot3^7$ | 69984 | 1 | 18688, 121282 | 5832 |
| 839809 | $2^7\cdot3^8$ | 419904 | 1 | 365267, 474543 | 419904 |
| 1179649 | $2^{17}\cdot3^2$ | 589824 | 1 | 210861, 968789 | 196608 |
| 5038849 | $2^8\cdot3^9$ | 2519424 | 1 | 2019323, 3019527 | 93312 |

At every row the golden matrix is split with $h_p=(p-1)/2$, $C^{h_p/2}\equiv-I$, and $2(p-1)$ hidden two-dimensional sectors at $p^2$. Among the family rows, 6 is primitive only at 109.

**Growth.** Every family member is a Pierpont prime. The [growth script](verification/confluence_family_growth.py) lists every prime $2^a3^b+1$ with $a\ge2$, $b\ge1$ below $10^{150}$ and splits T2 into its conditions using Lemmas 3.2 and 3.3.

| Measured below $10^{150}$ | Count | Fraction | Naive expectation |
|---|---|---|---|
| Pierpont primes ($a\ge2$, $b\ge1$) | 1,168 | | |
| in classes $a+3b\equiv0,1,3\pmod4$ | 400, 371, 397 | | equal thirds |
| golden split | 397 | 0.340 of all | 1/3 |
| golden root not a square | 208 | 0.524 of split | 1/2 |
| golden root not a cube | 273 | 0.688 of split | 2/3 |
| **structural family** | **148** | **0.127 of all** | **1/9 = 0.111** |

The family count is 1.7 standard deviations above the naive $1/9$. Per 25-digit band the member counts are 24, 16, 20, 36, 24 and 28. The Pierpont primes number 560 below $10^{75}$ and 1,168 below $10^{150}$, the doubling expected from the standard heuristic that their count grows linearly in $\log N$. The square condition is not a congruence condition over all primes: for $p\equiv1\pmod4$ with the golden roots split, a golden root is a square if and only if $p$ splits completely in the splitting field of $x^4-x^2-1$, whose Galois group is dihedral of order 8, and complete splitting in a non-abelian field is not described by congruences. Whether that persists on the thin set of Pierpont primes is not known.

## 6. Two Uniqueness Theorems

**Theorem 6.1 (The base-6 relation).** T1, T2, T3 and T4 hold together only at $p=109$.

*Proof.* Suppose $p\equiv1\pmod4$ and $3\mid p-1$. By quadratic reciprocity $\left(\frac3p\right)=\left(\frac p3\right)=1$, so 3 is a square modulo $p$. For $6$ to be primitive it must be a non-square, so 2 is a non-square, which means $p\equiv5\pmod8$ and $a=2$. Then $p=4\cdot3^b+1$, $j=\max(2,b)$ and $c=6^j/(p-1)=2^{j-2}3^{j-b}$. For $b\ge2$, $c=2^{b-2}$, and $c\le3$ forces $b\le3$. For $b=1$, $c=3$. So $p\in\{13,37,109\}$, and the golden roots do not exist at 13 or 37, which are not $\pm1$ modulo 5. $\square$

At other members of the structural family the relation $6^j=2(p-1)$ holds as it does at 109, for example at 3889, 139969, 839809 and 5038849, and so $6^j\equiv-2\pmod p$ there, but 6 is not primitive. The relation is shared; the primitivity of 6 is unique to 109. The search confirms the first step: the only Pierpont primes below $10^{60}$ with 6 primitive are 13, 109 and 2917, all with $a=2$, and 2917 has $c=16$.

**Theorem 6.2 (The tame kernel).** $\lvert K_2(\mathcal O_{\mathbb Q(\sqrt p)})\rvert=p-1$ holds for three primes only, $5$, $109$ and $197$. Among them only $109$ is golden split, with two distinct golden roots in $\mathbb F_p$.

*Proof.* Let $K=\mathbb Q(\sqrt p)$ with discriminant $D$ and quadratic character $\chi$. The Birch–Tate formula, a theorem for real abelian fields, gives $\lvert K_2(\mathcal O_K)\rvert=w_2(K)\,\zeta_K(-1)=(w_2/24)\,B_{2,\chi}$, with $B_{2,\chi}=D^{-1}\sum_{a=1}^{D}\chi(a)a^2$, $w_2=24$ for $p\notin\{2,5\}$, $w_2(\mathbb Q(\sqrt5))=120$ and $w_2(\mathbb Q(\sqrt2))=48$. The functional equation gives $B_{2,\chi}=D^{3/2}L(2,\chi)/\pi^2$, and the Euler product gives $L(2,\chi)\ge\prod_q(1+q^{-2})^{-1}=\zeta(4)/\zeta(2)=\pi^2/15$. So $\lvert K_2\rvert\ge D^{3/2}/15$. For $p\equiv1\pmod4$, $D=p$ and $p^{3/2}/15>p-1$ once $p\ge225$, and the exact values below 225 leave 5, 109 and 197. For $p=2$ and $p\equiv3\pmod4$, $D\in\{8,4p\}$ and $D^{3/2}/15>p-1$ for every $p$. Of 5, 109 and 197, only $109\equiv-1\pmod5$; $5$ ramifies and $197\equiv2\pmod5$. $\square$

| $p$ | 2 | 3 | 5 | 7 | 13 | 29 | 41 | 61 | 101 | **109** | 113 | 149 | **197** | 241 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\lvert K_2\rvert$ | 4 | 4 | 4 | 16 | 4 | 12 | 32 | 44 | 76 | **108** | 144 | 140 | **196** | 568 |
| $p-1$ | 1 | 2 | 4 | 6 | 12 | 28 | 40 | 60 | 100 | **108** | 112 | 148 | **196** | 240 |

The script checks the bound numerically: $B_{2,\chi}=D^{3/2}L(2,\chi)/\pi^2$ matches to four decimals at eight primes, and the smallest observed $B_{2,\chi}/D^{3/2}$ is 0.0674 for $p\equiv1\pmod4$ and 0.0841 otherwise, both above $1/15\approx0.0667$.

**What the two theorems mean.** T4 amounts to $109=6^3/2+1$ with 6 primitive. T5 says the unit group of $\mathbb F_{109}$ and the tame kernel of $\mathbb Q(\sqrt{109})$, groups of different shape, have the same size, which can only happen at small primes because the kernel grows like $p^{3/2}$. Both traits entered the criterion because they were noticed at 109, and any trait taken from a single example tends to make that example unique. The content of this section is the two proofs and the fact that 109 is the smallest member of the structural family, not uniqueness as such.

## 7. Facts About 109 That Are Not Traits

Several observations made at 109 turn out to hold at every prime or to follow from the traits, so they do not distinguish it.

- *The cyclotomic orbit.* The 36 roots of $\Phi_{108}$ modulo 109 are the 36 primitive roots of $\mathbb F_{109}$. With conductor $p-1$ in place of 108 this holds at every prime, since the roots of $\Phi_{p-1}$ in $\mathbb F_p$ are by definition the elements of order $p-1$; the search checks it at all 77 primes below 400. With the conductor fixed at 108 it holds only when $q-1=108$.
- *One cyclic orbit for the golden root and the radix.* $11\equiv6^{83}\pmod{109}$ places a golden root in the cyclic orbit of 6. This holds at every prime where 6 is primitive, so it is covered by T4.
- *Generation.* The two golden reductions of the binary icosahedral group generate $\mathrm{SL}_2(\mathbb Z/109^e)$ for every $e$ ([proof note, Theorem 5.9](../research/papers/mathematics-of-hidden-information/golden-clock-fidelity-and-sl2-generation.md#5-the-two-golden-branches-generate-mathrmsl_2mathbb-z109e)). By Serre's lifting lemma this reduces to generation modulo $p$, which the proof note checks also at $p=29,41,61,89,101$ ([§5.5](../research/papers/mathematics-of-hidden-information/golden-clock-fidelity-and-sl2-generation.md#55-other-primes)). Only the explicit unipotent witness of trace 2 is particular to 109.
- *Blind censuses.* A rarity-weighted census of 79 frozen arithmetic properties ranked 109 fifteenth of 664,576 primes, behind 37 and 73 under every score ([why 109 keeps turning up](../obsidian/timestamps/2026/11/26/040402-why-109-keeps-turning-up.md)), and a panel of 17 physical-style tests singled it out in none ([depth five and beyond](../obsidian/timestamps/2026/11/27/213205-depth-five-and-beyond-in-the-digit-tower-what-changes-what-symmetry-breaks-and-whether-109-is-singled-out.md)). 109 wins only on scores built from the arithmetic the criterion already names, which is what a confluence of chosen traits predicts and what a distinguished prime would not.

## 8. Alignment With the Cyclotomic Companion's Census

The cyclotomic material in this repository ([EXTENSION_SUMMARY §3](cyclotomic/EXTENSION_SUMMARY.md#3-confluence-prime-enumeration), [exp12 script](cyclotomic/exp12_confluence_prime_search.py)) runs a census of the same three traits with $b\ge0$, finds seven members below $10^7$ and fourteen Pierpont members below $10^{15}$, and reports 109 as the least. By Lemma 3.2 the choice $b\ge0$ adds nothing, and [confluence_clock_data.py](verification/confluence_clock_data.py) confirms that our family has the same fourteen members below $10^{15}$.

Its fourth trait is different from T4: $(p-1)\mid B^3$ and $B^3\equiv-2\pmod p$ for an integer $1\le B\le20$, with the only hit $(109,6)$. The bound $B\le20$ caps $p$ at 8001 and is what makes the hit unique. Without it the condition is weak. By the Chinese remainder theorem a suitable $B$ exists if and only if $-2$ is a cube modulo $p$, which holds at 103 of the 148 family members below $10^{150}$. The exact relation $B^3=2(p-1)$, the natural unbounded analogue of $6^3=2\cdot108$, holds at 22 of them, among them $5038849=216^3/2+1$ and $57395629=486^3/2+1$. T4 replaces the size bound by a structural condition, that 6 itself is primitive, and Theorem 6.1 then proves uniqueness for every prime. We recommend that the companion's census cite Theorem 6.1 instead of the bounded search, or state that the bound on $B$ is what makes 109 unique.

## 9. Literature

- *Lemma 3.1 is Shanks's.* A Fibonacci primitive root is a primitive root $g$ with $g^2\equiv g+1$. Shanks (1972, §2) shows that for $p\equiv1\pmod4$ the two golden roots are both primitive or neither is, and his Table 1 lists $109$ with roots $11$ and $99$. The primes with a Fibonacci primitive root are OEIS A003147, and 109 is among them. Their density is conjectured by Shanks to be $27A/38\approx0.2657$ of all primes, with $A$ Artin's constant, and this was proved under the generalized Riemann hypothesis by Lenstra (1977) and by Sander (1990); see Moree's survey of Artin's conjecture, §24.
- *Pierpont primes.* Primes of the form $2^a3^b+1$ are OEIS A005109. That there are infinitely many is conjectured and open; see Gleason (1988). So the infinitude of the structural family cannot be settled with current methods.
- *The tame kernel.* The Birch–Tate formula for real abelian fields follows from the main conjecture of Iwasawa theory (Mazur and Wiles 1984; Wiles 1990) for the odd part, and from Kolster's appendix to Rognes and Weibel (2000) for the 2-part. Lim and Qin (2025, Table 1) tabulate $\lvert K_2(\mathcal O_K)\rvert$ for real quadratic fields of discriminant at most 501, and their table gives $108=2^2\cdot3^3$ at $D=109$; a scan of it finds $\lvert K_2\rvert=D-1$ among primes $D\equiv1\pmod4$ only at 5, 109 and 197, as in Theorem 6.2. We did not find the statement that these are the only primes with $\lvert K_2\rvert=p-1$.
- *Wall–Sun–Sun primes.* The threshold $k_p$ exceeds 1 if and only if $p$ is a Wall–Sun–Sun prime (Wall 1960; Sun and Sun 1992), and none is known.
- *The name and the family.* OEIS has no entry for "confluence prime" and no sequence beginning 109, 3889, 10369, and a web search found the word "confluence" only in the sense of rewriting systems. So the family appears not to be listed and the name does not clash. The literature check also computed the family independently below $10^{18}$ and found 17 members beginning with the eight listed in Section 5.

References: D. Shanks, "Fibonacci primitive roots", *Fibonacci Quart.* 10 (1972) 163–168, 181; D. Shanks, L. Taylor, "An observation of Fibonacci primitive roots", *Fibonacci Quart.* 11 (1973) 159–160; H. W. Lenstra Jr., "On Artin's conjecture and Euclid's algorithm in global fields", *Invent. Math.* 42 (1977) 201–224; P. Moree, "Artin's primitive root conjecture — a survey", arXiv:math/0412262; A. M. Gleason, "Angle trisection, the heptagon, and the triskaidecagon", *Amer. Math. Monthly* 95 (1988) 185–194; B. Mazur, A. Wiles, "Class fields of abelian extensions of $\mathbb Q$", *Invent. Math.* 76 (1984) 179–330; A. Wiles, "The Iwasawa conjecture for totally real fields", *Ann. of Math.* 131 (1990) 493–540; J. Rognes, C. Weibel, "Two-primary algebraic $K$-theory of rings of integers in number fields", with an appendix by M. Kolster, *J. Amer. Math. Soc.* 13 (2000) 1–54; M. F. Lim, C. Qin, "On even $K$-groups of rings of integers of real abelian fields", arXiv:2509.13796; D. D. Wall, "Fibonacci series modulo $m$", *Amer. Math. Monthly* 67 (1960) 525–532; Z.-H. Sun, Z.-W. Sun, "Fibonacci numbers and Fermat's last theorem", *Acta Arith.* 60 (1992) 371–388; OEIS A003147 and A005109.

## 10. Verification

| Script | What it checks | Runtime |
|---|---|---|
| [confluence_prime_search.py](verification/confluence_prime_search.py) | Section 5 counts below $10^6$ and the Pierpont list below $10^{60}$; the tame kernel by Birch–Tate and the bound of Theorem 6.2; the case analysis of Theorem 6.1; the orbit facts of Section 7 | 58.6 s |
| [confluence_family_growth.py](verification/confluence_family_growth.py) | the growth table below $10^{150}$ and Lucas certificates for all 148 members | 19.9 s |
| [confluence_clock_data.py](verification/confluence_clock_data.py) | the golden-matrix table of Section 5, the alignment of Section 8, and the golden trace data quoted in the main paper | 0.4 s (55 checks) |

Each script uses exact integer arithmetic with `sympy`, writes a JSON file to `verification/results/`, and is run from `verification/`. The runtimes are from one sequential run on 2026-11-30 on an Apple M3 Pro laptop with Python 3.10.14 and sympy 1.14.0, and every check passed. `confluence_clock_data.py` reads the JSON file written by `confluence_family_growth.py`, so it runs last.

## 11. What This Note Does Not Establish

- **That the structural family is infinite.** It lies inside the Pierpont primes, whose infinitude is open, so a proof would settle that question. The measured statement is that the family is a steady fraction, about one in eight, of the Pierpont primes up to $10^{150}$.
- **That these are the right traits.** The criterion is a choice. Dropping T3 makes 41 the smallest prime with T1 and T2. The search answers which primes meet these traits, not which traits matter.
- **Anything about the Birch–Tate formula itself.** Theorem 6.2 depends on it and cites it.
- **That 109 is needed for any theorem in the main paper.** It is not.
