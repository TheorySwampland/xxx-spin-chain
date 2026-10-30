# Low-weight content of an opposite-rapidity height

Date: 2026-10-30. Status: exact transformation, covariance, and low-weight identities, not independently reviewed. No numerical computation was performed.

Opposite real rapidities give a commuting probe with zero Euler translation and an exact current height. Its real-parameter dispersion tuning does not eliminate its low Pauli-weight source: the height has a nonzero weight-one component for every nonzero rapidity. The inverse transformation in the height is essential to this conclusion.

The [phase calculation](nonzero-rapidity-probe.md) is the primary summary. This note supplies the operator-level test of its tuning; the [unitary primitive theorem](real-rapidity-average.md) and [positive-filter estimate](rapidity-probe-averaging.md) have separate roles.

## Exact ratio and height

Fix a shifted auxiliary size $b\geq1$ and a real rapidity $\lambda$. Write

\[
\Theta_+=\theta_{b-1/2,\lambda},\qquad
\Theta_-=\theta_{b-1/2,-\lambda},\qquad
\Phi=\Theta_+\Theta_-^{-1},
\qquad B_\pm=B_{b,\pm\lambda;1}^z.
\]

The two transformations commute. Use the Fourier multiplier $d(k)=e^{-ik}-1$ and the boundary anchor for which $\Theta_\pm S-S=-dB_\pm$. Their exact rectangle identity gives

\[
\boxed{
g_\Phi=B_+-\Phi B_-
=\Theta_-^{-1}(B_+-B_-),
\qquad
\Phi S-S=-d g_\Phi.
}
\tag{1}
\]

For every admitted commuting spin-conserving charge flow $\mathcal D=i[Q,\cdot]$, with physical spin current $J$, the height satisfies

\[
\boxed{\mathcal Dg_\Phi=(I-\Phi)J.}
\tag{2}
\]

Indeed $\mathcal DB_\pm=(I-\Theta_\pm)J$, and substituting these identities in the second expression of (1) proves (2). In particular it applies to the corrected difference flow $D_a=H-Q_a/(2a^3\gamma_a)$.

The susceptibility overlap $(S,B_\pm)_0=\chi_b=(b^2-1/4)/3$ is independent of rapidity, while every transformation fixes $S$ in the zero-momentum quotient. Thus $(S,g_\Phi)_0=0$: the ratio has zero Euler displacement and requires no integer spatial recentering. Spatial reflection sends each factor to the inverse factor with opposite rapidity, so $\Phi$ commutes with reflection.

## Primitive admissibility

The [unitary primitive note](real-rapidity-average.md) proves that $g_\Phi$ has no invariant component under $\Phi$ at zero momentum. Its rectangle cocycle and the common-invariant classification give this result without a kinetic assumption. Together with fixed-label fiber continuity, it yields an $o(n^2)$ squared primitive cost along every joint limit $n\to\infty$, $k\to0$. The present calculation uses the exact height but does not repeat that argument or infer a current-decay rate from it.

## Exact weight-one component

Put

\[
D=b^2+\lambda^2,\quad r=1-D^{-1},\quad c_b=b^2-\tfrac14,
\quad L_{b,\lambda}=c_b-\kappa_{bb}(2\lambda),
\]

\[
\mathcal P_r(k)=\frac{1-r^2}{1-2r\cos k+r^2}.
\tag{5}
\]

Here $\kappa$ is the exact mixed boundary-spin kernel. The two rapidities have the same spatial decay factor, so their carrier Gram is

\[
\langle B_-,B_+\rangle_k
=\frac{\kappa_{bb}(2\lambda)}3\mathcal P_r(k),
\qquad
\|B_\pm\|_k^2=\frac{c_b}3\mathcal P_r(k).
\]

Their one-spin overlaps also agree, since those depend only on $D$. Expanding both output spins with the exchange identity in (1), and subtracting the corresponding equal-rapidity norm identity, gives

\[
\boxed{
F_\Phi(k):=4\langle S,\Phi S\rangle_k
=1-\frac43|d(k)|^2L_{b,\lambda}\mathcal P_r(k).
}
\tag{6}
\]

This is an exact single-application compression, not a formula for its powers. Combining (6) with (1) fixes the entire one-spin projection of the height:

\[
\boxed{
P_1g_\Phi(k)
=\frac43\overline{d(k)}\,
L_{b,\lambda}\mathcal P_r(k)\,S(k),
\qquad \|S(k)\|^2=\frac14.
}
\tag{7}
\]

The full height norm is independently explicit:

\[
\boxed{\|g_\Phi(k)\|_k^2
=\frac23L_{b,\lambda}\mathcal P_r(k).}
\tag{8}
\]

For $\lambda\ne0$, the coefficient $L_{b,\lambda}$ is strictly positive. Indeed

