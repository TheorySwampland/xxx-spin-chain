# One-step two-carrier current overlap

Date: 2026-10-29. Status: exact finite-contact reduction and controlled one-step asymptotic, not independently reviewed. No numerical computation was performed.

Conjugating a scalar continuity current by a commuting boundary-spin transformation changes its density gauge. A single transformed current has unchanged norm, but its cross norm with the original can be much smaller. For the unprojected charge $Q_a=aX_{a-1/2}(a)$ and a zero-rapidity transformation of size $b$, the full zero-momentum cross norm has a controlled limit when $a,b\to\infty$ with $b/a\to\rho>0$:

\[
\boxed{
(\kappa_a^{\rm can},\theta_{b,0}\kappa_a^{\rm can})_0
\longrightarrow\frac18\gamma(\rho),
\qquad
\gamma(\rho)=1-2\int_{-1}^1
\frac{1-u^2}{2+\rho^2+2\rho u}\,du.
}
\tag{1}
\]

For example $\gamma(1)=-2+(5/4)\log5$. The result uses the full current and its spatially summed Gram. An exact two-contact property removes the potential long-range sum for this one-step calculation.

This is a result for the unprojected charge. The needed reflection-odd charge retains nontrivial cross terms between rapidities $+a$ and $-a$; their evaluation requires additional carrier data. Likewise, a geometric prediction for repeated transformations is not yet a uniform full-susceptibility theorem.

## Canonical scalar current as a boundary observable

For a target label $(a,\lambda)$, put

\[
D_a=a^2+\lambda^2,
\qquad c_a=a^2-\frac14,
\qquad v_a=\frac{\lambda}{D_a},
\qquad
C_a=\frac{a^2c_a}{D_a^2}.
\]

The canonical charge density is

\[
q_{a,x}=\frac a{D_a}\boldsymbol\sigma_x\cdot\boldsymbol B_{a,\lambda;x+1}.
\]

The endpoint identities in [the current calculation](slow-charge-current.md) give its exact physical continuity current,

\[
\boxed{
\kappa_{a,x}^{L}
=\ell_{a,x}+v_a q_{a,x+1},
\qquad
\ell_{a,x}=\frac{2a}{D_a}
\boldsymbol j_x\cdot\boldsymbol B_{a,\lambda;x+2}.
}
\tag{2}
\]

Here $\boldsymbol j_x=\boldsymbol S_x\times\boldsymbol S_{x+1}$. Indeed $iTq=(2a/D_a)\boldsymbol j_0\cdot B_{a,2}$, and $-i\tau_1T^\dagger q=v_aq_{a,1}$. The boundary carrier in $\ell_{a,x}$ lies strictly to the right of its physical bond. Thus $\ell_{a,x}$ is canonically anchored at $x$ and

\[
\|\ell_a\|_0^2=\|\ell_a\|_2^2=\frac12C_a,
\qquad (\ell_a,q_a)_0=v_aC_a.
\tag{3}
\]

The density gauge identity from [the two-carrier RLL construction](two-carrier-gauge-algebra.md) implies $\theta_{b,0}q_a=q_a$ in the zero-momentum quotient. Since $\theta$ is an isometry there, (2)–(3) give the exact separation

\[
\boxed{
(\kappa_a^L,\theta_{b,0}\kappa_a^L)_0
=(\ell_a,\theta_{b,0}\ell_a)_0+3v_a^2C_a.
}
\tag{4}
\]

Thus the density term need not be discarded as an uncontrolled small correction.

## Independent sequential cut and finite trace

At a cut just after physical sites $0,1$, use the exact product factors

\[
S_a\mapsto B_{a,\lambda;2},
\qquad
S_b\mapsto\theta_{a,\lambda}(B_{b,0;2}).
\]

They commute and have the independent normalized auxiliary trace. Let $R=R_{ab}(\zeta)$, $\zeta=\lambda$, be the fused rational intertwiner. In these factors, the original zero-rapidity $b$ carrier and the transformed $a$ carrier are respectively $RS_bR^\dagger$ and $RS_aR^\dagger$. For every operator $Z$ on the two retained physical sites and the target auxiliary factor,

