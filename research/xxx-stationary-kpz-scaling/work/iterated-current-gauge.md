# An iterated boundary transformation as a current gauge

Date: 2026-10-29. Status: exact microscopic channel reduction and quantitative transport bound, not independently reviewed. No numerical calculation was performed.

Repeated zero-rapidity boundary transformations supply another exact current gauge. Their on-site and nearest-site current returns decay geometrically in the iteration number, but a nonzero spatial tail appears after two iterations. That tail is controlled explicitly for two iterations. For a general number of iterations, its entire spatial sum is a matrix element of one finite composite auxiliary-channel resolvent.

The [unitary source-divergence estimate](current-source-dirichlet.md) controls the signed resolvent pairing uniformly in momentum and iteration number. It proves

\[
\boxed{
z\widetilde G(z)=O(z^{2/7}),
\qquad
M_2(t)=O(t^{12/7}).
}
\]

A uniform momentum estimate also freezes the Schwartz-tested spin profile on every length scale $\ell(t)\gg t^{6/7}$. These are upper bounds; they do not identify the actual exponent or stationary KPZ profile.

## Convention and exact gauge

Fix $s\geq1/2$, $a=s+1/2$, and $c=s(s+1)=a^2-1/4$. Use

\[
\theta=\theta_{s,0},\qquad
j_x=(\boldsymbol S_x\times\boldsymbol S_{x+1})^z,
\qquad \|j\|_0^2=\frac18.
\]

The transformation and its half-chain tensor factorization are proved in [the boundary-spin transformation note](boundary-spin-transform.md). Write $B=B_{s,0;1}^z$, shifted so that the height identity is

\[
\delta B=j-\theta(j),\qquad \delta=i[H,\cdot].
\tag{1}
\]

The transformation is unitary in the susceptibility Hilbert space and commutes with $\delta$. Therefore

\[
J_n=\frac1n\sum_{r=0}^{n-1}\theta^r(j),\qquad
b_n=\frac1n\sum_{r=0}^{n-2}(n-1-r)\theta^r(B)
\]

satisfy exactly

\[
\boxed{j-J_n=\delta b_n.}
\tag{2}
\]

The finite sum lies in the susceptibility generator domain. The static boundary-spin norm gives

\[
\|B\|_0^2=\frac{c(2a^2-1)}3\leq\frac23a^4,
\qquad
\boxed{\|b_n\|_0^2\leq\frac{n^2a^4}{6}.}
\tag{3}
\]

Thus the main issue is the norm of the averaged transformed current, not the primitive's existence or domain.

The $n^2a^4$ order of this particular primitive is necessary. The exact spin–boundary overlap is $(S^z,B)_0=\chi_a$, where $\chi_a=c/3$, and the exchange identity gives $\theta(S^z)=S^z$ in the zero-momentum susceptibility quotient. Therefore

\[
(S^z,b_n)_0=\frac{n-1}{2}\chi_a,
\qquad
\boxed{
\chi_a^2(n-1)^2
\leq\|b_n\|_0^2
\leq\frac{(n-1)^2}{4}\chi_a(2a^2-1).
}
\tag{3a}
\]

The lower bound is its conserved-spin projection; the upper bound uses the exact sum of the positive weights. Their ratio tends to $3/2$ as $a\to\infty$. Although the carriers $\theta^rB$ are independent at one common cut, their spatially summed covariances share this conserved component.

One may remove it at zero momentum without changing the current gauge:

\[
b_n^\perp=b_n-2\chi_a(n-1)S^z,
\qquad \delta b_n^\perp=\delta b_n,
\]

\[
\|b_n^\perp\|_0^2
\leq\frac{(n-1)^2(a^2-\frac14)(a^2-1)}{18}.
\tag{3b}
\]

This improves a constant only. An $O(na^4)$ bound after subtraction would require new summability control of $(B-4\chi_aS^z,\theta^r(B-4\chi_aS^z))_0$; common-cut product independence does not supply it.

