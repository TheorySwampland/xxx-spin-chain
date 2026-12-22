# An instantaneous packet-generator cutoff on the polynomial prefix window

Date: 2026-11-01. Status: analytic triangular-array fluctuation theorem and a limitation on generator matching, not independently reviewed. No numerical computation was performed.

On the polynomial large-prefix regime, the normalized instantaneous quantum packet generator and its classical counterpart have different Gaussian limits. If $a=a_N\to\infty$, $a=o(\sqrt N)$, and $\log a/\log N\to r$, then the quantum limit has variance $2r\|f'\|_2^2$, while the selected classical generator has variance $\|f'\|_2^2$ under the same normalization. In particular $N/a^{26}\to\infty$ allows only $r\leq1/26$, giving a strict mismatch.

This excludes a direct stationary-generator comparison on that window, even in bounded tests and subquadratic moments. It does not exclude matching of time-integrated currents, bounded-time semigroups, scalar resolvents, or the eventual two-point profile. Such a comparison would have to control the temporal regularization of the differing instantaneous source.

## Quantum generator and exact current input

Use the accelerated spin-$s$ cut flow from [the uniform current note](uniform-quantum-current.md), with $a=s+1/2$, normalized spins $n_j=S_j/a$, and negative-sign generator $\mathcal A_a$ fixed there. Its component continuity equation is

\[
\mathcal A_an_j^z=T_j^z-T_{j-1}^z,
\qquad
T_j^z=-i[2H_{J_{j,j+1}},S_j^z].
\tag{1}
\]

Put

\[
\eta_a=\tau((n_j^z)^2)=\frac{a^2-1/4}{3a^2},\qquad
Z_{a,N}(f)=\frac1{\sqrt{\eta_aN}}\sum_jf(j/N)n_j^z,
\tag{2}
\]

where $f$ is a real compactly supported smooth function. The exact two-spin tangent calculation gives

\[
\boxed{
\tau(T_j^z)=0,\qquad
\tau(T_j^zT_k^z)=\sigma_a^2\mathbf1_{j=k},
\qquad
\sigma_a^2=\frac13\left(2H_{2a-1}-1+\frac1{2a}\right).
}
\tag{3}
\]

