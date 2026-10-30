# Boundary transfer charge and physical energy dispersion

Date: 2026-10-29. Status: analytic thermodynamic dressing calculation, not independently reviewed. No numerical computation was performed.

The small-positive-label transfer charge has the physical giant-string energy dispersion after multiplying the proposed clock by $3/4$. The factor comes from an exact finite-auxiliary formula: a spin-$s_{\rm aux}$ carrier with $a=s_{\rm aux}+1/2$ gives the coefficient

\[
\boxed{\gamma_a=\frac{4a^2-1}{3a^2}.}
\tag{1}
\]

It equals one at the fundamental quantum carrier $a=1$ and tends to $4/3$ as $a\to\infty$. Thus taking the giant-carrier limit before moving its label to zero changes the time normalization. This is an exact comparison of dressed thermodynamic charge functions. It does not establish convergence of their Hamiltonian derivations or unitary flows.

## Charge convention

Use $w=y+i\eta$ for a physical giant string, with

\[
\eta=\frac{\delta(m+1)}2,\qquad y=\delta u,
\qquad m\geq1,
\]

and $z=i\xi$, $\xi=\delta a$, for a transfer-charge source at zero rapidity. The microscopic charge is $Q_a=aX_{a-1/2}(0)$. Its continuum phase is $\mathcal Q_\xi=\delta Q_a$, and

\[
P_\xi=\frac{\mathcal Q_\xi}{\xi}
\]

is the centered transfer-charge observable with bare potential

\[
f_\xi(w)=-\log\frac{|i\xi-\bar w|^2}{|i\xi-w|^2}.
\tag{2}
\]

The proposed normalized microscopic charge $Q_a/(2\xi^3)$ corresponds to the Poisson Hamiltonian

\[
\mathcal G_\xi=\frac{\mathcal Q_\xi}{2\xi^3}
=\frac{P_\xi}{2\xi^2}.
\tag{3}
\]

The factor $\delta$ in the first numerator is essential. In the microscopic particle description, the same Poisson normalization has dressed charge function

\[
\mathcal E_{a,\delta}(w)
=\frac{X_{a-1/2}^{\rm dr}(m,y/\delta)}{2\delta^2a^2}.
\tag{4}
\]

The transfer potential, dressing operator, and phase convention are fixed in [the Lax–Bethe matching note](lax-bethe-fluctuation.md#the-matched-spectral-observable). In particular $X_{1/2}(0)=2H$, so (4) at $a=1$ is precisely the physical dressed energy divided by $\delta^2$.

## Bare pole and dressed boundary limit

Write $r^2=y^2+\eta^2$. On every closed target region with $\eta\geq\eta_0>0$, the bare expansion is

\[
\boxed{
\frac{f_\xi(w)}{2\xi^2}
=-\frac{2\eta}{\xi r^2}
+\xi\left(\frac{2\eta}{r^4}-\frac{8\eta^3}{3r^6}\right)
+O_{\eta_0}(\xi^3).
}
\tag{5}
\]

The remainder is uniform in all real $y$. The leading pole is a multiple of $\eta/r^2$, the harmonic Poisson kernel at the boundary point zero. It has the bare energy or momentum-derivative shape, rather than the momentum itself. Harmonicity is meant in the open upper half-plane; the boundary singularity remains relevant.

For the physical Friedrichs dressing

\[
\mathscr D=L^{-1}(-\Delta),\qquad
L=-\Delta+\frac2{\eta^2},
\]

the exact dressed source is

\[
F_\xi=\mathscr Df_\xi=-2Q_1(q),\qquad
q=\frac{r^2+\xi^2}{2\xi\eta},
\qquad Q_1(q)=q\operatorname{arccoth}q-1.
\tag{6}
\]

Since $Q_1(q)=1/(3q^2)+1/(5q^4)+O(q^{-6})$,

\[
\frac{F_\xi(w)}{2\xi^2}
=-\frac{4\eta^2}{3(r^2+\xi^2)^2}
-\frac{16\xi^2\eta^4}{5(r^2+\xi^2)^4}
+O_{\eta_0}(\xi^4).
\tag{7}
\]

Consequently,

\[
\boxed{
\frac{F_\xi(w)}{2\xi^2}
\longrightarrow -\frac{4\eta^2}{3r^4}
\quad\text{uniformly for }\eta\geq\eta_0,
}
\tag{8}
\]

with error at most $C_{\eta_0}\xi^2$. This regular boundary coefficient can also be written as $-\partial_\xi^2Q_1(q)|_{\xi=0}/2$, interpreted through the regular extension of (6). It is the second boundary coefficient of the dressed Green source; the first boundary coefficient belongs to the bare harmonic pole.

Subtracting that harmonic pole before taking an interior pointwise limit would make the normalized bare source tend to zero. It does not make the dressed limit in (8) zero. A singular harmonic source lies outside the finite-energy domain on which the dressing inverse is controlled, and an interior Taylor expansion cannot be passed through this inverse without its boundary data. There is therefore no justified cancellation obtained merely by declaring the pole harmonic.

## Physical energy anchor

At zero field and infinite temperature, the exact string density gives

\[
\rho_m^{\rm tot}(u)
=\frac{(m+1)^2}
{4\pi[u^2+m^2/4][u^2+(m+2)^2/4]}.
\tag{9}
\]

The bare energy is $e_m=-\pi a_m$, while the bare momentum derivative is $p_m'=2\pi a_m$. Since $(p_m')^{\rm dr}=2\pi\rho_m^{\rm tot}$,

