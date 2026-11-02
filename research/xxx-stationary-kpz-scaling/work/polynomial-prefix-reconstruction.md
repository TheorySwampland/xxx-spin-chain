# Prefix reconstruction on a polynomial large-prefix window

Date: 2026-11-01. Status: analytic quantitative Euler and source-reconstruction consequence, not independently reviewed. No numerical computation was performed.

The physical-to-cut prefix reconstruction holds on the explicit growing-spin regime

\[
\boxed{a\longrightarrow\infty,\qquad N/a^{26}\longrightarrow\infty.}
\tag{1}
\]

This is a different ordering of scales from the earlier condition $N^2\log(e+N)=o(\log\log a)$. It permits a polynomially large cut prefix relative to auxiliary spin. The proof retains the actual nonzero-momentum corrector and its propagated unitary orbit; it does not reset the source between spatial blocks.

The later [quadrupole-source theorem](quadrupole-prefix-reconstruction.md) improves this sufficient regime to $N/[a^4\log(e+aN)]\to\infty$, and the [reversed-source refinement](reversed-quadrupole-source.md) further reaches $N/[a^2\log^2(e+aN)]\to\infty$. Both retain the complete remote tail. The present power-$26$ theorem remains valid; none of these source comparisons supplies critical-time propagation.

In the notation of [the exact prefix identity](prefix-channel-saturation.md), with $L=\operatorname{round}(4\chi_aN)$, the conclusion is

\[
\boxed{
\frac{\|Q_{a,N}-M_L\|_2^2}{\chi_aN}\longrightarrow0,
\qquad
\frac{\langle K_N,\mathcal E_{a,N}^{L}K_N\rangle}{\chi_aN}
\longrightarrow0.
}
\tag{2}
\]

Together with the established classical prefix saturation, this also makes the normalized quantum/classical scalar return discrepancy in that note tend to zero. This is a comparison of their vanishing Euler-scale source returns, not a growing-time semiclassical theorem for their Hamiltonian dynamics.

## Explicit target-spin range moment

Write

\[
\chi_a=\frac{a^2-1/4}{3},\qquad
v_a=4\chi_a,\qquad r_a=1-a^{-2},\qquad
\Theta_a=\theta_{a-1/2,0}.
\]

Use the anchored residual representative already constructed in [the fixed-carrier estimate](fixed-carrier-current-bound.md):

\[
A_a=a^2(B_{a,0}^z-r_aB_{a,1}^z)-v_aS_0^z,
\qquad A_a=\sum_{\ell\geq3}A_{a,\ell}.
\tag{3}
\]