Both one-site partial traces of $T_j^z$ vanish, which proves the adjacent-bond orthogonality in (3); disjoint bonds factorize. The [exact radial spectrum](stationary-tangent-schatten-bound.md#exact-radial-spectrum) also gives

\[
\boxed{\|T_j^z\|_{\rm op}\leq\sqrt{4a^2-1}\leq2a.}
\tag{4}
\]

The currents on adjacent bonds need not commute. None of the arguments below treats them as independent.

Define the normalized instantaneous generator

\[
Y_{a,N}(f)=\frac{N}{\sqrt{\log N}}\mathcal A_aZ_{a,N}(f),
\qquad
w_{N,j}=N[f((j+1)/N)-f(j/N)].
\]

Summation by parts in (1) gives exactly

\[
\boxed{
Y_{a,N}(f)
=-\frac1{\sqrt{\eta_aN\log N}}
\sum_jw_{N,j}T_j^z.
}
\tag{5}
\]

The coefficients are uniformly bounded, supported on $O_f(N)$ bonds, and their squared Riemann sum tends to $\|f'\|_2^2$. Hence

\[
\boxed{
\tau(Y_{a,N}(f)^2)
=\frac{\sigma_a^2}{\eta_a\log N}
\frac1N\sum_jw_{N,j}^2.
}
\tag{6}
\]

The exact coefficient has asymptotic

\[
\frac{\sigma_a^2}{\eta_a}=2\log a+O(1)
\qquad(a\to\infty).
\tag{7}
\]

This is the finite-spin current cutoff which remains after susceptibility normalization.

## Quantum fluctuation theorem

Assume

\[
\boxed{
a_N\to\infty,\qquad a_N=o(\sqrt N),\qquad
\frac{\log a_N}{\log N}\longrightarrow r\in[0,1/2].
}
\tag{8}
\]

Then, in the tracial spectral law of the self-adjoint observable (5),

\[
\boxed{
Y_{a_N,N}(f)\Longrightarrow
\mathcal N(0,2r\|f'\|_2^2).
}
\tag{9}
\]

At $r=0$, the limit is the point mass at zero, and the convergence already holds in tracial $L^2$. For every $0<p<2$, the absolute $p$th moment converges to its Gaussian value. The quantum second moment itself converges by (6), independently of the moment argument below.

Here is an elementary blocking proof retaining the noncommuting adjacent bonds. Choose an integer block size

\[
m_N=\max\left\{1,\left\lfloor(N/a_N^2)^{1/4}\right\rfloor\right\}.
\tag{10}
\]

It tends to infinity and is $o(N)$. Partition the finite current support into blocks of $m_N$ retained consecutive bonds, omitting one bond between successive blocks. Different retained blocks then involve disjoint site algebras. Their self-adjoint sums commute with one another and have independent scalar spectral laws in the product trace, even though currents within each block need not commute.

Let $\widetilde Y_N$ be the sum of those normalized block observables. Equation (3) bounds the removed bonds by

\[
\|Y_{a_N,N}-\widetilde Y_N\|_2^2
\leq C_f\frac{\sigma_{a_N}^2}{\eta_{a_N}\log N}
\left(m_N^{-1}+N^{-1}\right)
\longrightarrow0.
\tag{11}
\]

The prefactor is bounded on (8). For any fixed real $t$, tracial Duhamel and Cauchy–Schwarz therefore give

\[
\left|\tau(e^{itY_{a_N,N}})-\tau(e^{it\widetilde Y_N})\right|
\leq |t|\|Y_{a_N,N}-\widetilde Y_N\|_1
\leq |t|\|Y_{a_N,N}-\widetilde Y_N\|_2\to0.
\tag{12}
\]

This is the step which removes the omitted, noncommuting current bonds without assuming classical independence for the full sum.

Each retained normalized block $B_{N,b}$ has mean zero. Its operator norm, using (4), is at most

\[
\boxed{
\max_b\|B_{N,b}\|_{
\rm op}
\leq C_f\frac{a_Nm_N}{\sqrt{N\log N}}
\leq C_f\frac{(a_N^2/N)^{1/4}}{\sqrt{\log N}}
\longrightarrow0.
}
\tag{13}
\]

Their total variance tends to $2r\|f'\|_2^2$ by (6) and (11). The scalar characteristic function of each block has Taylor remainder bounded by

\[
\left|\tau(e^{itB_{N,b}})-1
+\frac{t^2}2\tau(B_{N,b}^2)\right|
\leq\frac{|t|^3}{6}
\|B_{N,b}\|_{\rm op}\tau(B_{N,b}^2).
\]

Summing this remainder gives $o(1)$ by (13) and the bounded total variance. Multiplication of the independent block characteristic functions proves

\[
\tau(e^{it\widetilde Y_N})
\longrightarrow e^{-r t^2\|f'\|_2^2}.
\tag{14}
\]

Equations (12)–(14) prove (9). The bounded quantum second moments make $|Y_{a_N,N}|^p$ uniformly integrable for every $p<2$, proving the asserted absolute-moment convergence. Finite real combinations of profile derivatives or spin components can be handled by the same block argument; the single component already suffices for the obstruction below.

## Adopted classical normalization

For the selected unit-label classical chain, use

\[
\mathcal A_\infty n_j=g_j-g_{j-1},\qquad
g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}},
\qquad
Z_{\infty,N}(f)=\sqrt{\frac3N}\sum_jf(j/N)n_j^z.
\tag{15}
\]

The coefficient is $\kappa=1$, the same classical clock as the accelerated quantum group in (1). The adopted [critical-current theorem, equations (2)–(4)](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/critical-current-field.md) gives

\[
\sqrt{\frac3{N\log N}}\sum_jf'(j/N)g_j^z
\Longrightarrow\mathcal N(0,\|f'\|_2^2),
\tag{16}
\]

with all absolute moments of order below two converging. That theorem retains the dependence between adjacent classical currents and is used here as prior work.

Replacing $f'(j/N)$ by $w_{N,j}$ has vanishing error in every fixed $L^p$, $1<p<2$: the uniform coefficient difference is $O_f(N^{-1})$, there are $O_f(N)$ terms, and $\|g_j^z\|_p<\infty$, so the normalized error is at most $C_{p,f}/\sqrt{N\log N}$. Therefore

\[
\boxed{
\frac{N}{\sqrt{\log N}}\mathcal A_\infty Z_{\infty,N}(f)
\Longrightarrow\mathcal N(0,\|f'\|_2^2).
}
\tag{17}
\]

The classical variables in (17) have infinite second moment at every fixed nontrivial packet size. Its Gaussian limiting variance describes bounded-test convergence and subquadratic moments, not convergence of those microscopic second moments. The mismatch with (9) consequently persists in a topology where both sides have controlled moments; it is not merely the already known infinite-versus-finite second-moment distinction.

## Consequence on the polynomial large-prefix window

The [polynomial prefix theorem](polynomial-prefix-reconstruction.md) permits $N/a_N^{26}\to\infty$. This implies $a_N=o(\sqrt N)$ and

\[
\limsup_{N\to\infty}\frac{\log a_N}{\log N}\leq\frac1{26}.
\tag{18}
\]

Every subsequential quantum limit in (9) therefore has variance at most $\|f'\|_2^2/13$, whereas the classical limit in (17) has variance $\|f'\|_2^2$. For example, if $N=a^p$ with $p>26$, the quantum Gaussian variance is exactly $(2/p)\|f'\|_2^2$.

There is a bounded-test separation which does not require convergence of the logarithmic ratio. For every fixed $t\ne0$ and $f$ with $\|f'\|_2>0$, subsequence compactness of that ratio and (14) give

\[
\boxed{
\liminf_{N\to\infty}\tau[\cos(tY_{a_N,N}(f))]
\geq\exp\left[-\frac{t^2\|f'\|_2^2}{26}\right]
>\exp\left[-\frac{t^2\|f'\|_2^2}{2}\right],
}
\tag{19}
\]

the last expression being the classical limit. Subquadratic absolute moments likewise have different limits along each ratio-convergent subsequence. Thus a matching theorem which identifies these normalized instantaneous generators on the polynomial large-prefix regime is false.

Global adjoint SU(2) rank filtration does not remove this source: both scalar Hamiltonians map a spin-one packet to the spin-one operator sector, and subsequent time evolution preserves that rank. Moreover stationarity preserves the spectral distribution of each individual quantum generator observable and the corresponding one-time classical distribution. Evaluating these derivatives at a later common time does not erase (19). This statement concerns single-time generator laws and does not assert temporal independence.

## Meaning of the cutoff scale

The finite-spin current is bounded at magnitude $O(a)$ and has component variance $(2/3)\log a+O(1)$. The adopted classical fluctuation proof uses the natural heavy-tail cutoff $\sqrt N$, whose component variance is $(1/3)\log N+O(1)$. Their ratio is exactly the coefficient $2\log a/\log N$ appearing above.

Thus $a$ of order $\sqrt N$ is the comparison scale for this **instantaneous stationary current cutoff**. Equality of leading logarithms there would not prove quantum/classical dynamics or identify a hydrodynamic crossover. The theorem was proved on $a=o(\sqrt N)$; its endpoint and larger-spin regimes require their own fluctuation treatment if needed.

At the KPZ clock $N^{3/2}$, both unregularized generators remain singular, so disagreement of the normalized derivatives does not disprove covariance matching. The uniform time-integrated-current estimates and the commuting rapidity approximations operate in different, weaker topologies and are not contradicted. A compatible growing-time proof on $N/a^{26}\to\infty$ must retain time smoothing or another dynamical suppression of the cutoff-dependent source, rather than infer the needed propagation comparison from stationary generator averaging alone.
