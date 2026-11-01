# A quantitative cross-flow current estimate

Date: 2026-11-01. Status: analytic positive-power $L^p$ estimate for the actual selected currents, not independently reviewed. No numerical computation was performed.

The ordered-frame estimate can transfer a quantitative current average from one commuting time to the other. This strengthens the preceding qualitative perpendicular-current decay without assuming that the instantaneous current, or its perpendicular Abel average, belongs to $L^2$.

Use unit clocks and write

\[
An_j=g_j-g_{j-1},\qquad Bn_j=a_{j-1}-a_j,
\]

\[
g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}},\qquad
a_j=\frac{n_j+n_{j+1}}{1+n_j\cdot n_{j+1}}.
\tag{1}
\]

For every fixed $1<p<2$, put

\[
\beta_p=\frac2p-1,\qquad
\xi_p=\frac{\beta_p}{4+14\beta_p}
=\frac{2-p}{28-10p}>0.
\tag{2}
\]

Then, uniformly in the spatial translate $j$,

\[
\boxed{
\|\eta(\eta-B)^{-1}g_j\|_p
+\|\eta(\eta-A)^{-1}a_j\|_p
\leq C_p\eta^{\xi_p}\log(e/\eta)^{1/4},
\qquad0<\eta\leq\eta_p.
}
\tag{3}
\]

For example,

\[
\boxed{\|\eta(\eta-B)^{-1}g_j\|_{3/2}
\leq C\eta^{1/26}\log(e/\eta)^{1/4}.}
\tag{4}
\]

With a common physical coefficient $\kappa>0$ in both generators, replace $\eta$ on the right sides by $\eta/\kappa$. The constants do not assert uniformity as $p$ approaches either endpoint. They are ordinary probability-space norms, not translation-summed susceptibility norms.

## Adopted dynamical input

The [integrated-current bound](regularized-current-resolvent.md), in convention (1), gives

\[
\left\|\int_0^T G_A(t)g_j\,dt\right\|_2^2
\leq CT\sqrt{\log(e+T)}.
\tag{5}
\]

The [chiral current construction](commuting-flow-current-gauge.md) gives the corresponding estimate for $\int_0^T G_B(t)a_j\,dt$. Hence, with $Q_{A,w}=w(w-A)^{-1}$,

\[
\|Q_{A,w}g_j\|_2
\leq C\sqrt w\log(e/w)^{1/4},
\qquad0<w\leq1,
\tag{6}
\]

and similarly $\|Q_{B,w}a_j\|_2$ has this bound. The resolvents of the singular currents are first defined in $L^p$, and (5) supplies the indicated extra regularity.

The second input is the actual [ordered-frame estimate](frame-corrector-mixing.md). If $\lambda=\cot(\theta/2)$, the covariant groups $\mathscr U_{A,\lambda}$ and $\mathscr U_{B,\lambda}$ differ from the corresponding ordinary groups by a unitary frame whose $L^p$ displacement has bound

\[
C_p\left[|\theta|\sqrt T\log(e+T)^{1/4}+\theta^2T\right]
\tag{7}
\]

at long times, with the direct $C_p|\theta|T$ bound at bounded times. The full matrix ordering is part of that theorem and is not discarded here.

For a bounded smooth covariant source $F$, fixed by the anchored spatial twist, let $\mu_F$ be its positive joint physical $A/B$ spectral measure and put

\[
M_F=\int\sqrt{\omega_A^2+\omega_B^2}\,\mu_F(d\omega_A,d\omega_B).
\tag{8}
\]

The exact angular identity in the same note gives

\[
\int_0^{2\pi}
\left\|\mathsf A_\lambda\eta(\eta-\mathsf B_\lambda)^{-1}F\right\|_2^2
\frac{d\theta}{2\pi}
\leq\eta M_F.
\tag{9}
\]

The derivative in (9) is square integrable for almost every label when $M_F<\infty$. Neither the ordinary derivative $AF$ nor its unfiltered second spectral moment is assumed finite. The finite-cylinder domain restriction in the [adopted cache baseline](current-spectrum-baseline.md) is respected throughout.

## A bounded anchor-current source

Place the twist reference cut immediately to the right of the chosen bond. Its two endpoint spins, and therefore $g$ and $a$ at that bond, are fixed by every anchored twist. Choose a smooth radial cutoff $\chi$ equal to one on $[0,1]$ and zero on $[2,\infty)$, with $0\leq\chi\leq1$. For $R\geq2$, define

\[
F_R=\chi(|g|/R)g.
\tag{10}
\]

