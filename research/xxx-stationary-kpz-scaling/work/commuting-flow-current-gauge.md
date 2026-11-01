# A commuting-flow current gauge and a positive spectral filter

Date: 2026-11-01. Status: exact two-flow current identity, Hilbert-space primitive bound, and uniform spin-resolvent comparison for the selected critical hierarchy, not independently reviewed. No numerical computation was performed.

The selected chiral flow provides an actual temporal current gauge for the Ishimori flow. Its primitive is square integrable even though both instantaneous currents have infinite variance. The same construction gives a positive spectral filter that removes high chiral frequencies while preserving every physical-spin packet correlation under arbitrarily long Ishimori evolution.

For packet length $\delta^{-2}$, the later [chiral Euler filter theorem](chiral-euler-filter.md) gives the sharp source-preserving condition

\[
\frac{\kappa\delta^2}{\eta_\delta}\longrightarrow0.
\tag{1}
\]

This comparison is uniform in the Ishimori time and Laplace parameter, including the desired $\delta^{-3}$ time. The direct point-current proof below retains its independent bound with a square-root logarithm; the proved chiral Euler theorem removes that logarithm from the admissible window and evaluates the contact loss at a fixed Euler-scale width. Neither comparison proves that the filtered complementary source has width $\delta^3$.

## Two currents and their closed time form

Let $U_t$ and $V_s$ be the actual commuting stationary groups constructed in [the twist hierarchy](twist-hierarchy.md), with both clocks multiplied by the same $\kappa>0$. Write their generators as $\mathsf A$ and $\mathsf B$. For the right bond define

\[
g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}},
\qquad
a_j=\frac{n_j+n_{j+1}}{1+n_j\cdot n_{j+1}}.
\]

Then

\[
\mathsf A n_j=\kappa(g_j-g_{j-1}),
\qquad
\mathsf B n_j=\kappa(a_{j-1}-a_j).
\tag{2}
\]

Both currents are centered, belong to every $L^p$ for $p<2$, and fail to belong to $L^2$. Their exact radial relations are

\[
a_j\cdot g_j=0,
\qquad |a_j|^2=1+|g_j|^2,
\]

\[
\mathbb P(|g_j|>R)=\frac1{1+R^2},
\qquad
\mathbb P(|a_j|>R)=R^{-2}\quad(R\geq1).
\tag{3}
\]

Commutation on the smooth local coordinate paths gives

\[
\mathsf A a_j+\mathsf B g_j
=\mathsf A a_{j-1}+\mathsf B g_{j-1}.
\]

Each side is a local rational vector function of finitely many spins. A local function equal to all its lattice translates on the no-antipodal configuration domain is constant: disjoint translates can vary independently. Global rotational covariance forces the constant vector to vanish. Therefore the exact pathwise current identity is

\[
\boxed{\mathsf A a_j=-\mathsf B g_j.}
\tag{4}
\]

The differentiated currents in (4) are not being asserted to lie in $L^1$ or in a Hilbert-space generator domain. The safe form is an integrated rectangle identity that can be proved without constructing a jointly smooth two-parameter sample path. Define the Bochner integrals initially in $L^p$, $1<p<2$,

\[
I_A(t)=\int_0^tU_r g_j\,dr,
\qquad
I_B(s)=\int_0^sV_r a_j\,dr.
\]

Then

\[
\boxed{
(U_t-I)I_B(s)=-(V_s-I)I_A(t).
}
\tag{5}
\]

Here is a direct proof on the actual selected probability space. Let $F_j$ be the sum of the two sides of (5), moved to the left. The two integrated spin continuity equations in (2) give

\[
\kappa(F_j-F_{j-1})
=-(U_t-I)(V_s-I)n_j+(V_s-I)(U_t-I)n_j=0.
\]

The equality uses the proved commutation of the selected groups. The family $F_j$ is translation covariant, so $F_0$ is an invariant $L^p$ function under the iid spatial shift. Ergodicity makes it constant, and its mean is zero by stationarity and the centering of both currents. Hence $F_j=0$. This proof neither exchanges an unintegrable current derivative with expectation nor assumes absence of singularities over an entire two-dimensional time rectangle.

