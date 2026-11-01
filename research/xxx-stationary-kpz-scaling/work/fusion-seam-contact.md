# A two-fundamental fusion identity with the axial seam retained

Date: 2026-11-01. Status: exact finite-spin fusion block and all-field counting identity, not independently reviewed. No numerical computation was performed.

Two real-rapidity fundamental vertices coupled to a spin-$s$ factor have an exact two-channel fusion block. Its singlet–triplet leakage is positive at every finite real rapidity. Keeping an axial counting field through that block gives a closed character contribution and an explicit curvature contact. More strongly, a complete row with one spin-$s$ carrier and arbitrarily many fundamental sites has a closed twisted-channel representation. Its counting function is diagonal in auxiliary operator rank and is exactly the endpoint counting function of a finite magnetic birth–death chain. Its nonabelian source-spin probabilities obey a separate explicit positive nearest-neighbor recurrence, including all adjacent ranks.

A useful cancellation is visible at this finite level: the full counting function is unchanged by reversing either vertex rapidity, although its singlet–triplet contribution changes. The triplet-to-triplet sector cancels that change exactly. Thus a source-preserving fusion calculation must retain the adjacent-spin channel even when a scalar vertex phase admits a simpler fusion interpretation.

These are local and single-row identities for vertices occurring in the [mixed-flow network](mixed-flow-source-network.md). They do not evaluate its multiple-carrier contraction or establish cancellation of the frequency-filtered Hamiltonian and calibrated-charge sources.

## Two vertices and fusion convention

Let $S$ be a spin-$s$ factor, put $a=s+1/2\geq1$ and $c=s(s+1)=a^2-1/4$, and take two fundamental spins with Pauli vectors $\sigma_1,\sigma_2$. For real $\lambda_1,\lambda_2$, define

\[
D_i=a^2+\lambda_i^2,\qquad u_i=\frac12+i\lambda_i,
\qquad
U_i(\lambda_i)=\frac{u_i+\sigma_i\cdot S}{\sqrt{D_i}},
\]

\[
\boxed{V=U_2(\lambda_2)U_1(\lambda_1).}
\tag{1}
\]

Each gate is unitary, with the mixed-spin convention used throughout the carrier construction. All traces below are normalized over $\mathbb C^2\otimes\mathbb C^2\otimes V_s$, of dimension $4(2a)$.

Let $P_0,P_1$ project the fundamental pair onto its singlet and triplet, respectively. Set

\[
T=\frac{\sigma_1+\sigma_2}{2},\qquad
d=\sigma_1-\sigma_2,\qquad K=T\cdot S.
\tag{2}
\]

On the triplet, the total spin of $T+S$ is $F=s+1,s,s-1$, and $K$ has eigenvalues $s,-1,-s-1$. The last sector is absent when $s=1/2$. Write $P_F^{(1)}$ for these triplet-sector projectors.

The map

\[
\mathcal I=\frac{d\cdot S}{2\sqrt c}P_0
\tag{3}
\]

is an isometry from the singlet tensor $V_s$ onto the triplet $F=s$ sector. Indeed

\[
P_0d^\alpha d^\beta P_0=4\delta_{\alpha\beta}P_0,
\]

so $\mathcal I^*\mathcal I=P_0$. The map intertwines total SU(2), its range lies in the triplet, and both its domain and the triplet $F=s$ representation have dimension $2a$. Hence $\mathcal I\mathcal I^*=P_s^{(1)}$.

## Exact fusion block

Define

\[
\beta=\frac{u_1u_2-c}{\sqrt{D_1D_2}},\qquad
z=\frac{\sqrt c[-1+i(\lambda_2-\lambda_1)]}{\sqrt{D_1D_2}},
\]

\[
r_\pm=\frac{(\pm a+i\lambda_1)(\pm a+i\lambda_2)}{\sqrt{D_1D_2}}.
\tag{4}
\]

The complete blocks are

\[
\boxed{
\begin{aligned}
P_0VP_0&=\beta P_0,\\
P_1VP_0&=z\mathcal I,\\
P_0VP_1&=-\overline z\,\mathcal I^*,\\
P_1VP_1&=r_+P_{s+1}^{(1)}
+\overline\beta P_s^{(1)}+r_-P_{s-1}^{(1)}.
\end{aligned}
}
\tag{5}
\]