It is a globally covariant smooth bounded two-spin function. The cutoff removes a neighborhood of the antipodal singularity, while it is constant near $g=0$. Crucially,

\[
F_R\circ D_\theta=F_R,
\qquad \|F_R\|_\infty\leq2R.
\tag{11}
\]

The exact current tail $\mathbb P(|g|>u)=(1+u^2)^{-1}$ gives

\[
\boxed{
\|g-F_R\|_p\leq C_p R^{-\beta_p},\qquad
\|F_R\|_2^2\leq C\log(e+R).
}
\tag{12}
\]

Thus there is no additional small-angle source-replacement error depending on $R$: the truncated current is fixed exactly by the twist.

## First radial frequency moment of the cutoff

For completeness, the required bound is uniform in the current cutoff:

\[
\boxed{M_{F_R}\leq C R[\log(e+R)]^{1/3}.}
\tag{13}
\]

Let the central spins be $u,v$, put $s=u+v$, $d=1+u\cdot v=|s|^2/2$, and denote the neighboring currents by $g_L,g_R,a_L,a_R$. The central internal term cancels from each derivative of the pair sum:

\[
A s=g_R-g_L,\qquad B s=a_L-a_R.
\tag{14}
\]

The identities $g_L\cdot u=g_R\cdot v=0$ and $a_L\cdot u=a_R\cdot v=1$ also give

\[
A d=s\cdot(g_R-g_L),\qquad
B d=s\cdot(a_L-a_R).
\tag{15}
\]

Differentiating $g=u\times v/d$ and using (14)–(15) therefore yields the pointwise bounds

\[
|Ag|\leq C(1+|g|^2)(1+|g_L|+|g_R|),
\]

\[
|Bg|\leq C(1+|g|^2)(|a_L|+|a_R|).
\tag{16}
\]

For example the internal numerator in $Ag$ is $g\times s$, whose size stays bounded; the potentially larger denominator derivative has the extra factor $|s|$ in (15). This avoids a spurious third power of $|g|$.

Conditional on the central pair, each exterior spin is fresh and uniform. The conditional moments of every neighboring current of order $q<2$ are therefore bounded by constants independent of the pair. Since the derivative of the map $g\mapsto\chi(|g|/R)g$ is uniformly bounded and supported on $|g|\leq2R$, (16) gives

\[
\|AF_R\|_q+\|BF_R\|_q
\leq C_qR^{2-2/q},\qquad1<q<2.
\tag{17}
\]

These are actual $L^q$ derivatives of bounded local observables. Stationarity and integration of their local path derivatives justify the $L^q$ group identity; no $L^2$ cylinder core is used.

Take $q=3/2$. Interpolating an increment between its $L^{3/2}$ norm and its bound $4R$ gives, for either time group,

\[
\|G(t)F_R-F_R\|_2^2
\leq C\min\{\log(e+R),(R|t|)^{3/2}\}.
\tag{18}
\]

Exponential time integration implies the positive one-time spectral tail estimate

\[
\nu_{F_R}(|\omega|>\Omega)
\leq C\min\{\log(e+R),(R/\Omega)^{3/2}\}.
\tag{19}
\]

Integrating (19) in $\Omega$ bounds the first absolute frequency moment by $CR[\log(e+R)]^{1/3}$. Sum the bounds for the two marginal measures and use $\sqrt{\omega_A^2+\omega_B^2}\leq|\omega_A|+|\omega_B|$ to obtain (13).

## Quantitative transfer inequality

Let $0<\eta\leq w\leq1$, and let an angular probability weight be supported on $|\theta|\leq\epsilon$ with density at most $C/\epsilon$ relative to uniform circle measure. Put

\[
X=Q_{B,\eta}F_R,\qquad
X_\theta=\eta(\eta-\mathsf B_\lambda)^{-1}F_R.
\tag{20}
\]

Both are bounded in magnitude by $2R$. The Abel integral of (7) gives

\[
\|X-X_\theta\|_p
\leq C_pR\left[
\epsilon\eta^{-1/2}\log(e/\eta)^{1/4}
+\epsilon^2/\eta\right].
\tag{21}
\]

The same frame comparison for the ordinary and covariant $A$ Abel operators at frequency $w$, applied to the bounded source $X_\theta$, has the corresponding bound with $\eta$ replaced by $w$. Since $w\geq\eta$, it is dominated by the right side of (21), up to an absolute constant.

For almost every angle, (9) places $X_\theta$ in the covariant $A$ generator domain and gives

