# The second-order correction to the exact two-spin Liouvillian

Date: 2026-11-01. Status: analytic local semiclassical identity with explicit regular-source conditions, not independently reviewed. No numerical computation was performed.

Under the product Stratonovich–Weyl isometry, the exact accelerated harmonic-Casimir bond has no first-order $a^{-1}$ commutator error. Its leading correction is $a^{-2}$ and is an explicit differential operator of order three. This follows from the exact left/right Casimir decomposition, the even spin-harmonic edge coefficients, and the centered harmonic-number expansion; it is not a Toeplitz-symbol approximation substituted for the integrable interaction.

For a smooth two-spin source $f$ supported on $u=|m_1+m_2|^2\geq2\delta$, with $a^{-2}\leq\delta\leq1$, the actual quantum bond generator obeys

\[
\boxed{
\|\mathscr L_aX_a(f)-X_a(\mathscr L_0f)\|_2
\leq Ca^{-2}\delta^{-14}\|f\|_{H^4}.
}
\tag{1}
\]

Here $X_a$ is the exact harmonic quantization followed by its local rank cutoff, and $\mathscr L_a=-ia[2H_J,\,\cdot\,]$ is the actual bond from [the cut-chain recoding](cut-rapidity-chain.md). The explicit coefficient below further gives, at each fixed cutoff and smooth source,

\[
\boxed{
\mathscr L_aX_a(f)
=X_a(\mathscr L_0f+a^{-2}\mathscr L_2f)+o_{L^2}(a^{-2}).
}
\tag{2}
\]

No claim about a propagated long-chain source is included in (1)–(2). In particular, a temporal Abel filter does not by itself supply the spatial cutoff and Sobolev bounds required here.

## Exact harmonic convention

Let $s=a-1/2$, $\varepsilon=a^{-1}$, and work on two independent spin-$s$ factors with normalized product trace. Let $\mathcal Q_a$ identify normalized product spherical harmonics of ranks $\ell_i\leq2a-1$ with the corresponding orthonormal tensor operators. Write

\[
X_a(f)=\mathcal Q_a\Pi_af,\qquad
\Lambda_i=-\Delta_i,\qquad
\|f\|_{H^r}=\|(1+\Lambda_1+\Lambda_2)^{r/2}f\|_2.
\]

