# A bounded norming frame that reconstructs the physical spin

Date: 2026-11-01. Status: analytic thermodynamic reconstruction, not independently reviewed. No numerical computation was performed.

The divergent coherent source in [the coherence calculation](norming-source-coherence.md) can be replaced by a bounded local source. Average the rank-one real projections onto the norming directions, using their local spin amplitude rather than its spatial average. On every fixed smooth compact spectral band, this matrix frame converges in mean square to a scalar multiple of the identity. Its action therefore reconstructs the physical spin, with an error uniform under every finite-ring evolution time.

The theorem does not evaluate a time correlation. The local amplitudes have a nontrivial current balance, unlike the conserved averaged coefficient $\alpha_a$. The [local norming-density calculation](norming-density-current.md) retains this distinction and its residual current. The reconstruction removes a static source obstruction without proving the long-time profile.

## Matrix source and theorem

Use the iid-spin periodic Potapov ensemble of [the spectral construction](potapov-spin-ensemble.md). Its real poles are $\lambda_a$, and the positive rank-one residue at cut $j$ is

\[
R_{a,j}=\frac{w_a}{2}(I+m_{a,j}\cdot\sigma),
\qquad |m_{a,j}|=1.
\tag{1}
\]

The weights $w_a$ and the poles are independent of the cut. Let $f\in C_c^\infty(\mathbb R)$ be a fixed complex filter, and set

\[
c_f=\frac1\pi\int_{\mathbb R}\frac{f(\lambda)}{1+\lambda^2}\,d\lambda,
\qquad
\mathsf T_{L,j}(f)=\frac1L\sum_{a=1}^L
f(\lambda_a)m_{a,j}m_{a,j}^{\mathsf T}.
\tag{2}
\]

Then, for every fixed cut and jointly for finitely many cuts,

\[
\boxed{
\mathsf T_{L,j}(f)\longrightarrow\frac{c_f}{3}I_3
\quad\text{in }L^2\text{ of the iid spin ensemble.}
}
\tag{3}
\]

The matrix norm can be Frobenius norm; all finite-dimensional choices are equivalent. For $f\geq0$ the frame is positive and has trace $L^{-1}\sum_a f(\lambda_a)\to c_f$. For general $f$, its norm is uniformly bounded by a constant depending only on $f$.

Define the local scalar amplitude and vector source

\[
a_{a,j}=n_j\cdot m_{a,j},
\qquad
A_{L,j}(f)=\frac1L\sum_a f(\lambda_a)a_{a,j}m_{a,j}
=\mathsf T_{L,j}(f)n_j.
\tag{4}
\]

Since $|n_j|=1$, equation (3) gives

\[
\boxed{
A_{L,j}(f)-\frac{c_f}{3}n_j\longrightarrow0
\quad\text{in }L^2.
}
\tag{5}
\]

For $c_f\ne0$, the normalized source $3A_{L,j}(f)/c_f$ recovers all three physical spin components. This is not the source $\sum_a f(\lambda_a)\alpha_am_{a,j}$ excluded in the coherence note. The local amplitude in (4) varies with $j$ and time, whereas $\alpha_a=L^{-1}\sum_j a_{a,j}$ is conserved.

## Counting interlacing as a random quadrature bound

At cut zero, write

\[
F_L(z_\lambda)=e^{iL\theta/2}U_L(\lambda),
\qquad
\theta=\pi-2\arctan\lambda,
\qquad
U_L=C_\theta(n_{L-1})\cdots C_\theta(n_0),
\]

\[
C_\theta(n)=\cos(\theta/2)I-i\sin(\theta/2)n\cdot\sigma.
\tag{6}
\]

Write $U_L=u_0I-i u\cdot\sigma$, with real $u_0,u$ and $u_0^2+|u|^2=1$. Away from $U_L=\pm I$, both eigenlines have the same real dyad

\[
\mathsf D_L(\lambda)=\frac{uu^{\mathsf T}}{|u|^2}.
\tag{7}
\]

At every simple spectral pole, $m_{a,0}m_{a,0}^{\mathsf T}=\mathsf D_L(\lambda_a)$. No choice of eigenaxis sign is needed.

The deterministic interlacing grid is $\gamma_r=-\cot(\pi r/L)$, with one pole in each interval separated by the $\gamma_r$. For the counting measure and Cauchy measure,

\[
\nu_L=\frac1L\sum_a\delta_{\lambda_a},
\qquad
\nu(d\lambda)=\frac{d\lambda}{\pi(1+\lambda^2)},
\]

\[
\boxed{
\sup_x|\nu_L(({-\infty},x])-\nu(({-\infty},x])|
\leq\frac1L.
}
\tag{8}
\]

Indeed the Cauchy distribution function at $\gamma_r$ is $r/L$, and pole interlacing bounds the discrepancy between successive grid points. Integration by parts consequently gives, pathwise for a continuously differentiable dyad on the filter support,

