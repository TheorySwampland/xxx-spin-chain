# A local conserved norming density and its spin source

Date: 2026-11-01. Status: analytic finite-ring identity and thermodynamic local-law calculation, not independently reviewed. No numerical computation was performed.

The cut-dependent pole directions contain a local conserved scalar density that is absent from the fixed-cut coherent source. Its exact current has an explicit equilibrium conditional law: a drift proportional to the preceding density plus a martingale difference with a universal density proportional to \((1+z^2)^{-3/2}\). This current has infinite second moment. Multiplying the local scalar density by its local pole direction gives a bounded vector source with nonvanishing physical-spin contact and a controlled static packet norm.

The scalar continuity equation does not close its time evolution. The vector source has an additional torque term, and its spatial current correlations under actual time evolution remain unknown. The construction does not identify a long-time profile.

## Cut eigenline and local density

Use the finite periodic Ishimori chain with

\[
\dot n_j=\kappa n_j\times
\left[\frac{n_{j+1}}{1+n_j\cdot n_{j+1}}
+\frac{n_{j-1}}{1+n_{j-1}\cdot n_j}\right],
\qquad \kappa>0.
\tag{1}
\]

The real spectral poles and residue directions are those of [the positive Potapov ensemble](potapov-spin-ensemble.md). At cut \(j\), write

\[
R_{a,j}=\frac{w_a}{2}(I+m_{a,j}\cdot\sigma),
\qquad |m_{a,j}|=1,
\qquad
D_j(i\lambda)=P_j+\frac{i\lambda-1}{i\lambda+1}Q_j.
\tag{2}
\]

Moving the first factor of the cut monodromy to the opposite end gives

\[
R_{a,j+1}=D_j(i\lambda_a)R_{a,j}D_j(i\lambda_a)^\dagger.
\tag{3}
\]

Thus \(m_{a,j+1}\) is obtained from \(m_{a,j}\) by rotation through
\(\theta(\lambda_a)=\pi-2\arctan\lambda_a\) about \(n_j\). Define

\[
\boxed{a_{a,j}=n_j\cdot m_{a,j}=n_j\cdot m_{a,j+1}.}
\tag{4}
\]

The local eigenvector relation in [the thermodynamic source calculation](thermodynamic-norming-source.md), applied at each cyclic cut, gives

\[
a_{a,j}=1-\frac{2(1+\lambda_a^2)}{w_a}|(\psi_a)_j|^2,
\qquad
\sum_{j=0}^{L-1}a_{a,j}=L\alpha_a,
\qquad
\alpha_a=1-\frac{2(1+\lambda_a^2)}{Lw_a}.
\tag{5}
\]

Here \(\psi_a\) is a normalized eigenvector of the Hermitian realization at a fixed reference cut. Cyclic movement changes its components by a signed permutation, which preserves their squared absolute values. In particular the zero-momentum sum in (5) is conserved.

There is also a pointwise projection interpretation. The periodic vector field \(j\mapsto m_{a,j}\) has Euclidean squared norm \(L\). Its inner product with the physical spin configuration is \(L\alpha_a\). Hence \(j\mapsto\alpha_am_{a,j}\) is the orthogonal projection of that configuration onto the one-dimensional span of this rotation-cocycle eigenfield. The local field \(a_{a,j}m_{a,j}\) below is a different projection, applied separately at each site.

## Exact scalar continuity equation

Set

\[
d_j=1+n_{j-1}\cdot n_j,\qquad
A_j=n_{j-1}+n_j,\qquad
C_j=n_{j-1}\times n_j.
\tag{6}
\]

For each pole, the time connection at cut \(j\) is

\[
B_j(i\lambda)=
i\kappa\,\frac{A_j-\lambda C_j}{d_j(1+\lambda^2)}\cdot\sigma.
\tag{7}
\]

The scalar density satisfies

\[
\boxed{\dot a_{a,j}=J_{a,j}-J_{a,j+1},}
\tag{8}
\]

