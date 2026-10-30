# A Dirichlet estimate for the scalar current

Date: 2026-10-29. Status: exact finite-channel source and detector estimate, not independently reviewed. No numerical computation was performed.

The scalar current averaged over the commuting zero-rapidity boundary transformation obeys

\[
\boxed{
\sup_k\left\|\frac1N\sum_{r=0}^{N-1}
\Theta(k)^r\kappa_a^{\mathrm{can}}(k)\right\|_k^2
\leq C\left[\frac1N+\frac1a+\frac N{a^2}\right],
\qquad 2\leq N\leq a,
}
\tag{1}
\]

where \(\Theta=\theta_{a-1/2,0}\) and the target charge is \(Q_a=aX_{a-1/2}(a)\). In particular, choosing an allowed integer \(N\asymp a\) gives

\[
\boxed{\sup_k\|\kappa_a^g(k)\|_k^2\leq C/a.}
\tag{2}
\]

Odd-reflection projection gives the same estimate for the odd scalar charge. The density and current are the exact full continuity pair after the transformation average. The earlier [absolute-tail estimate](scalar-tail-cancellation.md) remains valid, but a signed Fourier-resolvent bound is substantially stronger here.

The new ingredient is a physically centered one-site lift of the actual scalar source, after a harmless density-endpoint change used only during the norm estimate. An independently centered lift of its detector supplies the other side of a Dirichlet Cauchy–Schwarz inequality. No bound on the complete channel inverse is needed in this estimate.

## A centered-lift inequality

For a unitary \(V\) on one physical qubit and an auxiliary algebra, define

\[
\mathcal E(X)=\operatorname{tr}_{p}[V^\dagger(I\otimes X)V],
\qquad
\mathcal J_V(F)=\operatorname{tr}_{p}(V^\dagger F V).
\]

All traces are normalized. For a phase \(z=e^{ik}\), set

\[
\mathcal D_k(X)=\operatorname{Re}
\langle X,(I-z\mathcal E)X\rangle.
\]

If \(\operatorname{tr}_pF=0\), then

\[
\langle\mathcal J_V(F),X\rangle
=\langle F,V(I\otimes X)V^\dagger-zI\otimes X\rangle.
\]

Unitarity gives the exact norm identity

\[
\|V(I\otimes X)V^\dagger-zI\otimes X\|_2^2
=2\mathcal D_k(X).
\]

Consequently

\[
\boxed{
|\langle\mathcal J_V(F),X\rangle|^2
\leq2\|F\|_2^2\mathcal D_k(X).
}
\tag{3}
\]

For the reversed gate \(V^\dagger\), the corresponding form at phase \(\bar z\) is the same real quadratic form. Thus, if

\[
S=\mathcal J_V(F_S),\qquad
D=\mathcal J_{V^\dagger}(F_D),
\qquad
\operatorname{tr}_pF_S=\operatorname{tr}_pF_D=0,
\]

then

\[
\boxed{
|\langle D,(I-z\mathcal E)^{-1}S\rangle|
\leq2\|F_S\|_2\|F_D\|_2.
}
\tag{4}
\]

Indeed, for \(X=(I-z\mathcal E)^{-1}S\), (3) first gives \(\mathcal D_k(X)\leq2\|F_S\|_2^2\); applying its adjoint version to the detector proves (4). The centered inverse exists for the finite mixed-carrier channels by the established complete absorption result. That result is used only for existence, not for the size of the inverse. Simultaneous auxiliary unitary conjugation preserves (3)–(4), including their phase uniformity.

## Probe source and scalar lift

Fix \(m\geq1\) zero-rapidity probe factors and their one-site gate

\[
V_b=U_{b_m}\cdots U_{b_1},
\qquad
T_\alpha(X)=\operatorname{tr}_{p}
\left[V_b^\dagger(\sigma^\alpha\otimes X)V_b\right],
\qquad R^\alpha=T_\alpha(I).
\]

The physical current convention is \(j^z=(\sigma_0^x\sigma_1^y-\sigma_0^y\sigma_1^x)/4\). Its probe source is therefore