The [residual spectrum calculation](residual-carrier-spectrum.md) now proves that this residual has no invariant component, but is not a bounded susceptibility coboundary: its spectral inverse grows at least as $c_a/\varepsilon$ for every fixed $a>1$. The [moving gauge](moving-current-gauge.md) removes the conserved-spin contribution exactly while preserving the small-current bound. Its proposed narrow operator localization is ruled out by an exact original-site survival law; the remaining quantitative residual-covariance estimate is separate.

## An exact finite-interval channel semigroup

Let $I=[l,r]$ and let $\mathbb E_I$ be physical conditional expectation onto its full matrix algebra. The unitary train with the boundary spin at $r+1$ gives

\[
\theta(A)=W_I(B_{r+1})^\dagger A W_I(B_{r+1}),
\qquad A\in\mathcal M_I.
\]

The tail splits as the product of its boundary spin algebra and its transformed tail. Hence, for $A\in\mathcal M_I$ and a tail operator $C\in\mathcal M_{[r+1,\infty)}$,

\[
\mathbb E_I\theta(AC)=\mathbb E_I\theta(A)\,\tau(C).
\]

Linearity and completion give $\mathbb E_I\theta=\mathbb E_I\theta\mathbb E_I$ on the right half-chain. Consequently

\[
\boxed{
\mathbb E_I\theta^n(A)=\Phi_I^n(A),\qquad
\Phi_I(A)=\operatorname{tr}_s
\left[W_I^\dagger(A\otimes I)W_I\right].
}
\tag{4}
\]

Here $W_I=\prod_{x=l}^rU_x$ and $U_x=(1/2+\boldsymbol\sigma_x\cdot\boldsymbol S)/a$. The auxiliary trace is normalized.

Equation (4) is a channel on the **full** finite-interval operator algebra. It does not replace the spatial one-spin compression by a Markov transition matrix. Higher Pauli weights inside the interval remain present.

## Two exact local returns for every iteration number

Define

\[
C_n(x)=\tau(j_x\theta^n(j_0)),\qquad
K_n=(j,\theta^n(j))_0=\sum_xC_n(x).
\]

Right-half-chain causality gives $C_n(x)=0$ for $x<0$. At zero rapidity the channel preserves total SU(2) rank and spin time-reversal parity. On two physical sites the rank-one, time-reversal-even sector is one-dimensional, spanned by the current. The exact single-iteration overlap therefore gives

\[
\Phi_{[0,1]}(j_0)=\alpha_a j_0,
\qquad
\alpha_a=-\frac13+\frac1{3a^2}.
\]

By (4),

\[
\boxed{C_n(0)=\frac{\alpha_a^n}{8}.}
\tag{5}
\]

On three physical sites the same symmetry sector is spanned by the three pair currents. The single-iteration conditional-trace marker from [the physical-time boundary identity](boundary-spin-time-law.md) eliminates the non-nearest pair from $\Phi_{[0,2]}(j_0)$. The exact two remaining coefficients are

\[
\Phi_{[0,2]}(j_0)=\alpha_a j_0+\beta_a j_1,
\qquad \Phi_{[0,2]}(j_1)=\alpha_a j_1,
\qquad \beta_a=\frac{4c}{3a^4}.
\]

The second identity also follows from right causality. Thus this two-dimensional current subspace really is invariant under the three-site channel, and

\[
\boxed{C_n(1)=\frac{n\beta_a\alpha_a^{n-1}}8.}
\tag{6}
\]

The fundamental swap case $a=1$ has $\alpha_a=0$, $\beta_a=1$, consistent with exact lattice translation. Equations (5)–(6) do not determine $K_n$: the rest of the spatial sum is essential.

## Composite auxiliary channel and its source

Introduce $n$ independent auxiliary spin-$s$ factors and, at one physical site, the product gate

\[
V_n(\lambda)=U_n(\lambda)\cdots U_1(\lambda),
\qquad
\mathcal E_n(X)=\operatorname{tr}_{1/2}
\left[V_n(0)^\dagger(I\otimes X)V_n(0)\right].
\tag{7}
\]

