# A compensated source current and a positive packet estimate

Date: 2026-11-01. Status: exact spatial martingale decomposition and positive temporal bound for the selected stationary Ishimori flow, not independently reviewed. No numerical computation was performed.

The compensated transported source has an exact three-level spatial martingale generator. Combining neighboring levels cancels the terms of order $\delta$ on the giant scale. The resulting current has a controlled positive regularization of order $\delta^2\sqrt{\log(1/\delta)}$. For an actual smooth physical packet $X_\delta$ made from these sources, this gives

\[
\boxed{
\|U_T X_\delta-X_\delta\|_2^2
\leq C\left[
T^2\delta^4\log(e/\delta)
+(T\delta^{7/3})^{4/3}\right].
}
\tag{1}
\]

In particular the packet is frozen whenever $T_\delta\delta^2\sqrt{\log(1/\delta)}\to0$. This is a full-source estimate in the physical spin Hilbert space, beyond the signed weak generator form. It does not control the desired time $T\asymp\delta^{-3}$.

## Source and filtration

Use the stationary iid Ishimori chain with clock $\kappa>0$, and right-bond current

\[
\mathsf A n_j=\kappa(g_j-g_{j-1}),
\qquad g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}}.
\]

For real $\lambda$ and $0<\zeta<1$, set

\[
c=1+\lambda^2,\quad
\beta=\frac{2\lambda}{c},\quad q=\frac2c,\quad
\rho=1-\frac4{3c},\quad d_0=1-\zeta\rho,
\]

\[
R(n)v=(1-q)v-\beta n\times v+q(n\cdot v)n,
\qquad M(n)=R(n)-\rho I.
\tag{2}
\]

Thus $R(n)=\operatorname{Ad}(C(n)^\dagger)$ in [the transported-source convention](transported-current-drift.md). Write $R_{j,r}=R(n_j)\cdots R(n_{j+r-1})$, with $R_{j,0}=I$, and define

\[
V_j=\sum_{r\geq0}\zeta^rR_{j,r}n_{j+r},
\qquad
W_j=V_j-\zeta\rho V_{j+1}
=n_j+\zeta M(n_j)V_{j+1}.
\tag{3}
\]

Let $\mathcal F_j=\sigma(n_j,n_{j+1},\ldots)$. Because $\mathbb E_nM(n)=0$,

\[
\mathbb E[W_j\mid\mathcal F_{j+1}]=0.
\tag{4}
\]

Call an $\mathcal F_j$-measurable random vector with this conditional mean a reverse martingale difference anchored at $j$, and denote its space by $\mathcal D_j$. Distinct such levels are orthogonal whenever the vectors lie in $L^2$.

The first-spin projection is $P_1W_j=n_j$. At fixed parameters, $V_j,W_j$ are bounded and belong to the generator domain in every $L^p$, $1<p<2$, by the graph-norm Abel construction in [the current-contact note](transported-current-drift.md). All identities below are initially in these spaces. No $L^2$ generator domain is assumed.

## Three generator levels

Define the following two boundary components:

\[
\ell_{j+1}
=-\kappa\left[g_j+\zeta\,D R(n_{j+1})[g_j]V_{j+2}\right],
\tag{5}
\]

\[
\tau_j
=-\kappa\zeta\beta W_j
-\kappa\zeta^2q\rho\,n_j\times V_{j+1}.
\tag{6}
\]

Both are anchored at $j$. In (5), condition on the entire future beginning at $j+1$ and integrate the fresh $n_j$. The current has zero azimuthal mean, and the differential is linear in that current. Thus $\mathbb E[\ell_{j+1}\mid\mathcal F_{j+1}]=0$. Equation (6) is centered for the same reason as (4).

More specifically,

\[
\ell_j
=\mathsf A V_j-\mathbb E[\mathsf A V_j\mid\mathcal F_j],
\qquad
\tau_{j+1}=\mathbb E[\mathsf A W_j\mid\mathcal F_{j+1}].
\tag{7}
\]

The first identity is just the left-bond contribution to the derivative of $V_j=n_j+\zeta R(n_j)V_{j+1}$. For the second, only the bond $(j,j+1)$ remains after integrating $n_j$. If $a,b$ are independent sphere spins and $g=a\times b/(1+a\cdot b)$, direct angular integration gives

\[
\mathbb E_a D R(a)[g]=0,\qquad
\mathbb E_aM(a)g=\beta b,
\]

\[
\mathbb E_aM(a)D R(b)[g]
=\beta M(b)+q\rho[b]_\times.
\tag{8}
\]

For example, the last matrix has symmetric part $\beta q(bb^{\mathsf T}-I/3)$ and antisymmetric part $-q(1-q/3)[b]_\times$, which is exactly the right side. These integrals use only the finite first moment of $g$.

