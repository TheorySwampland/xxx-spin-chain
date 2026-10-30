# Current range closure and zero spin Drude weight

Date: 2026-10-29. Status: analytic microscopic proof, not independently reviewed. No numerical computation was performed. The Hamiltonian, full tracial ensemble, and thermodynamic-first order of limits are those of the input.

The physical spin current belongs to the closure of the range of the zero-momentum Liouvillian. Consequently its thermodynamic-first zero-frequency spectral atom vanishes:

\[
\boxed{
j\in\overline{\operatorname{Ran}\delta},
\qquad \|P_{\ker\delta}j\|_0^2=0,
\qquad
\lim_{z\downarrow0}z\widetilde G(z)=0.
}
\tag{1}
\]

The proof averages exact boundary-spin time derivatives at geometrically separated auxiliary scales. At zero rapidity, all mixed force correlations beyond nearest neighbors vanish exactly. Their remaining Gram matrix is expressed exactly through the finite Racah charge kernel. An elementary common-scale limit then supplies a microscopic range approximation without assuming completeness of quasiparticle charges or a classical dynamical limit.

Immediate consequences are $M_2(t)/t^2\to0$ and a frozen spin profile on the Euler scale. Together with the earlier divergent Abel lower bound, (1) removes its ballistic loophole. It does not determine the superdiffusive exponent or the stationary KPZ profile.

## Susceptibility Hilbert space and domain

For centered densities, use

\[
(A,B)_0=\sum_{x\in\mathbb Z}\tau(A^\dagger\tau_xB),
\]

with the quotient and completion described in [the current-gauge note](current-gauge-bound.md). The physical current is

\[
j_x^\alpha=(\boldsymbol S_x\times\boldsymbol S_{x+1})^\alpha,
\qquad \|j^z\|_0^2=\frac18.
\]

Heisenberg evolution is unitary in this Hilbert space; its closed skew-adjoint generator is $\delta=i[H,\cdot]$.

Fix an auxiliary size $a=s+1/2\geq1$ and set its rapidity to zero. Write $B_{a,x}$ for the exact boundary spin, and put

\[
c_a=a^2-\frac14,
\qquad \chi_a=\frac{c_a}{3},
\qquad r_a=1-a^{-2}.
\]

Its exact spatial covariance gives a finite susceptibility norm,

\[
\boxed{
\|B_a^z\|_0^2
=\chi_a\frac{1+r_a}{1-r_a}
=\chi_a(2a^2-1)<\infty.
}
\tag{2}
\]

The boundary spin is also in the susceptibility generator domain, not just the physical tracial $L^2$ domain. To see this, decompose it into increments of finite-interval conditional expectations. At fixed $a$, the boundary-spin construction bounds the physical $L^2$ norm of the range-$R$ increment by $C_ae^{-\gamma_aR}$. A density supported on $R$ sites has susceptibility norm at most $\sqrt{2R-1}$ times its physical $L^2$ norm. Commutation with the nearest-neighbor Hamiltonian costs one additional factor of order $R$. Therefore both the density series and its differentiated series converge absolutely in susceptibility norm. Closedness of the generator proves the domain assertion.

Define the actual range vector

\[
\boxed{
F_{a,x}^\alpha:=\delta B_{a,x}^\alpha
=j_{x-1}^\alpha-\theta_{a,0}(j_{x-1}^\alpha).
}
\tag{3}
\]

The exact physical-time and transform identities are proved in [the boundary-time note](boundary-spin-time-law.md) and [the transformation note](boundary-transform-dynamics.md). Every $a$ below is fixed before taking a Hilbert-space closure or a low-frequency limit.

## Local force decomposition

Let $B_a=B_{a,x+1}$ denote the tail boundary spin, independent of the two physical spins at $x-1,x$. Define the operator-valued symmetric matrix

\[
M_a^{\alpha\beta}
=\frac{c_a}{a^2}\delta_{\alpha\beta}
-\frac1{2a^2}\{B_a^\alpha,B_a^\beta\}.
\tag{4}
\]

The one-gate expansion and the exact boundary time equation give

\[
\boxed{
F_{a,x}^\alpha=L_{a,x}^\alpha+I_{a,x}^\alpha,
\qquad
L_{a,x}^\alpha=2\sum_\beta M_a^{\alpha\beta}j_{x-1}^\beta,
\qquad
I_{a,x}^\alpha=-\frac{(\boldsymbol\sigma_x\times\boldsymbol B_a)^\alpha}{2a^2}.
}
\tag{5}
\]