In the two copies of total spin $F=s$, using $\mathcal I$ to identify the triplet copy with the singlet copy, this is the explicit matrix

\[
\boxed{
V\big|_{F=s}=
\begin{pmatrix}
\beta&-\overline z\\
z&\overline\beta
\end{pmatrix},\qquad
|\beta|^2+|z|^2=1.
}
\tag{6}
\]

Here is a direct derivation. Expand

\[
\sqrt{D_1D_2}\,V
=u_1u_2+u_2\sigma_1\cdot S
+u_1\sigma_2\cdot S
+(\sigma_2\cdot S)(\sigma_1\cdot S).
\]

The singlet expectation of $\sigma_1^\alpha\sigma_2^\beta$ is $-\delta_{\alpha\beta}$, giving $\beta$. The antisymmetric part of the last product is $-\tfrac i2(\sigma_1\times\sigma_2)\cdot S$, and

\[
(\sigma_1\times\sigma_2)P_0=-i,dP_0.
\]

Thus its singlet-to-triplet block, together with the unequal linear coefficients, is

\[
\frac{-1+i(\lambda_2-\lambda_1)}{2\sqrt{D_1D_2}}
(d\cdot S)P_0=z\mathcal I.
\]

The reverse block has coefficient $[1+i(\lambda_2-\lambda_1)]/(2\sqrt{D_1D_2})$, yielding the sign in (5). On the triplet, the diagonal polynomial is

\[
\frac{2K^2+[2+i(\lambda_1+\lambda_2)]K+u_1u_2-c}
{\sqrt{D_1D_2}}.
\tag{7}
\]

Substituting the three eigenvalues of $K$ gives the last line of (5). This derives the full block including its orientation; no semiclassical approximation or discarded multiplicity is involved.

## Positive real-rapidity leakage

The probability of leaving the singlet, conditional on a normalized singlet input and product trace on the spin-$s$ factor, is exactly

\[
\boxed{
\ell_a(\lambda_1,\lambda_2)=|z|^2
=\frac{c[1+(\lambda_2-\lambda_1)^2]}{D_1D_2}.
}
\tag{8}
\]

In particular $\ell_a>0$ for every finite real pair. The common-zero-rapidity value is

\[
\ell_a(0,0)=a^{-2}-\frac1{4a^4}.
\tag{9}
\]

At fixed real rapidities it is of order $a^{-2}$. If instead $\lambda_i=ah_i$, the exact expression is

\[
\ell_a(ah_1,ah_2)
=\frac{(1-1/(4a^2))[a^{-2}+(h_2-h_1)^2]}
{(1+h_1^2)(1+h_2^2)}.
\tag{10}
\]

Thus a nonzero scaled rapidity separation can retain order-one leakage in the large-spin limit.

The leakage can saturate one at real rapidity: choosing $\lambda_1=-\lambda_2=\sqrt{a^2-1/2}$ makes $\beta=0$ and hence $\ell_a=1$. The two $F=s$ copies are then exchanged completely. Thus there is no uniform small-leakage statement over the full real rapidity family.

This distinguishes real unitary refactorization from algebraic fusion at imaginary spectral shifts. The two off-diagonal numerators in the derivation of (5) vanish at $\lambda_2-\lambda_1=-i$ and $+i$, respectively. At those complex values one obtains a triangular block suitable for the corresponding fusion subquotient; the real-unitary probability formula (8) is not a statement about those complex continuations. No real rapidity makes the physical two-channel block triangular.

## Axial counting field through the fusion block

Count both fundamental spins with

\[
Q=\sigma_1^z+\sigma_2^z=2T^z,\qquad
D(\eta)=e^{i\eta Q},
\qquad
\chi_a(\eta;\lambda_1,\lambda_2)
=\tau[V^*D(\eta)VD(\eta)^*],
\quad\eta\in\mathbb R.
\tag{11}
\]

This is the local counterpart of the complete two-seam counting source. The axial twist commutes with both $P_0$ and $P_1$, so the echo splits exactly into four sector terms

\[
\chi_a=\sum_{i,j\in\{0,1\}}\chi_{ij},\qquad
\chi_{ij}
=\tau[(P_jVP_i)^*D(\eta)(P_jVP_i)D(\eta)^*].
\tag{12}
\]