The local factors at different physical sites and different probes commute, so the finite rectangular array can be ordered as a train of these composite gates. The sequential cut algebras are independent copies of the auxiliary algebra by iterating the half-chain factorization.

Let $\Pi$ reverse the order of the probes. Since $U_i(0)$ is Hermitian,

\[
V_n(0)^\dagger=\Pi V_n(0)\Pi,
\qquad \mathcal E_n^\dagger=\Pi\mathcal E_n\Pi.
\]

For the total auxiliary spin $C^\alpha=\sum_iS_i^\alpha$, define the current source

\[
\boxed{
Q_n=\frac12\left.\partial_\lambda
\mathcal E_{n,\lambda}(C^z)\right|_{\lambda=0}.
}
\tag{8}
\]

The derivative shifts the common rapidity of all probes. The composite Lax matrix obeys the same physical two-site Sutherland identity as each factor. Tracing the two initial physical sites of the current gives precisely (8).

One can also obtain the source without differentiating a half-chain limit. Set

\[
\mathcal T_\alpha(X)=\operatorname{tr}_{1/2}
\left[V_n^\dagger(\sigma^\alpha\otimes X)V_n\right].
\]

Then the initial current contraction is

\[
Q_n=\frac14\left[
\mathcal T_y(\mathcal T_x(I))
-\mathcal T_x(\mathcal T_y(I))\right].
\]

The Sutherland relation identifies this finite expression with (8), with the stated current orientation. The source is centered, total-spin rank one, and time-reversal even.

Tracing intermediate physical sites propagates this source by $\mathcal E_n$. The two final current insertions give the reversed-probe detector with the opposite antisymmetric ordering. Therefore

\[
\boxed{
C_n(x)=-\left\langle\Pi Q_n\Pi,
\mathcal E_n^{x-2}Q_n\right\rangle_{\rm aux}
\qquad(x\geq2).
}
\tag{9}
\]

The inner product uses the normalized product auxiliary trace. In particular,

\[
\boxed{
K_n=\frac{\alpha_a^n+n\beta_a\alpha_a^{n-1}}8
-\left\langle\Pi Q_n\Pi,
(I-\mathcal E_n)^{-1}Q_n\right\rangle_{\rm aux}.
}
\tag{10}
\]

The inverse is taken on centered operators. For every fixed finite $(a,n)$ it exists on the source sector: iterated auxiliary absorption embeds the entire finite probe algebra in the physical tail. A centered peripheral eigenoperator of $\mathcal E_n$ would saturate conditional-expectation contraction and remain in the external auxiliary algebra under every finite train, contradicting that absorption. This fixed-parameter argument supplies no useful uniform inverse bound as $n$ increases.

## Exact source strength

The source norm itself is controlled uniformly. Write the one-probe physical-spin exchange as

\[
U_i^\dagger\boldsymbol\sigma U_i=A_i(\lambda)\boldsymbol\sigma+v_i(\lambda),
\]

\[
A_i^{\alpha\beta}(\lambda)
=\left(1-\frac{2c}{a^2+\lambda^2}\right)\delta_{\alpha\beta}
+\frac{\{S_i^\alpha,S_i^\beta\}}{a^2+\lambda^2}
-\frac{2\lambda\epsilon_{\alpha\beta\gamma}S_i^\gamma}{a^2+\lambda^2},
\qquad
v_i^\alpha(\lambda)=\frac{2S_i^\alpha}{a^2+\lambda^2}.
\tag{11}
\]

At zero rapidity, $v_i'=0$, while $A_i'=-2R_{S_i}/a^2$. The affine composition for the total output spin and conservation of physical plus auxiliary spin give

\[
Q_n=-\frac14\partial_\lambda
\operatorname{tr}_{1/2}(V_n^\dagger\sigma^zV_n)\Big|_0.
\]

Its terms are indexed by pairs of probes $l<j$: the derivative hits $A_l$ before the affine source $v_j$. Terms with different $(l,j)$ are orthogonal in auxiliary trace. At the largest differing source index one has a traceless spin against the identity; if the source indices agree, the differing derivative index has a linear spin against an even quadratic polynomial.

