# Conserved-charge dressing and a divergent Abel bound

Date: 2026-10-29. Status: analytical operator construction and bound, not independently reviewed. No numerical computation was performed. No priority claim is made. The Hamiltonian, full tracial state, and order of limits are exactly those in [the input](../input/98-xxx-stationary-kpz-scaling.md).

## Result

Let

\[
j_x=(\boldsymbol S_x\times\boldsymbol S_{x+1})^z,\qquad
G(t)=\sum_x\tau(\alpha_t(j_x)j_0),\qquad
\widetilde G(z)=\int_0^\infty e^{-zt}G(t)\,dt.
\]

A new explicit trial family, built from magnetization times the scalar energy-current charge, improves the elementary finite bound to

\[
\boxed{
\liminf_{z\downarrow0}\widetilde G(z)
\geq\frac18+\frac1{12}\sqrt{\frac23}.
}
\tag{1}
\]

More generally, products of magnetization with conserved scalar charges give a matrix variational bound. A canonical anchored-Pauli density gauge makes the full current map uniformly bounded. The exact construction in [the gauge note](current-gauge-bound.md) then turns a divergent static charge capacity into a divergent Abel response.

A sparse higher-auxiliary-spin transfer-charge family constructed below has such divergent capacity. Its norm bounds are proved directly from the finite singlet Jacobi matrix; they do not assume the closed all-spin kernel formula or an unproved full auxiliary spectral gap. Together these constructions give

\[
\boxed{\liminf_{z\downarrow0}\widetilde G(z)=+\infty.}
\tag{2}
\]

This excludes a finite Abel diffusion coefficient. It does not determine a divergence rate, exclude a ballistic contribution, establish $z=3/2$, or identify the Prähofer–Spohn profile. The original research target remains unresolved.

Since $M_2''(t)=8G(t)$ and the initial second moment and its slope vanish,

\[
\boxed{
\lim_{z\downarrow0}z^2\int_0^\infty e^{-zt}M_2(t)\,dt=+\infty,
\qquad
\limsup_{t\to\infty}\frac{M_2(t)}t=+\infty.
}
\tag{2a}
\]

Thus ordinary second-moment diffusion $M_2(t)\sim2Dt$ with finite $D$ is excluded. The second assertion follows because an eventual bound $M_2(t)\leq Ct$ would bound the displayed Abel average. No Tauberian claim about a pointwise growth exponent is used.

## An explicit product charge

Write

\[
\chi_x=\boldsymbol S_x\cdot
(\boldsymbol S_{x+1}\times\boldsymbol S_{x+2}),\qquad
Q_3=\sum_x\chi_x,\qquad M=\sum_xS_x^z.
\]

Both $Q_3$ and $M$ commute with $H$ and with each other. Hence $MQ_3$ is exactly conserved on a periodic chain. It is quadratically extensive, not a local charge.

Its Pauli-weight-two component is particularly simple. The on-site anticommutator
$\{S^a,S^b\}/2=\delta_{ab}/4$ gives

\[
P_2(MQ_3)=\frac12J_1-\frac14J_2,
\qquad
J_r=\sum_x(\boldsymbol S_x\times\boldsymbol S_{x+r})^z.
\tag{3}
\]

The remaining component has Pauli weight four. Thus its uncut weight-four tail cancels the weight-three commutator of the combination in (3), and has no uncanceled weight-five commutator.

This does not evade the finite-range obstruction in [current acceleration return](current-acceleration-return.md). The source in (3) still overlaps that obstruction; the cancellation is possible because the dressing is nonlocal and quadratically extensive. A finite separation cutoff leaves boundary gradients.

## Local continuity equation

Put $P_x=2\boldsymbol S_x\cdot\boldsymbol S_{x+1}+1/2$. The identity
$\chi_x=(i/4)[P_x,P_{x+1}]$, the braid relation, and the Jacobi identity give

\[
\delta\chi_x=\kappa_x-\kappa_{x+1},\qquad
\delta=i[H,\cdot],
\]

