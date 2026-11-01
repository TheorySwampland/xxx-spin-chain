# A uniform rapidity discretization of the quantum cut flow

Date: 2026-11-01. Status: analytic finite-step approximation, uniform in auxiliary spin, not independently reviewed. No numerical computation was performed.

The accelerated quantum cut-chain flow can be approximated by a specified number of commuting rapidity transformations with an explicit error independent of the auxiliary spin. For a normalized smooth spin packet of index length $N$, the generator error gains a factor $N^{-1/2}$ through the exact spin continuity identity. At index time of order $N^{3/2}$, this reduces growing-time quantum-to-classical matching to a static comparison of order $N^{13/2+\varepsilon}$ transformations.

That static comparison is not established by the discretization alone. The subsequent [finite-network construction](finite-rapidity-network.md) and [quantitative spin comparison](growing-spin-classical-comparison.md) establish it in the explicit window $N^{15}=o(\log\log\log a)$. The result below quantifies the time-discretization part of that argument without claiming the fundamental Hamiltonian comparison.

## Convention and result

Use the full physical tracial realization of the cut chain in [the rapidity-chain calculation](cut-rapidity-chain.md). Write

\[
a=s+\frac12,\qquad \theta_\lambda=\theta_{s,\lambda},\qquad
B_\lambda=B_{s,\lambda;0},\qquad
n_j=\frac{\theta_0^jB_0}{a},
\]

\[
\eta_a=\tau((n_0^z)^2)=\frac{a^2-1/4}{3a^2}\in[1/4,1/3].
\tag{1}
\]

The time group $V_a(t)$ has generator

\[
\mathcal A_a=-ia\operatorname{ad}\!\left(2\sum_jH_{J_{j,j+1}}\right).
\tag{2}
\]

It is the negative-sign group used in [the uniform integrated-current bound](uniform-quantum-current.md). Define the centered static transformation and its bounded difference generator by

\[
U_{a,h}=\theta_{ah}\theta_0^{-1},\qquad
\mathcal D_{a,h}=\frac{U_{a,h}-I}{h},\qquad 0<h\leq1.
\tag{3}
\]

All these transformations commute with $V_a(t)$. For a real Schwartz profile $f$, put

\[
Z_{a,N}(f)=\frac1{\sqrt{\eta_aN}}
\sum_{j\in\mathbb Z}f(j/N)n_j^z,\qquad N\geq1.
\tag{4}
\]

Complex profiles follow by linearity. For every $1\leq p<2$, let

\[
\beta_p=\frac{2-p}{2p},\qquad
\gamma_p=\frac{\beta_p}{2+\beta_p}
=\frac{2-p}{2+3p}.
\tag{5}
\]

There are constants independent of $a,N,h,t$ such that

\[
\boxed{
\|\mathcal A_aZ_{a,N}(f)-\mathcal D_{a,h}Z_{a,N}(f)\|_p
\leq C_{p,f}N^{-1/2}h^{\gamma_p},
\qquad
\|\mathcal D_{a,h}Z_{a,N}(f)\|_p
\leq C_{p,f}N^{-1/2}.
}
\tag{6}
\]

Consequently, for $t\geq0$ and $m=\lfloor t/h\rfloor$,

\[
\boxed{
\|V_a(t)Z_{a,N}(f)-U_{a,h}^{m}Z_{a,N}(f)\|_p
\leq\frac{C_{p,f}}{\sqrt N}
\left[t h^{\gamma_p}+\sqrt{th}+h\right].
}
\tag{7}
\]

Negative time uses the inverse curve, with the identical estimate. The endpoint $p=1$, where $\gamma_1=1/5$, is included explicitly in the proof.

## Uniform variation of the actual stationary tangent

Let

\[
D_\lambda^\alpha=\partial_\lambda B_\lambda^\alpha.
\]

The [stationary tangent representation](stationary-quantum-tangent.md) identifies it with the same finite two-spin matrix at every real rapidity, embedded through the commuting product-trace pair

\[
q_\lambda=\frac{B_\lambda}{a},\qquad
r_\lambda=\frac{\theta_\lambda(B_\lambda)}a.
\tag{8}
\]

The [Schatten tangent bound](stationary-tangent-schatten-bound.md) therefore gives $\|D_\lambda^\alpha\|_p\leq C_p$, uniformly in $a,\lambda$, for $1\leq p<2$. Integration in rapidity gives

\[
\|q_\lambda-q_\mu\|_p\leq C_p\frac{|\lambda-\mu|}{a}.
\tag{9}
\]

All vector norms here may be read as the sum of the three component norms. The second member of the pair obeys the same bound with a factor three. Indeed the exact exchange identity is

\[
B_\lambda+\theta_\lambda(B_\mu)
=B_\mu+\theta_\mu(B_\lambda).
\]

It implies

