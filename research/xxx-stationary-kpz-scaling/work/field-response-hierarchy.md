# Microscopic field-response hierarchy

Date: 2026-10-29. Status: exact finite-volume spin identities and fixed-time thermodynamic consequences, not independently reviewed. No numerical computation was performed.

## Result

Exact spin conservation and SU(2) covariance sharpen the weak-field comparison structurally, but the resulting uniform bound still scales as \(h^2N\) on a locality region of \(N\) sites. They do not, by themselves, improve the established condition \(h(t)^2t\to0\).

The main new result is an exact response hierarchy. After dividing out the static susceptibility, the coefficient of the polarization squared is the transfer from a one-spin operator into a specific vector three-spin cloud. It is a completely specified dynamical four-point quantity. Higher field powers probe higher odd-spin clouds. Conservation makes every nontrivial response coefficient have zero spatial mass, and SU(2) removes all irreducible tensor ranks except one.

An improved comparison on \(h\sim t^{-1/3}\) therefore needs bounds on these dynamical transfer amplitudes, not just a better estimate of the tilted state density. The identities below specify both the four-point quantity and the higher-response remainder that would have to be controlled.

## Convention

Work first on a finite open or periodic chain of \(N\) spins. Put

\[
q_x^a=\sigma_x^a,
\qquad M^a=\frac12\sum_xq_x^a,
\qquad Q=2M^z=\sum_xq_x^z.
\]

The Hamiltonian is the restriction of the fixed XXX interaction and commutes with all \(M^a\). The normalized product state has density relative to the product trace

\[
D_m=\prod_x(I+mq_x^z),\qquad m=\tanh h.
\]

For a normalized packet

\[
A^a=\sum_xc_xq_x^a,
\qquad \sum_x|c_x|^2=1,
\qquad s_A=\sum_xc_x,
\]

write

\[
B_h(A,t)=\omega_h(A^z(t)A^{z\dagger})-m^2|s_A|^2,
\qquad
\widetilde B_m(A,t)=\frac{B_h(A,t)}{1-m^2}.
\tag{1}
\]

The denominator is the exact one-site longitudinal susceptibility in Pauli units. At zero field \(B_0=\widetilde B_0\). Stationarity gives \(\omega_h(A^z(t))=ms_A\).

## Exact susceptibility-normalized identity

At a single site,

\[
(q_j^z-m)(I+mq_j^z)=(1-m^2)q_j^z.
\]

Consequently

\[
\boxed{
\widetilde B_m(A,t)=
\tau\left[A^z(t)
\sum_j\overline{c_j}\,q_j^z
\prod_{i\ne j}(I+mq_i^z)\right].
}
\tag{2}
\]

This removes the connected-mean subtraction exactly. No growing \(m^2|s_A|^2\) error is needed.

For a site correlation,

\[
\boxed{
\frac{C_h^q(x,t)}{1-m^2}
=\tau\left[q_x^z(t)q_0^z\prod_{i\ne0}(I+mq_i^z)\right].
}
\tag{3}
\]

All products on the right are initial-time operators. The evolved spin itself is not replaced by a classical random variable.

## Odd-spin transfer hierarchy

For a set \(K\) of distinct sites, let \(q_K^z=\prod_{j\in K}q_j^z\). Expand (2). Global spin flip eliminates all even-cardinality products, giving

\[
\boxed{
\widetilde B_m(A,t)
=B_0(A,t)+\sum_{r\geq1}m^{2r}\mathcal T_{2r+1}(A,t),
}
\]

\[
\mathcal T_n(A,t)=
\sum_{|K|=n}\left(\sum_{j\in K}\overline{c_j}\right)
\tau\bigl(A^z(t)q_K^z\bigr),
\qquad n=3,5,\ldots.
\tag{4}
\]

The finite-volume sum terminates. At any fixed time, each fixed-order coefficient has an infinite-volume limit: finite-range locality bounds the coefficients outside a growing finite region by an exponential, which dominates the polynomial number of fixed-cardinality subsets. Uniform control of the entire hierarchy in a joint field/time limit is a separate requirement.

In particular,

\[
\left.\partial_h^2B_h(A,t)\right|_{h=0}
=-2B_0(A,t)+2\mathcal T_3(A,t).
\tag{5}
\]