Each term is an unnormalized positive endpoint-counting characteristic function: resolving $Q$ inside its input and output sectors expresses its coefficients as squared matrix elements. Positivity here concerns endpoint weights; it does not authorize measuring or discarding fusion-sector coherences between successive network vertices.

The singlet term is $\chi_{00}=(1-\ell_a)/4$. SU(2) covariance gives

\[
\operatorname{Tr}_{V_s}(\mathcal I\mathcal I^*)
=\frac{2a}{3}I_{V_1}.
\]

Since $D$ equals one on the singlet and has spin-one character $1+2\cos(2\eta)$ on the triplet, the two off-diagonal terms are

\[
\boxed{
\chi_{01}=\chi_{10}
=\frac{\ell_a}{12}[1+2\cos(2\eta)],
\qquad
\chi_{01}+\chi_{10}
=\frac{\ell_a}{6}[1+2\cos(2\eta)].
}
\tag{13}
\]

Their total probability mass is $\ell_a/2$, accounting for the initial singlet weight $1/4$ and the equal reverse weight. Their contribution to the counting curvature is

\[
\boxed{
-\partial_\eta^2(\chi_{01}+\chi_{10})\big|_{\eta=0}
=\frac{4\ell_a}{3}.
}
\tag{14}
\]

This is an explicit nonnegative adjacent-sector source contact. It survives when the twist is kept as a finite field and differentiated only after the exact sector contraction.

## Complete all-field polynomial

The full source can also be evaluated without leaving any triplet term implicit. The possible transferred Pauli magnetizations are $0,\pm2,\pm4$, and spin reversal makes their probabilities symmetric. Write $p_2,p_4$ for the total probabilities of transfer magnitude two and four. Then

\[
\boxed{
\chi_a(\eta;\lambda_1,\lambda_2)
=1-p_2[1-\cos(2\eta)]-p_4[1-\cos(4\eta)],
}
\tag{15}
\]

with the exact coefficients

\[
\boxed{
p_2=\frac{2c[2a^2+3+5(\lambda_1^2+\lambda_2^2)]}{15D_1D_2},
\qquad
p_4=\frac{4c(a^2-1)}{15D_1D_2}.
}
\tag{16}
\]

To derive $p_4$, the matrix element of $V$ from triplet magnetization $-1$ to $+1$ is $(S^-)^2/\sqrt{D_1D_2}$, from the quadratic term in (7). The normalized spin trace is

\[
\operatorname{tr}_{s}[(S^+)^2(S^-)^2]
=\frac8{15}c\left(c-\frac34\right)
=\frac8{15}c(a^2-1).
\tag{17}
\]

This follows by expanding in $S^z$ and using $\operatorname{tr}_s(S^z)^2=c/3$ and $\operatorname{tr}_s(S^z)^4=c(3c-1)/15$. Each directional transfer has one quarter of this trace divided by $D_1D_2$; adding the two directions gives $p_4$ in (16).

For the curvature, a single gate has physical Pauli compression

\[
\operatorname{tr}_{s}[U_i^*\sigma_i^\alpha U_i]
=w_i\sigma_i^\alpha,
\qquad w_i=1-\frac{4c}{3D_i},
\]

and physical-to-auxiliary source $\operatorname{tr}_{1/2}(U_i^*\sigma_i^\alpha U_i)=2S^\alpha/D_i$. In the ordered product $V$, one cross correlation vanishes by causality and the other is $4c/(3D_1D_2)$. Therefore

\[
\tau(V^*QVQ)=w_1+w_2+\frac{4c}{3D_1D_2},
\]

\[
\boxed{
-\chi_a''(0)
=2\tau(Q^2)-2\tau(V^*QVQ)
=\frac{8c(D_1+D_2-1)}{3D_1D_2}.
}
\tag{18}
\]

Finally $-\chi_a''(0)=4p_2+16p_4$, which determines the remaining coefficient in (16). Equations (15)–(18) retain the full source and every fusion sector. At $a=1,\lambda_1=\lambda_2=0$, they give $p_2=1/2,p_4=0$, agreeing with the product of two swaps. In the large-$a$, fixed-rapidity limit, $p_2,p_4\to4/15$.

