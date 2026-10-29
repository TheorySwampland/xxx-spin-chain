# Giant-string susceptibility and velocity measure

Date: 2026-10-29. Status: analytic calculation within equilibrium thermodynamic Bethe ansatz, followed by an explicitly conditional Euler-scale interpretation. No numerical calculation or independent review was performed.

The infinite-temperature string formulas determine a positive continuum susceptibility measure with total mass \(1/4\). Its velocity pushforward has an algebraic tail and a logarithmically divergent second moment. This supplies an explicit input for a giant-string resummation. It also shows why substituting a time-dependent small field into a fixed-field Euler formula cannot by itself produce the specified KPZ profile.

## Convention and finite-field formula

Use the state proportional to \(e^{2h\sum_xS_x^z}\), with \(h>0\), and the Hamiltonian normalization in [the input](../input/98-xxx-stationary-kpz-scaling.md). Set

\[
a_s(u)=\frac{s}{2\pi(u^2+s^2/4)},\qquad
\chi_s(h)=\frac{\sinh((s+1)h)}{\sinh h}.
\]

Here \(\chi_s\) is a character, not the physical susceptibility. At infinite temperature,

\[
\vartheta_s=\chi_s^{-2},\qquad
\rho_s=\vartheta_s\rho_s^{\rm tot},
\]

\[
\rho_s^{\rm tot}(u;h)
=\frac{\chi_s}{\chi_1}
\left(\frac{a_s(u)}{\chi_{s-1}}
-\frac{a_{s+2}(u)}{\chi_{s+1}}\right).
\tag{1}
\]

