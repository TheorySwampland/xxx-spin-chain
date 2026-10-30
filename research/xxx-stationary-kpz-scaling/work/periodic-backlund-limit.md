# The periodic Bäcklund eigenline converges to the stationary future line

Date: 2026-10-30. Status: quantitative iid matrix-product theorem and local-map convergence, not independently reviewed. No numerical computation was performed.

For each fixed nonzero real rapidity displacement, the smaller-modulus eigenline of the periodic monodromy converges exponentially in mean squared chordal distance to the stationary future stable line on an iid lift of the ring. No estimate on the monodromy trace, eigenvalue separation, or independence of its selected eigenline is needed.

The estimate gives common bounded local approximants for the periodic and infinite Bäcklund maps. This establishes the outstanding static premise in [the commuting-transformation selection argument](commuting-chain-selection.md). The limiting map has exactly the carrier direction, shift convention, and centered clock of the selected infinite rapidity flow.

## Matrix normalization and one-step moment

Fix $\xi>0$ and $h\in\mathbb R\setminus\{0\}$. Set

\[
z=h+i\xi,
\qquad L_j=zI+i\xi n_j\cdot\sigma,
\qquad n_j\overset{\rm iid}\sim\omega_{S^2}.
\tag{1}
\]

The two eigenvalues of $L_j$ are $h+2i\xi$ and $h$. Put

\[
A_j=\frac{L_j}{|\det L_j|^{1/2}},
\qquad
\chi_h=\log\frac{|h+2i\xi|}{|h|}>0,
\qquad
\rho_h=\frac{\chi_h}{\sinh\chi_h}<1.
\tag{2}
\]

Then $|\det A_j|=1$, and its singular values are $e^{\chi_h/2}$ and $e^{-\chi_h/2}$. Its eigendirections are isotropic. The same assertions hold for $A_j^{-1}$ with the two singular directions exchanged.

For any unit spinor $v$ independent of the current matrix,

\[
\|A_j^{-1}v\|^2
\overset{\rm law}=
e^{\chi_h}U+e^{-\chi_h}(1-U),
\qquad U\sim\operatorname{Uniform}[0,1].
\]

Consequently

\[
\boxed{
\mathbb E\|A_j^{-1}v\|^{-2}
=\int_0^1\frac{du}{e^{\chi_h}u+e^{-\chi_h}(1-u)}
=\rho_h.
}
\tag{3}
\]

The conditional moment is independent of the direction of $v$. If

\[
P_L=A_{L-1}\cdots A_0
\]

and $s_L$ is any random unit spinor measurable from the iid tail after site $L-1$, successive conditioning from the rightmost inverse factor gives

\[
\boxed{\mathbb E\|P_L^{-1}s_L\|^{-2}=\rho_h^L.}
\tag{4}
\]

The phase of the chosen unit representative is immaterial. This is a negative norm moment, not a second moment of a rapidity tangent.

## Stationary future line

Let $\mathscr S_j$ be the stationary future stable projective line at cut $j$. The inverse-product construction in [the sequential reconstruction](sequential-carrier-reconstruction.md) gives

\[
\mathscr S_j=A_j^{-1}\mathscr S_{j+1},
\qquad
\mathscr S_j\in\sigma(n_j,n_{j+1},\ldots).
\tag{5}
\]

In particular,

\[
\mathscr S_0=P_L^{-1}\mathscr S_L,
\]

and $\mathscr S_L$ is independent of the first $L$ matrices. The direction is unique by the isotropic inverse-product contraction. Its Bloch vector is $-M_j$, with

\[
\boxed{M_j=N_{\xi,h}(T^jW),\qquad T=\mathcal T_{\xi,0},}
\tag{6}
\]

when the iid sequence is realized as $n_j=N_{\xi,0}(T^jW)$ at a cut. Indeed, equations (4) and (7) of the reconstruction note use exactly $L_j=zI+i\xi n_j\cdot\sigma$ and the same inverse ordering. The scalar normalization in (2) changes no line.