## A square-integrable chiral primitive

The current regularization in [the long-time current note](regularized-current-resolvent.md) applies to $a_j$ under the $B$ flow as well. Here are the required inputs. The product sphere law is stationary, disjoint bonds are independent, and the two parity classes of bonds can be treated separately. Centered truncation of (3) gives

\[
\left\|\frac1N\sum_{r=1}^Na_r\right\|_p
\leq C_p\sqrt{\frac{\log(e+N)}N},
\qquad 1<p<2.
\tag{6}
\]

The adjacent currents need not be independent. Splitting into even and odd bonds is enough for (6); the vector truncation is centered by simultaneous spin inversion.

Put

\[
P_N=\frac1\kappa\sum_{r=1}^N
\left(1-\frac{r-1}N\right)n_r.
\]

The chiral continuity equation gives the exact primitive approximation

\[
\mathsf B P_N=a_0-\frac1N\sum_{r=1}^Na_r.
\tag{7}
\]

The potential is a sum of independent bounded spins, so it has Gaussian tails of width $\sqrt N/\kappa$. The same holds for $V_sP_N$ by stationarity. Integrating (7), bounding the remainder by $|s|$ times (6), and choosing $N$ separately at each tail threshold gives the same tail optimization as in the cited current note. Restoring the clock yields

\[
\boxed{
\|I_B(s)\|_2^2
\leq \frac{C|s|}{\kappa}
\sqrt{\log(e+\kappa|s|)},
\qquad \kappa|s|\geq1.
}
\tag{8}
\]

There is also a locally uniform finite $L^2$ bound on compact $s$ intervals. The current cocycle identity gives its continuous Hilbert-space version, exactly as for $I_A$. The analogous bound holds for $I_A(t)$ after its current and clock normalization. Consequently (5) is an equality of genuine Hilbert-space vectors.

For $0<\eta\leq\kappa$, define

\[
b_\eta=(\eta-\mathsf B)^{-1}a_j
=\eta\int_0^\infty e^{-\eta s}I_B(s)\,ds.
\tag{9}
\]

The first expression is initially the $L^p$ resolvent; integration by parts gives the second. Equation (8) and Minkowski's inequality prove

\[
\boxed{
b_\eta\in L^2,
\qquad
\|b_\eta\|_2^2
\leq\frac{C}{\kappa\eta}
\sqrt{\log(e+\kappa/\eta)}.
}
\tag{10}
\]

It is not necessary for $a_j$ itself to have a finite variance.

## Exact Ishimori current gauge

Let

\[
Q_\eta=\eta(\eta-\mathsf B)^{-1}.
\tag{11}
\]

It is a contraction on every $L^p$ under consideration and commutes with $U_t$. Integrate (5) against $\eta e^{-\eta s}\,ds$ and use (9). This gives

\[
\boxed{
(U_t-I)b_\eta=(I-Q_\eta)I_A(t).
}
\tag{12}
\]

Dividing by $t$ in $L^p$ proves that $b_\eta$ is in the $L^p$ domain of $\mathsf A$ and

\[
\boxed{
g_j-Q_\eta g_j=\mathsf A b_\eta.
}
\tag{13}
\]

This is an actual current gauge, with a controlled square-integrable primitive. It does not assert $Q_\eta g_j\in L^2$, nor that $b_\eta$ is in the $L^2$ domain of $\mathsf A$.

There is a positive Hilbert-space version without either extra assertion. Let

\[
J_z=z\int_0^\infty e^{-zt}I_A(t)\,dt\in L^2,
\qquad z>0.
\]

It is the $A$-resolvent regularization of the instantaneous current. Laplace integration of (12) gives

\[
\boxed{
(I-Q_\eta)J_z
=\mathsf A(z-\mathsf A)^{-1}b_\eta.
}
\tag{14}
\]

For a skew-adjoint generator, the Abel multiplier satisfies

