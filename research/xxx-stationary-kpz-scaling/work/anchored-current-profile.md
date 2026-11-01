# An anchored-current criterion for the stationary profile

Date: 2026-11-01. Status: exact microscopic reformulation and a necessary moment lower bound, not independently reviewed. No numerical computation was performed.

The specified weak spin-profile limit is equivalent to locally uniform convergence of one scalar variance profile: the difference of currents integrated through two separated bonds, divided by the observation length. Anchoring at one bond removes the uncontrolled spatially constant part of the current. No convergence of unbounded spatial moments, no positivity of the spatial spin correlation, and no stochastic-process limit is needed.

There is also a sharp one-sided moment consequence. If the conjectured profile holds at length $L(t)=a t^{2/3}$, then the normalized signed first spatial moment satisfies

\[
\boxed{
\liminf_{t\to\infty}\frac{M_1(t)}{a t^{2/3}}
\geq\int_{\mathbb R}|u|f_{\rm KPZ}(u)\,du.
}
\tag{1}
\]

This does not prove moment convergence. It uses the positive Fourier deficit $1-F(k,t)$, which remains available even when the spatial correlation changes sign.

## Microscopic current and anchored source

Use Pauli-normalized density and current,

\[
q_x=2S_x^z,\qquad J_x=2j_x,
\qquad j_x=(\boldsymbol S_x\times\boldsymbol S_{x+1})^z,
\qquad
\partial_t\alpha_t(q_x)=\alpha_t(J_{x-1}-J_x).
\tag{2}
\]

At each finite time define the actual quasilocal integrated current

\[
I_x(t)=\int_0^t\alpha_s(J_x)\,ds.
\tag{3}
\]

For an integer $n$, let $Q_n$ be the signed interval density between bonds $0$ and $n$:

\[
Q_n=
\begin{cases}
\sum_{x=1}^nq_x,&n>0,\\
0,&n=0,\\
-\sum_{x=n+1}^0q_x,&n<0.
\end{cases}
\]

Exact continuity gives

\[
\boxed{I_n(t)-I_0(t)=Q_n-\alpha_t(Q_n).}
\tag{4}
\]

In particular the current difference is a difference of two bounded interval observables. For any observation length $L=L(t)\to\infty$, put

\[
B_t(u)=\frac{I_{\lfloor Lu\rfloor}(t)-I_0(t)}{\sqrt L},
\qquad
V_t(u)=\tau(B_t(u)^2),
\qquad
\Sigma_t(u,v)=\tau(B_t(u)B_t(v)).
\tag{5}
\]

Traciality makes $\Sigma_t$ real and symmetric. Products of these operators are not assumed to commute, and no classical joint process is introduced.

Since $\tau(Q_n^2)=|n|$ and time evolution is a Hilbert-space isometry,

\[
\boxed{
\|B_t(u)-B_t(v)\|_2
\leq2\sqrt{|u-v|+L^{-1}},
\qquad V_t(u)\leq4(|u|+L^{-1}).
}
\tag{6}
\]

The first estimate uses the interval between the two integer endpoints in (4). Consequently the covariance kernels are equicontinuous on every compact set, up to the vanishing lattice error. For example, on $|u|,|v|,|u'|,|v'|\leq R$,

