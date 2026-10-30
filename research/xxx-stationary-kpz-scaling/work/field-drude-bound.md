# A quantitative weak-field Drude lower bound

Date: 2026-10-29. Status: analytic consequence of the explicit charge tower and its range bound, not independently reviewed. No numerical calculation was performed. This is a finite-field transport constraint, not the zero-field KPZ profile.

The selected auxiliary-spin charges give a microscopic lower bound

\[
\boxed{\mathscr D(h)\geq c h^2\log\frac1{|h|}}
\qquad(0<|h|<h_0)
\tag{1}
\]

for positive constants $c,h_0$. Here the temperature has already been set to infinity, $h$ is the dimensionless source in $e^{2hM}$, and $\mathscr D$ denotes the thermodynamic-first current spectral atom, with no conventional temperature prefactor. The estimate establishes a divergent quadratic response. It gives neither an upper bound nor the zero-field atom $\mathscr D(0)$.

The divergent-curvature mechanism is already present in [Ilievski–De Nardis–Medenjak–Prosen, arXiv:1806.03288v3, equations (7)–(12)](https://arxiv.org/html/1806.03288v3): its hydrodynamic calculation has a $1/s$ large-string contribution. The construction here obtains a lower bound directly from a sparse family of explicit conserved operators and a quantitative product-state comparison. No priority claim is made.

## Definition and conserved projection

Use the physical current $j_x=(\boldsymbol S_x\times\boldsymbol S_{x+1})^z$ and the stationary product state

\[
\omega_h\big|_{\{x\}}=\frac{e^{h\sigma_x^z}}{2\cosh h},
\qquad m=\tanh h.
\]

For local densities, let

\[
(a,b)_h=\sum_x\big[\omega_h(a^\dagger\tau_xb)
-\omega_h(a^\dagger)\omega_h(b)\big].
\tag{2}
\]

After quotient and completion this is the susceptibility Hilbert space. Stationary Heisenberg evolution is unitary on it. Let $P_h$ be its conserved projection, and put

\[
\mathscr D(h)=\|P_hj\|_h^2
=\lim_{z\downarrow0}z\int_0^\infty e^{-zt}(\alpha_tj,j)_h\,dt.
\tag{3}
\]

The equality follows from the spectral theorem; the limit exists without a pointwise large-time limit of the current correlation. All thermodynamic limits in (2) are taken before $z\downarrow0$.

For any centered conserved charge density $q$ in this Hilbert space, Cauchy–Schwarz gives the elementary Mazur bound

\[
\mathscr D(h)\geq\frac{|g_Q(h)|^2}{C_Q(h)},
\qquad g_Q(h)=(j,q)_h,\quad C_Q(h)=(q,q)_h.
\tag{4}
\]

The density need only be Hilbert–Schmidt quasilocal with sufficient decay in the specified state. The charge space does not have to be complete.

## Quantitative charge input

The [conserved-charge construction](conserved-charge-dressing.md) uses

\[
Q_a=aX_{a-1/2}(a),\qquad a=1,2,4,\ldots.
\]

Take the reflection-odd part of every charge, and write its canonical anchored density as a sum of exact-span pieces,

\[
q_a=\sum_{r\geq2}q_{a,r},
\qquad \operatorname{supp}q_{a,r}\subseteq[0,r-1].
\tag{5}
\]

Each piece is a Hermitian SU(2) scalar and odd under reflection of this interval. In particular $\omega_h(q_{a,r})=0$ for every $h$. Reflection preserves the exact span and is an isometry for the tracial Hilbert–Schmidt norm, so this projection cannot worsen the range bounds.

The [range estimate](charge-locality-rate.md) proves

\[
\sum_{r>R}\|q_{a,r}\|_{2,\tau}^2
\leq C\exp[-\gamma_a(R-2)],
\qquad \gamma_a\geq\frac1{4a^3},
\tag{6}
\]

with an absolute prefactor $C$. In particular, after a harmless change of $C$,

\[
\|q_{a,r}\|_{2,\tau}\leq C e^{-r/(8a^3)}.
\tag{7}
\]

For $n$ dyadic charges with maximum auxiliary parameter $A=2^{n-1}$, write

\[
Q^{(n)}=\sum_{\ell=0}^{n-1}Q_{2^\ell}^{\rm odd},
\qquad q_r=\sum_{\ell=0}^{n-1}q_{2^\ell,r}.
\]

The static estimates already proved are

\[
A_n:=\lim_{L\to\infty}\frac{\tau(JMQ^{(n)})}{L}
\geq\frac n{16},
\qquad C_n(0)\leq\frac{5n}{4}.
\tag{8}
\]

Define weighted density moments

\[
\mathcal M_p(\theta)=\sum_{r\geq2}(r+2)^p
e^{\theta(r+2)}\|q_r\|_{2,\tau}.
\]

For $0\leq\theta\leq1/(16A^3)$, equation (7) gives the deliberately coarse but uniform bound

\[
\boxed{\mathcal M_p(\theta)\leq C_p n A^{3(p+1)}}.
\tag{9}
\]

No optimization of the auxiliary cutoff exponent below depends on the sharp harmonic-number improvement to (6).

## Perturbing the susceptibility

For an interval containing $N$ sites, the density of $\omega_h$ relative to normalized trace is

\[
D_m=\prod_{x=1}^N(1+m\sigma_x^z).
\]

A spin-flip-even observable only sees its even part $D_{\rm ev}=(D_m+D_{-m})/2$. Expanding the product and using $\binom Nr\leq N^r/r!$ gives

\[
\|D_{\rm ev}-1\|\leq\cosh(|m|N)-1
\leq\frac12m^2N^2e^{|m|N}.
\tag{10}
\]

If the support intervals of $q_r$ and $\tau_xq_s$ are disjoint, their covariance vanishes in both product states. There are at most $r+s$ overlapping translations, and their union has at most $r+s$ sites. Each product is spin-flip even. The tracial Schatten inequality

\[
|\tau(Dab)|\leq\|D\|\,\|a\|_{2,\tau}\|b\|_{2,\tau}
\]

and (10) therefore imply

\[
\begin{aligned}
|C_n(h)-C_n(0)|
&\leq C m^2\sum_{r,s}(r+s)^3e^{|m|(r+s)}
\|q_r\|_{2,\tau}\|q_s\|_{2,\tau}\\
&\leq C m^2\mathcal M_3(|m|)\mathcal M_0(|m|)\\
&\leq C m^2n^2A^{15}.
\end{aligned}
\tag{11}
\]

The middle inequality uses $(r+s)^3\leq4(r^3+s^3)$. Centered subtraction introduces no additional terms because every range density has zero biased mean.

For fixed $A$, this also proves continuity of the susceptibility at $h=0$. More generally, when $|m|\leq1/(16A^3)$, the weighted density series and its commutator series converge in the biased susceptibility Hilbert space. Indeed $\|a\|_{2,\omega_h}^2\leq(1+|m|)^r\|a\|_{2,\tau}^2$ on $r$ sites, while commutation and overlap summation cost only polynomial factors in $r$. The coefficientwise conservation of the transfer charge thus extends to strong conservation in that Hilbert space. This establishes the admissibility needed in (4), including when the finite family is chosen as a function of $h$ within this window.

## Perturbing the current overlap

The product $j_0\tau_xq_r$ is spin-flip odd. Its expectation is zero for disjoint supports, since $\omega_h(j_0)=0$. There are at most $r+2$ overlapping translations, whose union has at most $r+2$ sites.

For the odd density part,

\[
\left\|\frac{D_m-D_{-m}}2-m\sum_{x=1}^N\sigma_x^z\right\|
\leq\sinh(|m|N)-|m|N
\leq\frac{|m|^3N^3}{6}e^{|m|N}.
\tag{12}
\]

The linear coefficient of the full overlap is exactly $2A_n$, since $\sum_x\sigma_x^z=2M$. Consequently

\[
\boxed{
|g_n(h)-2mA_n|
\leq C|m|^3\mathcal M_4(|m|)
\leq C|m|^3nA^{15}.
}
\tag{13}
\]

In particular, for any fixed admissible scalar charge $Q$,

\[
g_Q(h)=2hA_Q+O_Q(h^3),\qquad C_Q(h)=C_Q(0)+O_Q(h^2).
\]

Equations (4) and (8) already imply, by first fixing $n$ and then increasing it,

\[
\liminf_{h\to0}\frac{\mathscr D(h)}{h^2}=+\infty.
\tag{14}
\]

This statement concerns a quadratic lower response, not the existence of a second derivative of the full Drude function.

## Choosing a growing family

Take

\[
n(h)=1+\left\lfloor\frac{\log_2(1/|h|)}{20}\right\rfloor,
\qquad A(h)=2^{n(h)-1}\leq |h|^{-1/20}.
\tag{15}
\]

Then $|m|A^3\to0$ and

\[
m^2nA^{15}\leq O\!\left(|h|^{5/4}\log\frac1{|h|}\right)\to0.
\]

Thus (11)–(13), for sufficiently small $|h|$, give

\[
C_n(h)\leq2n,\qquad |g_n(h)|\geq\frac{|m|n}{16}.
\tag{16}
\]

Inserting these inequalities into (4) proves

\[
\mathscr D(h)\geq\frac{m^2n(h)}{512}
\geq c h^2\log\frac1{|h|},
\]

which is (1). The exponent $1/20$ is only a convenient conservative choice. It does not describe a physical crossover scale.

## A microscopic critical-field moment obstruction

Let

\[
M_{2,h}(t)=4\sum_xx^2\big[
\omega_h(\alpha_t(S_x^z)S_0^z)-\omega_h(S_x^z)\omega_h(S_0^z)
\big].
\tag{17}
\]

This uses the same factor four as the zero-field problem; its total spatial mass is $1-m^2$, which tends to one. The fixed-field continuity equation gives $M_{2,h}''=8G_h$, with zero initial value and slope. Since the current commutes with total magnetization, its spectral measure in $\omega_h$ is even and positive. The atom (3) therefore gives, at every time,

\[
\boxed{M_{2,h}(t)\geq4\mathscr D(h)t^2.}
\tag{18}
\]

The remaining spectral contribution is nonnegative. In particular, this lower bound does not require a relaxation estimate uniform in $h$.

Combining (1) with the conventional critical field $h(t)=b t^{-1/3}$, for fixed $b\ne0$, gives

\[
\boxed{
\frac{M_{2,h(t)}(t)}{t^{4/3}}
\geq c_b\log t\longrightarrow\infty.
}
\tag{19}
\]

Thus a finite-field regularization at this scale cannot have uniformly integrable second moments after the proposed spatial rescaling. This is a microscopic counterpart of the logarithmic velocity-moment obstruction in [the giant-string measure](giant-string-measure.md). It does not rule out convergence against Schwartz tests, and it is not a zero-field counterexample. The [proven field-removal window](weak-field-transfer.md) is $h(t)^2t\to0$, which excludes $h(t)=b t^{-1/3}$; moreover that comparison itself concerns bounded spatial tests, not second moments.

## Limit order and source scope

The finite-field result itself does not prove that ballistic transport is absent at exactly zero field. A separate [boundary-force range construction](current-range-closure.md) now establishes $\mathscr D(0)=0$ directly. No continuity of $P_h$ at $h=0$ is used in either argument. The zero-field divergent Abel-response lower bound is established separately by the spatially cut product charges.

An older proposed stiffness bound needs particular care: [Carmelo–Prosen, arXiv:1611.08582v1, equations (62)–(66)](https://arxiv.org/pdf/1611.08582v1) gives a finite-coefficient quadratic small-magnetization expression, and its abstract and conclusion describe evidence for the absence of ballistic transport. Such a quadratic upper bound cannot be applied to the quantity (3) in the present regime while retaining (1). This note does not adjudicate every approximation in that source. It retains the explicit conserved-projection lower bound and does not use that source to close the zero-field dynamical limit.

There is also a general order-of-limits issue independent of that source. Let $\mu_L$ be the finite-ring current spectral measure normalized per site, and $\mu$ its thermodynamic limit. Fixed-time locality gives weak convergence of these positive finite measures. Vanishing $\mu_L(\{0\})$ does not imply $\mu(\{0\})=0$: for example, $(\delta_{1/L}+\delta_{-1/L})/2$ has no zero atom but converges to $\delta_0$. A sufficient missing estimate is

\[
\lim_{\eta\downarrow0}\limsup_{L\to\infty}
\mu_L([-\eta,\eta])=0.
\tag{20}
\]

Equivalently, one needs a thermodynamic-first upper bound $z\widetilde G_0(z)\to0$, or a proof that $j$ lies in the closure of the zero-field Liouvillian range. The linked boundary-force construction now provides both; the [quantitative extension](quantitative-current-bound.md) gives $z\widetilde G_0(z)=O(1/\log(1/z))$. These conclusions do not follow from the finite-volume atom calculation or the finite-field lower bound alone.

Neither (1) nor (14) identifies the profile-sensitive joint momentum-frequency limit in [the resolvent criterion](resolvent-criterion.md). The field-to-zero comparison also needs the finite-field dynamics uniformly at the observation time, which cannot be inferred from its infinite-time conserved projection alone.
