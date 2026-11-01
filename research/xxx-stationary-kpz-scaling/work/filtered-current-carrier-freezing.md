# Freezing the carrier inside an actual chiral current average

Date: 2026-11-01. Status: analytic current-rectangle identity and quantitative temporal carrier estimate, not independently reviewed. No numerical computation was performed.

The large-radius Darboux rotation can be frozen inside the actual chiral Abel average of the Ishimori current, with a controlled error. The needed estimate follows from an exact current rectangle: the carrier's change under chiral time is the difference of two signed, time-integrated chiral currents. It therefore costs the square root of the averaging time, up to the existing fourth-root logarithm, rather than that time itself.

The absolute-source theorem in [the power-current calculation](power-current-decay.md) controls the remaining singular-current product. This proves an ordinary $L^2$ rotation bound for the actual filtered current and its commuting averages. Spatial independence and susceptibility still require their own estimates; they are not inferred from this temporal bound.

## Matching the carrier cut to the bond current

Use unit clocks and the bond conventions

\[
g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}},
\qquad
a_j=\frac{n_j+n_{j+1}}{1+n_j\cdot n_{j+1}},
\]

\[
An_j=g_j-g_{j-1},\qquad
Bn_j=a_{j-1}-a_j.
\tag{1}
\]

Let $T$ shift the index to the right, set $\partial=I-T^{-1}$, and denote the positive zero-rapidity transformation of radius $R\geq4$ by $\mathcal T_R$. Its future carrier is $M_{R,j}=N_{R,0}(T^jW)$. The exact vector exchange gives

\[
\mathcal T_Rn_j-n_j=R(M_{R,j+1}-M_{R,j}).
\]

For the bond $g_0$ put

\[
m_R=M_{R,1},\qquad b_R=Rm_R.
\]

Then $(\mathcal T_R-I)n_0=\partial b_R$. This is exactly the shared-cut carrier in the bond-current Darboux formula; no spatial cut is silently changed.

Commutation with $B$ and (1) imply

\[
\partial\left[Bb_R+(\mathcal T_R-I)a_0\right]=0.
\]

The bracket is an integrable translation-covariant vector. Iid shift ergodicity makes an index-invariant such vector constant, and its expectation is zero. Thus

\[
\boxed{Bb_R=-(\mathcal T_R-I)a_0.}
\tag{2}
\]

This identity can equally be obtained in integrated form before taking a generator derivative. All currents belong to $L^p$, $1<p<2$, and the selected coordinate equations hold there. If

\[
I_B(t)=\int_0^tG_B(u)a_0\,du,
\]

then

\[
\boxed{
R[G_B(t)m_R-m_R]=-(\mathcal T_R-I)I_B(t).
}
\tag{3}
\]

Both sides are genuine $L^2$ vectors: the [chiral current primitive](commuting-flow-current-gauge.md) gives $I_B(t)\in L^2$. Thus (3) does not assert that $Bm_R$ itself lies in the Hilbert generator domain.

## Square-root temporal carrier motion

The existing signed own-current estimate is

\[
\|I_B(t)\|_2^2\leq C|t|\sqrt{\log(e+|t|)},\qquad |t|\geq1,
\]

with a locally uniform finite bound on bounded intervals. Since $\mathcal T_R$ is an isometry, (3) proves

\[
\boxed{
\|G_B(t)m_R-m_R\|_2
\leq\frac C R\sqrt{|t|}\,[\log(e+|t|)]^{1/4},
\qquad |t|\geq1.
}
\tag{4}
\]

At bounded times the right side can be replaced by $C/R$. The unit-vector bound always gives an additional upper bound two. Integrating these estimates against the Abel weight yields

\[
\boxed{
\eta\int_0^\infty e^{-\eta t}
\|G_B(t)m_R-m_R\|_2\,dt
\leq\frac C{R\sqrt\eta}[\log(e/\eta)]^{1/4},
\qquad0<\eta\leq1.
}
\tag{5}
\]

The sign and the commutation in (3) matter. Bounding $Bm_R$ by an absolute current and integrating it directly would instead lose a full factor of the averaging time.

## The product commutator with the singular current

Let

\[
F_\eta=Q_\eta^Bg_0,
\qquad Q_\eta^B=\eta(\eta-B)^{-1},
\qquad O_m=2mm^{\mathsf T}-I.
\]

The exact [bond-current transformation](large-radius-bond-current.md) gives

\[
|\mathcal T_Rg_0-O_{m_R}g_0|
\leq\frac C R(1+|g_0|).
\tag{6}
\]

The absolute-current bound $\sup_{\eta\leq1}\|Q_\eta^B|g_0|\|_2<\infty$ from [the power-current theorem](power-current-decay.md) therefore proves