The needed one-probe contractions are

\[
\operatorname{tr}_s(A_i^\dagger A_i)=t_a I_3,
\qquad t_a=1-\frac4{3a^2}+\frac1{3a^4},
\]

\[
\operatorname{tr}_s(A_i'{}^\dagger A_i')
=\frac{8c}{3a^4}I_3,
\qquad
\operatorname{tr}_s(v_i^\alpha v_i^\beta)
=\frac{4c}{3a^4}\delta_{\alpha\beta}.
\tag{12}
\]

For example, $A_i(0)$ on $V_1\otimes V_s$ has eigenvalues $1-a^{-2}$, $-1+a^{-1}$, and $-1-a^{-1}$ on total spins $s$, $s+1$, and $s-1$, respectively; the absent $s-1$ block at $s=1/2$ is omitted. Their dimensions give the first identity in (12).

Successive auxiliary traces now give the exact component norm

\[
\boxed{
\|Q_n\|_2^2
=\frac{2c^2}{9a^8}
\sum_{r=0}^{n-2}(r+1)t_a^r
\leq\frac{n(n-1)}{9a^4}.
}
\tag{13}
\]

Thus the boundary source is small when $n\ll a^2$. The remaining possible amplification comes from the channel inverse in (10).

## Two iterations have an infinite but controlled tail

For $n=2$, direct differentiation in (8) gives

\[
Q_2=-\frac{(\boldsymbol S_1\times\boldsymbol S_2)^z}{a^4},
\qquad \Pi Q_2\Pi=-Q_2.
\]

The total-rank-one, time-reversal-even sector is spanned by coupled auxiliary operator ranks $(j,j)$, $j=1,\ldots,2s$. In a normalized sign-gauged basis, its channel is

\[
\mathcal E_2=I-\frac{M_a^{(1)}}{a^4},
\]

\[
M_{jj}^{(1)}=\frac{j(j+1)[4a^2-j(j+1)]}{4},
\]

\[
M_{j,j+1}^{(1)}
=-\beta_j\frac{\sqrt{j(j+2)}}{j+1},
\qquad
\beta_j=\frac{j(j+1)(j+2)[4a^2-(j+1)^2]}
{4\sqrt{(2j+1)(2j+3)}}.
\tag{14}
\]

The diagonal is the square of the one-probe rank eigenvalue,
$(\mathcal E_2)_{jj}=[1-j(j+1)/(2a^2)]^2$. The off-diagonal factor differs from the singlet density matrix. The relevant finite recoupling contractions are

\[
\left\{\begin{matrix}j&j&1\\j+1&j+1&1\end{matrix}\right\}
=-\frac{\sqrt{j(j+2)}}{(j+1)\sqrt{(2j+1)(2j+3)}},
\qquad
\left|\left\{\begin{matrix}j&j&0\\j+1&j+1&1\end{matrix}\right\}\right|
=\frac1{\sqrt{(2j+1)(2j+3)}}.
\]

These follow by substituting into the finite Racah factorial sum. The additional factor in (14) must be retained; the current channel is not the singlet density transfer.

All entries of $\mathcal E_2$ in this gauge are nonnegative, and they are bounded entrywise by $I-M_{aa}(0)/a^4$. The latter is the zero-rapidity density transfer. Positive inverse comparison and its exact first inverse entry therefore give

\[
\bigl((M_a^{(1)})^{-1}\bigr)_{11}
\leq(M_{aa}(0)^{-1})_{11}=\frac3{4c}.
\tag{15}
\]

The source is its first basis vector times $\sqrt2c/(3a^4)$. Hence

\[
\boxed{
C_2(x)=\frac{2c^2}{9a^8}(\mathcal E_2^{x-2})_{11}
\quad(x\geq2),
\qquad
0\leq\sum_{x\geq2}C_2(x)\leq\frac{c}{6a^4}.
}
\tag{16}
\]