The first term is $i[h_{x-1,x},B_{a,x}]$. Indeed only the Pauli coefficient at site $x$ in the boundary recursion contributes, and $i[h_{x-1,x},\sigma_x^\beta]=2j_{x-1}^\beta$. The second term is the internal boundary commutator at zero rapidity.

Their norms are exact:

\[
\|L_a^z\|_2^2
=\chi_a\left(a^{-2}-\frac1{2a^4}\right)\leq\frac13,
\qquad
\|I_a^z\|_2^2=\frac{\chi_a}{2a^4}\leq\frac1{6a^2}.
\tag{6}
\]

The cross term vanishes because $L_a$ has a traceless factor at site $x-1$, whereas $I_a$ acts trivially there. These norms are physical tracial $L^2$ norms at a fixed site.

## Exact disappearance of the spatial tail

At zero rapidity, tracing physical site $x$ in the exact time equation gives

\[
\boxed{\mathbb E_x F_{a,x}^\alpha=0.}
\tag{7}
\]

This also follows directly from (5). The force is supported in $[x-1,\infty)$. If $y\geq x+2$, then $F_{b,y}$ acts trivially at site $x$, so (7) proves

\[
\boxed{
\tau(F_{a,x}^\alpha F_{b,y}^\beta)=0
\qquad\text{whenever }|x-y|\geq2,
}
\tag{8}
\]

for arbitrary finite auxiliary sizes $a,b$. The opposite order follows by exchanging the two forces. Thus no uncontrolled long spatial sum is hidden in their susceptibility Gram.

For $y=x+1$, tracing site $x-1$ removes $L_{a,x}$. The $I_aI_b$ term also vanishes by tracing site $x$. Only $I_{a,x}L_{b,x+1}$ remains. Equation (6) therefore gives the bounds uniform in the other auxiliary size,

\[
|\tau(F_{a,0}^zF_{b,1}^z)|\leq\frac1{\sqrt{18}\,a},
\qquad
|\tau(F_{a,0}^zF_{b,-1}^z)|\leq\frac1{\sqrt{18}\,b}.
\tag{9}
\]

In particular, the full mixed zero-momentum Gram differs from its same-site covariance by at most $(a^{-1}+b^{-1})/\sqrt{18}$.

There is also an exact formula for these two contacts, derived below. The simple bounds (9) already show that no accumulation of long-range correlations can obstruct the large-spin limit.

## Exact current overlap

Only two contacts contribute to the overlap with a physical current:

\[
\tau(j_{x-1}^zF_{a,x}^z)=\frac{c_a}{6a^2},
\qquad
\tau(j_x^zF_{a,x}^z)=-\frac{c_a}{6a^4}.
\tag{10}
\]

For the first, use (5), bond-current orthogonality
$\tau(j^\beta j^\gamma)=\delta_{\beta\gamma}/8$, and $\tau(M_a^{zz})=2c_a/(3a^2)$. For the second, only the internal term contributes; its contraction uses $\tau(S_{x+1}^\beta B_{a,x+1}^\gamma)=\delta_{\beta\gamma}\chi_a/a^2$. Every other contact vanishes by an unmatched physical Pauli factor.

Thus

\[
\boxed{
(j^z,F_a^z)_0
=\frac{c_a}{6a^2}(1-a^{-2})\longrightarrow\frac16.
}
\tag{11}
\]

Since $\theta$ is an isometry commuting with translations, (3) also gives

\[
\boxed{
\|F_a^z\|_0^2
=2(j^z,F_a^z)_0
=\frac{c_a}{3a^2}(1-a^{-2})\longrightarrow\frac13.
}
\tag{12}
\]

At $a=1$, $B_x=S_x$ and $F_a$ is an ordinary spatial current difference; its zero-momentum vector is zero, consistently with (11)–(12).

For reference, the input/output current cross kernel is also explicit. With $K_a(k)=\sum_xe^{-ikx}\tau(j_x^z\theta_a(j_0^z))$ and the corresponding choice of Fourier orientation,

\[
K_a(k)=\frac18-\frac{\chi_a}{2a^2}
+\frac{\chi_a}{2a^4}e^{-ik}.
\tag{13}
\]