The generator depends on no spin to the left of $j-1$. Also $\mathbb E[\mathsf A W_j\mid\mathcal F_{j+2}]=0$: integrate the two boundary spins, use the invariant pair area measure for the boundary bond, and commute the remaining future derivatives with the zero conditional mean in (4). Equivalently, this follows directly from (6). Therefore

\[
\boxed{\displaystyle
\mathsf A W_j=\ell_j+m_j+\tau_{j+1},
\qquad
\ell_j\in\mathcal D_{j-1},\quad m_j\in\mathcal D_j,
\quad\tau_{j+1}\in\mathcal D_{j+1}.}
\tag{9}
\]

This is a decomposition of the full generator vector in $L^p$, not only its pairing with the original source family. In particular the singular left component is retained; [the complementary-force calculation](compensated-source-force.md) describes its additional angular harmonics.

## Exact cancellation at one anchor

Introduce the transported current sum

\[
K_j=\sum_{r\geq0}\zeta^rR_{j,r}g_{j+r}.
\tag{10}
\]

The series converges in every $L^p$, $p<2$, at fixed $\zeta$. The differentiated Lax equation in [the transported-source time law](transported-source-time-law.md), summed with the geometric weights, gives

\[
F_j:=\mathbb E[\mathsf A V_j\mid\mathcal F_j]
=-\kappa q\,n_j\times V_j+\kappa\beta n_j
+\kappa(1-\zeta)(K_j-\beta V_j).
\tag{11}
\]

For clarity, the endpoint identity used here is $\mathcal J_{j+r+1}=\kappa R(n_{j+r})^{-1}g_{j+r}-\kappa\beta n_{j+r}$. Its transported geometric average is $\kappa(1-\zeta)(K_j-\beta V_j)$. The left temporal connection has conditional mean $\kappa n_j/c$, yielding the first term of (11).

By (7)–(9),

\[
m_j=F_j-\zeta\rho F_{j+1}
-\zeta\rho\ell_{j+1}-\tau_{j+1}.
\]

Combine all three contributions that land at the same anchor:

\[
\mathcal G_j:=\ell_{j+1}+m_j+\tau_j.
\]

Substitute (6), (11), $V_j=n_j+\zeta R(n_j)V_{j+1}$, and $K_j=g_j+\zeta R(n_j)K_{j+1}$. The matrix identity

\[
q[n]_\times(R(n)+\zeta\rho I)
+\beta(R(n)-\zeta\rho I)
=(1-\zeta\rho)(\beta I-q[n]_\times)
\tag{12}
\]

then cancels the unsuppressed terms. The result is

\[
\boxed{
\mathcal G_j
=d_0\ell_{j+1}
+\kappa q\zeta d_0\,n_j\times V_{j+1}
+\kappa(1-\zeta)
\left[g_j+\zeta M(n_j)K_{j+1}\right].
}
\tag{13}
\]

Every term is individually anchored at $j$. This fact will allow a positive norm estimate after truncation. The factors $d_0$ and $1-\zeta$ in (13) result from the neighboring-source cancellation; they are absent in the separate bound on a single generator component.

For any summable scalar packet coefficients $f_j$,

\[
\boxed{
\mathsf A\sum_j f_jW_j
=\sum_j\left[
f_j\mathcal G_j+(f_{j+1}-f_j)\ell_{j+1}
+(f_{j-1}-f_j)\tau_j\right].
}
\tag{14}
\]

Each bracket is a reverse martingale difference at $j$. Formally taking $f_j=e^{ikj}$ replaces the right side's anchored coefficient by

\[
(e^{ik}-\zeta\rho)\ell_{j+1}
+\kappa q\zeta d_0 n_j\times V_{j+1}
+\kappa(1-\zeta)[g_j+\zeta M(n_j)K_{j+1}]
+(e^{-ik}-1)\tau_j.
\tag{15}
\]

Equation (15) is only a useful notation for the anchor of the Fourier sum. The physical packet formula (14) is the Hilbert-space statement used below.

## Current truncation and its mean

The iid bond current has exact tail $\mathbb P(|g_j|>R)=(1+R^2)^{-1}$. Put

\[
g_j^{[R]}=g_j\mathbf1_{\{|g_j|\leq R\}},
\qquad K_j^{[R]}=\sum_{r\geq0}\zeta^rR_{j,r}g_{j+r}^{[R]},
\qquad R\geq1.
\tag{16}
\]

At the last site of each summand in $K_j^{[R]}$, the newly exposed spin has zero conditional current mean. The rotation $R_{j,r}$ is measurable with respect to the preceding spins, and the radial cutoff depends only on the last bond's scalar product. These summands are therefore forward martingale differences, despite adjacent currents sharing a spin. They are exactly orthogonal in $L^2$, so