For every $a>1$ the diagonal entry $(\mathcal E_2)_{11}=(1-a^{-2})^2$ is positive, so $C_2(x)>0$ at every $x\geq2$. There is no finite spatial propagation cone in the iteration number. At $a=1$ the channel vanishes on this sector, leaving only $C_2(2)=1/8$, exactly as translation by two sites requires.

The [Hardy gap](biased-charge-kernel.md) also gives the pointwise envelope

\[
C_2(x)\leq\frac{2c^2}{9a^8}
\left(1-\frac1{4a^2}\right)^{x-2}.
\]

Thus two iterations support the local rotation approximation after the entire spatial tail is included, with error $O(a^{-2})$.

## Growing-iteration control of the full spatial tail

The [composite-carrier proof](composite-carrier-gap.md) supplies the missing uniform estimate. It first establishes a complete auxiliary absorption bound with decay length $16a^2r$, and then applies it directly to the low-degree matrix-product source $Q_r$. The source-specific argument avoids the exponential dimension of the full auxiliary algebra.

For $2\leq r\leq a$ it proves

\[
\sum_{m\geq0}\|\mathcal E_r^mQ_r\|_2
\leq Ca^2r\log(2ar)\|Q_r\|_2.
\]

Combining this with (9) and (13) gives

\[
\boxed{
\sum_{x\geq2}|C_r(x)|
\leq C\frac{r^3\log(2ar)}{a^2},
\qquad 2\leq r\leq a.
}
\tag{17}
\]

The constant is absolute. This bound controls the actual source orbit; it does not assume a Hermitian one-step channel gap or a physical-time Markov dynamics. Its absolute spatial sum also controls every Fourier phase.

For the current norm, the signed Fourier sum admits a substantially stronger exact bound. The [unitary source-divergence proof](current-source-dirichlet.md) constructs a physical-trace-zero matrix $F_n$ such that

\[
Q_n=\operatorname{tr}_{1/2}(V_n^\dagger F_nV_n),
\qquad \|F_n\|_2^2=\frac{1-t_a^n}{8}.
\]

For any unit phase $\zeta$, subtracting $\zeta X$ inside the unitary dilation gives both the source and reversed detector the same Dirichlet bound

\[
|\langle Q_n,X\rangle|^2,
\ |\langle\Pi Q_n\Pi,X\rangle|^2
\leq\frac{1-t_a^n}{4}
\operatorname{Re}\langle X,(I-\zeta\mathcal E_n)X\rangle.
\]

Applying this to the resolvent solution proves, for every finite $a,n$,

\[
\boxed{
\sup_k\left|\sum_{x\geq2}e^{-ikx}C_n(x)\right|
\leq\frac{1-t_a^n}{4}
\leq\frac{n\chi_a}{a^4}
\leq\frac n{3a^2}.
}
\tag{17a}
\]

The fixed-parameter absorption proof still ensures convergence of the series and supplies locality estimates. Its growing-iteration mixing constant no longer enters the current norm. Equation (17a) does not assert the same improvement for the absolute spatial sum in (17).

## Current average in every momentum fiber

For the tracial translation fiber, write $\theta(k)$ for the unitary induced by $\theta$. Commutation with translations and exponential tails at every fixed auxiliary size justify this fiber action and the finite sums below. Define

\[
J_n(k)=\frac1n\sum_{r=0}^{n-1}\theta(k)^rj(k),
\qquad n\geq2.
\]

Let $\mathcal K_r(k)=\sum_xe^{-ikx}C_r(x)$. Up to a harmless complex conjugation from the fiber convention, the exact Cesàro norm is

\[
\|J_n(k)\|_k^2
=\frac1{n^2}\left[
\frac n8+2\sum_{r=1}^{n-1}(n-r)\operatorname{Re}\mathcal K_r(k)
\right].
\]

Equations (5)–(6) give its two local terms. Their absolute sums are bounded uniformly because $|\alpha_a|\leq1/3$ and $\beta_a\leq4/(3a^2)$. For the remaining terms use the full signed Fourier bound (17a). Since $\sum_{r<n}(n-r)r=n(n^2-1)/6$, one obtains

