# Proof map and review boundary

The current [English article](tex/paper-en.tex) and [Chinese article](tex/paper-zh.tex) have the same numbering. The links below lead to the English text. The corresponding chapters have the same filenames in [the Chinese source](tex/zh/). This is one revision of the moment paper. The mathematical arguments can be read without obtaining the research notes listed below.

## Field theorem

[Theorem 1.4](tex/en/field.tex) uses the normalized product trace at zero field. The thermodynamic limit precedes all large spatial windows and time rescalings. The normalization is $N^{-1/2}$ for a sum of Pauli matrices $\sigma_j^a=2S_j^a$ with cell averages of the tests. The statements are for each fixed finite number of factors. Times need not be distinct or sorted. The left product is the ordered quantum product, including adjoints if desired.

| Step | Input and test of the argument | Source of the derivation |
| --- | --- | --- |
| [§15](tex/en/joint.tex) | (3.21), (3.26) and Lemma 9.1. Apply one common automorphism to clear negative powers. Use a single list of numbered slots for every permutation in (15.3). Separate lists with fresh random samples for each observable would not give the mixed moments. | `flow.md` (4)–(5), `rapidity-process.md` (5)–(8), `projective.md` (4)–(5), `wiener.md` (1)–(3) |
| [§16](tex/en/noise.tex) | (9.3), (9.7) and (15.8). The norm correspondence uses one component at a time. The step covariance is $4\xi^2 I_3/3$. The left kernel uses the inverse adjoint and the right kernel the inverse. Independence at the input to each matrix is essential for (16.8). | `cayley.md` (3)–(5), `rapidity-process.md` (9)–(11), `loop.md` on normalized products, `wiener.md` (4)–(13) |
| [§17](tex/en/flow.tex) | (3.18), (12.10) and (13.3). The sign in (17.1) is fixed by taking the real part of (11.1). Integer powers preserve multiplication. For intervals the time word and the word for the left endpoint preserve all trace norms. Only the repeated spatial increment in (17.6) enters the moment estimate. | `flow.md` (1)–(10), with the direct time comparison detailed below |
| [End of §17](tex/en/flow.tex) | Apply tracial Hölder to one difference in $L^2$ and the other $m-1$ factors in $L^{2(m-1)}$. For $m=1$ use $L^2$. Use (14.7) for (17.9), separately from the existence of the group. The exponential series keeps the given order. | `flow.md` (2)–(3), (9)–(10), `variance.md` (1)–(2) |

The following proof choices differ from the route in the notes.

* **Probability space.** Signed word translates are included at the outset by their consistent compactly supported laws. The auxiliary coordinates are classical limits of ordered products. They are distinct from the spectral phases used for the linear norm comparison. The one-sided deletion has a proper image. Theorem 16.4 must still show that both forward and inverse words can be recovered from the same two-sided spatial noise. This precludes adding a hidden probability space to obtain invertibility.
* **Recovery on the given sample.** In (16.9) the terms indexed by distinct subsets of steps are orthogonal by centering. The upper limit of the squared error for $b$ blocks is $O_{s,w}(1/b)$. Each fixed block product converges in $L^2$ to a function of the increments. The negative half moment of a one-step squared length multiplier is $1/\cosh(\ell/4)$. Its product gives the contraction in (16.8). There is no interchange of a marginal weak limit with a conditional reconstruction.
* **Time by a word.** On a bounded rescaled momentum interval a principal angle applied to $Q$ has norm at most $C_j\xi^2|p|$. Rounding an exponent of size $O_t(\xi^{-3})$ and replacing the sine by its argument costs at most $C_t\xi^{1/2}|p|$. Together with (12.10) this gives (17.3). The global norm estimate (17.2) integrates the squared bound against (9.4). A third, distinct label in (15.9) avoids uniform inversion at coincident microscopic parameters. The resulting automorphisms give the main theorem before any rapidity differentiation.
* **Order of limits.** For an error tolerance fix the time radius $\xi$, then the spatial radius $\eta$, hence every list and power. Take $N\to\infty$ at these choices. Only afterwards remove the approximations. The high moment bound for the interval word is uniform in the tolerances after taking the upper limit in $N$. No growing-list spherical limit is invoked.
* **Gaussianity.** The initial noise generates the entire probability algebra. Joint Gaussianity of the full fields would make a later linear observable equal to its projection onto the initial linear span. The strictly positive $D_*$ makes that projection lose norm in a small band by (1.13). The argument concerns full fields, without claiming that every pair of scalar tests detects the dependence.