\[
\boxed{
J_{a,j}=
\kappa\,\frac{
[2\lambda_a A_j+(1-\lambda_a^2)C_j]\cdot m_{a,j}}
{d_j(1+\lambda_a^2)}.
}
\tag{9}
\]

This identity holds along every nonsingular finite-ring trajectory. To derive it, choose a normalized eigenline vector \(v_j\) with
\(v_{j+1}=D_jv_j\) and \(\dot v_j=B_jv_j\). These choices are compatible with
\(\dot D_j=B_{j+1}D_j-D_jB_j\). Direct differentiation gives

\[
iD_j^\dagger\partial_\lambda D_j
=\frac{I-n_j\cdot\sigma}{1+\lambda^2},
\]

\[
\partial_t\!\left(
i v_j^\dagger D_j^\dagger\partial_\lambda D_jv_j\right)
=i v_{j+1}^\dagger(\partial_\lambda B_{j+1})v_{j+1}
-i v_j^\dagger(\partial_\lambda B_j)v_j.
\tag{10}
\]

The left side is \(-\dot a_j/(1+\lambda^2)\). Multiplication by \(1+\lambda^2\), followed by differentiation of (7), proves (8)–(9).

The vectors \(A_j,C_j\) are orthogonal and have squared lengths \(2d_j\) and \(d_j(2-d_j)\). Consequently

\[
\boxed{|J_{a,j}|\leq\kappa\sqrt{2/d_j}}
\tag{11}
\]

uniformly in the spectral parameter. Equation (8) gives a genuine nonzero-momentum density identity. It is stronger than conservation of the global number \(\alpha_a\), but does not by itself bound a momentum-resolved dynamical covariance.

## Thermodynamic local pole law

Let

\[
p(\lambda)=\frac1{\pi(1+\lambda^2)},
\qquad
c_f=\int f(\lambda)p(\lambda)\,d\lambda,
\qquad f\in C_c^\infty(\mathbb R).
\tag{12}
\]

The normalized one-pole counting law has the following local limit. At a fixed spectral parameter, start with an independent uniform \(m_j\in S^2\), take the physical spins to be iid uniform, and propagate \(m\) by (3). For every bounded continuous observable \(H\) of a fixed finite spin window and its cut directions,

\[
\boxed{
\frac1L\mathbb E\sum_a f(\lambda_a)
H(\{n_r,m_{a,r}\})
\longrightarrow
\int f(\lambda)p(\lambda)\,
\mathbb E_{\rm cocycle,\lambda}H(\{n_r,m_r\})\,d\lambda.
}
\tag{13}
\]

The initial direction is independent of the spins in that finite window. Both sides retain the spatial cocycle; the directions at different cuts are not independent.

Here is a proof using only the one-parameter mixing already established in the thermodynamic source note. Start the cut immediately before the finite window. Condition on its physical spins and use the transported-axis product for the remaining independent suffix. Its zeroth Haar density tends to one exponentially, and its first moment density tends to zero exponentially. The eigenphase crossing Jacobian divided by \(L\) is

\[
\frac{1-r\cdot Y_L/L}{1+\lambda^2}.
\]

The fixed-window contribution to \(Y_L/L\) is \(O(L^{-1})\); the suffix first moment is exponentially small after conditioning on its terminal group element. The leading terminal eigenaxis is uniform. Its combined eigenphase density is
\([1-\cos(L\theta(\lambda))]/\pi\). Integrating against the fixed smooth spectral filter removes the determinant oscillation. Rotation through the fixed window preserves the uniform distribution of the initial axis. This proves (13), first for smooth local functions and then by bounded approximation. The same argument gives conditional convergence with the physical window held fixed.

When \(H\) has a factor \(d_j^{-q/2}\), \(q<2\), the conclusion still holds. The remaining bounded factors are controlled by the deterministic spectral counting bound, while
\[
\mathbb E d_j^{-q/2}=\frac{2^{-q/2}}{1-q/2}<\infty.
\]
One can therefore truncate the bond weight, apply (13), and remove the truncation by dominated convergence. The analogous statement with a fixed cutoff \(d_j\geq\varepsilon>0\) allows all polynomial current moments.