\[
\boxed{
\sup_k\|J_n(k)\|_k^2
\leq E_{a,n}:=C\left[
\frac1n+\frac n{a^2}
\right],
\qquad n\geq2.
}
\tag{18}
\]

No positivity of the transformed-current spatial kernel is required.

The static boundary-spin Fourier norm has its maximum at zero momentum,

\[
\|B_a^z(k)\|_k^2
=\frac c3\frac{1-r_a^2}{1-2r_a\cos k+r_a^2}
\leq\frac23a^4,
\qquad r_a=1-a^{-2}\geq0.
\]

Consequently the primitive in (2) satisfies, in every fiber,

\[
\boxed{
j(k)-J_n(k)=\delta b_n(k),
\qquad
\sup_k\|b_n(k)\|_k^2\leq\frac{n^2a^4}{6}.
}
\tag{19}
\]

All equalities are at finite $(a,n)$ before any observation-time choice of the cutoffs. Their domains follow from the fixed-parameter boundary-density graph bounds and commutation of $\theta$ with the physical generator.

## A bounded spin-density gauge and its locality

Restore the spatial label in the aligned primitive,

\[
b_{n,x}=\frac1n\sum_{r=0}^{n-2}(n-1-r)\theta^r(B_{a,x+1}^z).
\]

The exact exchange identity $B_{x+1}-B_x=\theta(S_x)-S_x$ telescopes the density gauge as well:

\[
\boxed{
S_{g,x}:=S_x^z+b_{n,x}-b_{n,x-1}
=\frac1n\sum_{r=0}^{n-1}\theta^r(S_x^z).
}
\tag{19a}
\]

Its continuity current is $J_{n,x}$, and

\[
\boxed{
\|S_{g,x}\|_{\rm op}\leq\frac12,\qquad
\sup_k\|S_g(k)\|_k\leq\frac12,\qquad
S_g(0)=S^z(0).
}
\tag{19b}
\]

The last equality is in the zero-momentum susceptibility quotient. Thus the density retains susceptibility $1/4$ and does not acquire a large density norm when its current is reduced. The physical primitive itself obeys $\|b_{n,x}\|_{\rm op}\leq na/2$.

There are also explicit spatial tails. The buffered generator-absorption estimate in [the composite-carrier note](composite-carrier-gap.md) gives, for every $r<n$, a physical approximation to $\theta^rB_a^z$ on the first $R$ sites with $L^2$ error at most
$Cna^3\exp[-R/(16a^2n)]$. Conditional expectation is the best physical $L^2$ approximation on that interval. Consequently

\[
\|b_n-\mathbb E_{[1,R]}b_n\|_{2,\tau}
\leq Cn^2a^3e^{-R/(16a^2n)}.
\tag{19c}
\]

Decompose the primitive into exact right-end range increments. Every increment of range $r$ is centered and has susceptibility norm at most $\sqrt{2r-1}$ times its physical $L^2$ norm, uniformly in Fourier phase. Commutation with the finite-range Hamiltonian costs at most a further factor $Cr$. Summing these bounds with half the exponential retained gives the conservative estimates

\[
\boxed{
\begin{aligned}
\sup_k\|b_n-\mathbb E_{[1,R]}b_n\|_k
&\leq Cn^4a^7e^{-R/(32a^2n)},\\
\sup_k\|\delta(b_n-\mathbb E_{[1,R]}b_n)\|_k
&\leq Cn^5a^9e^{-R/(32a^2n)}.
\end{aligned}
}
\tag{19d}
\]

These estimates concern the actual generator difference, not a discarded commutator of a truncated conserved density. The spin-density gauge has the same decay length, with only a one-site shift. They permit using the explicit small current in a spatially cut product trial.

## Physical current resolvent and second moment

At zero momentum use the exact spectral contraction
$S_z=z(z^2+\mathcal L^2)^{-1/2}$, with $\delta=i\mathcal L$. Equations (18)–(19) give

