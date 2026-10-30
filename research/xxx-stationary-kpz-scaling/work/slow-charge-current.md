# Endpoint gauge and the slow scalar-current problem

Date: 2026-10-29. Status: analytic operator calculation, not independently reviewed. No numerical computation was performed.

The higher-spin conserved charge can be given a midpoint density gauge with an explicit full current norm. That norm does not become small at large auxiliary spin. For the selected charge $Q_a=aX_{a-1/2}(a)$,

\[
\boxed{
\frac{D_a^{\rm mid}}{C_a}
=\frac14+\frac{23}{24a^2}-\frac1{48a^4}
\longrightarrow\frac14.
}
\tag{1}
\]

Here $C_a$ is the charge susceptibility, and $D_a^{\rm mid}$ is the susceptibility norm squared of its full continuity current. The midpoint minimizes this norm among all real constant affine mixtures of left- and right-endpoint densities. The reflection-odd charge used in the transport trial also has $D_{a,-}^{\rm mid}\geq C_{a,-}/4$. Thus endpoint redistribution does not supply the desired $D_a=O(C_a/a^2)$ estimate.

The midpoint result concerns a specified density gauge. A separate exact conserved-charge overlap below gives a gauge-independent lower bound $D_a\gtrsim a^{-2}\log a$ for the unprojected charge. Thus an $O(a^{-2})$ target must be restricted to the reflection-odd charge needed by the transport trial; the full unprojected family already violates that target.

## Operator convention

Use the anchored Pauli-word Hilbert space of [the current-gauge construction](current-gauge-bound.md). The Hamiltonian is $H=\sum_x\boldsymbol S_x\cdot\boldsymbol S_{x+1}$ and $\mathcal L=[H,\cdot]$. At zero momentum an exponentially Hilbert–Schmidt-quasilocal scalar charge has a canonical vector

\[
q=\sum_{r\geq2}q_r,\qquad \mathcal L(0)q=0,
\qquad C=\|q\|^2,\qquad p_2=\|q_2\|^2.
\]

Each $q_r$ has exact span $r$ and nonidentity endpoints. Let $T$ create a new site on the left, and $U$ create one on the right. Their local actions on the endpoint Pauli label are

\[
T|a;\mathrm{tail}\rangle
=-\frac i2\sum_{b,c}\epsilon_{abc}
|b,c;\mathrm{shifted\ tail}\rangle,
\]

\[
U|\mathrm{head};a\rangle
=\frac i2\sum_{b,c}\epsilon_{abc}
|\mathrm{head};b,c\rangle.
\tag{2}
\]

The adjoints remove the corresponding endpoint when the first or last pair is antisymmetric. Direct Pauli orthogonality gives

\[
T^\dagger T=U^\dagger U=\frac12I.
\tag{3}
\]

The zero-fiber currents of the left- and right-endpoint gauges are

\[
j_L=i(T-T^\dagger)q,
\qquad j_R=-i(U-U^\dagger)q.
\tag{4}
\]

The first formula is the canonical gauge already constructed. The second follows by reflecting the anchor calculation. Both are full continuity currents, before any conserved projection or time average.

## Endpoint identity of the transfer density

Put $s=a-1/2$, $\nu=(\lambda^2+a^2)^{-1}$, and $c=\lambda\nu$. For the transfer charge $q=q[a,\lambda]$ representing $aX_s(\lambda)$, the local matrix-product formula gives

\[
\boxed{T^\dagger q=icq,\qquad U^\dagger q=-icq.}
\tag{5}
\]

Here the charge and spectral sign convention is the one in [conserved-charge dressing](conserved-charge-dressing.md), with $X'_{1/2}(0)=4Q_3$. A simultaneous reversal of this convention reverses the displayed imaginary eigenvalues without changing the norm conclusions.