\[
\boxed{
\theta_{b,0}(Z)
=R W_b^\dagger ZW_bR^\dagger,
\qquad
W_b=U_{0,b}U_{1,b},
\qquad U_{x,b}=\frac{1/2+\boldsymbol\sigma_x\cdot S_b}{b}.
}
\tag{5}
\]

This is an equality after the product-cut embedding. It is not a replacement of correlated original carriers by independent ones: independence belongs to the sequential cut, and $R$ implements the change of cut coordinates.

Define $L_a=(2a/D_a)\boldsymbol j_0\cdot S_a$ in the finite algebra. The same-site cross norm is exactly

\[
\boxed{
H_{ab}^{(0)}
=\operatorname{tr}_{0,1,a,b}
\big[L_a R W_b^\dagger L_aW_bR^\dagger\big].
}
\tag{6}
\]

The trace is normalized over every factor. It is a finite matrix expression with two physical qubits and two auxiliary spins.

## Exact two-contact property

At zero outer rapidity, the two-site unitary $W_b$ is invariant under spin time reversal. The physical current is time-reversal even. Therefore

\[
\operatorname{tr}_{0,1}(W_b^\dagger\boldsymbol j_0W_b)=0.
\tag{7}
\]

For an algebraic explanation, the left side is a Hermitian SU(2) vector in one irreducible spin-$b-1/2$ auxiliary algebra, hence a real multiple of $S_b$. That vector is time-reversal odd, whereas the expression being traced is even. Its coefficient must vanish.

Since $S_a$ commutes with $W_b$ and $R$ does not act on the physical sites, (5)–(7) imply

\[
\mathbb E_{\{0,1\}}\theta_{b,0}(\ell_{a,0})=0.
\]

For $x\geq2$, $\ell_{a,x}$ acts trivially at sites $0,1$. For $x<0$, its leftmost nonidentity Pauli factor lies strictly before the support of $\theta_{b,0}(\ell_{a,0})$. Hence

\[
\boxed{
(\ell_a,\theta_{b,0}\ell_a)_0
=H_{ab}^{(0)}+H_{ab}^{(1)},
\qquad
H_{ab}^{(1)}=\tau(\ell_{a,1}\theta_{b,0}(\ell_{a,0})).
}
\tag{8}
\]

This exhausts the complete spatial sum. A finite expression for the second contact uses three physical sites and a cut at site three. Put

\[
L_{a,1}=\frac{2a}{D_a}\boldsymbol j_1\cdot S_a,
\qquad
L_{a,0}=\frac{2a}{D_a}
\boldsymbol j_0\cdot(U_{2,a}^\dagger S_aU_{2,a}),
\]

\[
W_b^{[3]}=U_{0,b}U_{1,b}U_{2,b}.
\]

Then

\[
\boxed{
H_{ab}^{(1)}
=\operatorname{tr}_{0,1,2,a,b}
\big[L_{a,1}R(W_b^{[3]})^\dagger
L_{a,0}W_b^{[3]}R^\dagger\big].
}
\tag{9}
\]

It also has a simple uniform bound. The output-spin identity gives

\[
\mathbb E_0\theta_b(\sigma_0)=\frac{2}{b^2}B_{b,1},
\]

and the cut commutant makes this boundary spin commute with the remaining output observables. Consequently

\[
\mathbb E_0\theta_b(\ell_{a,0})
=\frac a{D_ab^2}
(B_{b,1}\times\theta_b\boldsymbol\sigma_1)
\cdot\theta_b B_{a,2}.
\tag{10}
\]

Using the bounded spin norms, its operator norm is at most $6a^2/(D_ab)$. Equations (3) and (10) prove

\[
\boxed{|H_{ab}^{(1)}|\leq C/b}
\tag{11}
\]

with an absolute constant, uniformly in the target label. This bound is sufficient for the common large-spin limit.

## Exact fused-R trace