\[
Q_m^z=\frac14[T_y(R^x)-T_x(R^y)],
\qquad
Q_m^\alpha=-\frac14\epsilon_{\alpha\beta\gamma}
T_\beta(R^\gamma).
\tag{5}
\]

The exact affine-source variance from [the vector Dirichlet construction](current-source-dirichlet.md) is

\[
\operatorname{tr}_b(R^\alpha R^\beta)
=r_m\delta_{\alpha\beta},
\qquad
r_m=1-t_a^m,
\]

\[
t_a=1-\frac4{3a^2}+\frac1{3a^4},
\qquad
0\leq r_m\leq C\min\{1,m/a^2\}.
\tag{6}
\]

Let \(\boldsymbol S\) be the independent target spin. On the ray \(\lambda=a\), write

\[
\ell_{a,x}=\frac1a\boldsymbol j_x\cdot\boldsymbol B_{a,a;x+2},
\qquad
q_{a,x}=\frac1{2a}\boldsymbol\sigma_x\cdot\boldsymbol B_{a,a;x+1},
\qquad v_a=\frac1{2a}.
\]

The actual canonical current is \(\kappa_{a,x}^{\mathrm{can}}=\ell_{a,x}+v_aq_{a,x+1}\). Before moving the target through the probe rows, the two-site source of \(\Theta^m\ell\) is

\[
X_m=\frac1a\sum_\alpha Q_m^\alpha S^\alpha
=\mathcal J_{V_b}(F_s),
\]

\[
\boxed{
F_s=-\frac1{4a}\epsilon_{\alpha\beta\gamma}
\sigma^\beta R^\gamma S^\alpha,
\qquad \operatorname{tr}_pF_s=0.
}
\tag{7}
\]

Independence of the target factor and (6) give the exact norm

\[
\boxed{\|F_s\|_2^2=\frac{c_a r_m}{8a^2},
\qquad c_a=a^2-\frac14.}
\tag{8}
\]

The minus sign in (7) follows from the ordering in (5). It matters for the density-endpoint correction below, although it does not affect (8).

## Centering after the target row

Use the cut order with probes first and target last. Its one-site gate and channel are

\[
V'=U_aV_b,
\qquad
U_a=\frac{\frac12+ia+\boldsymbol\sigma\cdot\boldsymbol S}{\sqrt{2a^2}},
\qquad
\mathcal E'(Y)=\mathcal J_{V'}(I\otimes Y).
\]

Set \(F'=U_aF_sU_a^\dagger\). Then \(\mathcal J_{V'}(F')=X_m\), but \(F'\) has a nonzero physical mean. The exact one-site identity

\[
\epsilon_{\alpha\beta\gamma}
\operatorname{tr}_p
\left[U_{a,\lambda}(\sigma^\beta S^\alpha)U_{a,\lambda}^\dagger\right]
=-\frac{2\lambda}{a^2+\lambda^2}S^\gamma
\tag{9}
\]

gives, with the sign in (7),

\[
\boxed{
g:=\operatorname{tr}_pF'
=\frac{\boldsymbol R\cdot\boldsymbol S}{4a^2}
=v_aq_{\mathrm{source}},
\qquad
q_{\mathrm{source}}=\frac{\boldsymbol R\cdot\boldsymbol S}{2a}.
}
\tag{10}
\]

For (9), expand \(U=(A+i\lambda)/\sqrt{a^2+\lambda^2}\), \(A=1/2+\sigma\cdot S\). The \(A(\sigma^\beta S^\alpha)A\) term vanishes after the antisymmetric contraction by the target Casimir. The remaining term is \(i\lambda[S^\alpha,S^\beta]\), which gives (9).

At a cut immediately after its anchor, \(\Theta^m q\) has source \(q_{\mathrm{source}}\). Moving the cut one site to the right applies \(\mathcal E'\). Thus at the common two-site cut the density at the right endpoint contributes \(q_{\mathrm{source}}\), whereas the density at the left endpoint contributes \(\mathcal E'(q_{\mathrm{source}})\).