\[
e_m^{\rm dr}=-\pi\rho_m^{\rm tot}.
\]

Therefore the scaled physical dispersion is exactly

\[
\frac{e_m^{\rm dr}(y/\delta)}{\delta^2}
=-\frac{\eta^2}
{[y^2+(\eta-\delta/2)^2][y^2+(\eta+\delta/2)^2]}
\longrightarrow
E(w):=-\frac{\eta^2}{r^4}.
\tag{10}
\]

The source and target limits (8) and (10) differ by $4/3$. The next calculation locates that factor in the exact finite quantum auxiliary rather than inserting it as a phenomenological correction.

## Exact finite-auxiliary Green ratio

Let $n=2s_{\rm aux}=2a-1$ and $\ell=n+1=2a$. The bare additive transfer charge is

\[
X_{a-1/2}(m,u)=-2\pi G_{nm}(u),
\qquad
G_{nm}=\sum_{r=1}^{\min(n,m)}a_{|n-m|-1+2r},
\tag{11}
\]

up to scalar centering. This is the string-charge kernel used in the matching note. Fourier transform in the unscaled rapidity with $\widehat f(q)=\int e^{-iqu}f(u)\,du$, and put

\[
c=|q|/2,\qquad j=m+1,\qquad b_j=1-j^{-2}.
\]

The inverse of $I+\mathsf T$ is $I-\kappa(S_++S_-)$ with $\kappa=(2\cosh c)^{-1}$, and $G=\kappa(I+\mathsf T)$ in source-index notation. Applying this inverse to the dressing equation gives

\[
\widehat X_j^{\rm dr}
-\kappa\bigl(b_{j-1}\widehat X_{j-1}^{\rm dr}
+b_{j+1}\widehat X_{j+1}^{\rm dr}\bigr)
=-2\pi\kappa\delta_{j\ell}.
\tag{12}
\]

Thus $v_j=b_j\widehat X_j^{\rm dr}$ solves

\[
J_cv=-2\pi e_\ell,\qquad
J_c=\frac{2\cosh c}{b_j}-S_+-S_-,\qquad v_1=0.
\tag{13}
\]

The regular and decaying homogeneous solutions are

\[
U_j(c)=2\sinh c\cosh(jc)-\frac{2\cosh c}{j}\sinh(jc),
\]

\[
V_j(c)=e^{-jc}\left(\sinh c+\frac{\cosh c}{j}\right).
\tag{14}
\]

Their discrete Wronskian is $2\sinh^3c$, and $U_2(c)=2\sinh^3c$. Therefore, whenever $j\geq\ell$,

\[
\boxed{
\widehat X_{a-1/2}^{\rm dr}(j,q)
=R_{2a}(c)\widehat X_{1/2}^{\rm dr}(j,q),
}
\tag{15}
\]

where

\[
\boxed{
R_\ell(c)
=\frac{\sinh c\cosh(\ell c)
-\ell^{-1}\cosh c\sinh(\ell c)}{\sinh^3c},
\qquad
R_\ell(0)=\frac{\ell^2-1}{3}.
}
\tag{16}
\]

For example, the fundamental column is

\[
\widehat X_{1/2}^{\rm dr}(j,q)=-\frac{2\pi}{b_j}V_j(c),
\]

which equals $-2\pi\widehat\rho_{j-1}^{\rm tot}(q)$ from (9). This checks both the sign and factor of two in (15).

## Uniform low-rapidity expansion

The ratio has a useful positive exponential-polynomial representation. Since

\[
\frac{\sinh(\ell c)}{\ell\sinh c}
=\frac1\ell\sum_{r=0}^{\ell-1}e^{(\ell-1-2r)c},
\qquad
R_\ell(c)=\frac1{\sinh c}\frac d{dc}
\frac{\sinh(\ell c)}{\ell\sinh c},
\]