The leading same-site term can be evaluated without assuming a global semiclassical limit for the fused $R$ matrix. In the independent auxiliary product trace, put

\[
\Omega=S_a\cdot S_b,
\qquad c_a=a^2-\frac14,\quad c_b=b^2-\frac14,
\]

and define the zero-rapidity quantum rotation tensor

\[
O_b^{\alpha\beta}
=\left(-1+\frac1{2b^2}\right)\delta_{\alpha\beta}
+\frac{\{S_b^\alpha,S_b^\beta\}}{b^2}.
\tag{12}
\]

Then the exact finite-spin identity is

\[
\boxed{
\operatorname{tr}_{a,b}
\left[(R^\dagger S_aR)\cdot(O_bS_a)\right]
=c_a-\frac{\zeta^2+a^2}{b^2}\kappa_{ab}(\zeta).
}
\tag{13}
\]

Here $\kappa$ is the proved finite kernel in [the Racah note](mixed-spin-kernel.md).

One derivation uses only adjacent total-spin blocks. The normalized squared vector matrix element between total auxiliary spins $r-1$ and $r$ is

\[
t_r:=\sum_\alpha\operatorname{tr}_{a,b}
(P_rS_a^\alpha P_{r-1}S_a^\alpha)
=\frac{[r^2-(a-b)^2][(a+b)^2-r^2]}{16ab\,r}.
\tag{14}
\]

This reduced matrix element follows from the diagonal identity
$P_JS_aP_J=[J(J+1)+c_a-c_b]P_JJ/[2J(J+1)]$ and the sum rule $\sum_\alpha(S_a^\alpha)^2=c_aI$: the latter gives a two-neighbor recurrence for $t_r$, and substitution of (14) satisfies it with zero endpoint values. The $J=0$ diagonal block is zero.

The fused phase ratio on this edge is $(\zeta-ir)/(\zeta+ir)$, with cosine $(\zeta^2-r^2)/(\zeta^2+r^2)$. Therefore

\[
T_0:=\operatorname{tr}_{a,b}[(R^\dagger S_aR)\cdot S_a]
=c_a-4\sum_rt_r\frac{r^2}{\zeta^2+r^2}
=c_a-\kappa_{ab}(\zeta).
\tag{15}
\]

On the same edge, the sum of the two eigenvalues of $\Omega$ is $r^2-c_a-c_b$. The weighted trace is consequently

\[
\operatorname{Re}\operatorname{tr}_{a,b}
\left[\Omega\sum_\alpha(R^\dagger S_a^\alpha R)S_a^\alpha\right]
=-\frac23c_ac_b
+\frac{\zeta^2+c_a+c_b}{2}\kappa_{ab}(\zeta).
\tag{16}
\]

The remaining sum uses $\sum_r4t_rr^2=(4/3)c_ac_b$, or the leading large-$\zeta$ coefficient of the finite kernel. Finally $R$ commutes with $S_a+S_b$ and $\Omega$, and $\operatorname{tr}\Omega^2=c_ac_b/3$. Substitution of (15)–(16) into (12) proves (13).

## Controlled local rotation and full one-step asymptotic

The exact one-site conjugation is

\[
U_{x,b}^\dagger\sigma_x^\alpha U_{x,b}
=\frac{2S_b^\alpha}{b^2}
+\sum_\beta O_b^{\alpha\beta}\sigma_x^\beta.
\tag{17}
\]

Conjugating the normalized auxiliary spin by the same gate changes it in operator norm by $O(1/b)$, by total physical–auxiliary spin conservation. The entries of (12) are bounded quadratic polynomials in $S_b/b$. Thus conjugation of those entries by the second physical gate costs $O(1/b)$ as well. The classical rotation identity for a cross product remains valid up to $O(1/b)$, because the normalized spin commutators are $O(1/b)$ and its Casimir differs from one by $O(b^{-2})$. Applying these facts to the two physical gates gives

\[
\boxed{
W_b^\dagger j_0^\alpha W_b
=\sum_\beta O_b^{\alpha\beta}j_0^\beta
+O_{\rm op}(b^{-1}).
}
\tag{18}
\]