The first term is only the static susceptibility variation. For the point correlation, the nontrivial term is

\[
\boxed{
\mathcal R_2(x,t)=
\sum_{i<j;\,i,j\ne0}
\tau\bigl(q_x^z(t)q_0^zq_i^zq_j^z\bigr).
}
\tag{6}
\]

Thus \(\partial_h^2C_h^q|_0=-2C_0^q+2\mathcal R_2\). This is the precise anchored four-point response needed at second order.

## SU(2) projection of the response cloud

Heisenberg evolution preserves the global spin-one tensor character of \(A^a\). Only the rank-one projection \(\Pi_1q_K^z\) can therefore contribute in (4).

For three distinct sites,

\[
\boxed{
\Pi_1(q_i^zq_j^zq_k^z)
=\frac15\left[
q_i^z(\boldsymbol q_j\cdot\boldsymbol q_k)
+q_j^z(\boldsymbol q_i\cdot\boldsymbol q_k)
+q_k^z(\boldsymbol q_i\cdot\boldsymbol q_j)
\right].
}
\tag{7}
\]

The rank-three traceless tensor has zero overlap with the evolved one-spin packet. Equation (6) is therefore a vector three-spin cloud coupled through scalar spin pairs; it is not an unrestricted even-operator response.

For any odd \(n=|K|\),

\[
\boxed{\|\Pi_1q_K^z\|_{2,\tau}^2=\frac3{n+2}.}
\tag{8}
\]

One derivation uses the rotational matrix element
\(\tau(q_K^zR q_K^zR^{-1})=(R_{zz})^n\).
The weight of angular momentum one is the coefficient of \(P_1(x)=x\) in \(x^n\):
\(\tfrac32\int_{-1}^1x^{n+1}dx=3/(n+2)\).
Different supports \(K\) remain orthogonal after the rotation projection.

## Conserved collective component

There is a second exact cancellation. Averaging the response cloud over site permutations replaces \(c_j\) by \(s_A/N\). Before applying \(\Pi_1\), this averaged cloud is proportional to

\[
\partial_mD_m
=\partial_m\left[(1-m^2)^{N/2}e^{\operatorname{arctanh}(m)Q}\right].
\]

It commutes with the Hamiltonian. Its rank-one projection is also conserved because the Hamiltonian commutes with every global spin rotation. Its terms of degree at least three have zero initial overlap with a one-spin packet and hence zero overlap at every time.

Thus the coefficient in (4) may be replaced by

\[
\sum_{j\in K}\overline{c_j}-\frac{n\overline{s_A}}N.
\tag{9}
\]

The global-charge component of the evolved packet likewise does not contribute. Its orthogonal complement has tracial norm squared \(1-|s_A|^2/N\).

This cancellation uses actual charge conservation, rather than treating the full locality cone as a generic even observable.

## Symmetry-refined uniform bound

For fixed cardinality \(n\), the elementary subset identity is

\[
\sum_{|K|=n}\left|
\sum_{j\in K}c_j-\frac{ns_A}N\right|^2
=\left(1-\frac{|s_A|^2}N\right)\binom{N-2}{n-1}.
\tag{10}
\]

It follows by counting how often one site or one pair belongs to a subset. Combine (8)–(10), the orthogonality of different Pauli support sizes, and Cauchy–Schwarz. For \(N\geq3\),

\[
\boxed{
\left|\widetilde B_m(A,t)-B_0(A,t)\right|
\leq
\left(1-\frac{|s_A|^2}N\right)
\left[
\sum_{r\geq1}\frac3{2r+3}
\binom{N-2}{2r}m^{4r}
\right]^{1/2}.
}
\tag{11}
\]

Binomial coefficients outside their usual range are zero. This bound is uniform in time and in every SU(2)-invariant finite-volume Hamiltonian. It vanishes for a packet proportional to the conserved total spin. It also shows that susceptibility-normalized longitudinal covariances on at most three spins have no field dependence under such dynamics.

For \(Nm^2\ll1\), its leading size is

\[
\left(1-\frac{|s_A|^2}N\right)
\sqrt{\frac35\binom{N-2}{2}}\,m^2
\sim\sqrt{\frac3{10}}Nm^2
\]