## Exact cancellation under rapidity reversal

The full coefficients (16) depend only on $\lambda_1^2,\lambda_2^2$, so

\[
\boxed{
\chi_a(\eta;\lambda_1,\lambda_2)
=\chi_a(\eta;\lambda_1,-\lambda_2).
}
\tag{19}
\]

The off-diagonal leakage does not share that invariance:

\[
\ell_a(\lambda_1,\lambda_2)-\ell_a(\lambda_1,-\lambda_2)
=-\frac{4c\lambda_1\lambda_2}{D_1D_2}.
\tag{20}
\]

Using (13), the singlet term, and (19), the retained triplet contribution must obey the closed identity

\[
\boxed{
\chi_{11}(\eta;\lambda_1,\lambda_2)
-\chi_{11}(\eta;\lambda_1,-\lambda_2)
=\frac{c\lambda_1\lambda_2}{3D_1D_2}
[-1+4\cos(2\eta)].
}
\tag{21}
\]

At the curvature level, the triplet-to-triplet difference is $16c\lambda_1\lambda_2/(3D_1D_2)$, while the difference of the adjacent-sector contacts (14) is its negative. The complete source cancels exactly. Omitting the adjacent-sector term would produce a spurious dependence on the relative rapidity sign even in this two-vertex example.

## Exact endpoint twist for a composite train

There is a general seam identity before specializing to one retained carrier. Let $V$ act on a fundamental site and an arbitrary finite auxiliary tensor product, and suppose it conserves their total axial spin. Put

\[
K^z=\sum_iS_i^z,\qquad
d_\eta=e^{i\eta\sigma^z},\qquad
g_\eta=e^{2i\eta K^z},\qquad
[V,d_\eta\otimes g_\eta]=0,
\]

\[
\mathcal E_V(X)=\operatorname{tr}_{1/2}[V^*(I\otimes X)V].
\]

For every auxiliary operator $X$, including arbitrary spectator coefficients, conservation implies

\[
V^*(d_\eta\otimes I)
=(d_\eta\otimes g_\eta)V^*(I\otimes g_\eta^*).
\]

Move the outer physical $d_\eta$ through its partial trace to cancel $d_\eta^*$. This gives the exact twisted-channel identity

\[
\boxed{
\operatorname{tr}_{1/2}
[V^*(d_\eta\otimes X)V(d_\eta^*\otimes I)]
=g_\eta\mathcal E_V(g_\eta^*X)
=L_{g_\eta}\mathcal E_VL_{g_\eta^*}(X).
}
\tag{21a}
\]

Thus a uniform counting field is removed from the bulk contraction by a similarity on operator space. For $L$ successive columns, possibly with different conserving vertices and channels, those similarities telescope:

\[
\boxed{
\chi_L(\eta)
=\operatorname{tr}_{\rm aux}
\left[g_\eta\mathcal E_{V_1}\cdots
\mathcal E_{V_L}(g_\eta^*)\right].
}
\tag{21b}
\]

In particular, for the exact $N$-carrier channel $\mathcal E_{a,N}$ of [the prefix reconstruction](prefix-channel-saturation.md), the complete interval echo of $\theta_a^N$ is

\[
\boxed{
\tau\!\left[\theta_a^N(D_L(\eta))D_L(\eta)^*\right]
=\operatorname{tr}_{\rm aux}
\left[e^{2i\eta K_N^z}\mathcal E_{a,N}^{L}
(e^{-2i\eta K_N^z})\right].
}
\tag{21c}
\]

As in the prefix proof, extra physical columns beyond the counted interval cancel under partial trace over those columns and the auxiliary endpoint. The exact stationary cut limit therefore introduces no additional error in (21c). This is an all-field version of that note's total-spin return identity. It does not diagonalize the multiple-carrier channel.

## Closed twisted channel for one carrier

The rapidity-sign cancellation extends to an operator identity before the auxiliary trace. Let $\sigma$ denote one fundamental site, let $X$ be an arbitrary operator on the spin-$s$ carrier and any spectator algebra, and put

\[
C=\frac12+\sigma\cdot S,\qquad
U_\lambda=\frac{C+i\lambda}{\sqrt{a^2+\lambda^2}},\qquad
d_\eta=e^{i\eta\sigma^z},\qquad
g_\eta=e^{2i\eta S^z}.
\]