\[
\|\mathcal T_RF_\eta-Q_\eta^B(O_{m_R}g_0)\|_2\leq C/R.
\tag{7}
\]

The second term in (7) is not yet $O_{m_R}F_\eta$. Their difference is the actual temporal product commutator

\[
\eta\int_0^\infty e^{-\eta t}
[O_{G_B(t)m_R}-O_{m_R}]G_B(t)g_0\,dt.
\tag{8}
\]

Split the original source at amplitude $K\geq1$. The low-amplitude contribution to (8) has $L^2$ norm at most $CK$ times (5). For the high-amplitude part, the matrix difference is bounded and the absolute-source theorem allows arbitrary bounded matrix coefficients inside the time integral. Thus, with its fixed exponent $\theta>0$,

\[
\boxed{
\|\mathcal T_RF_\eta-O_{m_R}F_\eta\|_2
\leq C\left[
R^{-1}+
\frac{K[\log(e/\eta)]^{1/4}}{R\sqrt\eta}
+K^{-\theta}\right].
}
\tag{9}
\]

This keeps the product commutator explicit and uses the actual Abel average throughout. There is no assumption about independence of $m_R$, the current, or their time paths.

Put $d_\eta=[\log(e/\eta)]^{1/4}/\sqrt\eta$. Optimizing $K=(R/d_\eta)^{1/(1+\theta)}$ when $R\geq d_\eta$, and using the uniform norm bound otherwise, gives

\[
\boxed{
\|\mathcal T_RF_\eta-O_{m_R}F_\eta\|_2
\leq C\left[
R^{-1}+
\min\left\{1,
\left(\frac{[\log(e/\eta)]^{1/4}}{R\sqrt\eta}\right)^{\theta/(1+\theta)}
\right\}\right].
}
\tag{10}
\]

In particular the temporal carrier can be frozen whenever $R\sqrt\eta/[\log(e/\eta)]^{1/4}\to\infty$. A fixed critical ratio $R\sqrt\eta$ is outside this sufficient small-error regime.

## Commuting averages retain the bound

Let $P_k$ be a product of the positive-label averages $\mathcal M_{R_i}=(I+\mathcal T_{R_i})/2$, and put $H=P_kF_\eta$. Let $S\geq2\max(2,R_i)$ and use $m_S=M_{S,1}$ at the same bond cut. The same-input companion formula gives

\[
|\mathcal T_{R_i}m_S-m_S|\leq CR_i/S.
\]

Apply (10) after each word of the convex average and commute $\mathcal T_S$ past that word. The transported-carrier difference telescopes, while every word preserves the source's ordinary norm. Consequently

\[
\boxed{
\|\mathcal T_SH-O_{m_S}H\|_2
\leq E_\eta(S)+\frac C S\left(\sum_{i<k}R_i\right)\|F_\eta\|_2,
}
\tag{11}
\]

where $E_\eta(S)$ is the right side of (10). This part of the special-word structure survives for the actual temporally filtered current.

The absolute-source theorem also gives $\sup_{\eta\leq1}\|F_\eta\|_{2+\delta}<\infty$ for every fixed $0<\delta<2\theta$. The same holds for $H$ by contraction. Hölder and the reverse-martingale carrier displacement estimate in [the full-tail calculation](iterated-current-contraction.md) therefore imply, for any finite index interval of length $L$,

\[
\boxed{
\|(O_{m_S}-O_{m_{S,L}})H\|_2
\leq C_\delta\left[\frac{\sqrt L}{S}+\frac L{S^2}\right].
}
\tag{12}
\]

Here $m_{S,L}$ is the carrier at the far end of that interval, with the orientation of the interval chosen consistently. The estimate does not require independence from $H$.

## Remaining spatial step

Equations (11)–(12) supply the ordinary rotation input for a spatial source/detector argument. They do not make the distant carrier independent of a source that still depends on spins outside the retained block. A quantitative conditional approximation of $H$, with its spatial-fiber error controlled, is still required before applying the full-tail susceptibility contraction.

The current [repeated-carrier locality estimate](repeated-carrier-locality.md) bounds the conditional error of $F_\eta$ at fixed $\eta$ by a power of the block length with exponent $\theta/[2(\theta+2)]$, up to logarithms. This exponent is below one-half. Its direct dyadic conversion therefore does not give a uniformly small spatial-fiber tail: the factor $\sqrt L$ in that conversion cannot be dropped. The spatial $L^q$ density theorem in [the spectral note](filtered-current-spatial-spectrum.md) likewise permits a peak at zero momentum.

The gain here is the exact signed-current control of temporal carrier motion and the resulting actual filtered-source rotation estimate. A bounded susceptibility or a source-preserving cubic-scale current response still needs additional spatial cancellation or a stronger source-specific tail estimate.