for a packet small compared with the whole region. A convenient coarser estimate replaces the bracket by
\(\tfrac35[\cosh((N-2)m^2)-1]\).
The exact normalized comparison removes the separate connected-mean error and improves constants, but its leading power is still \(m^2N\).

To apply (11) on the infinite chain, replace the evolution by the open-chain Hamiltonian on a buffer containing the packet and a Lieb–Robinson cone. This finite Hamiltonian retains SU(2) and charge conservation. The replacement costs \(O(\ell e^{-\mu r})\) in covariance, with packet support length \(\ell\) and buffer excess \(r\). For \(\ell\asymp t^{2/3}\), one still has \(N=O(t)\). Hence this refined argument reproduces, rather than improves the exponent in, [the established transfer window](weak-field-transfer.md): \(h^2t\to0\).

This does not prove that no better dynamical estimate exists. It proves that the exact dual norm remaining after these symmetry and conservation projections is still extensive. Replacing \(N\) by the packet length would require new information about dynamics inside the cone.

## Spatial and initial-time cancellation

For each \(r\geq1\), define the point-response coefficient

\[
\mathcal R_{2r}(x,t)=
\sum_{\substack{J\subset\mathbb Z\setminus\{0\}\\|J|=2r}}
\tau\bigl(q_x^z(t)q_0^zq_J^z\bigr).
\]

Total-spin conservation gives exactly

\[
\boxed{\sum_x\mathcal R_{2r}(x,t)=0.}
\tag{12}
\]

Indeed, the sum replaces \(q_x^z(t)\) by \(Q\), which is orthogonal in product trace to every distinct-site Pauli string of size \(2r+1\geq3\). Also \(\mathcal R_{2r}(x,0)=0\). Reflection and time reversal make these point kernels real and even in \(x\) and \(t\).

These cancellations fix the zero-momentum response but do not control the response at momentum \(k\asymp t^{-2/3}\). Zero total mass is compatible with a substantial central response, with escaping tails, or with cancellation between them.

There is an additional exact short-time cancellation. The Pauli-density current is

\[
\mathfrak j_x=2(\boldsymbol S_x\times\boldsymbol S_{x+1})^z,
\qquad
\omega_h(\mathfrak j_x\mathfrak j_y)
=\frac{1-m^2}{2}\delta_{xy}.
\]

Thus the susceptibility-normalized spin correlation through order \(t^2\) is independent of field. In particular \(\mathcal R_2(x,t)=O(t^4)\) at fixed separation near \(t=0\). This is an initial-time identity, not a long-time bound.

## Current-response representation

The four-point response can alternatively be placed in a time-integrated current channel. Let

\[
F_h(k,t)=\sum_xC_h^q(x,t)e^{-ikx},\qquad
K_h(k,t)=\sum_x\omega_h(\mathfrak j_x(t)\mathfrak j_0)e^{-ikx}.
\]

Stationarity and the continuity equation give

\[
\frac{F_h(k,t)}{1-m^2}
=1-4\sin^2(k/2)\int_0^t(t-s)
\frac{K_h(k,s)}{1-m^2}\,ds.
\tag{13}
\]

Let \(\mathcal K_2(k,t)\) be the coefficient of \(m^2\) in the normalized current correlation. Then

\[
\boxed{
\widehat{\mathcal R}_2(k,t)
=-4\sin^2(k/2)\int_0^t(t-s)\mathcal K_2(k,s)ds.
}
\tag{14}
\]

On a finite chain the coefficient is explicitly

\[
\mathcal K_2(k,t)=K_0(k,t)
+\frac12\sum_xe^{-ikx}
\tau\left[(Q^2-N)\mathfrak j_x(t)\mathfrak j_0\right].
\tag{15}
\]

The fixed-time thermodynamic limit uses the connected insertion implicit in \(Q^2-N\). Equation (14) identifies a second possible analytic target: a bound on the field curvature of the current covariance, integrated against the exact continuity kernel. For instance a uniform bound on \(\mathcal K_2\) in the relevant momentum/time window would imply \(\widehat{\mathcal R}_2(p/t^{2/3},t)=O(t^{2/3})\). Such a bound has not been derived here.

## Irreducible total-spin form

