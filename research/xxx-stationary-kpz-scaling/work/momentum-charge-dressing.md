# Charge dressing at finite momentum

Date: 2026-10-29. Status: analytic operator inequalities and fixed-charge asymptotics, not independently reviewed. No numerical simulation is used. This note advances [conserved-charge dressing](conserved-charge-dressing.md) from zero momentum to the joint momentum–frequency problem in [the exact resolvent criterion](resolvent-criterion.md).

## Result

The bounded anchor-changing part of the Liouvillian gives an exact comparison between the projected density memory at momentum \(k\) and its zero-momentum value. This transfers the divergent Abel response to a finite-momentum region, without making the number of conserved charges depend on frequency.

There is also a direct momentum-adapted product profile. It shares the Fourier phase between the spin and scalar-charge clusters and gives a stronger fixed-charge constant. These constructions imply a statement at the actual averaged KPZ scaling variables: the microscopic resolvent's deficit from the frozen pole is larger than every fixed multiple of \(\varepsilon\). The power-law zero-momentum input improves the quantitative deficit below. A subsequent [slow-gauge construction](finite-momentum-slow-gauge.md) gives the stronger order \(\varepsilon^{5/6}[\log(1/\varepsilon)]^{-1/3}\) by treating the contact phase directly.

The lower bound on that deficit still tends to zero. It therefore does not prove a nontrivial limiting profile or identify Prähofer–Spohn scaling.

## Fixed projection and memory

Use the common anchored-pattern fiber from [the current-gauge note](current-gauge-bound.md). Let \(a\) be the normalized one-spin density vector \(2S_0^z\), and let

\[
P=|a\rangle\langle a|,\qquad Q=1-P,\qquad
j=(\mathbf S_0\times\mathbf S_1)^z.
\]

Both \(a\) and \(j\) are independent of momentum in this anchored convention, \(\|j\|^2=1/8\), and \(j\perp a\). Define

\[
A_k=Q\mathcal L(k)Q
\]

as the self-adjoint generator on the complement of \(a\). The removed vector lies in the common generator domain; the off-diagonal rank-one pieces are bounded, so this compression is well-defined. The memory is

\[
\mathcal K(k,z)=4\langle j,(z-iA_k)^{-1}j\rangle
=4z\langle j,(z^2+A_k^2)^{-1}j\rangle>0.
\]

The second equality follows from Pauli-weight parity: \(A_k\) changes weight by one, while \(j\) has pure even weight and \(Q\) preserves parity. At zero momentum, \(a\) is conserved and its removal has no effect on the current return:

\[
\mathcal K_0(z):=\mathcal K(0,z)=4\widetilde G(z),
\qquad 0<\mathcal K_0(z)\leq\frac1{2z}.
\]

The exact density Schur complement is

\[
\boxed{R(k,z)=\frac1{z+\lambda(k)\mathcal K(k,z)},\qquad
\lambda(k)=4\sin^2(k/2).}
\]

In particular \(0<zR(k,z)\leq1\). This positivity concerns the resolvent and does not require nonnegative spatial spin correlations.

## Exact bounded-perturbation comparison

The anchor formula gives

\[
\mathcal L(k)-\mathcal L(0)
=(e^{-ik}-1)T+(e^{ik}-1)T^\dagger,
\qquad \|T\|=\frac1{\sqrt2}.
\]

Consequently

\[
\|A_k-A_0\|\leq v(k),\qquad
v(k)=2\sqrt2\,|\sin(k/2)|=\sqrt{2\lambda(k)}.
\]

This estimate has no charge-range or Pauli-weight factor. Put

\[
w=\sqrt{z^2+v(k)^2}.
\]

For every vector \(b\) in the common domain,

\[
\begin{aligned}
z^2\|b\|^2+\|A_kb\|^2
&\leq z^2\|b\|^2+(\|A_0b\|+v\|b\|)^2\\
&\leq\left(1+\frac vw\right)
\left(w^2\|b\|^2+\|A_0b\|^2\right).
\end{aligned}
\]

The last step is \(2w\|b\|\|A_0b\|\leq w^2\|b\|^2+\|A_0b\|^2\). Inverting this positive quadratic-form inequality and taking the current matrix element proves

\[
\boxed{
\mathcal K(k,z)\geq
\frac{z}{\sqrt{z^2+v(k)^2}+v(k)}
\mathcal K_0\!\left(\sqrt{z^2+v(k)^2}\right).
}
\tag{1}
\]

This is an all-\((k,z)\) bound. It compares projected memory with projected memory; no unprojected-current substitution is made at nonzero momentum.

There is a useful two-sided comparison at the same frequency. Set