For a fixed terminal line $\ell_*$, let

\[
\mathscr S_j^{(R)}
=A_j^{-1}\cdots A_{j+R-1}^{-1}\ell_*.
\tag{7}
\]

The earlier contraction estimate, with exponent one and bounded chordal distance, gives

\[
\boxed{
\mathbb E|M_j^{(R)}-M_j|^2\leq4\rho_h^R,
}
\tag{8}
\]

where $-M_j^{(R)}$ is the Bloch vector of (7). These are bounded continuous functions of the first $R$ spins for every fixed $h\ne0$.

## A deterministic projective estimate for the periodic line

For unit spinors, use chordal distance

\[
d_{\rm ch}([v],[w])
=\sqrt{1-|v^\dagger w|^2}=|\det[v,w]|.
\]

If $|\det A|=1$, its exact transformation rule is

\[
d_{\rm ch}(A[v],A[w])
=\frac{d_{\rm ch}([v],[w])}{\|Av\|\|Aw\|}.
\tag{9}
\]

Let $\mathscr E_L$ be the smaller-modulus eigenline of $P_L$, and let $e_L$ be a unit representative. Write its eigenvalue as $\lambda_s$. Since $|\det P_L|=1$,

\[
|\lambda_s|\leq1,
\qquad
\|P_L^{-1}e_L\|=|\lambda_s|^{-1}\geq1.
\]

The finite-ring branch theorem makes the smaller-modulus choice unambiguous almost surely. The inequality below would also hold for any eigenline with eigenvalue modulus at most one on an exceptional tie.

Apply (9) to $P_L^{-1}$, using its fixed line $\mathscr E_L$ and the future terminal line $\mathscr S_L$:

\[
\begin{aligned}
d_{\rm ch}(\mathscr E_L,\mathscr S_0)
&=\frac{d_{\rm ch}(\mathscr E_L,\mathscr S_L)}
{\|P_L^{-1}e_L\|\|P_L^{-1}s_L\|}\\
&\leq\|P_L^{-1}s_L\|^{-1}.
\end{aligned}
\tag{10}
\]

The selected eigenline may depend on the entire product. That dependence causes no difficulty: its numerator is bounded by one and its norm factor is bounded below by one, deterministically. Only $s_L$ is required to be independent of the first $L$ matrices, as already supplied by (5).

Combining (4) and (10) proves

\[
\boxed{
\mathbb E\,d_{\rm ch}(\mathscr E_L,\mathscr S_0)^2
\leq\rho_h^L,
\qquad
\mathbb E|M_0^{\rm per,L}-M_0|^2
\leq4\rho_h^L.
}
\tag{11}
\]

The factor four converts chordal to Bloch-vector distance. In particular the convergence holds in probability, and boundedness upgrades it to every finite $L^p$. No lower bound on the random eigenvalue gap is used.

## Common bounded local approximation

At any chosen ring cut, list the $L$ ring spins in their forward cyclic order and append an independent infinite tail. The listed block is iid, so (11) applies on that lift. For $R\leq L$, combine it with (8):

\[
\boxed{
\mathbb E_{\mu_L}|M_j^{\rm per,L}-M_j^{(R)}|^2
\leq8(\rho_h^L+\rho_h^R).
}
\tag{12}
\]

Both variables on the left depend only on the original ring block, so the auxiliary lift has disappeared from the estimate. This argument can be applied separately at each cut. A common infinite-tail coupling for all cuts is unnecessary.

The periodic map in [the branch theorem](periodic-backlund-branch.md) is

\[
(B_h^{(L)}n)_j
=n_j+M_{j+1}^{\rm per,L}-M_j^{\rm per,L}.
\tag{13}
\]

For an actual unit-spin local approximation, define

\[
(B_{h,R}^{\rm loc}n)_j
=n_j+M_{j+1}^{(R)}-M_j^{(R+1)}.
\tag{14}
\]