For completeness, the reduction behind (5) is local. The transfer-density coefficients have endpoint vectors $|\psi_\alpha\rangle$ in auxiliary spin one and internal matrices $\mathbb X^\beta$, as in [Ilievski–Medenjak–Prosen, equation (19)](https://arxiv.org/html/1506.05049v2). Contracting the first two physical labels with the antisymmetric tensor in $T^\dagger$ produces an auxiliary vector of spin one. It therefore only sees the spin-one block of $\mathbb X^\beta$, whose relevant term is $i\lambda\nu J^\beta$. The spin-one generator contraction is

\[
\frac i2\sum_{\alpha,\beta}
\epsilon_{\gamma\alpha\beta}
\langle\psi_\alpha|\mathbb X^\beta
=ic\langle\psi_\gamma|.
\tag{6}
\]

The right contraction has the opposite sign. Equation (6) applies to every remaining internal word, including identity insertions, proving (5) coefficient by coefficient. The exact-span-two scalar is annihilated by either remover and creates no extra endpoint term in this eigenvector identity.

The normalization already obtained from the singlet Jacobi resolvent and the two endpoint vectors is

\[
C=a^2\left(a^2-\frac14\right)\nu^2,
\qquad
p_2=\frac43a^2\left(a^2-\frac14\right)^2\nu^4.
\tag{7}
\]

On $\lambda=a$, these reduce to

\[
C=\frac{a^2-\frac14}{4a^2},\qquad
p_2=\frac{(a^2-\frac14)^2}{12a^6},\qquad
c=\frac1{2a}.
\tag{8}
\]

## The endpoint overlap

Left removal and right creation commute whenever the original exact span is at least three. On span two, the scalar subspace is the single vector proportional to $\sum_\alpha\sigma_0^\alpha\sigma_1^\alpha$. Applying (2) twice gives $T^\dagger U=-1/2$ on that vector, whereas $UT^\dagger=0$. Thus, on the scalar anchored space,

\[
\boxed{T^\dagger U=UT^\dagger-\frac12P_2,}
\tag{9}
\]

where $P_2$ projects onto exact span two. Combining (5) and (9), with the inner product conjugate linear in its first entry,

\[
\begin{aligned}
(Tq,Uq)
&=(q,T^\dagger Uq)\\
&=ic(q,Uq)-\frac12p_2
=-c^2C-\frac12p_2.
\end{aligned}
\tag{10}
\]

Also $(Tq,q)=icC$ and $(Uq,q)=-icC$. These identities determine the whole two-endpoint current Gram matrix. In particular,

\[
\boxed{
\|j_L\|^2=\|j_R\|^2
=\left(\frac12+3c^2\right)C.
}
\tag{11}
\]

## Midpoint norm and affine optimization

Choose the density that assigns half of each exact-span word to each endpoint. It is a genuine density gauge of the same extensive charge. Its current is the corresponding average,

\[
j_{\rm mid}=\frac12(j_L+j_R)
=\frac i2(T-T^\dagger-U+U^\dagger)q
=\frac i2[(T-U)q-2icq].
\tag{12}
\]

Equations (3), (5), and (10) give

\[
\|(T-U)q\|^2=(1+2c^2)C+p_2,
\qquad ((T-U)q,q)=2icC.
\]

Consequently

\[
\boxed{
D_{\rm mid}=\|j_{\rm mid}\|^2
=\left(\frac14+\frac72c^2\right)C+\frac14p_2.
}
\tag{13}
\]

Substituting (8) proves (1).

For any real $\theta$, the affine endpoint density has current $j_\theta=(1-\theta)j_L+\theta j_R$. Equality of the two norms in (11) makes the midpoint orthogonal, in the real Hilbert-space sense, to their difference. Therefore

\[
\boxed{
\|j_\theta\|^2
=D_{\rm mid}
+\left(\theta-\frac12\right)^2
\left[(1-2c^2)C-p_2\right].
}
\tag{14}
\]

The bracket is $\|j_R-j_L\|^2\geq0$. On $\lambda=a$, its ratio to $C$ is $1-5/(6a^2)+1/(12a^4)>0$. Thus the midpoint is the unique optimum within this constant affine class. The improvement from $D_L/C\to1/2$ to $D_{\rm mid}/C\to1/4$ is only a constant factor.

The same calculation gives a useful exact bilinear formula. For arbitrary transfer densities $q_i=q[a_i,\lambda_i]$, write $c_i=\lambda_i/(\lambda_i^2+a_i^2)$, $C_{ij}=(q_i,q_j)$, and $P_{ij}=(q_{i,2},q_{j,2})$. Then

\[
\boxed{
D^{\rm mid}_{ij}
=\left[\frac14+c_i^2+c_j^2+\frac32c_ic_j\right]C_{ij}
+\frac14P_{ij}.
}
\tag{14a}
\]

This computes the full current cost of any finite midpoint-gauge combination directly from static transfer data. The single-charge lower bound should not be extended to arbitrary linear combinations without analyzing this quadratic form: the terms $(c_i^2+c_j^2)C_{ij}$ need not separately define a positive matrix.

## Reflection-odd charge

Reflection sends $q[a,\lambda]$ to $q[a,-\lambda]$. Let

\[
q_\pm=\frac12(q[a,\lambda]\pm q[a,-\lambda]),
\qquad C_\pm=\|q_\pm\|^2.
\]

The two vectors are orthogonal and $C=C_++C_-$. Since $c$ changes sign,

\[
T^\dagger q_-=icq_+,\quad U^\dagger q_-=-icq_+,
\qquad
T^\dagger q_+=icq_-,\quad U^\dagger q_+=-icq_-.
\tag{15}
\]

The odd vector has no span-two component. Repeating (10)–(13) gives the exact odd-current norm

\[
\boxed{
D_{-,\rm mid}
=\left(\frac14+2c^2\right)C_-
+\frac32c^2C_+
\geq\frac14C_-.
}
\tag{16}
\]

Its two endpoint currents again have equal norms, so their midpoint also minimizes their real affine mixtures. The lower bound (16) applies directly to the reflection sector needed for the scalar-charge–magnetization transport trial.

On $\lambda=a$, the mixed-spectral Jacobi estimate gives $0\leq C(q[a,a],q[a,-a])\leq C/4$, hence $1\leq C_+/C_-\leq5/3$. Equation (16) therefore sharpens to

\[
\frac14+\frac7{8a^2}
\leq\frac{D_{-,\rm mid}}{C_-}
\leq\frac14+\frac9{8a^2}.
\]

The odd-sector midpoint ratio also converges to $1/4$.

For a finite family projected onto odd reflection parity, (14a) becomes

\[
\boxed{
D^{\rm mid,--}_{ij}
=\left[\frac14+c_i^2+c_j^2\right]C^{--}_{ij}
+\frac32c_ic_jC^{++}_{ij},
}
\tag{16a}
\]

where $C^{\pm\pm}_{ij}=(q_i^\pm,q_j^\pm)$. Thus a lower-spin-orthogonalized shell can be evaluated through known charge Gram kernels, even though its full-current norm is a different quadratic form from its charge susceptibility.

## Locality of the gauge

The endpoint move changes the physical density by a spatial difference. Moving an exact-span-$r$ word between its endpoints requires a telescoping gauge of at most $r-1$ translates. Its Hilbert–Schmidt range estimate therefore loses at most polynomial factors in $r$.

On the selected ray, [the charge-locality estimate](charge-locality-rate.md) gives exponential exact-span decay with inverse length at least $1/(4a^3)$ and polynomial weighted range moments. Consequently left, right, midpoint, and every fixed affine combination remain admissible Hilbert–Schmidt-quasilocal gauges with polynomial dependence on $a$. The obstruction is the nonvanishing norm in (13), rather than failure of spatial locality.

More generally, distributing a range-$r$ density over sites $0,\ldots,r-1$ with real weights $w_{r,d}$, $\sum_dw_{r,d}=1$, gives a fiber multiplier $\sum_dw_{r,d}e^{-ikd}$. The current at $k=0$ depends only on its derivative, hence only on the mean assignment $\sum_ddw_{r,d}$. Every redistribution with mean $(r-1)/2$ has the same zero-fiber current as midpoint. In particular uniform distribution over the whole interval cannot lower (13). Changing the mean in a word-dependent way is a different gauge problem.

## Gauge-independent logarithm for the unprojected charge

The endpoint eigenvector identity also determines the overlap of the full current with every other conserved transfer charge. For $q_a=q[a,a]$, $q_b=q[b,b]$, and $C_{ba}=(q_b,q_a)$,

\[
\begin{aligned}
(q_b,j_a)
&=i\big[(T^\dagger q_b,q_a)-(q_b,T^\dagger q_a)\big]\\
&=(c_a+c_b)C_{ba},\qquad c_a=\frac1{2a}.
\end{aligned}
\tag{17}
\]

The left side is unchanged by any admissible density gauge, because its change is a Liouvillian derivative paired with a conserved vector. Equation (17) is an exact microscopic overlap, not an assumed hydrodynamic projection formula.

For $1\leq b\leq a$, the positive singlet Jacobi representation in [conserved-charge dressing](conserved-charge-dressing.md) gives

\[
C_{ba}=\frac{\kappa_{ba}(a-b)}{4ab},\qquad
\kappa_{ba}(a-b)
=\frac43\left(a^2-\frac14\right)\left(b^2-\frac14\right)(M^{-1})_{11}.
\]

For a positive matrix, $(M^{-1})_{11}\geq1/M_{11}$. Here

\[
M_{11}=2(a^2-ab+b^2)-1\leq2a^2,
\]

and $a^2-1/4\geq3a^2/4$, $b^2-1/4\geq3b^2/4$. Therefore

\[
\boxed{C_{ba}\geq\frac{3b}{32a},\qquad
(q_b,j_a)\geq\frac3{64a}.}
\tag{18}
\]

Let $n=1+\lfloor\log_2a\rfloor$ and $S_n=\sum_{m=0}^{n-1}q_{2^m}$. The already established sparse Gram estimate applies before reflection projection and gives $\|S_n\|^2\leq5n/4$. Cauchy–Schwarz, or the projection onto this single conserved vector, now yields for every full continuity current of $q_a$

\[
\boxed{
\|j_a\|^2
\geq\frac{|(S_n,j_a)|^2}{\|S_n\|^2}
\geq\frac{9n}{5120a^2}.
}
\tag{19}
\]

Since $C_a\leq1/4$, no gauge of the unprojected $Q_a$ can satisfy $D_a\leq KC_a/a^2$ with an absolute $K$ as $a\to\infty$. The same obstruction applies to a conserved-current projection, since the test vector $S_n$ is conserved.

## Why the odd charge is a different target

For positive spectral parameters, define the parity-resolved Gram elements

\[
C_{ba}^{\pm\pm}
=\frac12\left[C(q[b,b],q[a,a])
\pm C(q[b,-b],q[a,a])\right].
\]

Mixed parity elements vanish. The scalar-current overlaps from (15) are

\[
\boxed{
(q_b^+,j_a^-)=c_bC_{ba}^{--}+c_aC_{ba}^{++},
\qquad
(q_b^-,j_a^+)=c_bC_{ba}^{++}+c_aC_{ba}^{--}.
}
\tag{20}
\]

The difference $C^{--}$ is nonnegative: increasing the spectral difference squared adds a positive diagonal matrix to $M$, so $(M^{-1})_{11}$ decreases, and $(a-b)^2\leq(a+b)^2$. Also $C^{++}\geq C_{ba}/2$. Consequently the even charge alone retains a logarithmic obstruction, by pairing $j_a^+$ with $\sum_{m<n}q_{2^m}^-$:

\[
\|j_a^+\|^2\geq\frac{9n}{20480a^2}.
\tag{21}
\]

For the odd charge, the coefficient $c_b$ multiplies the difference $C^{--}$ instead. The preceding logarithmic lower-bound argument does not apply. A basic lower bound of the expected small-current order follows by choosing $b=a$ in (20):

\[
(q_a^+,j_a^-)=c_a(C_a^-+C_a^+)=c_aC_a,
\qquad
\boxed{\|j_a^-\|^2\geq c_a^2C_a\geq\frac3{64a^2}.}
\tag{22}
\]

This leaves room for a matching $O(a^{-2})$ upper bound for a suitable odd-charge gauge. Such an upper bound is not obtained here. Keeping the parity restriction is essential: the unprojected family and its even part have the additional logarithm (19)–(21).

## What remains for a slow-current construction

A useful next estimate would give an explicit full current $j_a^{\rm slow}$ for the reflection-odd charge and constants independent of $a$ such that

\[
\|j_a^{\rm slow}(0)\|^2\leq\frac{K}{a^2}C_{a,-},
\qquad
\|j_a^{\rm slow}(k)\|^2
\leq K\left[\frac{C_{a,-}}{a^2}+C_{a,-}\ell_a^2\,4\sin^2(k/2)\right],
\tag{23}
\]

with polynomial $\ell_a$ and quantitative spatial tails. Such a statement would control the scalar-current term in a finite-frequency product trial. Equations (13)–(16) rule out obtaining it by the endpoint gauges considered here.

The mean-ergodic construction in [the current-gauge note](current-gauge-bound.md) can approach the conserved projection for each fixed charge, but gives no time or locality rate uniform in $a$. A quasiparticle effective velocity, a TBA current projection, or a diagonal matrix element does not replace the full norm in (23). An internal auxiliary insertion or a controlled temporal gauge must address the remaining off-diagonal operator weight explicitly.