These are the high-temperature dressing formulas underlying [Ilievski et al., the dressing supplement](https://arxiv.org/html/1806.03288v3). To fix indices and normalization independently of a transcription convention, (1) solves

\[
\rho_s^{\rm tot}
=\delta_{s1}\mathfrak s+
\mathfrak s*\big[(1-\vartheta_{s-1})\rho_{s-1}^{\rm tot}
+(1-\vartheta_{s+1})\rho_{s+1}^{\rm tot}\big],
\qquad
\widehat{\mathfrak s}(q)=\frac1{2\cosh(q/2)}.
\tag{2}
\]

There is no \(s=0\) density term. Indeed,
\(\widehat a_s(q)=e^{-s|q|/2}\),
\(\chi_s^2-1=\chi_{s-1}\chi_{s+1}\), and
\(\chi_{s-1}+\chi_{s+1}=\chi_1\chi_s\).
Substitution reduces (2) for \(s>1\) to
\(2\cosh(q/2)\widehat a_s=\widehat a_{s-1}+\widehat a_{s+1}\).
At \(s=1\), the extra \(\widehat a_0=1\) supplies the source. This verifies (1) directly.

The dressed spin is

\[
m_s^{\rm dr}
=\frac12\partial_h\log(\vartheta_s^{-1}-1)
=\frac12\left[
s\coth(sh)+(s+2)\coth((s+2)h)-2\coth h
\right].
\tag{3}
\]

The equilibrium susceptibility sum rule is

\[
\sum_{s\geq1}\int_{\mathbb R}
\rho_s(1-\vartheta_s)(m_s^{\rm dr})^2\,du
=\frac1{4\cosh^2h}.
\tag{4}
\]

The right side is also the exact variance per site of the product state. The argument below concerns this static measure; it does not assume a theorem about long-time quantum dynamics.

## Continuum measure

Use the centered string coordinate and scaled rapidity

\[
\xi=(s+1)h,\qquad y=hu.
\]

For fixed \(\xi>0\) and finite \(y\), define

\[
A(\xi,y)=\frac{\xi}{2\pi(y^2+\xi^2/4)},\qquad
b(\xi)=\xi\coth\xi,\qquad
q(\xi)=b(\xi)-1.
\]

Expanding the two neighboring terms of (1) gives

\[
h^{-2}\rho_s^{\rm tot}(y/h;h)\longrightarrow
r(\xi,y):=A(\xi,y)\coth\xi-\partial_\xi A(\xi,y),
\]

\[
r(\xi,y)=
\frac{(b-1)y^2+(b+1)\xi^2/4}
{2\pi(y^2+\xi^2/4)^2}>0.
\tag{5}
\]

At the same time,

\[
h^{-2}\vartheta_s\longrightarrow\operatorname{csch}^2\xi,
\qquad
h\,m_s^{\rm dr}\longrightarrow q(\xi).
\]

The sum over \(s\) and integral over \(u\) each contribute one inverse power of \(h\). Consequently the susceptibility measure has the local continuum density

\[
\boxed{
W(\xi,y)=
\operatorname{csch}^2\xi\,q(\xi)^2\,r(\xi,y),
\qquad \xi>0,\quad y\in\mathbb R.
}
\tag{6}
\]

Its rapidity marginal is elementary:

\[
\int_{\mathbb R}r(\xi,y)\,dy=\coth\xi,
\qquad
w(\xi):=\int W(\xi,y)\,dy
=\coth\xi\,\operatorname{csch}^2\xi\,
(\xi\coth\xi-1)^2.
\tag{7}
\]

In particular,

\[
w(\xi)\sim\frac{\xi}{9}\quad(\xi\downarrow0),
\qquad
w(\xi)\sim4(\xi-1)^2e^{-2\xi}\quad(\xi\to\infty).
\]

An explicit antiderivative proves the total mass without a numerical integral. Put

\[
\mathcal A(\xi)=\frac14\left[
\xi^2-2\xi\coth\xi
-\coth^2\xi(\xi\coth\xi-1)^2\right].
\]

Direct differentiation gives \(\mathcal A'=w\), while
\(\mathcal A(0+)=-1/2\) and \(\mathcal A(\infty)=-1/4\). Hence

\[
\boxed{\int_0^\infty\int_{\mathbb R}W(\xi,y)\,dy\,d\xi=\frac14.}
\tag{8}
\]

There is no missing static mass at \(\xi=0\), \(\xi=\infty\), or infinite scaled rapidity. More precisely, define the positive finite-field susceptibility measure by pushing its summand in (4) to \((\xi,y)=((s+1)h,hu)\). The local limits above give vague convergence to \(W\,d\xi\,dy\), first on compact subsets with \(\xi>0\). Equation (8) equals the limit of the total masses in (4), so the positive measures are tight and converge weakly. This converts the local expansion into a complete static limit.

The giant rescaling agrees with the soliton variables in [De Nardis et al., equations (8)–(9)](https://arxiv.org/html/2003.13708v2). The centered coordinate \((s+1)h\) removes an inessential one-string shift.

## Velocity pushforward

For the chosen energy normalization, the bare string energy is \(e_s=-\pi a_s\), while the bare momentum derivative is \(p_s'=2\pi a_s\). Since the filling is independent of rapidity, dressing commutes with \(\partial_u\). Thus

\[
v_s^{\rm eff}
=-\frac12\partial_u\log\rho_s^{\rm tot}.
\]

The giant velocity is

\[
v_s^{\rm eff}(y/h;h)=h\,v(\xi,y)+o(h),
\qquad
v(\xi,y)=-\frac12\partial_y\log r(\xi,y),
\]

\[
v(\xi,y)=
y\left[
\frac2{y^2+\xi^2/4}
-\frac{b-1}{(b-1)y^2+(b+1)\xi^2/4}
\right].
\tag{9}
\]

Reversing the rapidity orientation reverses \(v\) but leaves the even pushforward measure below unchanged.

Let \(P\) be the probability law defined by

\[
\int g(v)\,P(dv)
=4\int_0^\infty d\xi\int_{\mathbb R}dy\,
W(\xi,y)\,g(v(\xi,y)).
\tag{10}
\]

It is even and normalized. Because the static measures are tight and (9) is locally uniform away from \(\xi=0\), (10) is also the weak limit of the normalized finite-field susceptibility-weighted laws of \(v_s^{\rm eff}/h\). Small \(\xi\) carries arbitrarily small total mass, although it controls high velocity moments.

## Algebraic velocity tail

Set \(y=\xi z/2\). At small \(\xi\),

\[
W(\xi,y)\,d\xi\,dy
\sim\frac{2\xi}{9\pi(1+z^2)^2}\,d\xi\,dz,
\qquad
v(\xi,\xi z/2)\sim\frac{V(z)}{\xi},
\qquad
V(z)=\frac{4z}{1+z^2}.
\tag{11}
\]

For \(y>0\), the velocity in (9) is positive and obeys

\[
v(\xi,y)\leq \frac{2y}{y^2+\xi^2/4}\leq\frac2\xi.
\]

Therefore \(v>R\) implies \(0<\xi<2/R\). Substituting \(\xi=r/R\) in the positive tail integral, (11) and dominated convergence give

\[
\begin{aligned}
\lim_{R\to\infty}R^2P(v>R)
&=\frac8{9\pi}\int_0^\infty
\frac{dz}{(1+z^2)^2}\int_0^{V(z)}r\,dr\\
&=\frac4{9\pi}\int_0^\infty
\frac{16z^2}{(1+z^2)^4}\,dz
=\frac29.
\end{aligned}
\tag{12}
\]

The domination can be seen directly from (5): for \(\xi\leq2/R\), the rescaled weight is bounded by a constant times
\(r[(1+z^2)^{-2}+R^{-2}(1+z^2)^{-1}]\), integrable on \(0<r<2\), \(z>0\). Boundary level sets of \(V(z)/r=1\) have zero measure. The last integral is \(16\cdot\frac12B(3/2,5/2)=\pi/2\).

By evenness,

\[
\boxed{
P(|v|>R)\sim\frac4{9R^2},\qquad
\int_{|v|\leq R}v^2\,P(dv)\sim\frac89\log R.
}
\tag{13}
\]

The second relation follows by integrating the tail probability, with the endpoint subtraction \(R^2P(|v|>R)\). Thus this velocity law has finite mass and infinite second moment. The small-string edge of the continuum measure carries little susceptibility but cannot be discarded in quadratic velocity observables. This is consistent with the known small-field nonanalyticity of the ballistic weight; (13) is a direct calculation of the continuum tail, not a new transport theorem for the zero-field quantum chain.

Equivalently, its characteristic function has the nonanalytic origin behavior

\[
1-\widehat P(q)\sim\frac49q^2\log\frac1{|q|}
\qquad(q\to0).
\tag{13a}
\]

To obtain this, split the cosine integral at \(|v|=|q|^{-1}\). The quadratic term below the cutoff uses the truncated moment in (13); its fourth-order remainder and the probability above the cutoff are both \(O(q^2)\). This contrasts with \(1-\widehat f_{\mathrm{KPZ}}(q)=q^2/2+o(q^2)\) for the exact variance-one target, without making any assumption about convergence of microscopic spatial moments.

## Consequence for a proposed Euler resummation

At fixed nonzero field, linearized Euler GHD represents the connected spin correlation as a susceptibility-weighted mixture of propagation velocities:

\[
C_h^{\rm Euler}(x,t)
=\sum_s\int du\,
\rho_s(1-\vartheta_s)(m_s^{\rm dr})^2
\delta(x-v_s^{\rm eff}t).
\tag{14}
\]

This is the hydrodynamic formula used in this paragraph, not an exact finite-time identity. Taking its small-field limit on the scale \(x/(ht)\) gives the explicit law \(P\). A prescription \(h=c\,t^{-1/3}\) inserted into (14) would therefore produce a dilation of \(P\) on the \(t^{2/3}\) spatial scale. By (13), this is a different probability law from the specified finite-variance Prähofer–Spohn profile. The difference is established for the candidate limiting law itself; it is not an invalid inference of microscopic moment convergence from Schwartz-test convergence.

This is not a counterexample to the input. It diagnoses a nonuniform use of (14). At small field the spin diffusion coefficient has the kinetic asymptotic \(D(h)\asymp h^{-1}\), as discussed in [the soliton analysis](https://arxiv.org/html/2003.13708v2). Under \(h\asymp t^{-1/3}\),

\[
\sqrt{D(h)t}\asymp t^{2/3}\asymp ht.
\]

The omitted broadening has the same order as the Euler displacement. A time-dependent local magnetization fluctuation also differs from a fixed homogeneous field regulator. The continuum susceptibility measure is consequently useful initial data for a coupled fluctuation or memory calculation; its free-streaming pushforward does not solve that calculation.

## Next analytic use

The measure \(W\) fixes the normalized giant-string fluctuation weight explicitly. A resummation can now retain both the continuum velocity (9) and scattering-induced broadening at the same scale. It must control the \(\xi\downarrow0\) sector rather than truncate it: that sector produces (13) in free streaming and may be reorganized by screening.

The [odd-charge drift calculation](giant-string-drift.md) investigates how this structure responds to an energy-current bias. A successful dynamical theory should reproduce that response, the static mass (8), and the [averaged resolvent criterion](resolvent-criterion.md), while identifying the full spatial profile. None of these matching conditions alone establishes the conjecture.