\[
t=\frac{v(k)}z,\qquad
c(t)=\left(\frac{\sqrt{t^2+4}+t}{2}\right)^2.
\]

The maximum of \([1+(x+t)^2]/(1+x^2)\), for \(x\geq0\), is \(c(t)\). Applying that bound to the preceding norm inequality, and then interchanging \(A_k\) and \(A_0\), yields

\[
\boxed{c(t)^{-1}\mathcal K_0(z)
\leq\mathcal K(k,z)\leq c(t)\mathcal K_0(z).}
\tag{2}
\]

In particular,

\[
\frac{\mathcal K(k,z)}{\mathcal K_0(z)}\longrightarrow1
\qquad\text{whenever }z\downarrow0,\quad k=o(z).
\]

No rate or regular-variation assumption on \(\mathcal K_0\) is needed for this relative statement.

## Density consequence and controlled region

Define

\[
\alpha(k,z)=\frac{\lambda(k)\mathcal K_0(w)}{w+v(k)}.
\]

Equation (1) and the exact Schur complement give

\[
\boxed{
zR(k,z)\leq\frac1{1+\alpha(k,z)},\qquad
1-zR(k,z)\geq\frac{\alpha(k,z)}{1+\alpha(k,z)}.
}
\tag{3}
\]

The elementary upper bound on \(\mathcal K_0\) and \(v^2=2\lambda\) imply \(0\leq\alpha\leq1/8\). Thus the divergent Abel result transfers to the explicit joint statement

\[
\boxed{
\frac{w+v(k)}{\lambda(k)}[1-zR(k,z)]
\geq\frac89\mathcal K_0(w)\longrightarrow\infty
}
\tag{4}
\]

as \((k,z)\to(0,0)\) with \(k\ne0\). Equivalently, up to fixed constants, the deficit divided by \(k^2/(z+|k|)\) diverges.

Equation (2) gives uniform memory divergence in every cone \(|k|\leq Cz\). In the smaller region \(k=o(z)\), the bound \(\mathcal K_0(z)\leq1/(2z)\) also implies

\[
1-zR(k,z)\sim\frac{\lambda(k)}z\mathcal K_0(z).
\]

This extends the zero-momentum curvature identity to a genuine momentum window. It is, however, a very long-wavelength window. The KPZ relation \(k\asymp z^{2/3}\) has \(|k|/z\to\infty\), outside the region where the memory is relatively close to its zero-momentum value.

In that region equation (1) loses a factor of order \(z/|k|\) and evaluates \(\mathcal K_0\) at frequency of order \(|k|\). This loss is explicit; it cannot be ignored when transferring an Abel divergence to a profile statement.

## Momentum-adapted product profile

A direct fixed-charge construction improves the constants and identifies a more specific velocity cost. Let \(Q_0=\sum_xq_x\) be one admissible centered, reflection-odd SU(2)-scalar conserved charge, in a canonical density gauge. Denote its susceptibility, full current susceptibility, and contact overlap by

\[
C_Q=\frac{\tau(Q_0^2)}L,\qquad
D_Q=\frac{\tau(J_{Q_0}^2)}L,\qquad
A_Q=\frac{\tau(JMQ_0)}L.
\]

Use thermodynamic limits in these definitions, and assume the exponential Hilbert–Schmidt density/current tails established for the admitted charge family. The gauge bound is \(D_Q\leq2C_Q\).

For a separation profile \(f_r\), share total momentum between the clusters:

\[
B_f(k)=\sum_{x,r}e^{-ik(x+\eta r)}f_r
\frac{\{S_{x+r}^z,q_x\}}2.
\]

Here \(\eta\) is a momentum-sharing parameter, not the profile decay rate. The exact discrete gradient coefficients in its continuity equation are

\[
e^{-i\eta k}f_{r+1}-f_r,
\qquad
f_r-e^{i(1-\eta)k}f_{r+1}.
\]

For a slowly varying profile, disconnected-cluster factorization therefore gives the leading variational energy

\[
\int_{\mathbb R}\left[
\frac{C_Q}4z^2|f|^2
+\frac{C_Q}8|f'-i\eta kf|^2
+\frac{D_Q}4|f'+i(1-\eta)kf|^2
\right]dr.
\]

The two current terms have no cross susceptibility because the spin current and the spin density are orthogonal. Contact corrections have bounded separation range for local charges, and summable range moments for the admitted quasilocal charges.

For \(D_Q>0\), choose

\[
\eta=\frac{2D_Q}{C_Q+2D_Q},\qquad
f(r)=e^{-\gamma|r|},
\]

\[
\gamma^2=
\frac{2C_Q}{C_Q+2D_Q}z^2
+\frac{2C_QD_Q}{(C_Q+2D_Q)^2}k^2.
\]