The same curvature can be resolved into two invariant tensor channels. Define

\[
O_0=\frac13\sum_aA^a(t)A^{a\dagger},
\qquad
O_{2,ab}=\frac{A^a(t)A^{b\dagger}+A^b(t)A^{a\dagger}}2-\delta_{ab}O_0,
\]

\[
J^2=\sum_a(M^a)^2,\qquad
Q_{ab}=\frac{\{M^a,M^b\}}2-\frac{\delta_{ab}}3J^2.
\]

SU(2) tensor orthogonality gives

\[
\boxed{
\left.\partial_h^2B_h(A,t)\right|_0
=\frac43\operatorname{Cov}_\tau(J^2,O_0)
+\frac8{15}\sum_{a,b}\tau(Q_{ab}O_{2,ab})
-2|s_A|^2.
}
\tag{16}
\]

The scalar-Casimir and quadrupole terms are dynamical four-point information. Their source norms are

\[
\left\|\frac{J^2-3N/4}{3}\right\|_2^2=\frac{N(N-1)}{24},
\qquad
\|Q_{zz}\|_2^2=\frac{N(N-1)}{12}.
\]

Thus tensor decomposition alone does not make the source norm subextensive. Equations (6)–(11) incorporate the further conserved collective cancellation directly.

There is also an exact finite-field representation. Decompose the Hilbert space as
\(\bigoplus_jV_j\otimes\mathcal M_j\), and define multiplicity operators by

\[
P_jO_0P_j=I\otimes S_j(t),\qquad
P_jO_{2,zz}P_j=[(M^z)^2-j(j+1)/3]\otimes T_j(t).
\]

The unconnected longitudinal covariance equals

\[
\frac1{(2\cosh h)^N}\sum_j
\left\{
\chi_j(h)\operatorname{Tr}S_j(t)
+\left[\frac{\chi_j''(h)}4-\frac{j(j+1)}3\chi_j(h)\right]
\operatorname{Tr}T_j(t)
\right\},
\tag{17}
\]

where \(\chi_j(h)=\sinh[(2j+1)h]/\sinh h\), and the rank-two term is absent for \(j<1\). Conservation preserves total-spin sectors but does not control the sector dependence of \(S_j(t),T_j(t)\). Establishing such dynamical uniformity is another route to an improved comparison; it is not supplied by representation theory itself.

## What would improve the field window

For a packet on scale \(t^{2/3}\), the first required new datum is

\[
\mathcal T_3(A_t,t)
=\tau\left[A_t^z(t)\,\Pi_1
\sum_{|K|=3}\left(\sum_{j\in K}\overline{c_j}
-\frac{3\overline{s_A}}N\right)q_K^z\right].
\tag{18}
\]

The finite-volume collective subtraction has zero dynamical contribution and makes the conservation cancellation explicit. At \(h=bt^{-1/3}\), its contribution to the normalized covariance is \(b^2t^{-2/3}\mathcal T_3+o(1)\). Thus the four-point response at order \(t^{2/3}\), rather than the susceptibility alone, determines the first magnetic crossover coefficient.

Controlling only this coefficient is not enough for a full finite-field comparison. A sufficient uniform hierarchy estimate would be, for example,

\[
|\mathcal T_{2r+1}(A_t,t)|\leq C_g K^r t^{2r/3}
\quad(r\geq1),
\tag{19}
\]

with a justified common analytic remainder. It would transfer to zero field for \(h=o(t^{-1/3})\). At \(h=bt^{-1/3}\) with fixed nonzero \(b\), it would generally permit a nontrivial response series, not force equality with zero field. To prove equality at that scale would require stronger vanishing of the weighted hierarchy.

No estimate such as (19) is obtained here. Assuming a subballistic effective support or assuming the desired hydrodynamic crossover in order to establish it would be circular. The [finite-field Drude lower bound](field-drude-bound.md) also warns that unbounded spatial moments need not be uniform in the critical field window; that does not determine the Schwartz-test amplitudes in (18).

The concrete outcome is an exact microscopic hierarchy and a sharper conservation-aware bound. The remaining gap is now an identifiable dynamical multi-point estimate, rather than an unspecified appeal to SU(2) symmetry or local equilibrium.
