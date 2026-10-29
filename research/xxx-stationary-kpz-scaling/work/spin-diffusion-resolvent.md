# Spin-channel diffusion form and resolvent

Date: 2026-10-29. Status: analytic result for the linear giant-string GHD surrogate defined below, not independently reviewed. No numerical integration or simulation was performed. The original zero-field microscopic KPZ conjecture remains unresolved.

## Result

The spin vector belongs to the full continuum diffusion form domain. More strongly, its diagonal diffusion integral

\[
M_D:=\int W(a)d(a)\,da
\tag{1}
\]

is finite, including both string and rapidity boundaries. The small-string part is bounded by \(O(\varepsilon[1+|\log\varepsilon|])\). This is sufficient to construct a controlled contraction semigroup and resolvent in the spin channel without requiring \(Vf_m\in L^2\), which in fact fails logarithmically.

There is an explicit profile discriminator. Let \(F(k,T)\) be the normalized spin Fourier correlation of this surrogate, and let \(P\) be the Euler velocity law from [the giant-string measure](giant-string-measure.md). Then

\[
\boxed{\left|F(k,T)-\widehat P(kT)\right|\leq4M_Dk^2T.}
\tag{2}
\]

Consequently full mode diffusion preserves the \(k^2\log(1/|k|)\) singularity at each fixed \(T>0\). In the subsequent \(T\to\infty\) limit, the surrogate has ballistic profile \(P\), while its \(T^{2/3}\)-scaled correlation tends to zero in \(\mathcal S'\). This rules out using this frozen-background linear surrogate as a derivation of the required stationary KPZ profile. It is not a counterexample to the microscopic conjecture, which has a different order of limits and does not assume this surrogate.

## Operator and spin vector

Retain the notation of [the diffusion note](giant-diffusion.md): \(a=(\xi,y)\),

\[
q(\xi)=\xi\coth\xi-1,\qquad
n(\xi)=\operatorname{csch}^2\xi,\qquad
N(a)=n(\xi)r(a),\qquad W(a)=q(\xi)^2N(a),
\]

\[
r(\xi,y)=\frac{q(\xi)y^2+(q(\xi)+2)\xi^2/4}
{2\pi(y^2+\xi^2/4)^2},\qquad
V(a)=-\frac12\partial_y\log r(a).
\]

The dressed kernel \(\mathcal T(a,b)\) is symmetric and nonnegative, with Fourier representation

\[
\widehat{\mathcal T}(\xi,\zeta;p)
=2\left(-\partial_\xi^2+2\operatorname{csch}^2\xi+p^2/4\right)^{-1}(\xi,\zeta).
\tag{3}
\]

The whitened diffusion form is

\[
\mathcal E(f)=\frac12\int da\,db\,N(a)N(b)\mathcal T(a,b)^2|V(a)-V(b)|
\left|\frac{f(a)}{r(a)\sqrt{N(a)}}-
\frac{f(b)}{r(b)\sqrt{N(b)}}\right|^2,
\]

\[
d(a)=\frac1{r(a)^2}\int db\,N(b)\mathcal T(a,b)^2|V(a)-V(b)|.
\tag{4}
\]

Use the minimal closed realization obtained from compactly supported label fields. Its nonnegative operator is denoted \(\mathscr D\). The spin vector is

\[
f_m(a)=q(\xi)\sqrt{N(a)},\qquad
\|f_m\|_2^2=\frac14.
\tag{5}
\]

The main additional estimate is (1), stronger than \(\mathcal E(f_m)<\infty\).

## Kernel moment bound

Write \(z=y-y'\), and define rapidity-difference moments

\[
J_0(\xi,\zeta)=\int_{\mathbb R}\mathcal T(\xi,\zeta;z)^2dz,
\qquad
J_2(\xi,\zeta)=\int_{\mathbb R}z^2\mathcal T(\xi,\zeta;z)^2dz.
\]

For \(0<\zeta\leq\xi\), the following bounds hold with an absolute constant:

| String range | \(J_0\) bound | \(J_2\) bound |
| --- | --- | --- |
| \(0<\zeta\leq\xi\leq1\) | \(C\zeta^4/\xi^3\) | \(C\zeta^4/\xi\) |
| \(0<\zeta\leq1\leq\xi\) | \(C\zeta^4/\xi\) | \(C\zeta^4\xi\) |
| \(1\leq\zeta\leq\xi\) | \(C\zeta^2/\xi\) | \(C\zeta^2\xi\) |

Here is a derivation that retains the small-string screening. With \(\kappa=|p|/2\), the regular homogeneous Green-function solution normalized as \(\xi^2/3\) is

\[
R_\kappa(\xi)=\frac1{\sinh\xi}
\int_0^\xi\sinh s\,\frac{\sinh(\kappa s)}\kappa\,ds,
\]

with the continuous interpretation at \(\kappa=0\). The decaying solution is
\(f_+(\xi)=e^{-\kappa\xi}(\kappa+\coth\xi)\), and for \(\xi\geq\zeta\),

\[
\widehat{\mathcal T}(\xi,\zeta;p)=2R_\kappa(\zeta)f_+(\xi).
\tag{6}
\]

For \(\zeta\leq1\),

\[
|R_\kappa(\zeta)|\leq C\zeta^2e^{\kappa\zeta},
\qquad
|\partial_\kappa R_\kappa(\zeta)|\leq C\zeta^3e^{\kappa\zeta}.
\]

If \(\zeta\leq\xi/2\leq1/2\), (6) gives

\[
|\widehat{\mathcal T}|\leq C\zeta^2e^{-\kappa\xi/2}(\kappa+\xi^{-1}),
\qquad
|\partial_p\widehat{\mathcal T}|\leq C\zeta^2e^{-\kappa\xi/2}(1+\kappa\xi).
\]

Parseval proves the first row in the separated range. For \(\xi\geq1\) and \(\zeta\leq\min(1,\xi/2)\), replace \(\xi^{-1}\) by a constant in the first bound and bound the derivative by \(C\zeta^2\xi e^{-\kappa\xi/2}(1+\kappa)\); this proves the second row in that range.

The remaining comparable-string ranges follow from the positive bare-kernel bound

\[
0\leq\mathcal T(\xi,\zeta;z)\leq
\frac1\pi\log\frac{4z^2+(\xi+\zeta)^2}{4z^2+(\xi-\zeta)^2}.
\]

If \(\zeta\leq\xi/2\), its right side is bounded by \(C\xi\zeta/(z^2+\xi^2)\). If \(\xi/2\leq\zeta\leq\xi\), rescaling by \(\xi\) gives uniformly finite zeroth and second squared-kernel moments, including the integrable logarithmic singularity at coincidence. This proves the third row and fills the comparable ranges of the first two rows.

## Center-rapidity cancellation

The global spin estimate needs the relative velocity, not the crude bound \(|V(a)|+|V(b)|\). Let \(y=Y+z\) and \(y'=Y\). Then exactly

\[
\frac{r(\zeta,Y)}{r(\xi,Y+z)}
|V(\xi,Y+z)-V(\zeta,Y)|
=\frac12\left|\partial_Y
\frac{r(\zeta,Y)}{r(\xi,Y+z)}\right|.
\tag{7}
\]

The ratio is a positive rational function with numerator and denominator of degree six and the same finite limit at both ends of the real axis. Its derivative has a uniformly bounded number of zeros. Its total variation is therefore bounded by an absolute constant times its supremum.

For clarity, write

\[
r(\xi,y)=\frac{q(\xi)}{2\pi}
\frac{y^2+B_\xi^2}{(y^2+A_\xi^2)^2},
\qquad A_\xi=\frac\xi2,
\qquad B_\xi^2=A_\xi^2\left(1+\frac2{q(\xi)}\right).
\]

Since \(B_\xi\geq A_\xi\), elementary quadratic inequalities give

\[
\sup_Y\frac{r(\zeta,Y)}{r(\xi,Y+z)}
\leq C\frac{q(\zeta)+2}{q(\xi)}
\left(1+\frac{z^2+\xi^2}{\zeta^2}\right).
\tag{8}
\]

This controls the common large-rapidity direction, where bounding the two velocities separately would create a spurious logarithmic divergence.

## Global spin diagonal integral

Insert (7) into (1). After integrating over \(Y\), the ordered string-pair contribution is bounded by

\[
H(\xi,\zeta)
\leq C n(\xi)q(\xi)n(\zeta)[q(\zeta)+2]
\left[J_0(\xi,\zeta)+
\frac{\xi^2J_0(\xi,\zeta)+J_2(\xi,\zeta)}{\zeta^2}\right].
\tag{9}
\]

Use \(q(\xi)\asymp\xi^2\), \(n(\xi)\asymp\xi^{-2}\) for \(\xi\leq1\), and \(q(\xi)\asymp\xi\), \(n(\xi)\asymp e^{-2\xi}\) for \(\xi\geq1\), with constants adjusted on compact intervals. The kernel moment table gives, for \(\zeta\leq\xi\),

\[
H(\xi,\zeta)+H(\zeta,\xi)\leq
\begin{cases}
C/\xi,&0<\zeta\leq\xi\leq1,\\
C(1+\xi^2)e^{-2\xi},&0<\zeta\leq1\leq\xi,\\
C\xi^2\zeta e^{-2(\xi+\zeta)},&1\leq\zeta\leq\xi.
\end{cases}
\tag{10}
\]

All three bounds are integrable. In particular,

\[
\boxed{M_D=\int W(a)d(a)da<\infty.}
\tag{11}
\]

The pair region where either string label is below \(\varepsilon\) contributes at most

\[
C\varepsilon(1+|\log\varepsilon|),
\tag{12}
\]

and the region where either is above \(R\geq1\) is bounded by a polynomial in \(R\) times \(e^{-2R}\). The center and difference rapidity integrations were already performed in (7)–(9), so (11) includes the entire rapidity plane. On compact string intervals, the rational derivative and kernel bounds also give vanishing rapidity tails directly. Positivity and (11) then give global rapidity tightness without an additional moment assumption.

This establishes the missing global estimate rather than extrapolating a bound valid only at compact target labels.

## Form-domain consequence

For any field \(g\), the jump form satisfies

\[
\mathcal E(g)\leq2\int |g(a)|^2d(a)\,da.
\]

Thus \(\mathcal E(f_m)\leq2M_D<\infty\). Take smooth compact label cutoffs \(\chi_R\to1\). Since

\[
\mathcal E((1-\chi_R)f_m)
\leq2\int |1-\chi_R|^2W(a)d(a)\,da\longrightarrow0,
\]

and the corresponding \(L^2\) tail also vanishes, \(f_m\) belongs to the minimal form domain. In particular the full spin Onsager pair integral in equation (17) of [the diffusion note](giant-diffusion.md#positive-diffusion-form) is finite.

The streaming domain is different. The velocity law has

\[
\int W|V|<\infty,\qquad
\int WV^2=\infty.
\tag{13}
\]

Hence \(f_m\in D(|V|^{1/2})\), but \(f_m\notin D(V)\). A Taylor expansion that silently assumes a finite second streaming moment is invalid. The following semigroup construction avoids it.

## Contraction semigroup

Use the unitary ground-state transform

\[
(Uw)(a)=r(a)\sqrt{N(a)}w(a),\qquad
\mu(da)=r(a)^2N(a)\,da.
\]

Then \(-U^{-1}\mathscr DU\) is the symmetric jump generator

\[
(Lw)(a)=\int db\,\lambda(a,b)[w(b)-w(a)],
\qquad
\lambda(a,b)=\frac{N(b)}{r(a)^2}\mathcal T(a,b)^2|V(a)-V(b)|,
\tag{14}
\]

with finite total rate \(d(a)\) at every interior label and reversible measure \(\mu\). For each spatial Fourier variable \(k\), put \(\alpha=k^2/2\), construct the minimal jump process with rates \(\alpha\lambda\), and kill it if its jump times explode. Denote its lifetime by \(\zeta_*\). Define

\[
(T_k(T)w)(a)=\mathbb E_a\left[
e^{-ik\int_0^T V(X_s)ds}w(X_T);\ T<\zeta_*\right].
\tag{15}
\]

On every surviving finite-time path there are finitely many jumps, so the phase integral is defined even though \(V\) is unbounded over label space. Its modulus is one. Domination by the symmetric killed Markov semigroup proves \(L^2(\mu)\) contraction. Local finiteness of the rates proves strong continuity first on compact fields and then by density. Thus (15) is a controlled contraction semigroup; its generator realizes

\[
A_k=ikV+\frac{k^2}{2}\mathscr D
\]

after conjugating by \(U\). No condition \(Vf_m\in L^2\) is required.

The minimal, possibly killed realization is specified to avoid assuming nonexplosion or a boundary uniqueness theorem. Identification with every maximal-form realization would need such a theorem. The estimates below hold for this explicit cutoff-compatible realization and do not rely on conservativity at nonzero \(k\). At \(k=0\) both the jump rate and phase vanish, so \(T_0(T)=I\) exactly.

Reflection \(y\mapsto-y\) changes \(V\) to \(-V\) and preserves all other coefficients and the spin vector. The normalized spin function

\[
F(k,T)=4\langle w_m,T_k(T)w_m\rangle_{L^2(\mu)},
\qquad w_m=\frac q r,
\tag{16}
\]

is therefore real and even in \(k\), satisfies \(F(0,T)=1\), and obeys \(|F(k,T)|\leq1\). It defines a uniformly bounded family of tempered distributions through Fourier inversion; positivity of a spatial probability density is not assumed.

## Explicit resolvent equation

For \(\operatorname{Re}z>0\), the Laplace resolvent exists with

\[
\|(z+A_k)^{-1}\|\leq\frac1{\operatorname{Re}z}.
\tag{17}
\]

In the jump coordinates, \(u=(z+A_k)^{-1}w_m\) solves the integral equation

\[
\boxed{
\left[z+\frac{k^2}{2}d(a)+ikV(a)\right]u(a)
-\frac{k^2}{2}\int db\,\lambda(a,b)u(b)
=\frac{q(a)}{r(a)}.
}
\tag{18}
\]

The minimal solution can equivalently be constructed by conditioning (15) on its first jump. The spin resolvent is

\[
\mathcal R(k,z)=4\int\mu(da)\,w_m(a)u(a).
\]

Equation (18), with the explicit kernel (3), is a full mode profile/resolvent equation. It does not replace the continuum by a scalar diffusion constant.

## Comparison with free streaming

Let \(P_T^{(k)}\) be the killed jump semigroup without the phase in (15), and let
\(N_T^{(k)}w(a)=e^{-\alpha Td(a)}w(a)\)
be its no-jump part. The difference \(P_T^{(k)}-N_T^{(k)}\) has a positive symmetric kernel, with row mass at most \(1-e^{-\alpha Td(a)}\).

The no-jump contribution to (16) differs from free streaming by at most

\[
4\int W(a)(1-e^{-\alpha Td(a)})da\leq4\alpha TM_D.
\]

For paths with at least one jump, discard the phase. Cauchy–Schwarz against the positive symmetric kernel gives the same bound \(4\alpha TM_D\). Their sum proves (2), since \(2\alpha=k^2\). This argument uses only the finite diagonal spin integral, reversibility and sub-Markov domination; it requires no second velocity moment.

Laplace integration gives the associated resolvent estimate, for real \(z>0\),

\[
\left|\mathcal R(k,z)-\int\frac{P(dv)}{z+ikv}\right|
\leq\frac{4M_Dk^2}{z^2}.
\tag{19}
\]

## Profile discriminator

The previously derived velocity law satisfies

\[
1-\widehat P(s)\sim\frac49s^2\log\frac1{|s|}
\qquad(s\to0).
\]

For every fixed \(T>0\), the error in (2) is smaller than this nonanalytic term. Hence

\[
\boxed{
1-F(k,T)\sim\frac49T^2k^2\log\frac1{|k|}
\qquad(k\to0).
}
\tag{20}
\]

No constant dilation turns this Fourier profile into the specified finite-variance Prähofer–Spohn profile, whose Fourier transform has a finite quadratic coefficient. This comparison concerns the candidate distribution itself and does not infer convergence of microscopic moments from Schwartz convergence.

The same obstruction is visible in the resolvent. For fixed real \(z>0\), the velocity-tail integral in (19) gives

\[
\boxed{
\mathcal R(k,z)=\frac1z-
\frac{8}{9z^3}k^2\log\frac1{|k|}
+o\left(k^2\log\frac1{|k|}\right).
}
\tag{21}
\]

The coefficient follows either from the truncated second moment of \(P\), or from integrating \(T^2e^{-zT}\), whose integral is \(2/z^3\). The diffusion correction in (19) is only \(O(k^2)\).

## Subsequent long-time scaling

The global estimate also identifies a full large-\(T\) profile. At ballistic scale,

\[
\left|F\left(\frac{k}{T},T\right)-\widehat P(k)\right|
\leq\frac{4M_Dk^2}{T}\longrightarrow0.
\tag{22}
\]

The convergence extends to Schwartz tests by the uniform Fourier bound. Thus the surrogate's ballistic scaling profile is precisely the algebraic-tailed law \(P\), even with the complete diffusion operator retained.

At the proposed KPZ scale,

\[
\left|F\left(\frac{k}{T^{2/3}},T\right)-\widehat P(kT^{1/3})\right|
\leq4M_Dk^2T^{-1/3}.
\]

The law \(P\) is absolutely continuous: for each fixed \(\xi>0\), the nonconstant rational velocity \(V(\xi,y)\) has only finitely many critical points, so the rapidity density pushes forward to an integrable density; integration over \(\xi\) preserves absolute continuity. The Riemann–Lebesgue property therefore gives

\[
F\left(\frac{k}{T^{2/3}},T\right)\longrightarrow0
\quad\text{for every }k\ne0.
\tag{23}
\]

Dominated Fourier testing proves a zero limit in \(\mathcal S'\) on the \(T^{2/3}\) scale. The value at the single point \(k=0\) remains one; this is consistent with mass escaping to the larger ballistic scale.

## Order-of-limit implication

The surrogate is formed from a weak but nonzero homogeneous magnetic-field background, with giant labels \(\xi=(s+1)h\), and the scaling \(X=h^2x\), \(T=h^3t\). Its linear GHD diffusion coefficients are then treated as a fixed continuum kinetic model. Equations (20)–(23) are mathematical consequences of that model.

The problem instead fixes the tracial state at exactly zero field, takes the thermodynamic limit first, and asks for the long-time correlation of the quantum Hamiltonian. No theorem identifies that object with the surrogate, with a time-dependent field substitution, or with the subsequent large-\(T\) limit studied here. Nonlinear screening, evolving local magnetization, and the critical-cell fluctuation law can change this comparison.

The research consequence is therefore specific: retaining the complete **linear** diffusion operator repairs neither the Euler velocity-law singularity nor the order-of-limits problem. A successful use of the giant gas must control the nonlinear fluctuation or memory mechanism that reorganizes this finite-field continuum profile. The explicit resolvent (18) and bound (2) provide a concrete reference against which that mechanism can be tested.