The harmonic phases are the positive rank-one phases used in [the spatial comparison](spatial-channel-comparison.md#spin-harmonic-identification). Define on each local quantum operator Hilbert space

\[
L_i^\alpha X=S_i^\alpha X,\qquad
R_i^\alpha X=XS_i^\alpha,\qquad
J_i=L_i-R_i,\qquad
M_i=\frac{L_i+R_i}{2a}.
\tag{3}
\]

The $J_i$ are the exact spherical rotation generators, with $J_i^2=\Lambda_i$. If $m_i$ denotes coordinate multiplication on the unit sphere, the edge $\ell-1\leftrightarrow\ell$ of $M_i$ differs from that of $m_i$ by exactly $\sqrt{1-\varepsilon^2\ell^2/4}$. Consequently

\[
\boxed{
M_i=m_i+\varepsilon^2M_{2,i}+O_{H^{r+4}\to H^r}(\varepsilon^4),
\qquad
M_{2,i}=-\frac1{16}\{\Lambda_i,m_i\}.
}
\tag{4}
\]

Output harmonic projections are understood in this comparison. The weighted estimate also controls the cutoff edge. There is no term linear in $\varepsilon$.

## Exact central-difference representation

Put $K_a=(S_1+S_2)^2/a^2$. Transport its left and right multiplication operators through $\mathcal Q_a$, denoting them $K_{a,+},K_{a,-}$. Algebraically,

\[
\boxed{
K_{a,\pm}=B_a\pm\varepsilon T_a,
\qquad [B_a,T_a]=0,
}
\tag{5}
\]

\[
\begin{aligned}
B_a&=2(1-\varepsilon^2/4)+2M_1\cdot M_2
+\frac{\varepsilon^2}{2}J_1\cdot J_2,\\
T_a&=J_1\cdot M_2+M_1\cdot J_2.
\end{aligned}
\tag{6}
\]

Commutation in (5) is exact because left and right multiplication by the same physical Casimir commute. Both $K_{a,\pm}$ have spectrum in $[0,4]$, so $B_a$ and every $B_a+t\varepsilon T_a$, $|t|\leq1$, are nonnegative and bounded by four.

On the classical product sphere put

\[
u=2+2w,\qquad w=m_1\cdot m_2,
\qquad T=J_1\cdot m_2+m_1\cdot J_2.
\tag{7}
\]

Here $[T,u]=0$. Equations (4)–(6) give

\[
\begin{aligned}
B_a&=u+\varepsilon^2B_2+O(\varepsilon^4:H^4\to L^2),\\
T_a&=T+\varepsilon^2T_2+O(\varepsilon^4:H^5\to L^2),
\end{aligned}
\tag{8}
\]

where the explicit differential operators are

\[
\boxed{
\begin{aligned}
B_2&=-\frac12-\frac18\{\Lambda_1+\Lambda_2,w\}
+\frac12J_1\cdot J_2,\\
T_2&=-\frac1{16}\left[
J_1\cdot\{\Lambda_2,m_2\}
+\{\Lambda_1,m_1\}\cdot J_2\right].
\end{aligned}
}
\tag{9}
\]

Their orders are two and three. In particular $[u,T_2]+[B_2,T]=0$, the order-$\varepsilon^2$ part of the exact commutation in (5).

## The exact harmonic-number function

Up to an irrelevant scalar, the integrable bond is the exact spectral function

\[
\boxed{
h_a(v)=2\psi\!\left(a\sqrt{v+\frac1{4a^2}}+\frac12\right)-2\log a,
\qquad h_a(K_a)=2H_J-2\gamma-2\log a.
}
\tag{10}
\]

The centered digamma expansion, obtained by shifting [the standard digamma asymptotic](https://dlmf.nist.gov/5.11.E2), is $\psi(t+1/2)=\log t+1/(24t^2)+O(t^{-4})$. Substituting $t=a\sqrt{v+\varepsilon^2/4}$ gives

\[
\boxed{
h_a(v)=\log v+\frac{\varepsilon^2}{3v}
+O(\varepsilon^4v^{-2}).
}
\tag{11}
\]

The $1/(3v)$ coefficient includes both the $1/(4a^2)$ Casimir shift and the centered digamma term. Differentiated remainders satisfy $C_r\varepsilon^4v^{-2-r}$ for $v\geq\delta\geq a^{-2}$; the Euler–Maclaurin remainder or its differentiated integral form gives these bounds. The expansion contains no $a^{-1}$ term.

By (5), the exact bond Liouvillian transported to harmonics is

\[
\boxed{
-\frac i\varepsilon\left[
h_a(B_a+\varepsilon T_a)-h_a(B_a-\varepsilon T_a)\right].
}
\tag{12}
\]

The two arguments commute. Thus its leading classical operator is

\[
\boxed{\mathscr L_0=-2i\,u^{-1}T.}
\tag{13}
\]

For example $Tm_1=i(m_1\times m_2)$, so $\mathscr L_0m_1=(m_1\times m_2)/(1+w)$ and $\mathscr L_0m_2=-\mathscr L_0m_1$. This fixes the clock and sign against the exact cut-chain current.

## The explicit second-order differential correction

For a smooth scalar function $\varphi$ and a differential operator $B_2$ of order two, define its multiplication-operator derivative by

\[
\boxed{
\mathfrak D_\varphi(B_2)
=\varphi'(u)B_2
+\frac12\varphi''(u)[B_2,u]
+\frac16\varphi'''(u)[[B_2,u],u].
}
\tag{14}
\]

This is the exact first Fréchet derivative of $\varphi(u)$ in direction $B_2$ on smooth functions. To see it, apply one Duhamel insertion in $e^{it(u+vB_2)}$ and commute $B_2$ through the multiplication exponential. The commutator sequence stops after two terms because $B_2$ has order two. Fourier integration gives (14).

Expanding (12) with (8) and (11) now gives

\[
\boxed{
\mathscr L_2
=-2i\left[u^{-1}T_2+
\mathfrak D_{v\mapsto v^{-1}}(B_2)T\right]
+\frac{2i}{3}\left(u^{-2}T-u^{-3}T^3\right).
}
\tag{15}
\]

All multiplication factors in (15) stand on the left. More explicitly,

\[
\mathfrak D_{v\mapsto v^{-1}}(B_2)
=-u^{-2}B_2+u^{-3}[B_2,u]
-u^{-4}[[B_2,u],u].
\]

The last term of (15) comes from two distinct pieces: the derivative of $\varepsilon^2/(3v)$ in the exact Hamiltonian, and the cubic central difference of $\log v$. Both are needed. The order of $\mathscr L_2$ is at most three, and its coefficients are smooth on every regular set $u>0$.

## A uniform smooth-bond bound

To quantify the singular-gap cost, choose the smooth extension $h_{a,\delta}$ from [the spectral-localization lemma](two-spin-spectral-localization.md#transfer-from-a-smooth-bond-to-the-actual-hamiltonian): it agrees with $h_a$ on $[\delta,4]$ and is constant below $\delta/2$. Its classical leading function agrees with $\log v$ on $[\delta,4]$. Derivatives of order $j\geq1$ are bounded by $C_j\delta^{-j}$.

Central Taylor expansion in the joint spectral variables of $B_a,T_a$ gives

\[
\left\|\mathscr L_{a,\delta}X_a(f)
+2i\,\mathcal Q_a h_{a,\delta}'(B_a)T_a\Pi_af\right\|_2
\leq Ca^{-2}\delta^{-3}\|f\|_{H^3},
\tag{16}
\]

This bound requires no inequality of the form $\varepsilon\|T_a\|\ll\delta$: the segment between the two exact Casimirs lies in $[0,4]$, where the smooth derivative bound holds. Also $\|T_a^j\Pi_af\|_2\leq C_j\|f\|_{H^j}$ uniformly in $a$.

For completeness, the functional-calculus comparison needed for the leading term has a short contractive proof. The exact harmonic coefficients give

\[
\|B_a\Pi_ag-\Pi_a(ug)\|_2\leq Ca^{-2}\|g\|_{H^2}.
\]

Here $B_a$ acts on the transported operator Hilbert space. Duhamel against multiplication by $e^{itu}$ yields error at most $Ca^{-2}|t|(1+|t|)^2\|g\|_{H^2}$. Integrate against the Fourier transform of a compact extension of the smooth leading derivative $h_{0,\delta}'$. Its required weighted Fourier norm is bounded by $C\delta^{-6}$. Together with $T_a-T=O(a^{-2}:H^3\to L^2)$ and $h_{a,\delta}'-h_{0,\delta}'=O(a^{-2}\delta^{-2})$, this proves

\[
\boxed{
\|\mathscr L_{a,\delta}X_a(f)
-X_a(\mathscr L_{0,\delta}f)\|_2
\leq Ca^{-2}\delta^{-6}\|f\|_{H^3}.
}
\tag{17}
\]

Every propagator on the quantum side is used only through its norm one. The proof does not require a growing-time Sobolev estimate.

Keeping the first $B_2$ insertion, the $T_2$ correction, and the cubic central difference gives the coefficient (15). Two $B_a-u$ insertions require four derivatives; appending the current factor or the fifth central-difference remainder requires five. Multiplication exponentials have only polynomial Sobolev growth. Their Fourier moments and (11) give the conservative remainder

\[
\boxed{
\|\mathscr L_{a,\delta}X_a(f)
-X_a[(\mathscr L_{0,\delta}+a^{-2}\mathscr L_{2,\delta})f]\|_2
\leq Ca^{-4}\delta^{-12}\|f\|_{H^5}.
}
\tag{18}
\]

One explicit count is that the two-insertion functional-calculus remainder costs at most $(1+|t|)^8H^4$; the compact extension of $h_{0,\delta}'$ has the corresponding Fourier moment bounded by $C\delta^{-11}$. The displayed power $12$ also covers the remaining differentiated Hamiltonian terms. On sources supported in $u\geq2\delta$, the local operators in (17)–(18) agree exactly with (13) and (15).

## Return to the actual integrable bond and actual source

A band-limited harmonic quantization does not preserve classical support. The [two-spin localization theorem](two-spin-spectral-localization.md) supplies the missing quantitative statement: for $P_{a,\delta}=1_{K_a\leq\delta}$ and $\operatorname{supp}f\subset\{u\geq2\delta\}$,

\[
\|P_{a,\delta}X_a(f)\|_2
+\|X_a(f)P_{a,\delta}\|_2
\leq Ca^{-4}\delta^{-14}\|f\|_{H^4}.
\tag{19}
\]

The difference between the actual and smoothly extended bond functions is supported below $\delta$ and has norm at most $C\log(e+a)$. Hence the actual generator differs on this source by at most

\[
Ca^{-3}\log(e+a)\delta^{-14}\|f\|_{H^4}.
\]

Combining with (17) proves (1). Combining with (18) gives the more informative full-source estimate

\[
\boxed{
\begin{aligned}
&\|\mathscr L_aX_a(f)
-X_a[(\mathscr L_0+a^{-2}\mathscr L_2)f]\|_2\\
&\quad\leq C\left[
a^{-4}\delta^{-12}\|f\|_{H^5}
+a^{-3}\log(e+a)\delta^{-14}\|f\|_{H^4}
\right].
\end{aligned}
}
\tag{20}
\]

For fixed $\delta$ and $f$, this remainder is $o(a^{-2})$, proving (2). For a varying cutoff or source, (20) states the actual losses that must be controlled. There is no unmentioned exact projection of $X_a(f)$ onto a high-total-spin sector.

## Source normalization and calibrated clock

The susceptibility-normalized quantum spin maps exactly to the classical spin packet under the product-harmonic isometry, since

\[
\mathcal I_a(S_i/a)=q_a m_i,
\qquad q_a=\sqrt{1-1/(4a^2)},
\qquad \varkappa_a=q_a^2/3.
\]

Thus the normalized source itself creates no $a^{-1}$ error. When the physical critical clock at fixed cut packet length is expressed relative to its $a=\infty$ value, its established factor is also $q_a=1-a^{-2}/8+O(a^{-4})$. For that clock the correction is

\[
\boxed{\mathscr L_2^{\rm clock}=\mathscr L_2-\frac18\mathscr L_0.}
\tag{21}
\]

A local algebraic consequence illustrates why the exact calibration matters. On an open regular patch, direct substitution in (15) gives

\[
\mathscr L_2m_1=\frac18\mathscr L_0m_1,
\qquad
\mathscr L_2m_2=\frac18\mathscr L_0m_2.
\tag{22}
\]

For example, with $c=m_1\times m_2$, one has $T_2m_1=-ic/8$, $T^3m_1=uTm_1$, and $\mathfrak D_{v\mapsto v^{-1}}(B_2)c=c/(4u)$, which give (22). Hence the calibrated second-order differential correction annihilates a bare single-spin coordinate in the regular interior. This is not a claim of a global $L^2$ fourth-order current approximation: the bare coordinate is not supported away from the antipodal set, and a regular cutoff adds derivative terms in its transition region.

## What this supplies for propagation

Equations (1), (15), and (20) establish the genuine local second-order structure for the actual harmonic-Casimir interaction and the chosen exact quantum symbols. The absence of an $a^{-1}$ term survives source normalization and clock calibration. The singular-gap cost and the source support requirement are explicit.

A long-chain comparison would still have to apply such a bound to the actual propagated source or detector, including its small-gap mass and Sobolev norms. Neither a stationary product trace nor the bounded temporal graph norms from Abel regularization provide those controls automatically. A normal form for the summed correction, or another dynamical cancellation of its noncommuting neighboring-bond terms, remains a separate possible mechanism; no such global normal form is assumed in this local result.