Define the twisted contraction

\[
\mathcal T_{\lambda,\eta}(X)
=\operatorname{tr}_{1/2}\!
\left[U_\lambda^*(d_\eta\otimes X)
U_\lambda(d_\eta^*\otimes I)\right].
\tag{22}
\]

Let $O(\eta)$ be the real rotation determined by $d_\eta\sigma^j d_\eta^*=\sum_iO_{ij}(\eta)\sigma^i$. Direct expansion gives

\[
\boxed{
\mathcal T_{\lambda,\eta}(X)
=\frac{(\lambda^2+1/4)X+
\sum_{i,j}O_{ij}(\eta)S^iXS^j}
{a^2+\lambda^2}.
}
\tag{23}
\]

In particular it is exactly even in $\lambda$ on the complete operator space, including all spectators. To see the cancellation explicitly, the terms odd in $\lambda$ are

\[
i\lambda\operatorname{tr}_{1/2}
\left[C(d_\eta\otimes X)(d_\eta^*\otimes I)
-(d_\eta\otimes X)C(d_\eta^*\otimes I)\right].
\]

The first partial trace is $X/2$. The second is also $X/2$, by cyclicity in the traced physical factor and $\operatorname{tr}_{1/2}C=I/2$. No commutation of $X$ with $S$ is used. The even term follows from the Pauli trace, giving (23).

Write $L_gX=gX$ for left multiplication, and let

\[
\mathcal E_\lambda(X)
=\operatorname{tr}_{1/2}[U_\lambda^*(I\otimes X)U_\lambda],
\qquad
\mathcal J^2X=\sum_\alpha[S^\alpha,[S^\alpha,X]].
\]

The same computation without the twist gives

\[
\boxed{
\mathcal E_\lambda
=I-\frac{\mathcal J^2}{2(a^2+\lambda^2)},\qquad
\mathcal T_{\lambda,\eta}
=L_{g_\eta}\mathcal E_\lambda L_{g_\eta^*}.
}
\tag{24}
\]

For the second equality use $g_\eta S^j g_\eta^*=\sum_iO_{ij}(\eta)S^i$ in (23). The similarity in (24) is by unitary **left multiplication** on the operator Hilbert space. It is not conjugation of a density matrix by $g_\eta$, and the twisted map is not asserted to be completely positive. The untwisted channel $\mathcal E_\lambda$ is completely positive, trace preserving, and self-adjoint in normalized Hilbert–Schmidt norm.

## Exact all-length row formula

Let a single spin-$s$ factor pass successively through $L$ fresh fundamental sites, with arbitrary real rapidities $\lambda_1,\ldots,\lambda_L$. Define

\[
W_L=U_L(\lambda_L)\cdots U_1(\lambda_1),\qquad
D_L(\eta)=\exp\left(i\eta\sum_{x=1}^L\sigma_x^z\right),
\]

\[
\chi_{a,L}(\eta;\boldsymbol\lambda)
=\tau[W_L^*D_L(\eta)W_LD_L(\eta)^*].
\tag{25}
\]

Successive physical partial traces apply the maps (22) to the auxiliary identity. Their similarities telescope because the same twist is used at every counted site. Hence

\[
\boxed{
\chi_{a,L}(\eta;\boldsymbol\lambda)
=\operatorname{tr}_{s}\!
\left[g_\eta\left(\prod_{x=1}^L\mathcal E_{\lambda_x}\right)
(g_\eta^*)\right].
}
\tag{26}
\]

The channels commute, since each is an affine function of the same Casimir $\mathcal J^2$. Let $\mathcal P_r$ project auxiliary operator space onto tensor rank $r=0,1,\ldots,2s$, and define

\[
w_r(a,\eta)=\|\mathcal P_r g_\eta^*\|_{2,\operatorname{tr}_s}^2,
\qquad w_r\geq0,\qquad \sum_{r=0}^{2s}w_r=1.
\]

Equation (26) is the closed finite spectral sum

\[
\boxed{
\chi_{a,L}(\eta;\boldsymbol\lambda)
=\sum_{r=0}^{2s}w_r(a,\eta)
\prod_{x=1}^L
\left[1-\frac{r(r+1)}{2(a^2+\lambda_x^2)}\right].
}
\tag{27}
\]