## Exact spatial current noise

In the local cocycle law, \(m_j\) is measurable with respect to the preceding spins and the initial independent axis. The fresh \(n_j\) is uniform, so

\[
a_j=n_j\cdot m_j
\]

is uniform on \([-1,1]\), independently of the entire preceding spatial history. Thus the scalar densities \(a_j\) are iid uniform variables under this equilibrium law.

Put

\[
v_\lambda=\frac{2\kappa\lambda}{1+\lambda^2},
\qquad t=a_{j-1}=n_{j-1}\cdot m_j.
\tag{14}
\]

Conditioning on that spatial history gives the exact current representation

\[
\boxed{
J_j=v_\lambda a_{j-1}
+\kappa\sqrt{1-a_{j-1}^2}\,Z_j,
\qquad
\mathbb P(Z_j\in dz\mid{\rm past})
=\frac{dz}{2(1+z^2)^{3/2}}.
}
\tag{15}
\]

In particular \(Z_j\) is independent of the preceding spatial history; its law does not depend on \(\lambda\). It is not independent of the simultaneously generated \(a_j\).

To check (15), choose coordinates with \(p=n_{j-1}\) as the polar axis and
\(m_j=tp+\sqrt{1-t^2}e_1\). Write

\[
n_j=c p+\sqrt{1-c^2}(\cos\phi\,e_1+\sin\phi\,e_2),
\qquad e_2=p\times e_1.
\]

Here \(c\) is uniform on \([-1,1]\) and \(\phi\) is independent and uniform. Formula (9) becomes

\[
J_j=v_\lambda t+
\kappa\sqrt{1-t^2}\sqrt{\frac{1-c}{1+c}}
\left[
\frac{2\lambda}{1+\lambda^2}\cos\phi
+\frac{\lambda^2-1}{1+\lambda^2}\sin\phi
\right].
\tag{16}
\]

The two coefficients in brackets have squared sum one, so they only shift the fresh azimuth. The two-dimensional stereographic coordinate has density
\(\pi^{-1}(1+x^2+y^2)^{-2}\). Integrating out its second coordinate gives the one-dimensional density in (15).

Writing \(\eta_j=J_j-v_\lambda a_{j-1}\), one obtains a spatial martingale difference and the contacts

\[
\mathbb E[J_j a_\ell]=
\begin{cases}
v_\lambda/3,&\ell=j-1\ \text{or}\ \ell=j,\\
0,&\text{otherwise}.
\end{cases}
\tag{17}
\]

For the same-site contact, direct integration of (16) with
\[
a_j=ct+\sqrt{1-c^2}\sqrt{1-t^2}\cos\phi
\]
gives
\(\mathbb E[\eta_j a_j\mid{\rm past}]
=v_\lambda(1-t^2)/2\). Averaging \(t^2=1/3\) proves the second nonzero case of (17). The other cases follow by the fresh-spin conditional mean.

The current's ordinary second moment is infinite. With the bond cutoff \(d_j=1+c\geq\varepsilon\), the exact value is

\[
\boxed{
\mathbb E[J_j^2\mathbf1_{\{d_j\geq\varepsilon\}}]
=\frac{v_\lambda^2}{3}\left(1-\frac\varepsilon2\right)
+\frac{\kappa^2}{3}
\left[\log\frac2\varepsilon-1+\frac\varepsilon2\right].
}
\tag{18}
\]

Indeed the centered azimuthal term has conditional cutoff variance
\[
\frac{\kappa^2(1-t^2)}4
\left[2\log(2/\varepsilon)-(2-\varepsilon)\right].
\]
This proves (18). The coefficient of the logarithmic divergence is independent of the spectral parameter. Equations (15)–(18) describe spatial equilibrium, not a stochastic replacement of the deterministic time evolution.

## Bounded vector source and packet capacity

Define the local vector projection

\[
g_{a,j}=a_{a,j}m_{a,j}
=(n_j\cdot m_{a,j})m_{a,j}.
\tag{19}
\]