## Density argument

These steps are additional to the proof of Theorem 1.4.

| Step | Input and test of the argument | Source of the derivation |
| --- | --- | --- |
| [§18](tex/en/rapidity.tex) | The two-slot Gram kernel and (11.3) give the microscopic derivative with sign $-2$. Use (14.8) for local integrability, then a sine cutoff and the shifted (17.2) to prove (18.6) in $L^1$. In (18.4) the upper limit in $N$ comes before the vanishing rapidity step. Equation (18.7) at $u=0$ recovers the symmetric formula for the same flow. | `path.md` (3)–(5), `flow.md` (1), `boost.md` (6) |
| [§19](tex/en/shear.tex) | The fractional linear relabeling in (19.3) acts by a common extra rotation in (19.2). The conjugacy in (19.4) holds on rotation invariants. The triangular change of independent directions gives preservation of the cut law. The finite-list covariance (19.7) and finite differences give the derivative bounds without differentiating a stochastic integral. | `projective.md` on conformal covariance, `boost.md` (1)–(8) including the repeated-label clarification |
| [§20](tex/en/density.tex) | In (20.6) a low-frequency matrix and its dual convert the vector pairing to invariant ones. Choose enough columns for the inverse moments before taking derivatives. The error uses (17.9) and single-time bounds. A symmetric envelope and (14.2) give (20.11), then absolute integrability follows from the fractional difference estimate. | `decay.md` (1)–(11) |
| [§21](tex/en/profile.tex) | The former §15. The only possible scale is $a=\sqrt{D_*}$, and (21.3) is undecided. At general scale $a$ the spatial density is $a f_*(a x)$. The second equality of (21.4) requires the profile identity. | Problem 98, `limit.md` (8), `variance.md` (6) |

The density of the limiting frequency law implies $|\mathcal{F}(p)|<1$ for every $p\ne0$. Equation (20.14) makes the resulting linear prediction error explicit. Its short-time coefficient for an $H^1$ test is $D_*\|f'\|_2^2$. This consequence uses the frequency density. The argument for two complete fields in §17 needs only the behavior near zero.

The spatial density is real, even, continuous and absolutely integrable, of mass one and positive at zero. The estimate on its weighted absolute integral is for orders less than $1/4$. It supplies neither global nonnegativity nor an interchange of the spatial moment limits. The moment constants were derived independently.

## Earlier part of the paper

The source for §§1–14 is the earlier anonymous article at `6d28d621db3b7c6708d60e748a9a72483a2c0af1`. Its chain-specific estimates remain in the paper. The former local optimization variable in §7 now has the subscript “opt” to reserve $D_*$ for the variance coefficient.