\[
\boxed{
z\widetilde G(z)
\leq\left[\sqrt{E_{a,n}}+\frac{zna^2}{\sqrt6}\right]^2.
}
\tag{20}
\]

For physical time, let $U_t=e^{t\delta}$. Integrating (19),

\[
\int_0^tU_sj\,ds
=U_tb_n-b_n+\int_0^tU_sJ_n\,ds.
\]

The exact identity $M_2(t)=4\|\int_0^tU_sj\,ds\|_0^2$ therefore yields

\[
\boxed{
M_2(t)
\leq4\left[t\sqrt{E_{a,n}}+\frac{2na^2}{\sqrt6}\right]^2.
}
\tag{21}
\]

This is a direct pointwise-in-time bound. It uses neither a Tauberian inference nor nonnegativity of the spatial spin correlation.

For each integer $n\geq2$, choose the allowed auxiliary size

\[
\boxed{a_n=n.}
\tag{22}
\]

Then $E_{a_n,n}\leq C/n$ and $n^2a_n^4=n^6$. For all sufficiently large $t$, take

\[
n(t)=\lfloor t^{2/7}\rfloor.
\]

The two contributions in (21) are then of the same order. For (20) use the same choice with $t=z^{-1}$. This proves

\[
\boxed{
\begin{aligned}
z\widetilde G(z)&\leq Cz^{2/7},
&&z\downarrow0,\\
M_2(t)&\leq Ct^{12/7},
&&t\to\infty.
\end{aligned}
}
\tag{23}
\]

Equivalently, $\widetilde G(z)=O(z^{-5/7})$. The positive current spectral measure also obeys $\mu([-z,z])=O(z^{2/7})$. These exponents describe proved upper bounds, not claimed asymptotic behavior.

## Uniform momentum bound and frozen profile

For the physical Pauli density, $F(k,t)=4\sum_xC(x,t)e^{-ikx}$. Continuity and unitarity give

\[
2[1-F(k,t)]
=4\Lambda(k)\left\|\int_0^tU_sj(k)\,ds\right\|_k^2,
\qquad \Lambda(k)=4\sin^2(k/2).
\]

Using (18)–(19) and the cutoffs (22) proves the uniform estimate

\[
\boxed{
0\leq1-F(k,t)
\leq\min\left\{2,
C\Lambda(k)t^{12/7}\right\}.
}
\tag{24}
\]

In particular, if $\ell(t)/t^{6/7}\to\infty$, then $F(p/\ell(t),t)\to1$ for every fixed $p$, uniformly on compact momentum intervals. Fourier dominated convergence, using $|F|\leq1$, gives

\[
\boxed{
4\sum_xC(x,t)\,
\varphi\!\left(\frac{x}{\ell(t)}\right)
\longrightarrow\varphi(0)
\qquad(\varphi\in\mathcal S(\mathbb R)).
}
\tag{25}
\]

Thus the power improvement reaches the same weak spatial-test topology as the original question. It is not deduced from a moment bound on a signed spatial measure.

## Scope and continuation

The finite-interval channel (4) and the composite channel (7) are exact spatial contractions of a unitary equilibrium transformation. They do not replace Hamiltonian evolution by a Markov process. The only use of physical time is the exact commutation with $\theta$, the generator-range identity (2), and the integrated-current estimate.

The infinite two-probe tail demonstrates why local geometric returns alone were insufficient. Its complete signed Fourier sum is now controlled directly by a unitary source-divergence identity. Auxiliary absorption supplies convergence and locality, while the Dirichlet estimate avoids its relaxation-length cost. This improves the earlier absorption-based $2/11$ current exponent to $2/7$ and removes its logarithmic loss; both improve on the [earlier logarithmic upper bound](quantitative-current-bound.md).

The new upper bound remains compatible with the proposed $t^{2/3}$ profile and with many other subballistic scales. The [logarithmic current lower bound](charge-locality-rate.md) still leaves a substantial gap. No stationary KPZ exponent, profile, or physical-time convergence of the boundary orientations follows from (23)–(25).