\[
Q_\eta^*Q_\eta+(I-Q_\eta)^*(I-Q_\eta)=I.
\]

Therefore

\[
\boxed{
\|J_z\|_2^2
=\|Q_\eta J_z\|_2^2
+\|\mathsf A(z-\mathsf A)^{-1}b_\eta\|_2^2.
}
\tag{15}
\]

This exact positive decomposition separates the chiral-filtered current response from the removed part. Equation (10) bounds the latter, since $\|\mathsf A(z-\mathsf A)^{-1}\|\leq1$. It supplies no additional small upper bound for the first term on the KPZ scale.

## Physical-spin filter window

For summable packet coefficients $f_j$ with summable differences, let

\[
S_f=\sum_jf_jn_j,
\qquad \Delta f_j=f_j-f_{j+1}.
\]

The chiral continuity equation in (2) gives $\mathsf B S_f=-\kappa\sum_j\Delta f_j a_j$ in $L^p$. Apply its resolvent and use (9):

\[
\boxed{
(I-Q_\eta)S_f
=\kappa\sum_j\Delta f_j b_{\eta,j}.
}
\tag{16}
\]

Here $b_{\eta,j}$ is the translate of the cut primitive. Its ordinary Hilbert norm, not a translation-summed susceptibility norm, is controlled by (10). Thus

\[
\boxed{
\|(I-Q_\eta)S_f\|_2^2
\leq\frac{C\kappa}{\eta}
\sqrt{\log(e+\kappa/\eta)}\,
\|\Delta f\|_{\ell^1}^2.
}
\tag{17}
\]

For $f_{\delta,j}=\delta f(\delta^2j)$ with a fixed Schwartz profile, $\|\Delta f_\delta\|_{\ell^1}\leq C_f\delta$. Hence

\[
\boxed{
d_{\delta,\eta}:=\|(I-Q_\eta)S_{f_\delta}\|_2^2
\leq C_f\frac{\kappa\delta^2}{\eta}
\sqrt{\log(e+\kappa/\eta)}.
}
\tag{18}
\]

For example $\eta_\delta=\delta^{2-\epsilon}$ with any fixed $0<\epsilon<2$ obeys (1), after fixing the clock. Bound (18) uses only the actual point-current estimate and is independent of the later Euler theorem.

There is now a stronger source estimate. Put $N=\delta^{-2}$ and $b=N\eta/\kappa$. The [Euler filter theorem](chiral-euler-filter.md) proves, for $b\geq1$,

\[
\boxed{
\|(I-Q_\eta)S_{f_\delta}\|_2
\leq C_f\left[
[\log(e+N)]^{-1/8}+b^{-1}+e^{-b}\right].
}
\tag{18a}
\]

Thus (1) suffices without the logarithm in (18). For a nonzero fixed packet it is also necessary for this source error to vanish. At $\eta=\alpha\kappa/N$ with fixed $\alpha>0$, the filtered profile is instead $\alpha(\alpha-2\partial_x)^{-1}f$; with the summed vector norm used here, the lost positive contact is $\int 4p^2(\alpha^2+4p^2)^{-1}|\widehat f(p)|^2\,dp$. It is strictly positive. These statements retain the selected physical spin source and follow from the proved continuous chiral Euler limit.

Because the two groups commute, the spin packet has a joint positive spectral measure in their self-adjoint generators. Equivalently one can use that $Q_\eta$ and $I-Q_\eta^*Q_\eta$ commute with $U_t$. The positive multiplier $I-Q_\eta^*Q_\eta=(I-Q_\eta)^*(I-Q_\eta)$ then gives the uniform autocovariance bound

\[
\boxed{
\left|
\langle S_{f_\delta},U_tS_{f_\delta}\rangle
-\langle Q_\eta S_{f_\delta},U_tQ_\eta S_{f_\delta}\rangle
\right|
\leq d_{\delta,\eta},
\qquad t\in\mathbb R.
}
\tag{19}
\]

The corresponding positive resolvent comparison is