| Article | Claim and limiting operation | Earlier derivation |
| --- | --- | --- |
| [§1](tex/en/introduction.tex), [§2](tex/en/space.tex) | Periodic full trace first. Exponential tails at fixed time, a fiber at each momentum and the two variances (2.9). The absolute value in $M_1$ applies only to position. | `light-cone.md` (6), `scaling.md` (4) |
| [§3](tex/en/carrier.tex) | Absorption, inverse, generator domain and one-sided covariance in (3.11), (3.16)–(3.19). Fix every spin, rapidity and list length before removing endpoints in (3.21)–(3.31). | `one-sided-test.md` (2)–(4), (15)–(16), `rapidity-process.md` (8), `column.md` (1) |
| [§4](tex/en/tensor.tex) | Lemma 4.1 uses (4.4), the scalar block in (4.12), orthogonal support counting (4.18)–(4.21) and (4.24). The iteration requires fixed degree only. | `low-rank.md` (1)–(11), `rate.md` (5) |
| [§5](tex/en/cut.tex) | In (5.8)–(5.13) a prefix shifts the same reversed source with the same phase. The length of the first average in each suffix can vary. | `split-current.md` (2)–(6), (22)–(23), (25)–(29) |
| [§6](tex/en/transport.tex) | For Theorems 1.1–1.2 fix the layer count and degree before the spatial scale. The window in (6.12) holds at every sufficiently large real time. | `scaling.md` (5)–(11) |
| [§7](tex/en/frequency.tex) | Theorem 7.1 uses (7.3). The tail bound in (7.5) is restricted to $0<w\le1$. | `cayley.md` (1), `scaling.md` (12)–(13) |
| [§8](tex/en/translation.tex), [§9](tex/en/packet.tex) | Translation and absorption in (8.3)–(8.5). Restore the physical momentum weight in (9.6)–(9.9) by finite spherical integrals before decreasing the auxiliary radius. | `comoving.md` (1)–(7), `rapidity-process.md` (3), (5)–(12) |
| [§10](tex/en/column.tex), [§11](tex/en/bridge.tex) | Retain ordered words up to the last trace. Lemma 10.1 and (11.3)–(11.12) use a common expansion unit, a fundamental derivative, polynomial cancellation and six probe layers. | `column.md` (1)–(7), `bridge.md` (1), (3)–(9) |
| [§12](tex/en/uniform.tex) | First nonscalar slot for growing lists. The separate angular energy bounds in Lemmas 12.4–12.5 may depend on a fixed list with separated limits or exactly identical repeated labels. | `first-slot.md` (1)–(6), `finite-list.md` (1)–(5), `variance.md` (4)–(5) |
| [§13](tex/en/limit.tex) | For $b=\lceil\xi\sqrt N\rceil$ take $N\to\infty$ before $\xi\downarrow0$ in (13.4). The continuous quotient (13.1) gives the extension at zero. A nonzero-rapidity probe gives positivity in (13.6), and the integral in (13.12) has a bounded integrand near zero and an integrable tail. | `limit.md` (3)–(4), (9), `variance.md` (1)–(2) |
| [§14](tex/en/spectrum.tex) | Theorem 14.1 gives spectral constants and the moment threshold. Equations (14.7)–(14.8) give the global bounds used by §§17–18. The low-frequency mass asymptotic does not require a density of the microscopic current spectrum. | `variance.md` (3), (5a)–(5b), `scaling.md` (4) |

## Provenance

The filenames above identify unpublished research notes, not files required by this copy. The sources for §§1–14 use the moment snapshot, and those for §§15–18 use the flow snapshot unless another revision is specified.

| Record | Fixed identifier | Use |
| --- | --- | --- |
| Theoretical Physics Research Atlas, Problem 98 | `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5` | Statement of 23 October 2026. SHA-256 of the local question is `fde951b00335e811a01270925465392119bc8ef0c546d1c3165a3c4a741d0173`. |
| Earlier XXX research manuscript | `ab41c25f91c1c3522ef7be2568fd4ddf98aee507` | Earlier assessment through `ffb75ec87e9565b0686ca72854157f53cb4a99f7`. The earlier moment bounds and the single-carrier noise transform are antecedents. Neither the old time-window estimate nor an assumed continuum dynamics enters here. |
| Exponents | `a5b919c543fc5fee5c9519ab4034b0121c69d95a` | Direct microscopic proof behind §§1–7. |
| Frequency range | `b51635161a9f3b210ed880687c882b7c7ca0f72e` | Restricted frequency range for (7.5) and the spherical Gram factor. |
| Translation and localization | `bcec106ae8094b506bb846a2c8b2014f176b0f52` | Fixed-degree estimates with both the spin and number of translation steps allowed to grow. |
| Fixed spatial scale | `b53c4a7895888185c7a47e7baaedfa5ced888127` | Bounded momentum intervals, the first moment and Schwartz tests. |
| Extension through zero | `7937b08e3e4598ee7f4ae3d8a69b2b71ad5ffc94` | First-slot and fixed-list estimates. Equation (9.9) factors the specific physical weight on a singular measure. |
| Moment snapshot | `de4ca5e2e56da87a172eaddd30cff91f703cf707` | Zero-momentum positivity, the spectral tails and their constants in §§13–14. |
| Field and flow snapshot | `1e66be3336f61f78646088ab919780218dd9f534` | `wiener.md` and `flow.md`, including the regularity and exponential moment addendum. |
| Invariant shear and decay | `0e990cd0074dfa5f24c992179ac79cedeba5330b` | `boost.md` and `decay.md`. |
| Clarification of repeated labels | `a43817e191b4717cdaf99aeb18dd55d772f7a1ea` | In §19 the action is extended to repeated directions by continuity and iteration. |