The minimum energy is

\[
\frac1{2\sqrt2}
\sqrt{C_Q(C_Q+2D_Q)z^2+C_QD_Qk^2}.
\]

The product trial is exactly orthogonal to the density vector: a canonical reflection-odd scalar density has no Pauli component of weight zero, one, or two, and its symmetrized product with a one-site spin cannot have weight one. Projecting its commutator off the density can only lower its norm. Consequently the projected current return \(\mathcal G=\mathcal K/4\) satisfies

\[
\boxed{
\mathcal G(k,z)\geq
\frac{2\sqrt2 A_Q^2z}
{\sqrt{C_Q(C_Q+2D_Q)z^2+C_QD_Qk^2}}
[1-o_Q(1)].
}
\tag{5}
\]

For each fixed charge with \(D_Q>0\), the error is uniform for arbitrary \(k/z\) as \((k,z)\to(0,0)\). To include \(D_Q=0\) without a degenerate decay scale, replace \(D_Q\) by its upper bound \(2C_Q\) before optimizing. This gives

\[
\boxed{
\mathcal K(k,z)\geq
8\sqrt2\frac{A_Q^2}{C_Q}
\frac{z}{\sqrt{5z^2+2k^2}}[1-o_Q(1)].
}
\tag{6}
\]

Its explicit profile has \(\eta=4/5\) and \(\gamma^2=(2/5)z^2+(4/25)k^2\). Thus \(\gamma\) is comparable to \(\sqrt{z^2+k^2}\) uniformly in the ratio. For this profile, contact norm errors are \(O_Q(1)\), contact-overlap errors are \(o_Q(1)\), and commutator-energy errors are \(o_Q(\sqrt{z^2+k^2})\). This proves the stated relative error for each fixed charge. No error estimate uniform in charge-family size is used.

Using the unbounded static capacity only after the fixed-charge limit, equation (6) proves

\[
\liminf_{(k,z)\to(0,0)}
\frac{\sqrt{5z^2+2k^2}}z\mathcal K(k,z)=\infty.
\]

The charge-specific coefficient in (5) shows what further information could help: small \(D_Q/C_Q\) reduces the finite-momentum penalty. A bound on static capacity alone does not supply that additional control.

## Consequence at the exact averaged target

Write

\[
\mathscr R_\varepsilon(p,z)
=\varepsilon^{3/2}R(\varepsilon p,\varepsilon^{3/2}z),
\qquad z>0.
\]

The pole \(1/z\) corresponds to a frozen density mode. For every fixed admissible charge, equation (6) and the Schur complement imply, at each fixed \(p\ne0\),

\[
\liminf_{\varepsilon\downarrow0}
\frac{1-z\mathscr R_\varepsilon(p,z)}\varepsilon
\geq8\frac{A_Q^2}{C_Q}|p|.
\]

For \(p=0\), both sides are zero. Since \(0\leq z\mathscr R_\varepsilon\leq1\), Fatou's lemma applies to every nonnegative Schwartz function \(\psi\). Increase the fixed charge capacity only after taking this limit. The result is

\[
\boxed{
\liminf_{\varepsilon\downarrow0}
\frac1\varepsilon\int_{\mathbb R}\psi(p)
\left[\frac1z-\mathscr R_\varepsilon(p,z)\right]dp
=\infty
\qquad(\psi\geq0,\ \psi\not\equiv0).
}
\tag{7}
\]

Neither a charge-uniform nor a momentum-uniform remainder is needed for this order of limits. The exact shifted-frequency bound (1), combined with \(\mathcal K_0(w)\to\infty\), gives an independent proof of (7).

This strengthens the explicit weight-three analysis: that truncation has an averaged deficit only of order \(\varepsilon\). Therefore its difference from the true averaged resolvent, divided by \(\varepsilon\), diverges. The finite hierarchy cannot represent even the first correction to the pole on this scale.

## Logarithmic quantitative corollary

Suppose the quantitative zero-momentum bound is written as

\[
\widetilde G(u)\geq c_0\log(1/u)
\qquad(0<u\leq u_0).
\]

The constants established in [the charge-locality rate note](charge-locality-rate.md) are

\[
c_0=\frac1{98304\log2},\qquad u_0=e^{-256}.
\]

For fixed \(p\ne0\), the frequency in (1) satisfies

\[
w=\sqrt{\varepsilon^3z^2+v(\varepsilon p)^2}
\sim\sqrt2\,\varepsilon|p|.
\]

Since \(\mathcal K_0=4\widetilde G\), equation (3) then yields

\[
\liminf_{\varepsilon\downarrow0}
\frac{1-z\mathscr R_\varepsilon(p,z)}
{\varepsilon\log(1/\varepsilon)}
\geq\sqrt2\,c_0|p|.
\]