This replaces the global scalar \(\alpha_a\) in the divergent coherent trial by the local scalar density \(a_{a,j}\). In the thermodynamic cocycle law, \(g_j\) is a spatial martingale difference: conditional on the past, it is linear in the fresh centered spin \(n_j\). Therefore

\[
\boxed{
\mathbb E[g_j^z g_\ell^z]=\frac{\delta_{j\ell}}9,
\qquad
\mathbb E[n_j^z g_\ell^z]=\frac{\delta_{j\ell}}9.
}
\tag{20}
\]

At equal sites, average the fresh spin first and then use
\(\mathbb E(m_j^z)^2=1/3\). At distinct sites, integration of the later fresh physical spin gives zero.

Take a nonzero nonnegative \(f\in C_c^\infty(\mathbb R)\), and let

\[
\mathcal A_{L,j,f}=\frac1L\sum_a f(\lambda_a)g_{a,j},
\qquad
\mathcal A_{L,h,f}=\sum_j h_j\mathcal A_{L,j,f}^z,
\qquad
N_h=\sum_jh_jn_j^z,
\tag{21}
\]

where \(h\) is any fixed finitely supported complex packet. Equations (13) and (20) give

\[
\boxed{
\langle N_h,\mathcal A_{L,h,f}\rangle
\longrightarrow\frac{c_f}{9}\sum_j|h_j|^2.
}
\tag{22}
\]

There is also a uniform limiting packet bound without any assumption on the cross-pole Gram. The deterministic interlacing implies
\[
c_{L,f}:=\frac1L\sum_af(\lambda_a)=c_f+O_f(L^{-1})
\]
uniformly in the physical configuration. Pointwise Cauchy–Schwarz for the positive weights gives

\[
|\mathcal A_{L,h,f}|^2
\leq c_{L,f}\frac1L\sum_a f(\lambda_a)
\left|\sum_jh_jg_{a,j}^z\right|^2.
\]

Use (13)–(20) on the fixed packet to obtain

\[
\boxed{
\limsup_{L\to\infty}\|\mathcal A_{L,h,f}\|_2^2
\leq\frac{c_f^2}{9}\sum_j|h_j|^2.
}
\tag{23}
\]

Thus this trial has nonvanishing static contact and captures at least one third of the physical packet variance:

\[
\liminf_{L\to\infty}
\frac{|\langle N_h,\mathcal A_{L,h,f}\rangle|^2}
{\|\mathcal A_{L,h,f}\|_2^2}
\geq\frac19\sum_j|h_j|^2
=\frac13\|N_h\|_2^2.
\tag{24}
\]

The thermodynamic limit is taken before enlarging the finite packet. Equations (22)–(24) do not claim a rate uniform in packets whose support grows with \(L\).

The separate [norming-frame reconstruction](norming-frame-reconstruction.md) strengthens this static result by controlling two spectral parameters:
\[
\mathcal A_{L,h,f}\longrightarrow\frac{c_f}{3}N_h
\quad\text{strongly in }L^2
\]
for every fixed finite packet. It therefore recovers the full packet, up to the displayed scalar, and makes its source replacement uniform in finite-ring time by unitarity. The one-third bound (24) is retained as an independent consequence of the one-parameter local law and positivity; it requires neither that two-parameter mixing nor the coherent frame concentration.

## Vector continuity and torque

The bounded vector source is not itself a scalar conserved density. Define

\[
\mathcal J_{a,j}=J_{a,j}m_{a,j}.
\]

Equations (3), (7), and (8) give the exact identity

\[
\boxed{
\dot g_{a,j}=\mathcal J_{a,j}-\mathcal J_{a,j+1}
+\mathcal T_{a,j},
}
\tag{25}
\]

\[
\mathcal T_{a,j}
=J_{a,j+1}(m_{a,j+1}-m_{a,j})
+a_{a,j}\dot m_{a,j}.
\tag{26}
\]