\[
\boxed{
\kappa_x=\frac12\boldsymbol S_x\cdot\boldsymbol S_{x+1}
+(\boldsymbol S_{x-1}\times\boldsymbol S_x)
\cdot(\boldsymbol S_{x+1}\times\boldsymbol S_{x+2}).
}
\tag{4}
\]

One direct intermediate formula is

\[
\delta\chi_x=
\frac{P_x-P_{x+1}}4
-\frac{[P_{x-1},[P_x,P_{x+1}]]}{8}
+\frac{[P_x,[P_{x+1},P_{x+2}]]}{8}.
\]

The nested commutator is eight times
$(\boldsymbol S_0\cdot\boldsymbol S_3)
(\boldsymbol S_1\cdot\boldsymbol S_2)
-(\boldsymbol S_0\cdot\boldsymbol S_2)
(\boldsymbol S_1\cdot\boldsymbol S_3)$, which yields (4), up to an irrelevant constant in $\kappa$.

The tracial norms are

\[
\tau(\chi_x^2)=\frac3{32},\qquad
\tau(\kappa_x^2)=\frac3{32}.
\tag{5}
\]

For $\kappa$, its weight-two and weight-four terms are orthogonal and each has squared norm $3/64$. Translates of each term have zero overlap unless the translation is zero, so (5) is also the variance per site of the corresponding total operators.

## Smoothly cut product family

For a finite-support real sequence $f_r$, $r\in\mathbb Z$, define

\[
B_f=\sum_{x,r}f_r\,\frac{\{S_{x+r}^z,\chi_x\}}2.
\tag{6}
\]

Take a ring large enough to avoid wraparound before the thermodynamic limit. For a reflection-odd vector trial choose $f_{2-r}=f_r$.

The only weight-two terms occur at $r=0,1,2$. They give

\[
P_2B_f=\frac{f_0+f_2}{4}J_1-\frac{f_1}{4}J_2,
\qquad
\frac1L\tau(J_1B_f)=\frac{f_0+f_2}{32}.
\tag{7}
\]

For the weight-four terms, different supports are orthogonal except the two representations of four consecutive sites, corresponding to $r=-1$ and $r=3$. Their overlap is $1/128$. Hence

\[
\frac{\|B_f\|_2^2}{L}
=\frac1{128}
\left[
(f_0+f_2)^2+f_1^2
+3\sum_{r\notin\{0,1,2\}}f_r^2
+2f_{-1}f_3
\right].
\tag{8}
\]

The two continuity equations give an exact gradient commutator:

\[
\delta B_f
=\sum_r(f_{r+1}-f_r)D_r,
\]

\[
D_r=\sum_x
\left[
\frac{\{j_{x+r},\chi_x\}}2
-\frac{\{S_{x+r}^z,\kappa_x\}}2
\right].
\tag{9}
\]

For sufficiently large positive or negative separation, the three support types in $D_r$ are disjoint: a three-site chirality times a two-site current, a scalar bond times a spin, and a four-site scalar times a spin. Their squared norms per translation are each $3/256$. Different far separations and opposite orientations are orthogonal.

Choose $f_r=1$ on $|r-1|\leq R_0$ with a fixed $R_0\geq6$. Every nonzero gradient then lies in this separated region. Equations (8)–(9) reduce to

\[
\boxed{
\frac{\|B_f\|_2^2}{L}=\frac{3\sum_rf_r^2-2}{128},
\quad
\frac{\|\mathcal LB_f\|_2^2}{L}
=\frac9{256}\sum_r(f_{r+1}-f_r)^2,
\quad
\frac{\tau(J_1B_f)}L=\frac1{16}.
}
\tag{10}
\]

Here $\mathcal L=[H,\cdot]$; its norm equals the norm of $\delta$.

## Explicit Abel improvement

For $\lambda>0$, use the square-summable profile

\[
f_r=
\begin{cases}
1,&|r-1|\leq R_0,\\
e^{-\lambda(|r-1|-R_0)},&|r-1|>R_0.
\end{cases}
\]

It may be approximated by finite-support sequences in both quadratic forms. The sums are

\[
\sum_rf_r^2=2R_0+\coth\lambda,\qquad
\sum_r(f_{r+1}-f_r)^2=2\tanh(\lambda/2).
\]