The rank-zero weight is explicit:

\[
w_0(a,\eta)
=\left|\frac{\sin(2a\eta)}{2a\sin\eta}\right|^2,
\tag{28}
\]

with the removable values interpreted continuously. All remaining weights can be obtained by a finite orthogonal-polynomial transform on the magnetic grid: if $\phi_r(m)$ are real polynomials orthonormal for the uniform measure on $m=-s,\ldots,s$, ordered by degree, then

\[
w_r(a,\eta)
=\left|\frac1{2a}\sum_{m=-s}^{s}
\phi_r(m)e^{-2i\eta m}\right|^2.
\tag{29}
\]

Indeed a diagonal operator has magnetic tensor index zero, and the degree-$r$ diagonal harmonic is the rank-$r$ eigenvector of $\mathcal J^2$. Equivalently, the difference operator displayed below is triangular on polynomials with leading eigenvalue $r(r+1)$, which identifies the same basis.

Every real rapidity sign and every rapidity order are therefore irrelevant to the **complete one-carrier row** counting function. This is an exact statement for every length, stronger than the two-vertex cancellation (19). It neither averages azimuths of the underlying quantum gates nor omits any operator rank. The individual factors in (27) can be negative; the rank weights are nonnegative Hilbert-space weights, not transition probabilities of those eigenvalues.

Differentiation at zero field gives a particularly simple all-length curvature. Only the rank-one component of the first derivative of $g_\eta$ is needed, and $\operatorname{tr}_s(S^z)^2=c/3$. Thus

\[
\boxed{
-\partial_\eta^2\chi_{a,L}(0;\boldsymbol\lambda)
=\frac{8c}{3}
\left[1-\prod_{x=1}^L
\left(1-\frac1{a^2+\lambda_x^2}\right)\right].
}
\tag{30}
\]

At $L=2$, (30) reproduces (18). Formula (27), unlike (30) alone, retains every counting moment.

## Positive magnetic birth–death representation

The auxiliary diagonal algebra is invariant under each untwisted channel. For $X=f(S^z)$, equation (24) gives

\[
\begin{aligned}
(\mathcal E_\lambda f)(m)
={}&p_+(m;\lambda)f(m+1)
+p_-(m;\lambda)f(m-1)
+p_0(m;\lambda)f(m),\\
p_+(m;\lambda)&=\frac{c-m(m+1)}{2(a^2+\lambda^2)},\\
p_-(m;\lambda)&=\frac{c-m(m-1)}{2(a^2+\lambda^2)},\\
p_0(m;\lambda)&=\frac{\lambda^2+1/4+m^2}{a^2+\lambda^2}.
\end{aligned}
\tag{31}
\]

All three coefficients are nonnegative and sum to one; forbidden boundary moves have zero coefficient. Also $p_+(m;\lambda)=p_-(m+1;\lambda)$, so uniform measure on the magnetic grid is reversible. Let $M_0$ have this uniform law and let its successive transitions be (31), using $\lambda_x$ at step $x$. Then (26) is precisely

\[
\boxed{
\chi_{a,L}(\eta;\boldsymbol\lambda)
=\mathbb E\exp\{2i\eta(M_0-M_L)\}.
}
\tag{32}
\]

This positive one-dimensional chain is an exact contraction of the single-carrier row with its complete uniform interval twist. It is not a positive path replacement for the many-body Hamiltonian or for an arbitrary multiple-carrier network. The closure works because the carrier is one irreducible spin, its untwisted channel is exactly the Casimir polynomial (24), and its diagonal algebra has one coordinate per magnetic value.

The weights $w_r(a,\eta)$ in (27) must be distinguished from the source probabilities $p_\ell(I;\alpha)$ in [the nonabelian seam decomposition](nonabelian-seam-source.md). The latter are independent of the counting field and have $\ell\leq L$ for an $L$-site interval. Here $w_r$ is the squared rank projection of the auxiliary twist itself and depends on $\eta$. Neither set of weights may be substituted for the other. The next calculation nevertheless gives the actual source probabilities through a different auxiliary operator-state construction.

## Closed positive recurrence for the source spin