The error bound has an absolute constant. Multiplication by the normalized target auxiliary spin remains uniformly bounded, and conjugation by $R$ preserves that bound. Since $\tau(j^\alpha j^\beta)=\delta_{\alpha\beta}/8$, equations (6), (13), and (18) yield

\[
H_{ab}^{(0)}
=\frac{C_a}{2}
\left[1-\frac{\zeta^2+a^2}{b^2c_a}\kappa_{ab}(\zeta)\right]
+O(b^{-1}).
\]

Adding the exact density term (4) and the nearest contact (11) proves the full susceptibility statement

\[
\boxed{
(\kappa_a^L,\theta_{b,0}\kappa_a^L)_0
=\frac{C_a}{2}
\left[1-\frac{\lambda^2+a^2}{b^2c_a}\kappa_{ab}(\lambda)\right]
+3v_a^2C_a+O(b^{-1}).
}
\tag{19}
\]

No physical-time average or projected-current norm enters this formula.

Take $\lambda=a$ and $b/a\to\rho>0$. The exact kernel's Riemann sum gives (1). Equivalently,

\[
\boxed{
\gamma(\rho)
=-\frac2{\rho^2}
+\frac{\rho^4+4}{4\rho^3}
\log\frac{\rho^2+2\rho+2}{\rho^2-2\rho+2}.
}
\tag{20}
\]

In particular

\[
\gamma(1)=-2+\frac54\log5,
\qquad
\gamma(\rho)=-\frac13+\frac25\rho^2+O(\rho^4)
\quad(\rho\downarrow0),
\]

and $\gamma(\rho)\to1$ as $\rho\to\infty$. For the average of the original and once-transformed canonical current,

\[
\left\|\frac{\kappa_a^L+\theta_{b,0}\kappa_a^L}{2}\right\|_0^2
\longrightarrow\frac{1+\gamma(\rho)}{16}.
\tag{21}
\]

This is a genuine coherent-gauge improvement for suitable ratios, but it is still an order-one norm.

## Reflection-odd charge and repeated transformation

Let $q_\pm=(q_{a,+a}\pm q_{a,-a})/2$. Its odd canonical current is

\[
\kappa_-^L=\ell_-+v_aq_+.
\]

The same charge invariance and endpoint overlap give the exact reduction

\[
\boxed{
(\kappa_-^L,\theta_{b,0}\kappa_-^L)_0
=(\ell_-,\theta_{b,0}\ell_-)_0
+2v_a^2C_-+v_a^2C_+.
}
\tag{22}
\]

The finite-contact argument still holds. However $\ell_-$ contains both target rapidities, so its same-site trace includes $\tau(B_{a,+a}\,\theta_bB_{a,-a})$. The two-carrier trace (13) does not evaluate this mixed expression; a three-carrier cut is required. The overlap between the two original target carriers remains order one on this scale, so it cannot be discarded by halving the unprojected answer.

Repeated transformations have a useful exact finite same-site channel, described in the parent two-carrier gauge construction. Their sequential cut introduces independent fresh auxiliary $b$ factors, and the retained algebra of two physical spins plus the target spin has a six-dimensional SU(2)-scalar commutant. This gives a concrete finite-channel route to same-site autocorrelations along the transformation sequence.

At the classical leading-current level, a product-cut collision gives the conditional vector coefficient $\gamma$ in (20), suggesting geometric correlations. This remains a local collision calculation. For two or more transformations, tracing the physical prefix can leave chirality involving three auxiliary factors; the exact two-contact property (8) therefore does not follow by iteration. A proof uniform in the number of transformations must control those spatial contributions before using a channel eigenvalue or an $n^{-1}$ averaging law for the full susceptibility current.

The one-step result proves a nontrivial overlap reduction in a gauge class not covered by the earlier endpoint and one-cut obstructions. It does not yet establish the required $O(C_{a,-}/a^2)$ odd-current bound or its finite-momentum locality estimate.