\[
\theta_\lambda(B_\mu)-\theta_\mu(B_\mu)
=(\theta_\mu-I)(B_\lambda-B_\mu),
\]

and hence

\[
\boxed{
\|r_\lambda-r_\mu\|_p
\leq3C_p\frac{|\lambda-\mu|}{a}.
}
\tag{10}
\]

This argument uses a finite refactorization identity and tracial isometry; it does not differentiate a remote boundary approximation.

For $0<\epsilon\leq1$, define in this pair

\[
A_\lambda=(q_\lambda+r_\lambda)^2,\qquad
C_\lambda=q_\lambda\times r_\lambda,
\]

\[
D_{\lambda,\epsilon}^\alpha
=4\int_0^\infty e^{-u(A_\lambda+\epsilon I)}
C_\lambda^\alpha e^{-u(A_\lambda+\epsilon I)}\,du.
\tag{11}
\]

The two site factors commute within each pair; pairs at different rapidities need not commute. Positivity of $A_\lambda$ and boundedness of the normalized spins are sufficient below. The matrix cutoff estimate gives

\[
\|D_\lambda^\alpha-D_{\lambda,\epsilon}^\alpha\|_p
\leq C_p\epsilon^{\beta_p}.
\tag{12}
\]

For $p=1$, the same adjacent-total-spin-block proof applies directly. If $T=a\sqrt\epsilon$, its bound reads

\[
\|D-D_\epsilon\|_1
\leq\frac2a\sum_{n\geq1}\frac{T^2}{n^2+T^2}
\leq\frac2a\int_0^\infty\frac{T^2}{x^2+T^2}\,dx
=\pi\sqrt\epsilon.
\tag{13}
\]

Thus no extrapolation from an uncontrolled endpoint is needed.

Equations (9)–(10), the uniform component operator bounds, and telescoping products imply

\[
\|A_\lambda-A_\mu\|_p+
\|C_\lambda^\alpha-C_\mu^\alpha\|_p
\leq C_p\frac{|\lambda-\mu|}{a}.
\tag{14}
\]

The noncommutative Duhamel formula and contraction of both positive semigroups give

\[
\|e^{-uA_\lambda}-e^{-uA_\mu}\|_p
\leq u\|A_\lambda-A_\mu\|_p.
\]

Apply this to the two exponential factors in (11), and estimate the middle-factor difference separately. The integrals of $e^{-2\epsilon u}$ and $u e^{-2\epsilon u}$ are of orders $\epsilon^{-1}$ and $\epsilon^{-2}$ respectively. Consequently

\[
\boxed{
\|D_{\lambda,\epsilon}^\alpha-D_{\mu,\epsilon}^\alpha\|_p
\leq C_p\epsilon^{-2}\frac{|\lambda-\mu|}{a}.
}
\tag{15}
\]

Combining the two cutoff errors with (15), and choosing $\epsilon=(|\lambda-\mu|/a)^{1/(2+\beta_p)}$ when $|\lambda-\mu|\leq a$, proves the uniform Hölder estimate

\[
\boxed{
\|D_\lambda^\alpha-D_\mu^\alpha\|_p
\leq C_p\left(\frac{|\lambda-\mu|}{a}\right)^{\gamma_p}.
}
\tag{16}
\]

This is a modulus for the actual stationary tangent in its common physical tracial algebra. A one-point tangent law alone would not give (16).

## Centered quotient and packet continuity

The exact exchange identity at $\mu=0$ gives, for every cut index $j$,

\[
\boxed{
(U_{a,h}-I)n_j
=\theta_0^{j-1}(\theta_0-I)
\frac{B_{ah}-B_0}{a}.
}
\tag{17}
\]

Since

\[
\frac{B_{ah}-B_0}{ah}
=\frac1h\int_0^hD_{au}\,du,
\]

the actual cut-chain generator and (16) imply

\[
\mathcal A_an_j=\theta_0^{j-1}(\theta_0-I)D_0,
\]

\[
\mathcal A_an_j-\mathcal D_{a,h}n_j
=\theta_0^{j-1}(\theta_0-I)E_{a,h},
\qquad
E_{a,h}=D_0-\frac1h\int_0^hD_{au}\,du,
\]

\[
\boxed{\|E_{a,h}\|_p\leq C_ph^{\gamma_p}.}
\tag{18}
\]

All constants are independent of $j$ and $a$. Summation by parts in the cut index now retains the long-wave cancellation. If $f_j=f(j/N)$, then

\[
\sum_jf_j\theta_0^{j-1}(\theta_0-I)E
=\sum_j(f_{j-1}-f_j)\theta_0^{j-1}E,
\]

\[
\sum_j|f_{j-1}-f_j|\leq\|f'\|_{L^1}.
\tag{19}
\]

Dividing by $\sqrt{\eta_aN}$ and using $\eta_a\geq1/4$ proves the first assertion of (6). The same calculation with $h^{-1}\int_0^hD_{au}\,du$ instead of $E$ proves the second. Bounding every spin separately before summing would lose a factor $N$ and would miss this estimate.