\[
|\Sigma_t(u,v)-\Sigma_t(u',v')|
\leq C_R\left[
\sqrt{|u-u'|+L^{-1}}+
\sqrt{|v-v'|+L^{-1}}\right].
\tag{7}
\]

These estimates are uniform over all observation times and require no current-decay estimate.

## Candidate limit

Let $f$ be the even probability density in the target, in particular $f=f_{\rm KPZ}$. For every real $u$, define the oriented interval function

\[
h_u(x)=
\begin{cases}
\mathbf1_{(0,u]}(x),&u>0,\\
0,&u=0,\\
-\mathbf1_{(u,0]}(x),&u<0.
\end{cases}
\]

The candidate anchored-current covariance is

\[
\boxed{
\Sigma_f(u,v)=2\left[
\int h_u(x)h_v(x)\,dx
-\iint h_u(x)h_v(y)f(x-y)\,dx\,dy
\right].
}
\tag{8}
\]

Its diagonal is

\[
\boxed{
V_f(u)=2\left[
|u|-\int_{-|u|}^{|u|}(|u|-|r|)f(r)\,dr
\right].
}
\tag{9}
\]

For the exact target in the input, this is directly expressible using its specified Prähofer–Spohn function $g$. Since $f_{\rm KPZ}(u)=\sqrt{v_{\rm PS}}\,g''(\sqrt{v_{\rm PS}}u)/4$ and $g$ is even,

\[
\boxed{
V_{\rm KPZ}(u)=2|u|-
\frac{g(\sqrt{v_{\rm PS}}u)-g(0)}{\sqrt{v_{\rm PS}}}.
}
\tag{9a}
\]

This is a prescribed variance difference, not an identification of the microscopic full counting statistics with a KPZ height law.

Translation invariance of the increment kernel gives

\[
\Sigma_f(u,v)=\frac12\big[V_f(u)+V_f(v)-V_f(u-v)\big].
\tag{10}
\]

The Fourier representation, with $\widehat h_u(p)=(1-e^{-ipu})/(ip)$, is

\[
\Sigma_f(u,v)=\frac1\pi\int_{\mathbb R}
[1-\widehat f(p)]\,
\overline{\widehat h_u(p)}\widehat h_v(p)\,dp.
\tag{11}
\]

This is a nonnegative covariance form because $1-\widehat f(p)\geq0$. The product of the interval transforms is integrable: it is bounded near zero and of order $p^{-2}$ at infinity. Thus (11) uses admissible integrable Fourier tests despite the sharp interval endpoints.

The entire spatial profile can be recovered from this variance:

\[
\boxed{V_f''=4\delta_0-4f\quad\text{in spatial distributions}.}
\tag{12}
\]

For $u\ne0$ and continuous $f$, this is the ordinary identity $f(u)=-V_f''(u)/4$. The atom at zero records the cusp $2|u|$ in (9), not a singular component of the spin profile.

## Equivalence theorem

For $L(t)=a t^{2/3}$ with one fixed $a>0$, the following statements are equivalent:

1. The input's Schwartz-tested spin measures converge to $f(u)\,du$.
2. $\Sigma_t(u,v)\to\Sigma_f(u,v)$ locally uniformly on $\mathbb R^2$.
3. $V_t(u)\to V_f(u)$ locally uniformly on $\mathbb R$.

The equivalence in fact holds for any specified observation length tending to infinity, with the same scale used in the spin tests and (5). The theorem does not determine which scale or which profile the XXX chain has.

To prove the forward direction, use the [Fourier compression bound](exact-structure.md),

\[
F(k,t)=4\sum_xC(x,t)e^{-ikx}\in[-1,1],
\]

and its consequence that the weak spin-profile assertion is equivalent to weak-* convergence

\[
F(p/L,t)\overset{*}{\rightharpoonup}\widehat f(p)
\quad\text{in }L^\infty(\mathbb R).
\tag{13}
\]

For the signed lattice interval define $D_n(k)$ as the Fourier transform of its indicator. The exact covariance in (4) gives

\[
\Sigma_t(u,v)=\frac1\pi\int_{-\pi L}^{\pi L}
[1-F(p/L,t)]\,
\overline{\frac{D_{\lfloor Lu\rfloor}(p/L)}L}
\frac{D_{\lfloor Lv\rfloor}(p/L)}L\,dp.
\tag{14}
\]

The rescaled interval factors converge pointwise to $\widehat h_u$ and $\widehat h_v$, up to a harmless common endpoint convention. Uniformly for bounded $u$ and $|p|\leq\pi L$,

\[
\left|\frac{D_{\lfloor Lu\rfloor}(p/L)}L\right|
\leq\min\{|u|+L^{-1},\pi/|p|\}.
\tag{15}
\]

Thus the product kernels in (14) converge in $L^1$ to the kernel in (11). The uniform multiplier bound and (13) prove pointwise convergence of $\Sigma_t$. Equation (7) upgrades it to locally uniform convergence, proving 1 implies 2. Statement 2 immediately implies 3.

For the reverse direction, first use stationary increments of the actual current. For integer endpoints $n,m$,

\[
\tau[(I_n-I_0)(I_m-I_0)]
=\frac12\left[
\tau(I_n-I_0)^2+\tau(I_m-I_0)^2-\tau(I_n-I_m)^2
\right].
\]

The last variance depends only on $n-m$. Equations (6)–(7) absorb the rounding difference between $\lfloor Lu\rfloor-\lfloor Lv\rfloor$ and $\lfloor L(u-v)\rfloor$. Hence 3 gives 2 through (10).

To recover the spin covariance from 2, test $\Sigma_t$ against $\overline{\varphi'(u)}\psi'(v)$, with $\varphi,\psi\in C_c^\infty(\mathbb R)$. Differentiating the step source in (5), or summing its jumps, gives exactly

\[
\begin{aligned}
\iint\overline{\varphi'(u)}\psi'(v)\Sigma_t(u,v)\,du\,dv
={}&\tau\left[
\big(\alpha_tZ_L(\varphi)-Z_L(\varphi)\big)^*
\big(\alpha_tZ_L(\psi)-Z_L(\psi)\big)
\right],\\
Z_L(\varphi)={}&L^{-1/2}\sum_x\varphi(x/L)q_x.
\end{aligned}
\tag{16}
\]

The right side is twice the difference between the static packet covariance and its time covariance. The two mixed terms agree by the spatial reflection and time symmetry of the tracial spin correlation. The static covariance tends to $\langle\varphi,\psi\rangle_{L^2}$. Local uniform convergence of the left side therefore determines the limiting time covariance as

\[
\iint\overline{\varphi(x)}\psi(y)f(x-y)\,dx\,dy.
\tag{17}
\]

Product-trace packet norms and time isometry extend (17) from compact smooth profiles to Schwartz profiles by $L^2$ approximation. Products of their Fourier transforms are dense in $L^1$, and the multiplier bound is uniform. Consequently (17) implies (13), hence the original Schwartz-tested assertion. This completes the equivalence.

## A necessary first-moment lower bound

The exact first-moment identity in [the microscopic structure note](exact-structure.md) is, in the present Pauli-current normalization,

\[
M_1(t)=4\sum_x|x|C(x,t)=\tau(I_0(t)^2)\geq0.
\tag{18}
\]

It has a useful positive Fourier representation,

\[
\boxed{
M_1(t)=\frac1\pi\int_{-\pi}^{\pi}
\frac{1-F(k,t)}{4\sin^2(k/2)}\,dk.
}
\tag{19}
\]

Indeed, continuity identifies the spatial spectral measure of $I_0$ away from zero with the displayed density. At finite time the centered integrated current is quasilocal, so its spatial covariance is summable by locality and product-trace factorization; there is no spatial spectral atom at zero. Alternatively (19) follows by inserting the Fourier series of the discrete inverse Laplacian into (18). The value of the quotient at the single point zero is immaterial.

The key fact is that the integrand is nonnegative. After setting $k=p/L$,

\[
\frac{M_1(t)}L
=\frac1\pi\int_{-\pi L}^{\pi L}
\frac{1-F(p/L,t)}{4L^2\sin^2(p/(2L))}\,dp.
\tag{20}
\]

Restrict to any fixed annulus $\epsilon\leq|p|\leq R$. There the weight tends uniformly to $p^{-2}$ and (13) gives its limit. Nonnegativity permits discarding the complementary frequency region. Then send $\epsilon\downarrow0$ and $R\uparrow\infty$ to obtain

\[
\liminf_{t\to\infty}\frac{M_1(t)}{L(t)}
\geq\frac1\pi\int_{\mathbb R}
\frac{1-\widehat f(p)}{p^2}\,dp
=\int_{\mathbb R}|u|f(u)\,du.
\tag{21}
\]

The last equality uses $f\geq0$ and the elementary identity $\int_{\mathbb R}(1-\cos(pu))p^{-2}dp=\pi|u|$. The target has finite second moment and hence finite first absolute moment, so this is finite. Equation (21) proves (1).

In the original physical-current normalization $A_t=\int_0^t\alpha_s(j_0)\,ds$, the necessary condition is

\[
\liminf_{t\to\infty}\frac{\tau(A_t^2)}{a t^{2/3}}
\geq\frac14\int|u|f_{\rm KPZ}(u)\,du.
\tag{22}
\]

Thus the specified weak conjecture does contain a one-sided quantitative restriction on the first signed spatial moment. It does not contain the upper bound needed to conclude convergence of that moment.

## What the anchor leaves undetermined

When $f$ has finite first absolute moment, (9) gives

\[
\lim_{|u|\to\infty}V_f(u)=2\int|r|f(r)\,dr.
\tag{23}
\]

This saturation describes separated-bond differences after taking the scaling limit. It does not justify taking the large-separation limit uniformly before the long-time limit. Excess point-current variance may reside in spatial wavelengths longer than $L(t)$ and cancel in the anchored difference. In the Fourier expression (20), it is precisely the frequency region $p\to0$ that is not controlled by weak-* multiplier convergence. This is why the equality version of (21) requires additional information.

The anchored criterion is nevertheless exactly equivalent to the desired profile, with no hidden moment assumption. It suggests a distinct analytical target: establish the limiting separation-dependent current-difference variance (9), or its covariance form (8), while retaining the common quantum history on the two bonds. An independent-current replacement, a single-bond variance exponent, or a temporal signed first moment would not establish this target.

The [separation-current estimates](separation-current-bound.md) now give unconditional power bounds on this shared-history variance and on the point-current moment, although their lower bound remains too small on the KPZ scale. The [two-seam source](two-seam-current-source.md) gives a bounded integrable echo whose uniformly controlled small-field curvature is equivalent to (9). Its coherent long-time asymptotic remains to be evaluated.