\[
\boxed{
\|K_j^{[R]}\|_2^2
=\frac{\mathbb E|g_0^{[R]}|^2}{1-\zeta^2}
\leq\frac{C\log(e+R)}{1-\zeta^2}.
}
\tag{17}
\]

For $1<p<2$, the martingale difference inequality gives

\[
\boxed{
\|K_j-K_j^{[R]}\|_p
\leq C_p(1-\zeta^p)^{-1/p}R^{1-2/p}.
}
\tag{18}
\]

It follows by iterating $|x+y|^p\leq|x|^p+p|x|^{p-2}x\cdot y+C_p|y|^p$; conditioning kills the linear term. The single-current tail integral supplies $\mathbb E[|g|^p\mathbf1_{|g|>R}]\leq C_pR^{p-2}$.

In (13)–(14), replace $g_j,K_j,\ell_{j+1}$ by their versions with the cutoff (16), leaving the bounded spin terms and $\tau_j$ unchanged. This truncation is applied after the exact cancellation, rather than to an uncombined generator formula. Each new term remains a reverse martingale difference at $j$:

* $g_j^{[R]}$ and $\ell_{j+1}^{[R]}$ have zero mean over $n_j$ conditional on $n_{j+1},V_{j+2}$, by azimuthal symmetry and the linearity of $D R(n_{j+1})[g]$ in $g$.
* $n_j\times V_{j+1}$ is centered over $n_j$.
* $M(n_j)K_{j+1}^{[R]}$ is centered because $M$ has zero sphere mean and the current sum depends only on future spins.
* $\tau_j$ was already centered by (6).

Thus the truncated packet current is an actual $L^2$ sum of orthogonal anchors. It is not asserted to be the generator of a modified source.

## Giant-scale positive current bound

Fix $\Lambda\ne0$ and $\nu>0$, and take

\[
\lambda=\Lambda/\delta,\qquad
\zeta=e^{-\nu\delta^2},\qquad 0<\delta<\delta_0.
\tag{19}
\]

Constants below may depend on these fixed parameters and on $\kappa$. The elementary estimates are

\[
q=O(\delta^2),\quad \beta=O(\delta),\quad
d_0=O(\delta^2),\quad 1-\zeta=O(\delta^2),
\quad \|M(n)\|_{\rm op}\leq C\delta,
\]

\[
\|V_j\|_p\leq C_p\delta^{-1},\qquad
\|\tau_j\|_2\leq C\delta,
\qquad
\|\ell_{j+1}^{[R]}\|_2\leq C\sqrt{\log(e+R)}.
\tag{20}
\]

The first source bound follows from the iid transported-axis law and the geometric sum of squared weights. For the last bound, use $\|D R(n)[v]\|_{\rm op}\leq C\delta |v|$ and the independence of the tail $V_{j+2}$ from the current's two spins. Equations (13), (17), and (20) give

\[
\boxed{
\|\mathcal G_j^{[R]}\|_2
\leq C\delta^2\sqrt{\log(e+R)}.
}
\tag{21}
\]

The untruncated anchor also obeys $\|\mathcal G_j\|_p\leq C_p\delta^2\sqrt{\log(e/\delta)}$ for each fixed $p<2$: in (17)–(18), first choose $R$ of order $\delta^{-1}$ to get $\|K_j\|_p\leq C_p\delta^{-1}\sqrt{\log(e/\delta)}$. This is an anchor norm, not a norm of an unnormalized infinite Fourier sum.

For the discarded part, use $p=3/2$. Equations (5), (18), and the independence just noted yield

\[
\|\ell_{j+1}-\ell_{j+1}^{[R]}\|_{3/2}
\leq C R^{-1/3},
\]

\[
\boxed{
\|\mathcal G_j-\mathcal G_j^{[R]}\|_{3/2}
\leq C\delta^{5/3}R^{-1/3}.
}
\tag{22}
\]

The weakest term in (22) is $(1-\zeta)M(n_j)(K_{j+1}-K_{j+1}^{[R]})$: its factors have sizes $\delta^2$, $\delta$, and $\delta^{-4/3}R^{-1/3}$. The other discarded terms are $O(\delta^2R^{-1/3})$.

## Actual packet and time evolution

For a fixed Schwartz function $f$, define

\[
f_{\delta,j}=\delta f(\delta^2j),\qquad
X_\delta=\sum_j f_{\delta,j}W_j.
\tag{23}
\]

The coefficients are summable at each $\delta$. Their norms satisfy

\[
\|f_\delta\|_{\ell^2}\leq C_f,
\quad\|\Delta f_\delta\|_{\ell^2}\leq C_f\delta^2,
\quad\|f_\delta\|_{\ell^{3/2}}\leq C_f\delta^{-1/3},
\quad\|\Delta f_\delta\|_{\ell^{3/2}}\leq C_f\delta^{5/3}.
\tag{24}
\]