\[
\|(I-Q_{A,\lambda,w})X_\theta\|_2
\leq w^{-1}\|\mathsf A_\lambda X_\theta\|_2.
\]

Average this inequality over the small angular window. Cauchy–Schwarz and (9) bound the result by

\[
\frac Cw\sqrt{\frac{\eta M_{F_R}}\epsilon}.
\tag{22}
\]

Because the probability-space $L^p$ norm is bounded by the $L^2$ norm for $p<2$, (21)–(22) control $(I-Q_{A,w})X$ in $L^p$. The other part has the direct bound

\[
\|Q_{A,w}X\|_p
\leq\|Q_{A,w}F_R\|_p
\leq C\sqrt w\log(e/w)^{1/4}+C_pR^{-\beta_p},
\tag{23}
\]

using commutation of the physical groups, contraction of $Q_{B,\eta}$, (6), and (12). Finally replace $F_R$ by $g$ in $X$, again by $L^p$ contraction. The resulting actual-current estimate is

\[
\boxed{
\begin{aligned}
\|Q_{B,\eta}g\|_p\leq C_p\bigg[&R^{-\beta_p}
+\sqrt w\log(e/w)^{1/4}\\
&+R\epsilon\eta^{-1/2}\log(e/\eta)^{1/4}
+R\epsilon^2/\eta\\
&+\frac1w\sqrt{\frac{\eta R[\log(e+R)]^{1/3}}\epsilon}
\bigg].
\end{aligned}}
\tag{24}
\]

No term in (24) uses an unproved decay rate for a bounded local correlation. The quantitative input is the direct $A$-current bound (6), transferred through the positive angular derivative estimate and the ordered-frame comparison.

## One explicit compatible choice

Write $\beta=\beta_p$, $\xi=\xi_p$, and choose

\[
\gamma=\frac1{4+14\beta},\qquad
R=\eta^{-\gamma},\qquad
w=\eta^{2\xi},\qquad
\epsilon=\eta^{1/2+\gamma+\xi}.
\tag{25}
\]

For every fixed $p<2$, these parameters obey $R\to\infty$, $\eta\leq w\to0$, and $\epsilon/\sqrt\eta\to0$. The first three terms of (24) have power $\eta^\xi$. The fourth has the smaller size $\eta^{\gamma+2\xi}$. For the last term, the equality

\[
\gamma+\frac72\xi=\frac14
\]

gives exactly the same power $\eta^\xi$. Its logarithmic factor is at most $\log(e/\eta)^{1/6}$, while the two frame/current terms cost at most the displayed fourth root. This proves the first term of (3).

For $p=3/2$ the choice is particularly simple:

\[
R=\eta^{-3/26},\qquad w=\eta^{1/13},\qquad
\epsilon=\eta^{17/26}.
\tag{26}
\]

The second term of (3) follows by reversing the roles of the two time groups and using a radial cutoff of $a$. The anchor twist also fixes $a$, its radius has the same weak second-moment tail, and differentiating $a=2s/|s|^2$ with (14) gives the counterpart of (17). The direct input is then the $B$-time integral of its own continuity current $a$.

## Actual time averages and scope

The rate also controls the ordinary cross-flow Cesàro averages:

\[
\boxed{
\left\|\frac1T\int_0^T G_B(t)g_j\,dt\right\|_p
+\left\|\frac1T\int_0^T G_A(t)a_j\,dt\right\|_p
\leq C_pT^{-\xi_p}\log(e+T)^{1/4}
}
\tag{27}
\]

for sufficiently large $T$. To see this without a Tauberian assumption, let $Y=Q_{B,\eta}g\in D_p(B)$. The resolvent equation gives $g=Y-\eta^{-1}BY$, hence

\[
\left\|\frac1T\int_0^T G_B(t)g\,dt\right\|_p
\leq\left(1+\frac2{\eta T}\right)\|Y\|_p.
\]

Choose $\eta=T^{-1}$ and use (3); the other current is identical.

The exponent in (2) is a sufficient output of one explicit cutoff/frame balance, not a sharp dynamical exponent. The result supplies a genuine power rate for the ordinary physical current, uniformly in a single cut's position. It does not prove $Q_{B,\eta}g\in L^2$, nor bound its translation-summed spatial covariance, nor give a source-preserving positive domain lift at frequency $\delta^3$. Those are stronger tasks. The rate can nevertheless be combined with independently controlled higher moments of the $A$-regularized current to obtain positive joint-frequency information, with its own explicit scale losses.