Only its value at zero is used below; reversing the Fourier convention conjugates the last phase.

## Exact mixed force Gram

At one site, the independent physical bond gives the exact reduction

\[
\tau(L_{a,x}^zL_{b,x}^z)
=\frac12\sum_\beta\tau(M_a^{z\beta}M_b^{z\beta})
=\frac16\tau\operatorname{Tr}_{\mathbb R^3}(M_aM_b).
\tag{14}
\]

Rotational invariance proves the second equality. The cross terms $L_aI_b$ and $I_aL_b$ vanish, and $|\tau(I_aI_b)|\leq1/(6ab)$.

No unknown fourth moment is actually needed. The exact one-site recursion at zero rapidity is

\[
B_{a,x}^\alpha=r_aB_{a,x+1}^\alpha
+\sum_\beta\sigma_x^\beta M_a^{\alpha\beta}.
\]

Multiply the recursions for $a,b$, trace the fresh site, and sum over $\alpha$. Translation invariance and the exact mixed boundary overlap $\tau(\boldsymbol B_a\cdot\boldsymbol B_b)=\kappa_{ab}(0)$ give

\[
\boxed{
\tau\operatorname{Tr}(M_aM_b)
=(1-r_ar_b)\kappa_{ab}(0).
}
\tag{14a}
\]

The internal-force contraction in (5) is exactly $\tau(I_a^zI_b^z)=\kappa_{ab}(0)/(6a^2b^2)$. Hence the complete same-site force covariance is

\[
\boxed{
\tau(F_{a,x}^zF_{b,x}^z)
=\frac{\kappa_{ab}(0)}6(a^{-2}+b^{-2}).
}
\tag{14b}
\]

The nearest contact can be evaluated just as directly. Tracing the shared Pauli site in $I_{a,x}^zL_{b,x+1}^z$ gives

\[
-\frac1{4a^2}
\left[\tau(\operatorname{Tr}M_a\,M_b^{zz})
-\tau((M_aM_b)_{zz})\right].
\]

Here $\operatorname{Tr}M_a=2c_a/a^2$, $\tau(M_b^{zz})=2c_b/(3b^2)$, and (14a) fixes the second term. Therefore

\[
\boxed{
\tau(F_{a,0}^zF_{b,1}^z)
=-\frac1{12a^2}
\left[\frac{4c_ac_b}{a^2b^2}
-(1-r_ar_b)\kappa_{ab}(0)\right].
}
\tag{14c}
\]

The opposite contact exchanges $a$ and $b$. Combining (8), (14b), and (14c), and writing $A=a^{-2}$, $B=b^{-2}$ only in the following formula, gives the exact full Gram

\[
\boxed{
G_{ab}:=(F_a^z,F_b^z)_0
=\frac{A+B}{12}
\left[(2+A+B-AB)\kappa_{ab}(0)-4c_ac_bAB\right].
}
\tag{14d}
\]

It reproduces (12) when $a=b$. For $a=1$, the explicit kernel $\kappa_{1b}(0)=c_b/b^2$ makes the entire row zero, as required because $F_1$ is a spatial difference.

## Common large-spin limit

Fix a finite collection of positive labels $\xi_i$, and choose auxiliary sizes with $a_i/\Lambda\to\xi_i$ as $\Lambda\to\infty$, all at rapidity zero. The finite [mixed-spin kernel](mixed-spin-kernel.md) has the elementary Riemann-sum limit

\[
\frac{\kappa_{a_i a_j}(0)}{a_i a_j}
\longrightarrow m(r),
\qquad r=\frac{\min(\xi_i,\xi_j)}{\max(\xi_i,\xi_j)},
\]

where $m$ is displayed in (16). Formula (14d) directly yields

\[
\lim_{\Lambda\to\infty}G_{a_i a_j}
=\frac16(r+r^{-1})m(r).
\]

This calculation uses only the exact static kernel. It also has a useful interpretation through the [joint boundary-spin law](joint-boundary-spin-law.md). In that law $M_i$ tends in mixed moments to $P_{N_i}=I-N_iN_i^{\mathsf T}$, and

\[
\operatorname{Tr}(P_{N_i}P_{N_j})
=1+(N_i\cdot N_j)^2,
\]

equation (14) identifies the same full susceptibility limit as