A check of subsequent versions through `c9fb1ca6` found no further change to the adopted flow or density notes. Later work on a two-channel operator, a sharper weighted frequency integral, real-axis transport and marked observables is outside the argument of this revision. In particular no $C^{1,\beta}$ estimate or formula for the full profile from those separate notes is assumed here.

## Review record

* **Earlier reading.** The earlier review with SHA-256 `04c5216fedf2adf81e9eae18e31eb602f4f3c3cf3f93b209a0799bbd244f562b` covered the logarithmic bounds at `a5b919c` and the fixed-scale argument at `b53c4a7`. The prior manuscript separately checked the later zero-momentum and spectral calculations.
* **Field reading.** The independent section “Physical Time Flow” of the review dated 12 December 2026 covers `1e66be33` and direct inputs including the estimates at zero. SHA-256 of that section from its heading to the end of the consulted copy is `02d1f743fb78b9324b991a1cdc93b561e81f59457c5fef82acb3aa1ff2eefe97`. The full consulted copy had SHA-256 `da156804641ec0120d1f3df35287135733b59c19803b394d631ddc1a7b519bb0`. Its finite algebra checks concern matrix order and normalization. It did not review the later density proof or the rewritten proofs in this edition.
* **This revision.** The review traced the dependencies through (12.10), (13.1), (13.6), (14.7) and (14.8). Separate readings of the new sections checked the word comparison, measure algebra, inverse recovery, rapidity cutoff, common rotation, inverse moments and Fourier bounds. These are paper-and-pencil checks, not external certification. No new numerical computation or Lean build was used.
* **Finite example.** The retained [exact calculation](example.py) checks a finite swap, the three vector components and the trace pairing for (5.8). Its recorded squared norms are $16/243$ for the reversed source before cancellation and $0,1/8$ for the two front sources. It was not rerun in this revision and cannot test asymptotic or uniform estimates.
* **Formal statement.** Snapshot `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b` specifies a ring of length `n + 3`, each bond as half the swap minus one quarter of the identity and the full trace in (1.1)–(1.2). The prescribed density now appears at (21.1). The recorded status was `Drafted`. The two passes of 26 November 2026 concern the statement alone. The challenge declaration ended with `sorry`. No Lean proof, replay or Comparator acceptance of the article is claimed.

## Literature specific to the field statement

The [earlier literature comparison](PRIOR.md) is retained at the earlier manuscript version. Its §15 is now §21. The following context was added for the field theorem. The cited results are not hypotheses in the proof.

* [Goderis, Verbeure and Vets](https://doi.org/10.1007/BF02096872) study the dynamics of normal fluctuations for short-range interactions and spatial clustering. [Matsui, version 1](https://arxiv.org/abs/math-ph/0202011v1) treats mixing spin chains and constructs the fluctuation dynamics for one-dimensional finite-range Gibbs states.
* [Kuperberg, version 1](https://arxiv.org/abs/math-ph/0202035v1) treats tracial independent copies and polynomials of normalized sums. A fixed Pauli component in the unevolved product trace has a direct independent-sign estimate here.
* In (1.12), distinct rescaled times have microscopic separations of order $N^{3/2}$. Neither the single-time central limit argument nor a measurement of net magnetization transfer identifies the ordered mixed moments at these separations. The [two-mode model](https://arxiv.org/abs/2212.03696v5) and [magnetization-transfer experiment](https://arxiv.org/abs/2306.09333v2) provide physical context for distinguishing the full field, a two-point profile and a single transfer statistic.

The reference comparison is limited to the stated sources. It establishes no priority claim.