## Approximation of the actual time group

The exact commutation of $V_a(t)$ and $U_{a,h}$ gives a Duhamel estimate on a packet in the generator domain:

\[
\|V_a(t)Z-e^{t\mathcal D_{a,h}}Z\|_p
\leq t\|(\mathcal A_a-\mathcal D_{a,h})Z\|_p.
\tag{20}
\]

Here $e^{t\mathcal D_{a,h}}$ is a contraction: it is the Poisson average of $U_{a,h}^r$ with mean $t/h$. For every nonnegative integer $r$,

\[
\|U_{a,h}^rZ-U_{a,h}^mZ\|_p
\leq |r-m|h\|\mathcal D_{a,h}Z\|_p.
\]

The Poisson mean absolute deviation from $m=\lfloor t/h\rfloor$ is at most $\sqrt{t/h}+1$. Combining this observation, (20), and (6) proves (7). Finite profiles are a core, and the $\ell^1$ summability in (19), together with the generator bounds, permits the Schwartz extension in its graph norm. Strong continuity of the fixed-$a$ tracial group in $L^1$ follows by density from bounded local observables, so the endpoint argument uses the actual group as well.

## A specified static-word target at the KPZ scale

The component spins in (4) commute and are independent in the product trace. Their normalized one-site values are uniformly bounded and centered. Consequently

\[
\sup_{a\geq1,N\geq1}\|Z_{a,N}(f)\|_q<\infty
\qquad(1\leq q<\infty),
\tag{21}
\]

with a constant depending on $q,f$. Both the true time group and the static transformations preserve these norms. If $E$ is their difference on a packet, interpolation gives

\[
\|E\|_2\leq\|E\|_1^{1/3}\|E\|_4^{2/3}
\leq C_f\|E\|_1^{1/3}.
\tag{22}
\]

Take $t=TN^{3/2}$ with $T$ in a fixed compact interval, fix $\zeta>0$, and choose

\[
\boxed{
h_N=N^{-5-\zeta},\qquad
m_N(T)=\lfloor TN^{13/2+\zeta}\rfloor.
}
\tag{23}
\]

At $p=1$, the first term in (7) is $O_T(N^{-\zeta/5})$; its other terms decay faster. Therefore

\[
\boxed{
\sup_{a\geq1}\sup_{0\leq T\leq T_0}
\|V_a(TN^{3/2})Z_{a,N}(f)
-U_{a,h_N}^{m_N(T)}Z_{a,N}(f)\|_2
\leq C_{f,T_0,\zeta}N^{-\zeta/15}.
}
\tag{24}
\]

The bound is an upper estimate, not an optimized discretization exponent. Pairing with a second normalized packet, whose $L^2$ norm is uniformly bounded, gives the same order for its two-point covariance error. The actual iteration count, rather than a vague slowly growing choice, is fixed in (23).

The classical centered rapidity transformation and selected Ishimori group satisfy the same exchange identity, product-spin moment bounds, and bounded regularization formulas with commuting coordinates. The same argument therefore gives (24) for the classical normalized packet $Z_{\infty,N}=\sqrt{3/N}\sum_jf(j/N)n_j^z$. Thus matching the quantum and classical critical covariances on a diagonal $a=a_N\to\infty$ reduces to the explicitly static condition

\[
\begin{aligned}
&\tau\!\left[
Z_{a_N,N}(f)^*
U_{a_N,h_N}^{m_N(T)}Z_{a_N,N}(g)\right]\\
&\qquad-
\mathbb E\!\left[
\overline{Z_{\infty,N}(f)}
U_{\infty,h_N}^{m_N(T)}Z_{\infty,N}(g)\right]
\longrightarrow0.
\end{aligned}
\tag{25}
\]

One may impose (25) pointwise in $T$ and use the covariance bound and dominated convergence for a Laplace resolvent, or uniformly on compact $T$ intervals for a time-domain comparison. Equation (24) controls the time-discretization errors independently of this choice.

Existing fixed-word semiclassical convergence does not establish (25): the packet contains a growing number of cut spins, the rapidity step tends to zero, and the word length grows as the power in (23). A quantitative static transfer or refactorization estimate is still required jointly in these three parameters. The new uniform integrated-current bound controls actual packet increments but does not by itself compare the quantum and classical static words.

The [finite rapidity network](finite-rapidity-network.md) now expresses (25) as an exact trace over finitely many independent auxiliary spins. A [polynomial vertex comparison](growing-spin-classical-comparison.md) supplies the required joint estimate on a very slow explicit diagonal. Neither statement estimates the physical difference flow $H-K_a$.

No leading scale or profile is identified by (24). It does provide a quantitative replacement for the previously unqualified infinitesimal-rapidity approximation, with the singular stationary tangent retained and with no exponential-in-time stability estimate.