Let $Y_{\delta,R}$ be the packet current from (14) after the centered truncation, and $E_{\delta,R}=\mathsf AX_\delta-Y_{\delta,R}$. Orthogonality of the truncated reverse martingale anchors, followed by (20)–(21), proves the positive Hilbert-space bound

\[
\boxed{\|Y_{\delta,R}\|_2
\leq C_f\delta^2\sqrt{\log(e+R)}.}
\tag{25}
\]

For the remaining anchors, apply the $p=3/2$ martingale inequality used in (18), now in the reversed spatial order. Equations (22) and (24) give

\[
\boxed{\|E_{\delta,R}\|_{3/2}
\leq C_f\delta^{4/3}R^{-1/3}.}
\tag{26}
\]

This decomposition supplies a positive regularized full current. Neither (25) nor (26) is inferred from the signed compressed generator matrix.

There is also a uniform sixth moment for $X_\delta$. Indeed $\|W_j\|_6\leq C$ by (3), (19)–(20). The martingale moment inequality for deterministic coefficients gives

\[
\left\|\sum_jf_jW_j\right\|_6
\leq C\left(\sum_j|f_j|^2\|W_j\|_6^2\right)^{1/2}.
\tag{27}
\]

For finite sums this follows by the usual Taylor estimate for the sixth-power norm, conditioning away its linear term, and induction; the summable packet follows by a limit. Consequently stationarity bounds $\|U_TX_\delta-X_\delta\|_6$ uniformly in $T,\delta$.

Integrate the generator in $L^{3/2}$ and set $R=\delta^{-3}$. The actual increment is $B_T+E_T$, where stationarity and (25)–(26) give

\[
\|B_T\|_2\leq C_f T\delta^2\sqrt{\log(e/\delta)},
\qquad
\|E_T\|_{3/2}\leq C_f T\delta^{7/3}.
\tag{28}
\]

To convert this to a second moment, use the uniform sixth moment of the full increment, rather than assuming an $L^2$ derivative. If $Z=B+E$, $\|Z\|_6\leq C$, $\|B\|_2\leq b$, and $\|E\|_{3/2}\leq e$, integration of the union-bound tail below a threshold $H$, and the sixth-moment tail above it, gives

\[
\mathbb E|Z|^2\leq Cb^2+C e^{3/2}H^{1/2}+CH^{-4}.
\]

For $e\leq1$, choose $H=e^{-1/3}$ to obtain $\mathbb E|Z|^2\leq Cb^2+Ce^{4/3}$; for larger $e$ the same upper bound follows from the uniform sixth moment. Apply this to (28) to prove (1). The result concerns the actual unitary time evolution of the full packet.

The positive temporal spectral measure of any scalar component of $X_\delta$ consequently obeys

\[
\nu_\delta(|\omega|\geq\Omega)
\leq C_f\min\left\{1,
\frac{\delta^4\log(e/\delta)}{\Omega^2}
+\frac{\delta^{28/9}}{\Omega^{4/3}}\right\}.
\tag{29}
\]

This follows by exponential integration of the squared increment, whose multiplier is $2\omega^2/(\Omega^2+\omega^2)$. The same expression bounds the positive resolvent deficit with $\Omega$ replaced by the Laplace parameter. The source mass is uniformly bounded; for nonzero $f$ it is bounded below because $P_1X_\delta=\sum_jf_{\delta,j}n_j$ retains the physical spin packet.

## Remaining scale

The cancellation in (13) improves the positive control from the order-$\delta$ derivative bound of one source to the packet scale $\delta^2\sqrt{\log(1/\delta)}$. The logarithm comes from the borderline second moment of the actual current and its explicitly centered spatial truncation. It is an upper-bound loss, not a claimed logarithmic transport correction.

At the target Laplace scale $\Omega\asymp\delta^3$, (29) is still vacuous. The exact cubic weak generator form does not remove this gap: it controls signed pairings inside the transported span, while (25)–(29) retain the complementary source. Further progress needs an additional current cancellation or a controlled response estimate for that complement. The same-cut angular obstruction in [the force note](compensated-source-force.md) and the adjacent-anchor cancellation here describe different parts of that problem.

The [complete continuum force capacity](compensated-force-capacity.md) now shows that static label optimization cannot eliminate the remaining high-harmonic force at nonzero momentum within controlled continuum families. The [actual memory formulation](singular-source-memory.md) converts (29) into an all-frequency resolvent floor and expresses the missing estimate as a positive domain-lift problem. A [commuting chiral filter](commuting-flow-current-gauge.md) preserves physical-spin correlations and trial contact in an explicit width window, so temporal filtering is available without assuming that the chiral flow is Euler translation.