\[
\left\|\mathsf T_{L,0}(f)-\int f(\lambda)\mathsf D_L(\lambda)\,\nu(d\lambda)\right\|
\leq\frac1L\int\|(f\mathsf D_L)'(\lambda)\|\,d\lambda.
\tag{9}
\]

The integrand is random and depends on the same poles. The discrepancy inequality remains valid pathwise; no independence is being used.

## Eigenaxis variation costs only a square root of volume

The exact differentiated-product identity from [the thermodynamic source note](thermodynamic-norming-source.md) is

\[
iU_L^\dagger\partial_\lambda U_L
=-\frac{Y_L(\lambda)\cdot\sigma}{1+\lambda^2},
\tag{10}
\]

where $Y_L$ is the sum of the transported axes. Thus, if $\chi$ is the eigenangle of $U_L$, $|u|=|\sin\chi|$ and

\[
\|\mathsf D_L'(\lambda)\|^2
\leq\frac{C|Y_L(\lambda)|^2}
{(1+\lambda^2)^2\sin^2\chi}.
\tag{11}
\]

For any compact real parameter set $K$, the existing compact-group moment-density estimate gives, uniformly in $\lambda\in K$ and terminal group element $g$,

\[
\frac{\mathbb E[|Y_L(\lambda)|^2\mathbf1_{U_L(\lambda)\in dg}]}{dg}
=L+O_K(L^3\rho_K^L),\qquad \rho_K<1.
\tag{12}
\]

The Haar eigenangle density is $2\sin^2\chi/\pi$ on $[0,\pi]$, so its integral against $\sin^{-2}\chi$ is finite. Equations (11)–(12) imply

\[
\boxed{
\sup_{\lambda\in K}\mathbb E\|\mathsf D_L'(\lambda)\|^2
\leq C_KL,
\qquad
\mathbb E\int_K\|\mathsf D_L'\|\,d\lambda\leq C_K\sqrt L.
}
\tag{13}
\]

There are almost surely no degeneracies on $K$ for all sufficiently large fixed $L$. Here is a direct justification needed for the pathwise use of (9). The zeroth moment version of the compact-group estimate bounds the density of $U_L(\lambda)$ uniformly on $K$, once $L$ is sufficiently large. The deterministic derivative bound from (10) is $C_KL$. If the path hits $I$ or $-I$, a mesh of spacing $\epsilon$ has a point within group distance $C_KL\epsilon$ of that center. A bounded three-dimensional Haar density and a union bound over $O_K(\epsilon^{-1})$ points bound this probability by $C_KL^3\epsilon^2$. Sending $\epsilon$ to zero proves the assertion. Countable compact exhaustions suffice.

Combining (9) and (13) gives the quantitative quadrature estimate

\[
\boxed{
\mathbb E\left\|\mathsf T_{L,0}(f)-\int f\mathsf D_L\,d\nu\right\|
\leq C_f L^{-1/2}.
}
\tag{14}
\]

Both matrices in the difference are uniformly bounded. Thus the same difference tends to zero in mean square. This argument bypasses a two-pole crossing formula and its singular delta insertions.

## Distinct parameters become independent Haar matrices

For any two distinct angles $\theta,\phi\in(0,2\pi)$,

\[
\boxed{
\big(U_L(\theta),U_L(\phi)\big)
\Longrightarrow\text{independent Haar matrices on }
\mathrm{SU}(2)\times\mathrm{SU}(2).
}
\tag{15}
\]

The assertion needs only weak convergence at fixed distinct parameters, not a rate uniform as they merge. A finite-dimensional representation argument proves it as follows.

Let $H$ be the closed subgroup generated by all pairs $(C_\theta(n),C_\phi(n))$, $n\in S^2$. Each projection of $H$ is all of $\mathrm{SU}(2)$, since a noncentral conjugacy class generates that group. Each projection of its identity component is also all of $\mathrm{SU}(2)$: it is a connected normal subgroup, and the nonconstant continuous paths obtained by varying $n$ rule out the trivial subgroup.

The Lie algebra of $H$ therefore projects onto each copy of the simple algebra $\mathfrak{su}(2)$. If either projection kernel is nonzero, simplicity makes the Lie algebra the full direct sum. Otherwise it is the graph of an automorphism. Every such automorphism is an inner rotation $R\in\mathrm{SO}(3)$. The corresponding connected group is a conjugated diagonal subgroup. Its normalizer in the product group consists of pairs $(g,\pm A gA^{-1})$ for one fixed $A\in\mathrm{SU}(2)$. Consequently a proper $H$ would require

\[
C_\phi(n)=\varepsilon A C_\theta(n)A^{-1}
\quad\text{for every }n,\qquad \varepsilon\in\{1,-1\}.
\tag{16}
\]

The sign is constant by continuity in $n$. Comparing the scalar and vector parts, with both half-angle sines positive, forces $R=I$, $\varepsilon=1$, and $\theta=\phi$. The alternative would require $R=-I$, which is not a three-dimensional rotation. This contradicts distinctness. Thus $H=\mathrm{SU}(2)\times\mathrm{SU}(2)$.

For a nontrivial irreducible unitary representation $D$ of this product group, let