The two elementary estimates
\[
|m_{a,j+1}-m_{a,j}|\leq\frac2{\sqrt{1+\lambda_a^2}},
\qquad
|\dot m_{a,j}|
\leq\frac{2\sqrt2\kappa}
{\sqrt{d_j}\sqrt{1+\lambda_a^2}}
\]
imply

\[
\boxed{
|\mathcal T_{a,j}|
\leq\frac{2\sqrt2\kappa}{\sqrt{1+\lambda_a^2}}
\left(d_j^{-1/2}+d_{j+1}^{-1/2}\right).
}
\tag{27}
\]

The spectral coefficients \(f(\lambda_a)\) are conserved, so (25) also holds after the average in (21). If \(f\geq0\) is supported on \(|\lambda|\geq\Lambda\), the averaged current and torque obey, for \(1\leq q<2\),

\[
\|\mathcal J_{L,j,f}\|_q
\leq \kappa(c_f+O_f(L^{-1}))(1-q/2)^{-1/q},
\]

\[
\boxed{
\|\mathcal T_{L,j,f}\|_q
\leq
\frac{4\kappa(c_f+O_f(L^{-1}))}
{\sqrt{1+\Lambda^2}}\,(1-q/2)^{-1/q}.
}
\tag{28}
\]

These are single-site bounds. Summing a spatial packet requires its current and torque Gram; a triangle inequality alone loses the long-wavelength normalization.

For a periodic Fourier mode with convention \(\sum_j e^{-ikj}g_j\), equation (25) reads
\[
\partial_t g(k)=(1-e^{ik})\mathcal J(k)+\mathcal T(k).
\tag{29}
\]
This displays both terms that a momentum-resolved trial must control. The factor \(1-e^{ik}\) does not remove the torque, and the local \(L^q\) estimate with \(q<2\) is not an \(L^2\) bound on the Fourier current.

## Reconstructed current and torque

The norming-frame theorem identifies more than the source. Write

\[
T_{L,j,f}=\frac1L\sum_a f(\lambda_a)m_{a,j}m_{a,j}^{\mathsf T},
\qquad
w_\lambda=\frac{\kappa(1-\lambda^2)}{1+\lambda^2}.
\]

The exact averaged vector current is

\[
\mathcal J_{L,j,f}
=\frac1{d_j}\big[T_{L,j,fv}A_j+T_{L,j,fw}C_j\big].
\tag{30}
\]

Apply the frame theorem to the two smooth weights \(fv\) and \(fw\). Since
\(|A_j|/d_j\) and \(|C_j|/d_j\) are bounded by a constant times \(d_j^{-1/2}\), truncation of that integrable bond factor gives

\[
\boxed{
\mathcal J_{L,j,f}
-\frac1{3d_j}\big[c_{fv}A_j+c_{fw}C_j\big]
\longrightarrow0
\quad\text{in }L^q,\quad 1\leq q<2.
}
\tag{31}
\]

For completeness, fix a bond cutoff first. The multiplier is then bounded and the frame's \(L^2\) convergence proves convergence of the truncated product in \(L^q\). The frames are bounded uniformly in \(L\), and
\(\mathbb E[d_j^{-q/2}\mathbf1_{\{d_j<\varepsilon\}}]\to0\); this removes the cutoff uniformly.

The torque admits the same strong conclusion. Set \(R_j(\lambda)=\operatorname{Ad}D_j(i\lambda)\) and write \(B_j=i b_j\cdot\sigma\). Its two terms in (26) are

\[
\frac{(R_j-I)m_jm_j^{\mathsf T}R_j^{\mathsf T}
[v_\lambda A_{j+1}+w_\lambda C_{j+1}]}{d_{j+1}},
\qquad
-2[b_j]_\times m_jm_j^{\mathsf T}n_j.
\tag{32}
\]

Here \([b]_\times x=b\times x\). Entries of \(R_j\) are finite sums of local spin tensors times rational functions of \(\lambda\). Thus only finitely many smooth, compactly supported weighted frames occur after multiplication by \(f\). Their convergence, followed by the same bond truncation, proves strong \(L^q\) convergence to the isotropic average of (32). That average is