The one-carrier source probabilities themselves satisfy an exact nearest-neighbor fusion recurrence. Use the following Kraus operators for the untwisted channel:

\[
A_0(\lambda)=\sqrt{\frac{\lambda^2+1/4}{a^2+\lambda^2}}I,
\qquad
A_\alpha(\lambda)=\frac{S^\alpha}{\sqrt{a^2+\lambda^2}},
\quad \alpha=x,y,z.
\tag{33}
\]

Their squared sum is $I$. On the normalized Hilbert–Schmidt space $\mathscr H_s=\operatorname{End}(V_s)$, start with the operator-state density $\rho_0=|I\rangle\langle I|$, and update by

\[
\boxed{
\rho_x=\sum_{\mu=0,x,y,z}
L_{A_\mu(\lambda_x)}\rho_{x-1}
L_{A_\mu(\lambda_x)}^*.
}
\tag{34}
\]

The operators $L_A$ act by left multiplication. Equation (34) records the full product-Kraus covariance; it does not measure a physical fusion sector between gates. It is completely positive and trace preserving on operator-state density matrices. Global SU(2) covariance and invariance of $\rho_0$ make every $\rho_x$ invariant under conjugation on $\mathscr H_s$.

The decomposition $\mathscr H_s=\bigoplus_{r=0}^{2s}V_r$ is multiplicity free. Schur's lemma therefore gives

\[
\rho_x=\sum_{r=0}^{2s}\frac{p_r^{(x)}}{2r+1}\mathcal P_r,
\qquad p_r^{(x)}\geq0,\quad\sum_rp_r^{(x)}=1,
\qquad p_r^{(0)}=\mathbf1_{r=0}.
\tag{35}
\]

If $A_{\rm path}$ is a product Kraus operator, then the associated echo term is $\operatorname{tr}_s(g_\eta A_{\rm path}^*g_\eta^*A_{\rm path})$. Summing paths identifies the echo with $\operatorname{Tr}_{\mathscr H_s}(\rho_L\operatorname{Ad}_{g_\eta^*})$. Consequently

\[
\boxed{
\chi_{a,L}(\eta;\boldsymbol\lambda)
=\sum_{r=0}^{\min(L,2s)}p_r^{(L)}
\frac{\sin((2r+1)\eta)}{(2r+1)\sin\eta}.
}
\tag{36}
\]

By uniqueness of the character expansion, $p_r^{(L)}$ are precisely the nonabelian source probabilities for this one-row echo. They differ from the field-dependent weights $w_r$ in (27), even though both calculations use auxiliary operator harmonics.

Here are their closed transition coefficients. For $D=a^2+\lambda^2$ and current source spin $r$, define

\[
\boxed{
\begin{aligned}
P_\lambda(r,r+1)
&=\frac{(r+1)[4a^2-(r+1)^2]}{4(2r+1)D},\\
P_\lambda(r,r-1)
&=\frac{r(4a^2-r^2)}{4(2r+1)D},\\
P_\lambda(r,r)
&=\frac{\lambda^2+1/4+r(r+1)/4}{D}.
\end{aligned}
}
\tag{37}
\]

The missing boundary transitions vanish, all coefficients are nonnegative, and their sum is one. The exact source recurrence is

\[
\boxed{p_{r'}^{(x)}=\sum_rp_r^{(x-1)}P_{\lambda_x}(r,r').}
\tag{38}
\]

For a derivation of (37), let $L_S,R_S$ be left and right spin multiplication on $\mathscr H_s$, and put $J=L_S-R_S$, $K=L_S+R_S$. Then $J^2=r(r+1)$ on rank $r$, while

\[
K^2=4c-J^2,\qquad J\cdot K=0.
\tag{39}
\]

The vector operator $K$ can only connect ranks differing by at most one. Its same-rank block must be proportional to $J$ by multiplicity one, and $J\cdot K=0$ makes that coefficient zero. Denote its total squared upward and downward strengths on a normalized rank-$r$ vector by $b_r^+,b_r^-$. Rotational invariance makes them independent of the magnetic component, and (39), self-adjointness, and the dimensions give

\[
b_r^++b_r^-=4c-r(r+1),\qquad
(2r+1)b_r^+=(2r+3)b_{r+1}^-,\qquad b_0^-=0.
\]