The two finite carriers in (14) use the same fixed terminal line at cut $j+R+1$. They obey the exact one-step projective transport. The local refactorization identity therefore makes the right side a unit vector. It is a bounded continuous function of $n_j,\ldots,n_{j+R}$.

The infinite cut map is, by the same reconstruction identity,

\[
\boxed{(B_h n)_j=n_j+M_{j+1}-M_j.}
\tag{15}
\]

Using (8) and (12) at the two cuts gives, for $L>R+1$,

\[
\mathbb E_{\mu_L}|(B_h^{(L)}n)_j-(B_{h,R}^{\rm loc}n)_j|^2
\leq32(\rho_h^L+\rho_h^R),
\]

\[
\mathbb E_\mu|(B_hn)_j-(B_{h,R}^{\rm loc}n)_j|^2
\leq16\rho_h^R.
\tag{16}
\]

If $f$ is a bounded Lipschitz cylinder on a finite set $I$ of spins, put $f_{h,R}=f\circ B_{h,R}^{\rm loc}$ on those coordinates. It has the same supremum bound as $f$, and (16) gives

\[
\|f\circ B_h^{(L)}-f_{h,R}\|_2^2
\leq32|I|\operatorname{Lip}(f)^2(\rho_h^L+\rho_h^R),
\]

\[
\|f\circ B_h-f_{h,R}\|_2^2
\leq16|I|\operatorname{Lip}(f)^2\rho_h^R.
\tag{17}
\]

For each fixed $R$, the finite set of involved coordinates has its ordinary local interpretation on all sufficiently large rings. Boundedness and interpolation give the corresponding $L^p$ errors for every finite $p$. Approximation of bounded local observables by bounded Lipschitz functions, using measure preservation of both exact maps, extends the common-approximant statement by a diagonal choice. Thus equation (11) of the selection note is established.

## Direction, shift, and clock

The line in (11) has Bloch vector $-M_j$. It is the future stable line, reconstructed by inverse matrices from the right. It is not the past attracting forward line, and it is not the larger-modulus eigenline used to invert the periodic map.

Equation (6) identifies (15) with the actual cut action of $\mathcal T_{\xi,h}$, without a sign reversal in $h$. At zero displacement, $M_j=n_j$ and the map becomes the one-site shift

\[
(Sn)_j=n_{j+1}.
\]

The centered map is $S^{-1}B_h=B_hS^{-1}$. Its tangent is

\[
\frac1\xi\left[
\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}}
-\frac{n_{j-1}\times n_j}{1+n_{j-1}\cdot n_j}
\right],
\tag{18}
\]

the selected logarithmic-chain generator. Its deterministic products with step count $\lfloor\tau/h\rfloor$ use the centered rapidity clock of [the closed-flow construction](regularized-rapidity-flow.md), with no extra factor or time reversal. The separate Angelopoulos–Killip–Visan clock conversion remains $s=-\tau/(2\xi)$.

Only fixed $h\ne0$ is used in (11)–(17). Uniform estimates in a simultaneous limit $h\to0$, $L\to\infty$ are not required: fixed transformations first pass through a subsequential ring path limit; the existing strong product limit is then taken on the infinite probability space.

## Consequence for finite-ring selection

The finite periodic branch preserves the iid spin law and commutes with the finite logarithmic Hamiltonian flow. The common bounded local approximants above therefore pass its simultaneous path-law invariance through every tight ring subsequence. The [commuting-transformation lemma](commuting-chain-selection.md) then identifies each limiting two-time conditional operator with the selected infinite group, and unit-spin norm saturation identifies its whole continuous path law.

Consequently the static premise left open in that lemma is closed. Combined with the compactness and collision estimates in [the critical ring-limit construction](critical-ring-limit.md), it gives convergence of the full finite-ring stationary path sequence to the selected deterministic critical flow. This selection result does not assert uniqueness among arbitrary infinite-chain ODE solutions without the commuting symmetry, and it supplies no KPZ-scale estimate by itself.