To see that no unknown size of the actual \(\alpha(k,z)\) is needed, insert its logarithmic lower bound into the increasing function \(\alpha/(1+\alpha)\). That lower bound tends to zero, so its denominator tends to one. Fatou's lemma therefore proves the fully averaged estimate

\[
\boxed{
\liminf_{\varepsilon\downarrow0}
\frac{\displaystyle\int\psi(p)
\left[z^{-1}-\mathscr R_\varepsilon(p,z)\right]dp}
{\varepsilon\log(1/\varepsilon)}
\geq\frac{\sqrt2\,c_0}{z}\int|p|\psi(p)\,dp
}
\tag{8}
\]

for every nonnegative Schwartz \(\psi\). The very small stated threshold is sufficient asymptotically and is not presented as an optimal physical crossover scale.

## Power-law quantitative corollary

The [simultaneous scalar and vector gauge construction](power-current-lower-bound.md) now strengthens the zero-momentum input to

\[
\widetilde G(u)\geq c_*u^{-1/11}[\log(1/u)]^{-2/11}
\]

for all sufficiently small \(u>0\). Inserting this bound directly into (3) gives, at every fixed \(p\ne0\),

\[
\liminf_{\varepsilon\downarrow0}
\frac{1-z\mathscr R_\varepsilon(p,z)}
{\varepsilon^{10/11}[\log(1/\varepsilon)]^{-2/11}}
\geq 2^{5/11}c_*|p|^{10/11}.
\tag{9}
\]

Indeed, \(w\sim v\sim\sqrt2\varepsilon|p|\), \(\lambda\sim\varepsilon^2p^2\), and the inserted lower bound on \(\alpha\) tends to zero. Thus its denominator in \(\alpha/(1+\alpha)\) tends to one, irrespective of the actual size of \(\alpha\). At \(p=0\), (9) holds with both sides zero. Positivity and Fatou's lemma then give

\[
\boxed{
\liminf_{\varepsilon\downarrow0}
\frac{\displaystyle\int\psi(p)
\left[z^{-1}-\mathscr R_\varepsilon(p,z)\right]dp}
{\varepsilon^{10/11}[\log(1/\varepsilon)]^{-2/11}}
\geq\frac{2^{5/11}c_*}{z}
\int|p|^{10/11}\psi(p)\,dp
}
\tag{10}
\]

for every nonnegative Schwartz \(\psi\). No spatial-moment convergence or nonnegative spatial correlation is used. This improves the quantitative deficit in (8), but its scale still vanishes.

## Direct slow-gauge improvement

The [finite-momentum slow-gauge note](finite-momentum-slow-gauge.md) now controls the phase correction that was absent from the fixed-charge optimization. It proves, with \(d_k=|k|^{1/6}[\log(1/|k|)]^{1/3}\),

\[
\mathcal K(k,z)\geq c\frac{z|k|}{z^2+|k|^2d_k}.
\]

On the actual KPZ scale, \(\varepsilon^{3/2}z\ll |\varepsilon p|\sqrt{d_{\varepsilon p}}\) for each fixed \(p\ne0\). The resulting averaged inequality is

\[
\boxed{
\liminf_{\varepsilon\downarrow0}
\frac{\displaystyle\int\psi(p)[z^{-1}-\mathscr R_\varepsilon(p,z)]\,dp}
{\varepsilon^{5/6}[\log(1/\varepsilon)]^{-1/3}}
\geq\frac cz\int|p|^{5/6}\psi(p)\,dp,
\qquad\psi\geq0.
}
\tag{11}
\]

This improves (10) and uses the full projected memory. The local phase correction preserves the explicit current contact; no spatial-moment conclusion is substituted for a resolvent bound.

## Remaining scale gap

Equations (7)–(11) constrain the requested averaged resolvent directly, rather than only its zero-momentum curvature or an unbounded spatial moment. They show a definite departure from the frozen pole, larger than the first finite-weight correction.

They still permit that departure to vanish as \(\varepsilon\to0\). For example, a deficit of order \(\varepsilon^{5/6}[\log(1/\varepsilon)]^{-1/3}\) obeys all these conclusions while leaving the pole as its weak limit. Thus no order-one broadening or non-Gaussian limiting shape follows from these estimates.

Further progress requires controlling the joint memory on \(|k|/z\to\infty\) more sharply than the bounded-anchor comparison, or finding charge products whose momentum penalty shrinks while their static capacity remains large with uniform quantitative locality control. The exact finite-momentum inequality and the optimized phase-sharing profile specify both targets without assuming a KPZ exponent or replacing the projected dynamics.