\[
\boxed{
\lim_{\Lambda\to\infty}(F_{a_i}^z,F_{a_j}^z)_0
=\frac16\left[1+\mathbb E(N_i\cdot N_j)^2\right].
}
\tag{15}
\]

This is not an inference from a local-rotation picture alone: the exact spatial-tail cancellation and finite formula (14d) justify its use in the zero-momentum Hilbert space. The orientation law is an interpretation of the limiting Gram, rather than a necessary additional assumption in the range proof.

Let $r=\min(\xi_i,\xi_j)/\max(\xi_i,\xi_j)$, and let $m(r)=\mathbb E(N_i\cdot N_j)$. The zero-rapidity angle law gives

\[
m(r)=\frac{1+r^2}{2r}
-\frac{(1-r^2)^2}{4r^2}\log\frac{1+r}{1-r},
\qquad m(1)=1.
\tag{16}
\]

Stationarity of its scalar relative-angle generator yields

\[
1+\mathbb E(N_i\cdot N_j)^2=(r+r^{-1})m(r).
\]

Define

\[
e(r)=\frac34(r+r^{-1})m(r)-1.
\tag{17}
\]

Then (15) is $\frac29[1+e(r)]$. In particular widely separated scales give the nonzero common component $2/9$, while equal labels give $1/3$.

## Removing the common residual by scale averaging

Set $R_a=\frac34F_a^z-j^z$. Equations (11), (15), and $\|j\|_0^2=1/8$ give

\[
\boxed{
\lim_{\Lambda\to\infty}(R_{a_i},R_{a_j})_0
=\frac18e(r).
}
\tag{18}
\]

The precise scale-separation bound, derived in [linear carrier reconstruction](linear-carrier-reconstruction.md), is

\[
\frac12r^2\leq e(r)\leq\frac45r^2,
\qquad e(1)=\frac12.
\tag{19}
\]

For completeness, expansion of (16) gives

\[
e(r)=\frac45r^2
-\sum_{j\geq2}
\frac{12j\,r^{2j}}{(2j-3)(2j-1)(2j+1)(2j+3)}.
\]

The coefficients in the subtracted sum are positive and sum to $3/10$, proving (19).

Choose $n$ dyadic labels $\xi_i=2^i$, $0\leq i<n$, and let $a_i=A2^i$ with allowed integer $A\to\infty$. Thus $r^2=4^{-|i-j|}$. The exact range trial

\[
Z_{A,n}=\frac3{4n}\sum_{i=0}^{n-1}B_{a_i}^z
\]

satisfies

\[
\begin{aligned}
\limsup_{A\to\infty}\|\delta Z_{A,n}-j^z\|_0^2
&\leq\frac1{8n^2}
\left[\frac n2+\frac85\sum_{h=1}^{n-1}(n-h)4^{-h}\right]\\
&\leq\boxed{\frac{31}{240n}.}
\end{aligned}
\tag{20}
\]

For each fixed $n$, all labels are fixed before the common-scale limit. Every $Z_{A,n}$ belongs to the susceptibility generator domain by (2) and its graph estimate. Given an accuracy, first choose $n$ sufficiently large, then choose a finite $A$ sufficiently large. Equation (20) proves

\[
j^z\in\overline{\operatorname{Ran}\delta}.
\]

No relation between $A$, $n$, and a small frequency is needed for this closure proof. A subsequent [finite-spin quantitative bound](quantitative-current-bound.md), using the exact Gram (14d), removes the common-scale limit and gives $z\widetilde G(z)=O(1/\log(1/z))$ and $M_2(t)=O(t^2/\log t)$.

## Vanishing spectral atom

Let $\mathcal L=[H,\cdot]$ in the zero-momentum susceptibility space and let $P$ project onto $\ker\mathcal L$. Self-adjointness gives

\[
\overline{\operatorname{Ran}\delta}
=(\ker\mathcal L)^\perp.
\]

Therefore $Pj=0$. Let $\mu$ be the symmetric positive current spectral measure, normalized by $\mu(\mathbb R)=\|j\|_0^2=1/8$. Then

\[
G(t)=(j,\alpha_tj)_0=\int\cos(\omega t)\,\mu(d\omega),
\qquad
\widetilde G(z)=\int\frac{z}{z^2+\omega^2}\,\mu(d\omega).
\]