Each exact-span piece occupies both endpoints, has total spin one, and has odd Pauli weight at least three. The $\ell=2$ term vanishes. The generator tail in [the boundary law](joint-boundary-spin-law.md#uniform-removal-of-the-auxiliary-endpoint) has squared decay factor at most $(1-1/(4a^2))^R$ at zero rapidity. Apply it separately to the two boundary spins in (3), and take consecutive physical conditional expectations. It gives absolute constants $C,\kappa>0$ such that

\[
\boxed{\|A_{a,\ell}\|_2\leq Ca^3e^{-\kappa\ell/a^2},\qquad a\geq1,\ \ell\geq3.}
\tag{4}
\]

Changing the constant absorbs the two-site offset in the exponent. In particular, for each fixed $m\geq0$,

\[
H_m(a):=\sum_{\ell\geq3}\ell^m\|A_{a,\ell}\|_2
\leq C_m a^{2m+5}.
\tag{5}
\]

Only $m=0,1/2,1,5/2$ is used below. These bounds deliberately retain simple polynomial powers rather than optimizing the target-spin dependence.

In any anchored momentum fiber, an exact-span vector obeys $\|A_{a,\ell}(k)\|_k\leq\sqrt{2\ell-1}\|A_{a,\ell}\|_2$. Consequently

\[
\sup_k\|A_a(k)\|_k\leq Ca^6,
\qquad
\sup_k\left\|\sum_{\ell>R}A_{a,\ell}(k)\right\|_k
\leq Ca^6e^{-\kappa'R/a^2}.
\tag{6}
\]

The constants are uniform in $a,R,k$. The second estimate follows by using half the exponential in (4) for the cutoff and summing the remainder as in (5).

## Uniform residual average with a larger bath carrier

Let $c\geq1$ be the bath auxiliary size and $\theta_c=\theta_{c-1/2,0}$. The existing finite-interval arguments give two absolute estimates for exact-span odd sources $A_{a,\ell}$ and $A_{a,m}$:

* Their overlapping spatial contacts have total absolute value at most $C(\ell+m)2^{-r}\|A_{a,\ell}\|_2\|A_{a,m}\|_2$ whenever $\ell+m\leq\varepsilon_0\sqrt c$.
* Their complete signed remote Fourier tail is bounded by $C(\ell m)^{5/2}r^2c^{-4}\|A_{a,\ell}\|_2\|A_{a,m}\|_2$, without that span restriction.

These are respectively the whole-sector common-rotation contraction in [the fixed-carrier argument](fixed-carrier-current-bound.md#contraction-of-the-full-local-rank-one-channel) and the parity-source estimate in [the source calculation](parity-source-contraction.md#odd-target-and-signed-spatial-tail). Their proofs are not repeated. They apply to every momentum phase and preserve the complete auxiliary sources.

Truncate (3) at $R=\lfloor\varepsilon_0\sqrt c/2\rfloor$. Summing the contact bound costs $CH_1H_0\leq Ca^{12}$; summing the remote bound costs $CH_{5/2}^2\leq Ca^{20}$. Equation (6) and fiber unitarity control the removed tail. Thus, uniformly in momentum and every $r\geq1$,

\[
\boxed{
|\langle A_a(k),\theta_c(k)^rA_a(k)\rangle_k|
\leq C\left[
a^{12}2^{-r}+a^{20}\frac{r^2}{c^4}
+a^{12}e^{-\kappa_0\sqrt c/a^2}\right].
}
\tag{7}
\]

Small values of the integer cutoff are absorbed by increasing the absolute constant. Averaging the actual unitary orbit gives, for $n\geq2$,

\[
J_{a;n,c}^A(k)=\frac1n\sum_{r=0}^{n-1}\theta_c(k)^rA_a(k),
\]

\[
\boxed{
\sup_k\|J_{a;n,c}^A(k)\|_k^2
\leq C\left[
\frac{a^{12}}n+a^{20}\frac{n^2}{c^4}
+a^{12}e^{-\kappa_0\sqrt c/a^2}\right].
}
\tag{8}
\]

Choose an allowed half-integer size $c=c_{a,n}$ with

\[
a^4n^{3/4}\leq c\leq2a^4n^{3/4}.
\tag{9}
\]

Then $a^{20}n^2/c^4\leq a^4/n$, and $e^{-\kappa_0\sqrt c/a^2}\leq C/n$, since $\sqrt c/a^2\geq n^{3/8}$. Therefore

\[
\boxed{\sup_k\|J_{a;n,c_{a,n}}^A(k)\|_k\leq Ca^6n^{-1/2}.}
\tag{10}
\]

## Keep the exact nonzero-momentum correction

Use the convention that physical translation acts by $e^{ik}$. Set

\[
q=S^z(k),\quad \|q\|=\frac12,\quad d=e^{ik}-1,\quad
D_a(k)=B_a(k)-v_aq,
\]

\[
\zeta_a(k)=a^2(1-r_ae^{ik})=1-a^2r_ad.
\]

The source (3) obeys the exact relation

\[
A_a(k)=\zeta_a(k)D_a(k)-v_aa^2r_ad\,q,
\qquad |\zeta_a(k)|\geq1.
\tag{11}
\]

Let $J^D=n^{-1}\sum_{r<n}\theta_c(k)^rD_a(k)$. Unitarity and (10) give

\[
\boxed{\|J^D(k)\|_k\leq Ca^6n^{-1/2}+Ca^4|d|.}
\tag{12}
\]

Define the actual rectangle primitive

\[
P_{n,c}(k)=\frac1n\sum_{r=0}^{n-2}(n-1-r)\theta_c(k)^rB_c(k).
\tag{13}
\]

The exact boundary-spin covariance gives $\sup_k\|B_c(k)\|_k^2\leq\chi_c(2c^2-1)$. Hence (9) implies

\[
\boxed{\sup_k\|P_{n,c_{a,n}}(k)\|_k\leq Ca^8n^{5/2}.}
\tag{14}
\]

The rectangle cocycle and spin exchange relation hold in every fiber:

\[
(I-\theta_c)B_a=(I-\Theta_a)B_c,
\qquad (\theta_c-I)q=dB_c.
\]

They produce the exact, momentum-dependent identity

\[
\boxed{
D_a-J^D=(1+v_ad-\Theta_a)P_{n,c}.
}
\tag{15}
\]

The term $v_adP$ is retained. Replacing (15) by its zero-momentum coboundary would lose a contribution of the same order on the Euler scale.

## A quantitative Euler source estimate

Put $U=\Theta_a(k)$, $\lambda=e^{iv_ak}$, and $\lambda_0=1+v_ad$. Since $(U-I)q=dB_a$, equation (15) is equivalent to

\[
\boxed{(U-\lambda)(q+dP)=dJ^D+(\lambda_0-\lambda)(q+dP).}
\tag{16}
\]

Telescope $U^m-\lambda^m$ and use both unitary norms. For $m\geq0$,

\[
\begin{aligned}
\|U^mq-\lambda^mq\|
\leq{}&2|d|\|P\|\\
&+m\left[|d|\|J^D\|
+|\lambda_0-\lambda|\left(\frac12+|d|\|P\|\right)\right].
\end{aligned}
\tag{17}
\]

Negative powers have the same bound with $|m|$. Take $k=p/(v_aN)$, $|p|\leq P_0$ and $|m|\leq T_0N$. Since $v_a\asymp a^2$, $|d|\leq C_{P_0}/(a^2N)$ and $|\lambda_0-\lambda|\leq C_{P_0}/N^2$. Inserting (12) and (14) gives

\[
\boxed{
\sup_{\substack{|p|\leq P_0\\|m|\leq T_0N}}
\left\|\Theta_a\!\left(\frac p{v_aN}\right)^m q
-e^{ipm/N}q\right\|
\leq C_{P_0,T_0}\left[
\frac{a^6n^{5/2}}N+\frac{a^4}{\sqrt n}+\frac1N\right].
}
\tag{18}
\]

Choose $n$ of order $(N/a^2)^{1/3}$, rounded to an integer at least two. For $N\geq8a^2$, this proves the explicit estimate

\[
\boxed{
\sup_{\substack{|p|\leq P_0\\|m|\leq T_0N}}
\left\|\Theta_a\!\left(\frac p{v_aN}\right)^m q
-e^{ipm/N}q\right\|
\leq C_{P_0,T_0}\left[
a^{13/3}N^{-1/6}+N^{-1}\right].
}
\tag{19}
\]

Equation (1) makes the right side vanish. This is an actual source-vector estimate, uniform over the indicated momenta and iteration times, rather than a bound on only one scalar contact. All iterations in (17) act on the exact source and primitive in their original fiber.

## Variance saturation on the prescribed box

The established [Euler-to-prefix proof](cut-carrier-reconstruction.md#weak-convergence-saturates-the-exact-variance) now applies with varying $a$ after scaling physical distance by $v_aN$. For clarity, its inputs remain uniform: the physical spin multiplier has modulus at most one; (19) gives its weak convergence at momentum $p/(v_aN)$ to $e^{ip}$; and the physical one-spin projection coefficients $\beta_{a,N}$ satisfy

\[
\frac1{v_aN}\sum_x|\beta_{a,N}(x)|^2\leq1.
\]

The associated step functions $h_{a,N}(u)=\beta_{a,N}(\lfloor v_aNu\rfloor)$ therefore have bounded $L^2$ norm. Their exact Ward identity and (19) make their distributional derivative converge to $\delta_0-\delta_1$. Every weak $L^2$ limit is consequently $\mathbf1_{[0,1)}$, whose squared norm saturates the bound one. Thus the convergence is strong, including the disappearance of the component outside the physical one-spin sector. This proves (2) without assuming positivity of the spin correlation profile.

The same argument covers every fixed multiple of $N$ and signed prefixes by the existing reflection identity. Step approximation with the exact product-trace packet norms gives, for every Schwartz profile $f$,

\[
\boxed{
\left\|
\frac1{\sqrt{\chi_aN}}\sum_j f(j/N)\Theta_a^jB_{a,0}^z
-\frac1{\sqrt{v_aN}}\sum_xf(x/(v_aN))\sigma_x^z
\right\|_2\longrightarrow0
}
\tag{20}
\]

on (1). As before, a common physical Hamiltonian or charge evolution preserves this error exactly, so the static reconstruction is uniform over all common observation times.

The classical normalized return $R_N^{\rm cl}(4N/3)/N$ already tends to zero. Equation (2) therefore implies

\[
\frac1N\left|
\left\langle K_N/a,\mathcal E_{a,N}^{L}(K_N/a)\right\rangle
-R_N^{\rm cl}(4N/3)\right|\longrightarrow0
\tag{21}
\]

on (1), with $L=\operatorname{round}(4\chi_aN)$. No unknown constant from a fixed-$a$ qualitative Euler theorem is used.

## Relation to the remaining matching problem

The new window is complementary to the small-prefix semiclassical window, now strengthened separately to $N^{13}=o(\log a)$ by [the fixed-order channel comparison](fixed-order-spatial-comparison.md). The polynomial large-prefix result allows, for example, $N=a^{27}$. With $\delta^{-2}=v_aN$, its sufficient physical condition is $\delta^2a^{28}\to0$, or $a=o(\delta^{-1/14})$. This lies inside the size requirement $a=o(\delta^{-3/5})$ associated with the proposed late fixed-probe current regime. Thus static physical-to-cut source reconstruction can be supplied on such a diagonal.

The exponent $26$ is conservative and follows from explicitly unoptimized range moments and bath-size selection. It is not a proposed physical crossover exponent. The actual quantum-to-classical index-chain dynamics at time $TN^{3/2}$ is still uncontrolled on this new window: the existing sufficient condition $N^{15}=o(\log\log\log a)$ has the opposite ordering of scales. Neither (20) nor (21) closes that dynamical gap, and the conditional late-current estimate itself remains unproved. The new result removes the static source obstruction on a polynomial large-prefix regime without asserting the fundamental/calibrated Hamiltonian comparison or a stationary KPZ profile.