\[
M_D=\mathbb E_n D(C_\theta(n),C_\phi(n)).
\]

It is a contraction. An eigenvalue of modulus one would, by equality in the Hilbert-space triangle inequality, give a vector on which every support element acts by the same scalar. Its line would then be invariant under the generated full group. A connected product of $\mathrm{SU}(2)$ has no nontrivial continuous one-dimensional character, so such a line would be trivial, impossible in the chosen irreducible representation. Hence the spectral radius of $M_D$ is strictly less than one. Independence of the physical spins makes the Fourier transform of the $L$-step law equal to $M_D^L$, which tends to zero. Matrix coefficients and their finite linear combinations are uniformly dense in continuous functions on the compact group. This proves (15).

This proof supplies no estimate near $\theta=\phi$. Indeed the nontrivial coherence window in the earlier transported-axis calculation is consistent with (15).

## Frame concentration

For Haar $U$, its eigenaxis dyad has mean $I_3/3$. The dyad in (7) is bounded and continuous away from the two centers, a Haar-null set. Therefore (15) implies, for any distinct fixed real $\lambda,\mu$,

\[
\mathbb E[\mathsf D_L^{\alpha\beta}(\lambda)
\mathsf D_L^{\gamma\delta}(\mu)]
\longrightarrow\frac{\delta_{\alpha\beta}\delta_{\gamma\delta}}9.
\tag{17}
\]

The one-parameter mean converges similarly. Boundedness permits dominated convergence in the double spectral integral; the diagonal $\lambda=\mu$ has Lebesgue measure zero. It follows that

\[
\boxed{
\int f(\lambda)\mathsf D_L(\lambda)\,\nu(d\lambda)
\longrightarrow\frac{c_f}{3}I_3\quad\text{in }L^2.
}
\tag{18}
\]

Together with (14), this proves (3) at cut zero. Cyclic invariance gives the same error at every other cut, and a finite sum of errors gives the joint assertion. Although (14) has a rate, the decorrelation step has supplied no rate uniform over spectral pairs. No quantitative convergence rate for (3) is asserted.

## Local spectral amplitude and dynamical use

The local amplitude in (4) is itself an explicit eigenvector quantity. If $\psi_a$ is a normalized eigenvector of the Hermitian realization $A=i(G_<-G_<^\dagger)$, the first-row identity at cut zero and its cyclic translate give

\[
\boxed{
a_{a,j}=1-\frac{2(1+\lambda_a^2)}{w_a}|(\psi_a)_j|^2,
\qquad
\frac1L\sum_j a_{a,j}=\alpha_a.
}
\tag{19}
\]

Thus the source replaces the conserved average $\alpha_a$ by the actual local norming amplitude. It preserves the information erased by that average.

For every fixed finite packet $N_h=\sum_jh_jn_j^z$, let

\[
\widetilde N_{L,h,f}=\frac3{c_f}\sum_jh_jA_{L,j}^z(f),
\qquad c_f\ne0.
\]

Equation (5) gives $\|\widetilde N_{L,h,f}-N_h\|_2\to0$. If $U_t^{(L)}$ is the finite-ring Ishimori Koopman group, stationarity gives the same error uniformly for every $t\in\mathbb R$. In particular,

\[
\boxed{
\sup_t\left|
\langle\widetilde N_{L,h,f},U_t^{(L)}\widetilde N_{L,h,f}\rangle
-\langle N_h,U_t^{(L)}N_h\rangle
\right|\longrightarrow0.
}
\tag{20}
\]

The same statement holds for distinct packet pairs. More strongly, the corresponding positive temporal spectral measures differ in total variation by at most

\[
\|\widetilde N_{L,h,f}-N_h\|_2
\big(2\|N_h\|_2+\|\widetilde N_{L,h,f}-N_h\|_2\big).
\tag{21}
\]

To see (21), test against any bounded scalar function of the self-adjoint temporal generator and use its operator norm bound. Consequently all bounded spectral tests, including scaled resolvent multipliers, share this source-replacement error.

The [critical ring theorem](critical-ring-limit.md) then identifies the thermodynamic local-spin covariance with the selected infinite flow. It does not supply a volume error uniform in growing physical time. Equation (20) concerns replacement of the source within the same ring; it does not exchange the thermodynamic and long-time limits.

## Remaining temporal question

Every fixed nonnegative nonzero compact filter is allowed, including one supported on an arbitrarily distant spectral band. Its normalization $c_f$ may be small, but volume is taken to infinity before moving that band. The theorem does not hold uniformly for an unspecified filter that changes with $L$.

Slow precession of $m_{a,j}$ alone cannot imply slow evolution of the reconstructed spin. The coefficient $a_{a,j}$ in (4) is a local conserved density with a fluctuating continuity current, and the vector balance also contains a cut-transport and precession remainder. Those terms are retained in the local norming-density note. Controlling their momentum-resolved long-time covariance is the remaining task. The theorem supplies a bounded complete source for that task, not a KPZ profile or a fundamental-to-giant comparison.