The range result proves $\mu(\{0\})=0$. Dominated convergence yields

\[
\boxed{\lim_{z\downarrow0}z\widetilde G(z)=0.}
\tag{21}
\]

Equivalently the Cesàro time average of the current vector converges to zero in susceptibility norm. This does not assert pointwise decay of $G(t)$, absence of all other conserved charges, or completeness of a specified charge family.

## Subballistic second moment

The exact physical-spin second moment obeys

\[
M_2(t)=4\sum_xx^2C(x,t)
=8\int\frac{1-\cos(\omega t)}{\omega^2}\,\mu(d\omega),
\]

with the continuous value $t^2/2$ at $\omega=0$. The function $(1-\cos u)/u^2$ is bounded by $1/2$ and tends to zero as $|u|\to\infty$. Since the measure has no atom at zero,

\[
\boxed{\frac{M_2(t)}{t^2}\longrightarrow0.}
\tag{22}
\]

The earlier [logarithmic Abel bound](charge-locality-rate.md) and [time-average consequence](time-average-transport.md) remain valid. In particular the response diverges while staying $o(z^{-1})$, and sufficiently late dyadic time averages of $M_2(t)/t$ diverge. These two sides exclude both a finite Abel diffusion coefficient and a ballistic spin second-moment coefficient. They do not fix the intermediate power law.

## Frozen Euler-scale profile

The conclusion also reaches the bounded spatial-test topology, without using positivity of $C(x,t)$. The [finite-momentum memory comparison](momentum-charge-dressing.md) gives

\[
R(k,z)=\frac1{z+\lambda(k)\mathcal K(k,z)},
\qquad \lambda(k)=4\sin^2(k/2),
\qquad \mathcal K_0(z)=4\widetilde G(z),
\]

\[
0\leq\mathcal K(k,z)\leq
c\!\left(\frac{\sqrt{2\lambda(k)}}z\right)\mathcal K_0(z),
\qquad
c(t)=\left(\frac{\sqrt{t^2+4}+t}{2}\right)^2.
\tag{23}
\]

Fix $p\in\mathbb R$ and $z>0$, and put $k=\varepsilon p$, microscopic Laplace parameter $\varepsilon z$. The multiplier $c$ in (23) stays bounded for $p$ in a compact set. Equation (21) implies

\[
\frac{\lambda(\varepsilon p)}{\varepsilon z}
\mathcal K(\varepsilon p,\varepsilon z)
\leq C_{p,z}\,\varepsilon\widetilde G(\varepsilon z)
\longrightarrow0.
\]

Consequently

\[
\boxed{
\varepsilon R(\varepsilon p,\varepsilon z)\longrightarrow\frac1z,
}
\tag{24}
\]

uniformly for $p$ in compact sets. Temporal spectral positivity identifies the corresponding limiting frequency measure as a point mass at zero. The same tightness argument used in [the resolvent criterion](resolvent-criterion.md) then yields

\[
\boxed{
F(\varepsilon p,\tau/\varepsilon)\longrightarrow1
}
\tag{25}
\]

uniformly for $(p,\tau)$ in compact sets. For example, the frequency-tail bound follows directly from $1-z\varepsilon R\to0$, uniformly in $p$; on a bounded frequency interval the characteristic functions are uniformly continuous in $\tau$.

Since $|F|\leq1$, Fourier inversion and dominated convergence give, for every Schwartz test $\varphi$,

\[
\boxed{
4\sum_xC(x,t)\varphi(x/t)\longrightarrow\varphi(0).
}
\tag{26}
\]

Thus the physical spin profile is frozen on the Euler scale. The conjectured $t^{2/3}$ scale is finer and is not determined by (24)–(26).

## Scope

The microscopic range approximation (20) is the central result. It uses exact boundary-spin observables, their susceptibility generator domains, exact finite-range force covariance at zero rapidity, and the proved finite Racah kernel. The common-scale limit is consistent with the independently constructed joint orientation law, but does not require a physical-time or classical-field convergence theorem. The proof does not insert a conjectured transport coefficient or a quasiparticle-completeness assumption.

Zero Drude weight, the subballistic second moment, and the frozen Euler profile are therefore established within the current derivation, pending independent review. The original stationary KPZ profile remains unresolved: its joint small-momentum, low-frequency memory requires additional dynamical information beyond the range closure.