Resolvent Cauchy–Schwarz gives the all-$z$ lower bound

\[
\boxed{
\widetilde G(z)\geq
\frac{z}{
2\left\{
z^2[3(2R_0+\coth\lambda)-2]
+9\tanh(\lambda/2)
\right\}}.
}
\tag{11}
\]

Choosing $\lambda=z\sqrt{2/3}$ gives the limiting contribution
$\sqrt{2/3}/12$.

This contribution can be combined with the optimized bilocal cross-product trial in [the transport bound](transport-bound.md). Their current overlaps are $1/8$ and $1/16$. Their ordinary Gram cross term is finite:

\[
\frac{(Q_f,B_g)}L=\frac{f_1}{16}-\frac{f_2}{32}
\]

when $g$ is flat at the contacts. Their commutator cross term is zero: the old weight-three tail has a local spin-vector current on one cluster, whereas the new weight-three tail has a local scalar bond. SU(2) tensor orthogonality kills their overlap; the new weight-five terms are also orthogonal.

Thus the off-diagonal entry of the positive variational Gram is only $O(z^2)$, while its diagonal entries are of order $z$. The limiting two-direction bound is the sum in (1).

Using $M_2''(t)=8G(t)$, the finite bound alone implies

\[
\liminf_{z\downarrow0}z^2\int_0^\infty e^{-zt}M_2(t)\,dt
\geq1+\frac23\sqrt{\frac23}.
\]

The stronger tower result (2) makes this Abel quantity diverge. Neither statement gives a pointwise power law.

## General conserved scalar family

Let $Q_i=\sum_xq_{i,x}$ be a fixed finite collection of centered Hermitian SU(2)-scalar conserved charges, with local or exponentially Hilbert–Schmidt-quasilocal densities. Choose corresponding scalar currents

\[
\delta q_{i,x}=\kappa_{i,x}-\kappa_{i,x+1}.
\]

Define

\[
C_{ij}=\lim_{L\to\infty}\frac{\tau(Q_iQ_j)}L,\qquad
D_{ij}=\lim_{L\to\infty}
\frac{\tau(J_{Q_i}J_{Q_j})}L,
\quad J_{Q_i}=\sum_x\kappa_{i,x},
\]

\[
A_i=\lim_{L\to\infty}\frac{\tau(J_1MQ_i)}L.
\tag{12}
\]

Only the reflection-odd scalar part contributes to $A_i$; it may be taken from the outset. Form
$B_{\boldsymbol f}=\sum_i\sum_{x,r}f_{i,r}\{S_{x+r}^z,q_{i,x}\}/2$.
When profiles vary on a large separation scale, disconnected-cluster factorization gives the leading norm and gradient forms

\[
\mathsf A=\frac14C,\qquad
\mathsf B=\frac18C+\frac14D.
\tag{13}
\]

The mixed current-spin susceptibility vanishes, so there is no cross term between the two parts of the product continuity equation. Contact terms contribute only $O(1)$ to the norm and lower-order terms to the gradient energy.

For completeness, this passage is uniform for each fixed finite family. For finite-range densities, all cluster-overlap corrections have bounded separation range. Taking $f_i(r)=F_i(zr)$ makes their contribution $o(z)$ to
$z^2\|B\|^2/L+\|\mathcal LB\|^2/L$.
Exponential HS tails permit the same argument by truncating density ranges, using Cauchy–Schwarz and the summability of all polynomial range moments, and then removing the truncation. No uniform estimate in charge-family size is asserted or needed.

At fixed boundary vector $F(0)=v$, the continuum profile energy is

\[
\int_{\mathbb R}
\left(F^\mathsf T\mathsf AF+F'^\mathsf T\mathsf BF'\right)dr.
\]