\[
\kappa_{bb}(t)=\frac1{4b^2}\sum_{r'=1}^{2b-1}
\frac{r'^3(4b^2-r'^2)}{r'^2+t^2},
\qquad \kappa_{bb}(0)=c_b,
\]

and every positive term strictly decreases when $t^2$ increases. Consequently (7) is nonzero at every nonzero lattice momentum for every nonzero real rapidity. In particular neither of the real dispersion-tuning values in [the nonzero-rapidity phase calculation](nonzero-rapidity-probe.md) removes this operator component. At zero momentum it vanishes, consistently with zero Euler drift.

The bare difference $B_+-B_-$ has no one-spin projection. Equation (7) shows why omitting the inverse transformation in (1) would give a false operator cancellation.

There is also a nonzero quadratic contact in the zero-momentum susceptibility space. The ordinary current--carrier overlap is $(j_H,B_\pm)_0=\pm c_b\lambda/(3D)$. Using $\Theta_-j_H=j_H-\delta_HB_-$ and the [exact mixed streaming contact](boundary-streaming-matrix.md),

\[
(\delta_HB_-,B_+)_0
=\frac{2\lambda\kappa_{bb}(2\lambda)}{3D}\,r,
\qquad (\delta_HB_-,B_-)_0=0.
\]

Therefore

\[
\boxed{
(j_H,g_\Phi)_0
=\frac{2\lambda}{3D}
\left[c_b-r\kappa_{bb}(2\lambda)\right].
}
\tag{8a}
\]

Its sign is the sign of $\lambda$, and it is strictly nonzero for every $\lambda\ne0$. Since $j_H$ has pure Pauli weight two, this proves that the ratio height retains a quadratic component even at zero physical momentum. The tuned phase coefficients thus do not imply disappearance of the low-weight height as an operator or susceptibility vector. This contact does not compute the entire quadratic sector or a long-time memory.

## Leading odd-weight content

Let $X=X_{b-1/2}(0)$ and let $j_X$ be its centered-tangent spin current. Fixed-spin rapidity differentiation and the commuting charge-flow expansion give

\[
\boxed{
g_\Phi=2\lambda j_X-2\lambda^2\,i[X,j_X]+O_{b,L^2}(\lambda^3).
}
\tag{9}
\]

The zero-rapidity current $j_X$ has only even Pauli weights. Therefore its leading weight-three part is

\[
P_3g_\Phi=-2\lambda^2P_3i[X,j_X]+O_{b,L^2}(\lambda^3).
\tag{10}
\]

This formula retains the full charge and current in the acceleration. Keeping only their quadratic charge pieces would generally omit higher-weight contractions that can also contribute to weight three.

At the fundamental label $b=1$, the expression is fully local and explicit. Here $X=2H$, $j_X=2j_H$, and

\[
i[H,j_{H,x}]^alpha
=A_{x-1,x,x+1}^\alpha
-B_{x,x+1,x+2}^\alpha
+\frac{S_x^\alpha-S_{x+1}^\alpha}{2},
\]

\[
A_{i,j,k}= (\boldsymbol S_i\times\boldsymbol S_j)\times\boldsymbol S_k,
\qquad
B_{i,j,k}=\boldsymbol S_i\times(\boldsymbol S_j\times\boldsymbol S_k).
\]

Thus

\[
\boxed{
\begin{aligned}
P_1g_{\Phi,x}&=4\lambda^2(S_{x+1}-S_x)+O_{L^2}(\lambda^3),\\
P_3g_{\Phi,x}&=-8\lambda^2
\left[A_{x-1,x,x+1}-B_{x,x+1,x+2}\right]
+O_{L^2}(\lambda^3).
\end{aligned}
}
\tag{11}
\]

The first line agrees with the exact kernel (7). The second exhibits a nonzero returning three-spin sector even in the fundamental case.

There is a nonperturbative weight-three test for every $b$ and every $\lambda\ne0$. In the zero-momentum susceptibility space, let

\[
\mathcal A_H=\delta_Hj_H.
\]

The one-spin difference in the displayed acceleration formula vanishes in this quotient. Thus $\mathcal A_H$ has pure Pauli weight three and $\|\mathcal A_H\|_0^2=1/16$, as in the [bilocal commutator calculation](transport-bound.md#commutator-calculation). Skew symmetry of $\delta_H$ and (2) give

\[
\boxed{
(\mathcal A_H,g_\Phi)_0
=-(j_H,(I-\Phi)j_H)_0
=-\frac12\|(I-\Phi)j_H\|_0^2.
}
\tag{11a}
\]

The current orbit overlap is real for these Hermitian densities. The right side is strictly negative when $\lambda\ne0$. Otherwise $\Phi j_H=j_H$, and (2) would make $g_\Phi$ invariant under the Hamiltonian flow. The established [current range closure](current-range-closure.md) makes $j_H$ orthogonal to every such invariant vector, contradicting the nonzero contact (8a). All vectors here have the fixed-label graph-domain control used in the height identity.

Consequently

\[
\boxed{
P_3g_\Phi\ne0\quad(\lambda\ne0),
\qquad
\|P_3g_\Phi\|_0\geq2\|(I-\Phi)j_H\|_0^2>0.
}
\tag{11b}
\]

This supplies an exact three-spin witness even at the nonzero rapidities that cancel a dressed phase coefficient. It does not require a small-$\lambda$ expansion or a numerical evaluation of the orbit overlap. The bound is qualitative in $(b,\lambda)$ and supplies no current relaxation rate.

## Positive averaging and its height

For the self-adjoint contraction

\[
P=\frac{2I+\Phi+\Phi^{-1}}4,
\]

an exact height is

\[
\boxed{
g_P=\frac14(I-\Phi^{-1})g_\Phi,
\qquad
\mathcal Dg_P=(I-P)J.
}
\tag{12}
\]

Its one-spin projection is half of (7), because the scalar compression (6) is real. Spin time reversal sends $\Phi$ to $\Phi^{-1}$ and $g_\Phi$ to $\Phi^{-1}g_\Phi$, so (12) is half the odd-Pauli-weight part of $g_\Phi$. In particular $P_3g_P=P_3g_\Phi/2\ne0$ for every nonzero rapidity; at $b=1$ its leading coefficient is half of the second line of (11). Thus positive averaging does not erase these low-weight components either.

The additional difference factor in (12) does improve the primitive cost: the separate [rapidity-averaging calculation](rapidity-probe-averaging.md) obtains a bound linear in the number of averaging steps. It simultaneously broadens the phase window seen by the current from order $n^{-1}$ to order $n^{-1/2}$. Neither the exact height nor its improved primitive cost supplies a current-decay estimate by itself.