Introduce the norm-estimate surrogate

\[
\boxed{p_{a,x}=\ell_{a,x}-v_aq_{a,x}.}
\tag{11}
\]

Its two-site source is exactly

\[
\boxed{
S_p'=X_m-\mathcal E'g
=\mathcal J_{V'}(F'-I\otimes g),
\qquad
\operatorname{tr}_p(F'-I\otimes g)=0.
}
\tag{12}
\]

Conditional expectation is an orthogonal projection in tracial \(L^2\), so its centered lift obeys

\[
\|F'-I\otimes g\|_2^2
\leq\|F_s\|_2^2\leq Cr_m.
\tag{13}
\]

The fused intertwiner \(R_m\) changes this cut order to the target-first order used by the physical tail formula. The finite RLL identity conjugates both the channel and the source by the same auxiliary unitary. Conjugating the lift as well preserves its physical mean and norm, so (13) supplies a centered lift \(F_S\) for the actual source \(S_p\) in that convention.

No claim that \(p\) is itself a continuity current is needed. The full-fiber difference between \(p\) and \(\ell\) is at most \(C/a\), uniformly in momentum. The actual canonical current will be restored after the estimate.

## Centered adjoint lift of the detector

In target-first order let

\[
V=V_bU_a,
\qquad
T_\gamma^-(X)=\operatorname{tr}_p
\left[V(\sigma^\gamma\otimes X)V^\dagger\right].
\]

Tracing the two final physical sites of the \(\ell\) detector gives

\[
D_\ell=\frac1{4a}\epsilon_{\alpha\beta\gamma}
T_\beta^-\bigl(T_\gamma^-(S^\alpha)\bigr)
=\mathcal J_{V^\dagger}(F_D),
\]

\[
\boxed{
F_D=\frac1{4a}\epsilon_{\alpha\beta\gamma}
\sigma^\beta T_\gamma^-(S^\alpha),
\qquad \operatorname{tr}_pF_D=0.
}
\tag{14}
\]

This centering is exact and uses no approximation of the detector's tail.

To bound the lift, expand the single target conjugation in physical Pauli components:

\[
U_a(\sigma^\gamma S^\alpha)U_a^\dagger
=A_0^{\gamma\alpha}
+\sum_\delta\sigma^\delta A_\delta^{\gamma\alpha}.
\]

Spin conservation across the target gate gives
\(\|U_aS^\alpha U_a^\dagger-S^\alpha\|_{\mathrm{op}}\leq1\), while
\(\operatorname{tr}_p(U_a\sigma^\gamma U_a^\dagger)=2S^\gamma/(2a^2)\). Consequently \(\|A_0^{\gamma\alpha}\|_{\mathrm{op}}\leq3\). Unitarity and physical-Pauli orthogonality also give

\[
\sum_{\delta=1}^3\|A_\delta^{\gamma\alpha}\|_2^2
\leq\|S^\alpha\|_2^2=c_a/3.
\tag{15}
\]

The bath gates commute with every target coefficient. Writing
\(R_-^\delta=\operatorname{tr}_p(V_b\sigma^\delta V_b^\dagger)\), one obtains exactly

\[
T_\gamma^-(S^\alpha)
=A_0^{\gamma\alpha}
+\sum_\delta R_-^\delta A_\delta^{\gamma\alpha}.
\]

Probe reversal identifies the reversed affine-source Gram with (6). Its components are centered and have covariance \(r_m\delta_{\delta\eta}\). Independence of the target algebra therefore yields

\[
\|T_\gamma^-(S^\alpha)\|_2^2
\leq9+r_mc_a/3.
\]

Substituting in (14), with a fixed finite-dimensional Cauchy–Schwarz bound on its indices, proves

\[
\boxed{\|F_D\|_2^2\leq C(a^{-2}+r_m).}
\tag{16}
\]

## Signed tail at every momentum

For the mixed overlap

\[
\widetilde C_m(x)=\tau\bigl(\ell_{a,x}\Theta^m p_{a,0}\bigr),
\]

the exact source/detector contraction is

\[
\widetilde C_m(x)
=\langle D_\ell,\mathcal E_m^{x-2}S_p\rangle,
\qquad x\geq2.
\]

The centered lifts (13), (16), and (4) give

\[
\boxed{
\left|\sum_{x\geq2}e^{-ikx}\widetilde C_m(x)\right|
\leq C\sqrt{r_m(r_m+a^{-2})}
\leq C\frac{m+1}{a^2}
}
\tag{17}
\]

uniformly in real \(k\). This controls the signed Fourier sum. It does not assert the same bound for the sum of absolute correlations.

The two local contacts are inherited from [the retained collision estimate](scalar-collision-contraction.md): replacing its source \(\ell\) by \(p=\ell-v_aq\) changes each contact by at most \(C/a\). Thus

\[
\widetilde C_m(0)=\frac{C_a}{2}\gamma_a^m+O(a^{-1}),
\qquad
|\widetilde C_m(1)|\leq C/a,
\qquad |\gamma_a|\leq3/5.
\tag{18}
\]

The terms at \(x<0\) vanish by right-half-chain support and the anchored Pauli factor of \(\ell_x\). To return to the original entire overlap, use the full fiber norm directly:

\[
\left|\sum_xe^{-ikx}
\tau\bigl(\ell_{a,x}\Theta^m(\ell_{a,0}-p_{a,0})\bigr)\right|
\leq v_a\|\ell_a(k)\|_k\|q_a(k)\|_k
\leq C/a.
\tag{19}
\]

Here translation covariance and unitarity of \(\Theta(k)\) remove all dependence on \(m\). Consequently the original return \(K_m(k)=(\ell_a,\Theta^m\ell_a)_k\) satisfies

\[
\boxed{
\left|K_m(k)-\frac{C_a}{2}\gamma_a^m\right|
\leq C\left[a^{-1}+(m+1)a^{-2}\right].
}
\tag{20}
\]

Applying (20) to the exact Cesàro norm proves

\[
\sup_k\left\|N^{-1}\sum_{r<N}\Theta^r\ell_a(k)\right\|_k^2
\leq C\left[N^{-1}+a^{-1}+N/a^2\right].
\]

The canonical correction \(v_aq_{a,x+1}\) has fiber norm \(O(a^{-1})\), and averaging cannot increase it. A triangle inequality therefore proves (1), with an enlarged absolute constant. Projection onto the odd scalar charge preserves its supremum over momentum.

## Density gauge and locality

The density and primitive are the same explicit transformation averages as in [the scalar locality construction](scalar-gauge-locality.md). Their algebraic bounds do not restrict the iteration count to the earlier \(N\leq\sqrt a\) optimization range:

\[
\|q_{a,N}\|_{\mathrm{op}}\leq C,
\qquad \sup_k\|q_{a,N}(k)\|_k^2\leq C,
\]

\[
\|\chi_{a,N}\|_{\mathrm{op}}\leq CNa,
\qquad
\sup_k\|\chi_{a,N}(k)\|_k^2
\leq CN^2a^4\log(2a).
\tag{21}
\]

The buffered composition proof likewise works for \(N\leq a\): it uses one independent buffer per transformation and adds contraction errors. The resulting tails have length \(O(Na^2)\) and polynomial prefactors in \((a,N)\). The old range restriction entered the earlier current-tail optimization, not the buffer argument. A change of polynomial prefactor affects only the constant in a logarithmic cutoff.

At \(N\asymp a\), the resulting input is

\[
\boxed{
d_a\leq C/a,
\qquad H_\chi\leq Ca^6\log(2a),
\qquad L_{\mathrm{tail}}\leq Ca^3.
}
\tag{22}
\]

For parameters growing polynomially with a small frequency \(z\), the support buffer at polynomial accuracy is \(O(a^3\log(1/z))\). These are full-current and actual-gauge estimates. They are suitable for the microscopic product trial, but do not identify an optimal exponent or the stationary KPZ profile.