Its minimum is $2v^\mathsf T(\mathsf A\#\mathsf B)v$, where $\#$ is the positive matrix geometric mean. Optimizing $v$ therefore proves

\[
\boxed{
\liminf_{z\downarrow0}\widetilde G(z)
\geq
2\sqrt2\,A^\mathsf TC^{-1/2}
\left[I+2C^{-1/2}DC^{-1/2}\right]^{-1/2}
C^{-1/2}A.
}
\tag{14}
\]

Dependent charge vectors are removed before inverting $C$. This formula uses the full equal-time current Gram, not its Euler or Drude approximation.

## Canonical current bound

The [current-gauge construction](current-gauge-bound.md) gives a direct microscopic bound on the full current Gram. Translate every nonidentity Pauli word in a charge density so that its leftmost occupied site is zero. This canonical density differs from the original by a spatial difference, so the extensive charge, $C$, and $A$ are unchanged. Hermiticity and SU(2)-scalar character are preserved; no local reflection convention is required.

In the anchored-pattern Hilbert space,

\[
\mathcal L(k)=\mathcal L_{\rm stay}
+e^{-ik}T+e^{ik}T^\dagger,\qquad
T^\dagger T=\frac12I.
\]

For a canonically anchored conserved density $q$, $\mathcal L(0)q=0$. Its physical density commutator is therefore

\[
\delta q_0
=i(\tau_{-1}-1)Tq+i(\tau_1-1)T^\dagger q.
\]

An explicit continuity current is

\[
j_0^{\rm can}=i[Tq-\tau_1T^\dagger q],
\qquad
\delta q_x=j_{x-1}^{\rm can}-j_x^{\rm can}.
\]

Its zero-momentum vector is $i(T-T^\dagger)q$, so

\[
\boxed{
\|j^{\rm can}\|_0^2\leq2\|q\|_0^2,\qquad
D^{\rm can}\leq2C.
}
\tag{15}
\]

This is the full equal-time current norm in a specific density gauge, not a substitution of a conserved or Euler projection for an unbounded current. Canonical anchoring preserves exponential HS density decay with at most polynomial span factors, and the displayed current changes the pattern range by at most one. Thus the same bound applies to the quasilocal charge family used below.

Choose this gauge for each fixed finite family before applying (14). Using (15) then gives

\[
\boxed{
\liminf_{z\downarrow0}\widetilde G(z)
\geq2\sqrt{\frac25}\,A^\mathsf TC^{-1}A.
}
\tag{16}
\]

In particular a single admissible charge gives
$2\sqrt{2/5}\,A_Q^2/C_Q$.
Thus a sequence with unbounded static ratio is sufficient for (2).

For quasilocal charges, the necessary current and contact assumptions follow from exponential density tails. More generally, conservation makes each translation-orbit coefficient sum of a density commutator zero; taking a discrete antiderivative along the orbit constructs a current with only polynomial loss in range. The canonical formula above supplies a direct choice. The contact overlap has at most a square-root range loss, as the next section shows. Density gauge additions preserve both properties.

All locality assertions here concern Hilbert–Schmidt density tails and the translation-summed Hilbert/graph norms; operator-norm summability of the full density series is not required. For a quasilocal charge, define $B_{\boldsymbol f}$ as the HS and graph-norm limit of its density-range approximants at each fixed separation profile and $z>0$, and then apply the closed-form resolvent inequality. One does not truncate a conserved density at fixed range and silently discard its commutator error before increasing the separation scale.

An optional alternative is the mean-ergodic temporal gauge in the linked note, which approximates the conserved current projection for each fixed family. That construction requires an iterated gauge limit. The proof here uses the direct canonical current instead and has no temporal-gauge approximation parameter.

## An exact static contact witness

For a scalar charge of support diameter at most $d$, set

\[
L_r=\sum_x\boldsymbol S_x\cdot
(\boldsymbol S_{x+1}\times\boldsymbol S_{x+r}),\qquad
R_r=\sum_x\boldsymbol S_x\cdot
(\boldsymbol S_{x+r-1}\times\boldsymbol S_{x+r}),
\]

\[
Z_d=\frac13\left[2Q_3+\sum_{r=3}^d(L_r+R_r)\right].
\tag{17}
\]

SU(2) scalar projection replaces $J_1^zM^z$ by
$\boldsymbol J_1\cdot\boldsymbol M/3$. Only triangles within the charge support can overlap, so

\[
A_Q=\frac{(Z_d,Q)}L.
\]

Distinct triangle patterns are Pauli orthogonal; each has norm per site $3/32$, except that $L_2=R_2=Q_3$ is counted twice. Consequently

\[
\frac{\|Z_d\|^2}{L}=\frac d{48},\qquad
\boxed{A_Q^2\leq\frac d{48}C_Q.}
\tag{18}
\]

The bound is saturated by $Q_3$ at $d=2$. Applied range by range, it proves absolute convergence of the contact functional for exponentially HS-quasilocal densities. It also shows that its growth over an increasing charge space is not ruled out by an ordinary susceptibility bound.

## The fundamental transfer family has finite capacity

For orientation, the full fundamental auxiliary-spin family alone is insufficient for a divergent static ratio. Normalize it by $X'_{1/2}(0)=4Q_3$. The exact susceptibility kernel and contact overlap are

\[
C_X(\lambda,\mu)=
\frac{3}{
4(1+\lambda^2)(1+\mu^2)[1+(\lambda-\mu)^2]},
\]

\[
A_X(\lambda)=\frac{\lambda}{4(1+\lambda^2)^2}.
\tag{19}
\]

The first is the fundamental case of the primary transfer calculation; the second follows from the exact fundamental overlap in [Medenjak–Karrasch–Prosen, arXiv:1702.04677v2, equations (64) and (68)](https://arxiv.org/html/1702.04677v2), with $x=\tanh(\mu/2)$ for a source $\mu M$.

Put $N(\lambda)=(1+\lambda^2)^{-1}$ and $L(\lambda)=(1+\lambda^2)^{-1}$. Dividing out $N$ reduces the Gram kernel to $(3/4)L(\lambda-\mu)$, and the overlap to $a(\lambda)=\lambda/[4(1+\lambda^2)]$. Since

\[
\widehat L(k)=\pi e^{-|k|},\qquad
\widehat a(k)=-\frac{i\pi}{4}\operatorname{sgn}(k)e^{-|k|},
\]

the optimized static capacity is

\[
\boxed{
\sup_Q\frac{A_Q^2}{C_Q}
=\frac43\frac1{2\pi}
\int_{\mathbb R}\frac{|\widehat a(k)|^2}{\widehat L(k)}\,dk
=\frac1{12}.
}
\tag{20}
\]

This includes the ordinary local transfer derivatives. As $D\geq0$, their contribution to the product-family bound (14) is at most $\sqrt2/6$. Higher auxiliary spins are genuinely needed for divergence by this route.

For example, the independent local direction
$Q_5^\perp=X'''_{1/2}(0)/16+(9/2)Q_3$
has $C=81/64$ and $A=3/32$, obtained by differentiating (19). It improves the available static space but does not alter the finite-capacity conclusion (20).

## A rigorously admissible sparse auxiliary tower

The required higher-spin construction uses the local MPO density series associated with the normalized transfer charges of [Ilievski–Medenjak–Prosen, arXiv:1506.05049v2](https://arxiv.org/html/1506.05049v2). Its finite transfer charges commute exactly with $H$. Below, only its explicit local auxiliary matrices and finite singlet Jacobi block are used.

This source leaves an unrestricted all-spin auxiliary-gap proof and a closed kernel derivation incomplete. The estimates below avoid both gaps: they concern the density series on the selected ray $\lambda=s+1/2$, and use a direct Jacobi comparison.

Write

\[
a=s+\frac12,\quad c_a=a^2-\frac14=s(s+1),\quad
N_s(\lambda)=\frac1{\lambda^2+a^2}.
\]

The two-auxiliary identity propagator has eigenvalue
$1-\frac12N_s(\lambda)j(j+1)$ on auxiliary spin $j$. The local density endpoints occupy spin one. Their normalized vectors obey

\[
|\psi_\alpha\rangle=\sqrt2N_sS_1^\alpha|\mathrm{singlet}\rangle,
\qquad
\langle\psi_\alpha|\psi_\beta\rangle
=\frac23N_s^2s(s+1)\delta_{\alpha\beta}.
\]

Within that spin-one block, the vector insertion retains
$i\lambda N_sJ^\beta$; the auxiliary antisymmetric pieces have zero same-block matrix element. Hence the coefficient of a chirality triangle of span $r$ in the Pauli expansion is, with the sign fixed by $X'_{1/2}(0)=4Q_3$,

\[
\frac23s(s+1)\lambda N_s^3
(1-N_s)^{r-2}\epsilon_{\alpha\beta\gamma}.
\]

Pairing with the physical chirality supplies the factor $6/8$, and both triangle orientations in (17) contribute. The geometric series then gives the exact all-spin contact overlap

\[
\boxed{
A_s(\lambda)=
\frac{s(s+1)\lambda}
{3[\lambda^2+(s+1/2)^2]^2}.
}
\tag{21}
\]

This derives the needed overlap from the local MPO rather than assuming an all-spin extrapolation.

## Direct singlet-Jacobi norm bound

Let $a\leq b$ be the shifted auxiliary spins, and $\tau=\lambda-\mu$. After a sign gauge, the exact singlet matrix $M_{ab}(\tau)$ has negative off-diagonal entries. On $j=1,\ldots,2a-1$, put $u_j=j(j+1)$. Its entries are

\[
d_j=\frac{u_j}{4}
\left[2(a^2+b^2+\tau^2)-u_j\right],
\]

\[
\beta_j=
\frac{j(j+1)(j+2)}4
\sqrt{
\frac{[4a^2-(j+1)^2][4b^2-(j+1)^2]}
{(2j+1)(2j+3)}
},
\qquad M_{j,j+1}=-\beta_j.
\tag{22}
\]

These are the finite auxiliary matrix elements in the cited primary paper, equations (S23)–(S27). The density Gram is

\[
C(X_s(\lambda),X_{s'}(\mu))
=N_s(\lambda)N_{s'}(\mu)\kappa_{ab}(\tau),
\]

\[
\kappa_{ab}(\tau)=
\frac43c_ac_b(M_{ab}(\tau)^{-1})_{11}.
\tag{23}
\]

Use the positive vector

\[
g_j=\frac{\sqrt{2j+1}}{j(j+1)}.
\]

For $a=b,\tau=0$, substitution in (22) gives

\[
\boxed{
M_{aa}(0)g=\frac{2c_a}{\sqrt3}e_1.
}
\tag{24}
\]

The bulk terms cancel exactly; the upper endpoint closes because $\beta_{2a-1}=0$. A positive ground-state transform makes (24) a proof that $M_{aa}>0$: its quadratic form is a sum of weighted nearest-neighbor differences plus a strictly positive first-site boundary term. It also gives

\[
(M_{aa}^{-1})_{11}=\frac{3}{4c_a},
\qquad
\boxed{\kappa_{aa}(0)=c_a.}
\tag{25}
\]

For mixed spins, the diagonal is the arithmetic mean of the two diagonal blocks plus $\tau^2u_j/2$, and the off-diagonal magnitude is their geometric mean. Truncating the larger diagonal block at $2a-1$ adds a nonnegative upper-boundary term. Therefore

\[
M_{ab}(\tau)g
\geq
\left[
\frac{c_a+c_b}{\sqrt3}
+\frac{\sqrt3}{2}\tau^2
\right]e_1.
\]

The same positive-vector transform proves that this irreducible matrix is a nonsingular M-matrix. Its inverse is nonnegative, so

\[
\boxed{
0\leq\kappa_{ab}(\tau)
\leq
\frac{2c_ac_b}{c_a+c_b+\frac32\tau^2}.
}
\tag{26}
\]

No closed expression for the general kernel has been used.

## Density-series locality and conservation

The selected spectral ray is $\lambda=a$. For the diagonal block, (22) gives $d_j\leq a^4$. Also

\[
\beta_j\leq
\frac{(j+1)^2}{8}[4a^2-(j+1)^2]
\leq\frac{a^4}{2}.
\]

The first inequality follows from
$j(j+2)/\sqrt{(2j+1)(2j+3)}\leq(j+1)/2$.
Together with positivity and a row-sum bound,

\[
0<M_{aa}(0)\leq2a^4I.
\]

The normalized density-norm transfer on the relevant nonvacuum singlet block is

\[
\mathbb T_{\rm dens}=I-\frac{M_{aa}(0)}{(\lambda^2+a^2)^2}.
\]

At $\lambda=a$ its spectrum is contained in $[1/2,1)$. Thus the range-resolved HS density norms decay exponentially for every fixed $a$. The decay rate may deteriorate with $a$; no uniform gap is required because the charge set is fixed before the low-frequency limit.

Only this singlet block occurs in the density-norm series: its boundary vector is the SU(2) singlet obtained by contracting the three spin-one endpoint vectors. There is no need to control the full four-auxiliary trace spectrum to define this convergent local density series.

Conservation can likewise be established locally. For each fixed Pauli support, the density coefficients are limits of the exactly commuting finite transfer charges; the two-auxiliary scalar propagator has a strict finite-spin gap. Pairing with the commutator of any fixed local test density therefore gives zero. Exponential density tails place the resulting vector in the domain of the susceptibility-space Liouvillian, since commutation costs only polynomial range factors. Its weak conservation is consequently strong conservation in that Hilbert space.

The same range decay supplies a quasilocal continuity current and an absolutely convergent contact overlap, as explained after (16). Thus the charges used below satisfy the admissibility conditions of the variational construction. This argument avoids assuming the primary paper's conjectural unrestricted auxiliary-gap statement.

## Divergent static capacity

Choose $a_m=2^m$, $m=0,1,\ldots$, and let

\[
Q_m=a_mX_{a_m-1/2}(a_m).
\]

Equations (21) and (25) give

\[
A(Q_m)=\frac{1-\frac1{4a_m^2}}{12}\geq\frac1{16},
\qquad
C(Q_m,Q_m)=\frac{1-\frac1{4a_m^2}}4\leq\frac14.
\]

For $b\geq2a$, (26) implies $\kappa_{ab}(a-b)\leq2a^2$, and therefore

\[
0\leq C(Q_a,Q_b)
=\frac{\kappa_{ab}(a-b)}{4ab}
\leq\frac{a}{2b}.
\tag{27}
\]

Let $Q^{(n)}$ be the reflection-odd part of $\sum_{m=0}^{n-1}Q_m$. Reflection projection leaves $A$ unchanged and cannot increase the susceptibility norm. Consequently,

\[
A(Q^{(n)})\geq\frac n{16},
\]

\[
C(Q^{(n)},Q^{(n)})
\leq\frac n4+
\sum_{0\leq m<l<n}2^{m-l}
\leq\frac{5n}{4}.
\]

Hence

\[
\boxed{
\frac{A(Q^{(n)})^2}{C(Q^{(n)},Q^{(n)})}
\geq\frac n{320}\longrightarrow\infty.
}
\tag{28}
\]

Each $n$ uses one finite linear combination of admissible quasilocal conserved charges. Applying (16) to that charge gives

\[
\liminf_{z\downarrow0}\widetilde G(z)
\geq2\sqrt{\frac25}\,\frac n{320}
\qquad\text{for every finite }n.
\]

This proves (2). The sequence of limits is essential: fix $n$, choose the canonical density/current gauge, take the Abel lower limit with the quasilocal trial defined in its Hilbert/graph domain, then increase $n$. No quantitative relation between $n$ and $z$ is asserted.

## Relation to the leakage problem and remaining target

The construction gives a way to reduce commutator leakage by genuinely nonlocal conserved-charge dressing. Its simplest member exhibits weight-four cancellation explicitly, while the tower uses increasingly long quasilocal densities. It is consistent with the finite-range obstruction: no fixed local correction is claimed to cancel the current-acceleration channel.

The divergent Abel bound is stronger than a finite lower diffusion bound, but much weaker than the requested stationary KPZ limit. It provides neither a power of $z$ nor control of the joint $(k,z)$ memory. In particular, turning the charge-family size or gauge time into a function of $z$ would require quantitative uniform estimates not established here.

The next useful target is a rate-sensitive version of this variational construction or a controlled momentum-dependent charge dressing. Such a result would have to track charge locality lengths, separation-profile errors, and contact terms simultaneously. The exact profile still requires the full averaged resolvent criterion, not only divergence at zero momentum.