\[
\boxed{
\mathcal T_{L,j,f}
-\left[
\frac{c_f}{3}\dot n_j-
(\mathcal J^{\rm lim}_{j,f}-\mathcal J^{\rm lim}_{j+1,f})
\right]
\longrightarrow0
\quad\text{in }L^q,\quad 1\leq q<2,
}
\tag{33}
\]

where \(\mathcal J^{\rm lim}\) is the local expression in (31). One can verify the isotropic average without expanding its rational coefficients: at a fixed configuration, average the derivative of \(g_j=(n_j\cdot m_j)m_j\) over a uniform \(m_j\). The terms containing \(\dot m_j=L_jm_j\) cancel because \(L_j\) is antisymmetric, while the term containing \(\dot n_j\) gives \(\dot n_j/3\). Averaging the exact identity (25) then gives (33). This is an algebraic average; it does not exchange a derivative with the thermodynamic limit.

For a nonnegative even filter, put

\[
\beta_f=\frac1{c_f}\int f(\lambda)p(\lambda)
\frac{\lambda^2-1}{1+\lambda^2}\,d\lambda,
\qquad
j_j^{\rm phys}=-\frac{\kappa C_j}{d_j}.
\tag{34}
\]

Since \(\dot n_j=j_j^{\rm phys}-j_{j+1}^{\rm phys}\), the three reconstruction statements become

\[
\boxed{
\begin{aligned}
\mathcal A_{L,j,f}&\longrightarrow\frac{c_f}{3}n_j
&&\text{in }L^2,\\
\mathcal J_{L,j,f}&\longrightarrow\frac{c_f\beta_f}{3}j_j^{\rm phys}
&&\text{in }L^q,\ q<2,\\
\mathcal T_{L,j,f}&\longrightarrow
\frac{c_f(1-\beta_f)}3\dot n_j
&&\text{in }L^q,\ q<2.
\end{aligned}
}
\tag{35}
\]

All limits are differences from the displayed local expressions on the same finite ring. Stationarity makes each error norm independent of the evolution time. It also gives convergence of the integrated balance on every fixed time interval by the integral norm inequality.

If \(f\) is supported on \(|\lambda|\geq\Lambda\), then

\[
0\leq1-\beta_f
=\frac2{c_f}\int\frac{f(\lambda)p(\lambda)}{1+\lambda^2}\,d\lambda
\leq\frac2{1+\Lambda^2}.
\tag{36}
\]

The reconstructed torque is therefore of relative order \(\Lambda^{-2}\), improving its prelimit absolute bound of order \(\Lambda^{-1}\). The current simultaneously approaches the full physical current. The small one-pole drift \(v_\lambda\) has not made the reconstructed spin current small: the spectral current's spatial martingale component retains that current at leading order. Equation (35) is a controlled reconstruction of the actual balance, not an autonomous slow scalar closure.

## Remaining estimate

The construction repairs the static contact loss of the fixed-cut global-\(\alpha_a\) trial. It supplies a local conserved spectral scalar, its exact spatial current noise, and a bounded vector source that works for finite physical packets. The norming-frame theorem supplies the stronger full source reconstruction. The remaining dynamical estimate is specific: control the spatial Gram and long-time response of the averaged vector current and torque in (25), with a spectral band chosen compatibly with the physical momentum and time.

Neither the iid law of \(a_j\) nor the conditional law (15) licenses replacing the actual time flow by fresh noise. The direction field and its torque retain the orientation information. Establishing the KPZ profile still requires their dynamical covariance.

The [spatial-twist construction](twisted-spin-flow.md) gives a more explicit oriented realization for the independent one-parameter cocycle extension: its scalar density is a component of a local chiral spin flow in a common moving frame. The [phase hierarchy](twist-hierarchy.md) supplies the commuting dynamical partner of that flow. This does not identify arbitrary finite-volume pole-weighted path limits with independent marks, and does not remove the current residual or the physical-frame reconstruction from the profile problem.