\[
\boxed{
0\leq
z\operatorname{Re}\langle S_{f_\delta},(z-\mathsf A)^{-1}S_{f_\delta}\rangle
-z\operatorname{Re}\langle Q_\eta S_{f_\delta},(z-\mathsf A)^{-1}Q_\eta S_{f_\delta}\rangle
\leq d_{\delta,\eta},
\quad z>0.
}
\tag{20}
\]

Mixed packets obey the same comparison with error at most $\sqrt{d_{f,\delta,\eta}d_{g,\delta,\eta}}$, by Cauchy–Schwarz in the positive removed subspace. These estimates are uniform even when $t$ and $z^{-1}$ grow faster than any prescribed power of $\delta^{-1}$.

In particular the original selected-chain KPZ-scale spin resolvent can be studied with the chiral-filtered physical source whenever (1) holds. This removes a specified portion of the joint spectrum with a proved error; it does not identify the remaining $A$-frequency distribution.

## Filtered compensated source

Let $X_\delta$ be a compensated transported packet from [the positive current calculation](compensated-source-current.md), at fixed rescaled label and regulator. Its norm is uniformly bounded and its static physical contact is explicit. The filtered trial $Q_{\eta_\delta}X_\delta$ obeys

\[
\|Q_{\eta_\delta}X_\delta\|_2\leq\|X_\delta\|_2.
\]

Furthermore,

\[
\boxed{
\left|
\langle S_{f_\delta},Q_{\eta_\delta}X_\delta\rangle
-\langle S_{f_\delta},X_\delta\rangle
\right|
\leq\sqrt{d_{\delta,\eta_\delta}}\,\|X_\delta\|_2.
}
\tag{21}
\]

Indeed move $Q_\eta^*-I$ to the physical packet; its norm equals that of $(Q_\eta-I)S_{f_\delta}$ by spectral calculus. Thus (1) preserves the physical source contact even if the filter changes the nonlinear part of $X_\delta$ substantially. No approximation $Q_\eta X_\delta\approx X_\delta$ is required.

The next positive-response target can therefore be posed on these genuine filtered trials. One must bound their $A$-regularized complementary force at frequency $z\asymp\delta^3$, with a width $\eta_\delta$ satisfying (1). Commutation allows $Q_\eta$ to pass through the actual $A$ resolvent. The static high-harmonic obstruction in [the force calculation](compensated-source-force.md) does not rule out this temporal filtering, but neither (13) nor the signed generator kernel bounds the remaining response.

## A local limitation of chiral smoothing

There is no automatic two-spin regularization theorem for $Q_\eta g_j$. To see the issue, isolate the oriented chiral bond vector field on a pair $a,b$:

\[
\dot a=-\kappa\frac{b-(a\cdot b)a}{1+a\cdot b},
\qquad
\dot b=\kappa\frac{a-(a\cdot b)b}{1+a\cdot b}.
\]

It rotates both spins about the axis $g=a\times b/(1+a\cdot b)$ with angular velocity $-\kappa g$, and leaves that vector $g$ exactly invariant. On a two-site periodic chain the full chiral field vanishes while $g$ has infinite variance. This finite model is not a counterexample for the selected infinite flow; it demonstrates why commutation and an internal pair rotation alone do not prove $Q_\eta g\in L^2$. Any such estimate for the infinite chain must retain the exterior spins or another genuine dynamical mechanism.

The present result is the square-integrable primitive, the exact positive decomposition (15), and the uniform physical-source comparisons (19)–(21). The required filtered complementary response and the stationary KPZ profile remain unproved.

There is a separate exact benchmark for this smoothing mechanism. The [twist-character spectral theorem](twist-invariant-spectrum.md) gives a radial joint $A/B$ measure for a globally rotation-invariant twist character $f$. If its first radial moment is finite, it proves $\|\eta(\eta-\mathsf B)^{-1}\mathsf Af\|_2^2\leq C_f\eta$ for the actual flow. Centered bond energies satisfy that hypothesis. The vector spin current retains the temporal frame and is not covered by that scalar-sector theorem.