The unique solution is

\[
b_r^+=\frac{(r+1)[4a^2-(r+1)^2]}{2r+1},\qquad
b_r^-=\frac{r(4a^2-r^2)}{2r+1}.
\tag{40}
\]

Since $L_S=(J+K)/2$, multiplication by $S$ has strengths $b_r^+/4$, $b_r^-/4$, and $r(r+1)/4$ into the three respective ranks. Adding the scalar Kraus operator in (33) proves (37). This keeps all adjacent ranks rather than projecting onto a maximal-spin branch.

The chain has the common reversible probability

\[
\pi_r=\frac{2r+1}{4a^2},\qquad 0\leq r\leq2s,
\tag{41}
\]

as follows directly by detailed balance in (37). Its Casimir drift also closes exactly. If $C_r=r(r+1)$, then

\[
\boxed{
\mathbb E[C_{r_{x+1}}-C_{r_x}\mid r_x=r]
=\frac{2c-C_r}{a^2+\lambda_{x+1}^2},
}
\tag{42}
\]

and hence

\[
\boxed{
\sum_rp_r^{(L)}C_r
=2c\left[1-\prod_{x=1}^L
\left(1-\frac1{a^2+\lambda_x^2}\right)\right].
}
\tag{43}
\]

Multiplication by $4/3$, the exact Casimir-to-curvature factor, reproduces (30). This also gives the uniform one-carrier variance bound $-\chi_{a,L}''(0)\leq8c/3$. If normalized by a growing observation length $\mathscr L$, its contribution is therefore $O(a^2/\mathscr L)$. In particular one row alone vanishes at physical observation length $\mathscr L=v_aN$ when $N\to\infty$. Multiple shared carrier rows are essential for a nonzero critical source on that scale.

For two sites, the recurrence gives the source probabilities

\[
p_1^{(2)}=\frac{c(1+\lambda_1^2+\lambda_2^2)}{D_1D_2},\qquad
p_2^{(2)}=\frac{2c(a^2-1)}{3D_1D_2},\qquad
p_0^{(2)}=1-p_1^{(2)}-p_2^{(2)}.
\tag{44}
\]

These agree with $1-3p_2/2-p_4$, $3(p_2-p_4)/2$, and $5p_4/2$ obtained from the transfer-magnitude probabilities in (16). The recurrence supplies the all-length version of that finite fusion cancellation.

## Scope for the growing mixed network

The blocks (5) and source identities (13)–(21) can be inserted at a two-fundamental fusion step of the finite RLL network. They permit the twist to remain bounded while fusion sectors are exposed, and specify a positive curvature contact that is lost by projecting directly to a single spin-one factor. They also distinguish a legal complex-rapidity fusion subquotient from an unsupported real-unitary projection.

The two-vertex contacts cannot be summed independently over the entire mixed network. At later vertices the spin-$s$ factor and the fusion sectors generally carry correlations with earlier gates. Intermediate sector coherences can return, whereas the endpoint positivity used in (12) concerns a complete contraction. The single-row theorem does sum all its own contacts exactly. The more general identity (21b) still removes the counting field from a multiple-carrier bulk, but its channel is not generally a polynomial of one total Casimir. Its tensor product has representation multiplicities, and its fixed-total-magnetization blocks can contain internal coherences.

Even closure on functions of total magnetic spin fails in a simple exact case. For two fundamental auxiliary carriers at zero rapidity, the elementary gates are swaps. In the channel convention $V=U_2U_1$, one has $\mathcal E_2(S_1^z)=0$ and $\mathcal E_2(S_2^z)=S_1^z$. Hence

\[
\mathcal E_2(S_1^z+S_2^z)=S_1^z,
\]

which is not a function of $S_1^z+S_2^z$: its two eigenvalues differ inside the total-magnetization-zero block. This explicitly prevents extending the one-carrier birth–death closure by replacing several carriers with their total magnetization alone. A growing-network estimate must retain that additional sector information.

In particular, the exact rapidity-sign and ordering cancellation for one complete row is not a symmetry equating the full physical $H$ and calibrated $K_a$ flows. No estimate of their signed common-filter energy difference or of the stationary KPZ profile follows from the one-carrier closure alone.