one obtains

\[
R_\ell(c)=\frac2\ell
\sum_{\substack{b=\ell-1,\ell-3,\ldots\\b>0}}
b\sum_{r=0}^{b-1}e^{(b-1-2r)c}.
\tag{17}
\]

All coefficients are positive and the exponents are symmetric, with absolute value at most $\ell-2$. Dividing by $R_\ell(0)$ therefore gives the moment-generating function of a symmetric finitely supported probability measure. Its second moment is $(\ell^2-4)/5$, from direct expansion of (16). Taylor's remainder gives

\[
\left|\frac{R_\ell(c)}{R_\ell(0)}
-1-\frac{\ell^2-4}{10}c^2\right|
\leq\frac{[(\ell-2)|c|]^4}{24}e^{(\ell-2)|c|}.
\tag{18}
\]

Consequently the requested uniform auxiliary expansion is

\[
\boxed{
\frac{R_{2a}(|q|/2)}{a^2}
=\gamma_a\left[
1+\frac{a^2-1}{10}q^2+O((a|q|)^4)
\right],
\qquad |aq|\leq c_0,
}
\tag{19}
\]

where the remainder constant depends only on fixed $c_0$, uniformly over every allowed $a\geq1$. The expansion is exact without any correction at $a=1$, since $R_2=1$.

## Uniform comparison on positive target labels

The same representation supplies a global multiplier bound

\[
0\leq R_\ell(c)\leq R_\ell(0)e^{(\ell-2)|c|}.
\tag{20}
\]

Take $0<\delta\leq\xi=\delta a\leq\eta_0/2$, and target labels on the physical grid with $\eta\geq\eta_0$. Fourier transform (4) in $y$ and use (15):

\[
\widehat{\mathcal E}_{a,\delta}(\eta,k)
=-\frac{\pi}{\delta b_j}
\frac{R_{2a}(\delta|k|/2)}{a^2}
e^{-\eta|k|}
\left[\sinh(\delta|k|/2)
+\frac{\delta}{2\eta}\cosh(\delta|k|/2)\right].
\tag{21}
\]

Its leading multiplier is

\[
-\frac{\pi\gamma_a}{2}
e^{-\eta|k|}\left(|k|+\frac1\eta\right)
=\gamma_a\widehat E(\eta,k).
\]

Symmetry in (17) bounds the difference of $R_{2a}/a^2$ from $\gamma_a$ by $C\gamma_a\xi^2k^2e^{(\xi-\delta)|k|}$. The hyperbolic-factor remainder and $b_j^{-1}-1$ are $O(\delta^2)$, with the same exponential margin. Since $\delta\leq\xi$ and $\eta-\xi\geq\eta_0/2$, integration in $k$ yields

\[
\boxed{
\sup_{\substack{\eta\geq\eta_0\text{ on the physical grid}\\y\in\mathbb R}}
|\mathcal E_{a,\delta}(y+i\eta)-\gamma_aE(y+i\eta)|
\leq C_{\eta_0}\xi^2.
}
\tag{22}
\]

The estimate is uniform in the auxiliary spin, including finite $a$ and $a\to\infty$. In particular the limit $\delta\to0$, $a\to\infty$, $\delta a=\xi\to0$ gives $(4/3)E$, while fixed $a$ gives $\gamma_aE$. For $a=1$, it recovers the physical dispersion (10).

There is also a direct comparison with the exact physical dressed energy, without interchanging two limits. Write $E_{H,\delta}=e_m^{\rm dr}(y/\delta)/\delta^2$, the rational function in (10). Equation (15) gives the exact Fourier identity

\[
\widehat{\mathcal E}_{a,\delta}/\gamma_a
-\widehat E_{H,\delta}
=\left[\frac{R_{2a}(\delta|k|/2)}{a^2\gamma_a}-1\right]
\widehat E_{H,\delta}.
\tag{22a}
\]

The bracket is bounded by $C\xi^2k^2e^{(\xi-\delta)|k|}$, and the remaining factor is bounded by $C_{\eta_0}(1+|k|)e^{-(\eta-\delta/2)|k|}$. For each nonnegative integer $r$, Fourier inversion therefore yields

\[
\boxed{
\sup_{\substack{\eta\geq\eta_0\text{ on the physical grid}\\y\in\mathbb R}}
\left|\partial_y^r\left(
\frac{\mathcal E_{a,\delta}}{\gamma_a}-E_{H,\delta}
\right)\right|
\leq C_{\eta_0,r}\xi^2.
}
\tag{22b}
\]

In particular (22b) is uniform along any diagonal sequence $\delta\to0$ and $\xi_\delta=\delta a_\delta\to0$, subject only to $a_\delta\geq1$ and the stated target-label separation.

The estimate also controls equilibrium effective velocities. Let $v_a^{\rm corr}$ be the GHD velocity generated by the conserved charge $X_{a-1/2}(0)/(2a^2\gamma_a)$ in the same zero-field infinite-temperature background. Dressing commutes with rapidity differentiation there, and the dressed momentum derivative is $-2e_m^{\rm dr}$. Consequently

\[
\frac{v_a^{\rm corr}-v_H}{\delta}
=\frac{\partial_y(\mathcal E_{a,\delta}/\gamma_a-E_{H,\delta})}
{-2E_{H,\delta}}.
\]

For any compact $K\Subset\mathbb H$ with $\eta\geq\eta_0$, the denominator is uniformly positive, so

\[
\boxed{
\sup_{w\in K\text{ on the physical grid}}
\left|\frac{v_a^{\rm corr}(w)-v_H(w)}{\delta}\right|
\leq C_K\xi^2.
}
\tag{22c}
\]

This is a uniform two-parameter equilibrium-dispersion statement, not a limit of fluctuating trajectories or a time-dependent local-equilibrium approximation.

## Clock correction and scope of counterterms

On these thermodynamic dispersion tests, the positive-label candidate with the physical energy normalization is

\[
\boxed{
\widetilde{\mathcal G}_\xi
=\frac34\mathcal G_\xi
=\frac{3P_\xi}{8\xi^2}
=\frac{3\mathcal Q_\xi}{8\xi^3}.
}
\tag{23}
\]

Equivalently, multiply the proposed rapidity-clock rate by $3/4$. At finite auxiliary size the corresponding exact dispersion normalization is $\gamma_a^{-1}=3a^2/(4a^2-1)$.

The charge at zero rapidity is SU(2) scalar and invariant under spatial reflection. A nonzero translation-generator counterterm is reflection odd, and a fixed-axis global-spin-rotation generator is not SU(2) scalar. Neither can supply the missing scalar, reflection-even correction while preserving these symmetries. Identity centering changes neither the dispersion nor the dynamics. This symmetry statement does not classify arbitrary scalar conserved counterterms; the factor in (23) is a clock normalization rather than subtraction of a different flow.

## Fluctuation norm retains a boundary layer

The interior dressed limit is not a global susceptibility-space limit. From [the exact stationary phase covariance](boundary-charge-phase.md#collective-phase-law),

\[
\frac1T\operatorname{Var}(P_\xi(T))=\xi^{-2},
\qquad
\boxed{\frac1T\operatorname{Var}(\mathcal G_\xi(T))
=\frac1{4\xi^6}.}
\tag{24}
\]

For a fixed source $z=y+i\eta$, put $r^2=|z|^2$ and

\[
q=\frac{r^2+\xi^2}{2\xi\eta},\qquad
m(q)=q-(q^2-1)\operatorname{arccoth}q.
\]

The mixed covariance is exactly

\[
\frac1T\operatorname{Cov}(\mathcal G_\xi(T),P_z(T))
=\frac{\eta}{2\xi^3r^2}m(q)
=\frac{2\eta^2}{3\xi^2r^4}+O_z(1).
\tag{25}
\]

Here $m(q)=2/(3q)+O(q^{-3})$. Thus even covariance pairing with a fixed positive-label charge diverges, despite (8). In the TBA quadratic form the covariance measure is $d^2w/(2\pi|w|^4)$; the concentration at $|w|=O(\xi)$ is lost by restricting to a positive target-label compact set. The hypothetical limiting function $E(w)$ is not square-integrable in that measure near zero.

Such divergence does not itself rule out a weak flow limit. The physical microscopic critical Hamiltonian has the same type of divergent norm: on a cell of $T\delta^{-2}$ sites, $\operatorname{Var}(H)=3T/(16\delta^2)+O(1)$, so $H/\delta^2$ has variance of order $\delta^{-6}$. A bounded-observable unitary-flow limit can exist even when its generating charge does not converge in susceptibility norm.

The separate [quadratic-generator calculation](giant-local-charge-kernel.md#subquadratic-moment-obstruction) supplies a stronger instantaneous statement: after the corrected clock, the generator on a fixed nonconstant spin packet has $L^p$ norm bounded below by a positive multiple of $\xi^{-1}$ for every $1<p<2$, even after arbitrary first-chaos counterterms. That calculation uses an explicit Gaussian second-chaos component and applies also to bounded Weyl cylinders. It rules out a direct cylinder-generator limit in that topology, while still leaving finite-time and scalar-resolvent limits open. Equations (22)–(23) fix the dispersion normalization for such a limit; they do not provide its boundary-layer control or identify the stationary KPZ profile.
