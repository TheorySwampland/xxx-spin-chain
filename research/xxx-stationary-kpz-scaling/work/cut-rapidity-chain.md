# Exact rapidity dynamics on the cut-spin chain

Date: 2026-10-29. Status: finite-spin operator identity derived from RLL, not independently reviewed. No numerical computation was performed.

Fix an auxiliary spin $s\geq1/2$, set $a=s+1/2$, and let $\theta=\theta_{s,0}$. At one fixed physical cut, write $B_0=B_{s,0}$ and $B_j=\theta^j(B_0)$ for $j\in\mathbb Z$. These factors form an independent tracial spin-$s$ chain. The charge $Q_a=aX_s(0)$ acts on that chain by the nearest-neighbor Babujian–Takhtajan Hamiltonian

\[
\boxed{
Q_a\big|_{\rm cut}\ \equiv\
a\sum_{j\in\mathbb Z} h_{j,j+1},
\qquad
h_{j,j+1}=2\sum_{J=0}^{2s}H_J P_J(B_j,B_{j+1}),
}
\tag{1}
\]

where $H_0=0$, $H_J=\sum_{r=1}^Jr^{-1}$, and $P_J$ is the coupled-spin-$J$ projector. Equality in (1) first means equality of derivations on every finite cut observable, rather than equality of bounded extensive operators. The separate [inverse-exchange reconstruction](finite-window-primitivity.md) proves that these cut factors generate the full physical tracial algebra. The analytic-core argument below therefore promotes (1) to an exact recoding of the whole $Q_a$ flow.

The normalization and sign follow from the rational intertwiner and agree with $Q_1=2H$ at $s=1/2$. The finite-cut identity uses no tail-purity assumption; completeness enters only through the independent constructive reconstruction theorem.

## Independent cut factors

Let $\mathcal N$ be the physical right-half-chain algebra at the chosen cut. The [boundary transformation](boundary-spin-transform.md#exact-half-chain-tensor-decomposition) gives

\[
\mathcal N=\mathcal C_0\ \overline\otimes\ \theta(\mathcal N),
\qquad
\mathcal C_0=\operatorname{alg}(B_0)\cong M_{2s+1},
\tag{2}
\]

with product trace. Iteration yields, for every finite $N$,

\[
\mathcal N=
\left(\overline\bigotimes_{j=0}^{N-1}\mathcal C_j\right)
\overline\otimes\theta^N(\mathcal N),
\qquad \mathcal C_j=\theta^j(\mathcal C_0).
\tag{3}
\]

The full-chain map $\theta$ is an automorphism. Applying its negative powers to (3) proves the same independence for every finite interval of integer cut indices. Consequently

\[
[B_j^\alpha,B_k^\beta]
=i\delta_{jk}\epsilon_{\alpha\beta\gamma}B_j^\gamma,
\qquad B_j^2=s(s+1)I,
\]

and the trace of products over distinct $j$ factors. The von Neumann algebra

\[
\mathcal K=\operatorname{vN}(\mathcal C_j:j\in\mathbb Z)
\]

is thus a faithful tracial realization of the infinite spin-$s$ chain, with $\theta$ acting as its one-site shift. Equation (3) leaves $\theta^N(\mathcal N)$ intact; none of the following steps takes its intersection to be trivial.

## The regular fused vertex

For equal auxiliary spins, the exact RLL intertwiner is

\[
R_{ss}(\zeta)=\sum_{J=0}^{2s}
\left[\prod_{u=J+1}^{2s}\frac{\zeta+iu}{\zeta-iu}\right]P_J.
\tag{4}
\]

At zero rapidity difference its eigenvalue is $(-1)^{2s-J}$, hence $R_{ss}(0)=\mathsf P$, the swap of the two spin-$s$ factors. Define the regular checked vertex

\[
\check R_{ss}(\zeta)=\mathsf P R_{ss}(\zeta),
\qquad \check R_{ss}(0)=I.
\]

Differentiating the scalar eigenvalues fixes the sign:

\[
\frac{r_J'(0)}{r_J(0)}
=-2i\sum_{u=J+1}^{2s}\frac1u
=i(2H_J-2H_{2s}).
\]

Thus, with $h=2\sum_JH_JP_J$,

\[
\boxed{
\check R_{ss}(\zeta)
=I+i\zeta(h-2H_{2s}I)+O_s(\zeta^2).
}
\tag{5}
\]

The remainder is in operator norm. The scalar $2H_{2s}$ has no effect on the resulting commutator. In particular the positive quantity $2(H_{2s}-H_J)$ is $i\,r_J(0)^*r_J'(0)$; confusing this logarithmic-derivative convention with the Hamiltonian in (5) would reverse the sign.

The operator $\sum_JH_JP_J$ is precisely the polynomial convention in [Kitanine, equations (1.8)–(1.9)](https://arxiv.org/html/math-ph/0104016v3), following the Babujian–Takhtajan construction. Our $X_s$ cut interaction is twice that convention, and $Q_a$ supplies the additional factor $a$.

## Exact two-carrier refactorization

Keep the auxiliary spin fixed but allow two rapidities $\lambda,\mu$. Use the notation $B_\lambda=B_{s,\lambda}$ and $\theta_\lambda=\theta_{s,\lambda}$. The ordered pair

\[
C_0=B_\lambda,\qquad C_1=\theta_\lambda(B_\mu)
\tag{6}
\]

consists of two commuting spin-$s$ algebras in product trace. Evaluate the polynomial spectral projections in (4) on this pair, and put

\[
V_{\lambda,\mu}
=\check R_{ss}(\lambda-\mu;C_0,C_1).
\]

The finite-train RLL identity implies

\[
\boxed{
B_\mu=V_{\lambda,\mu}C_0V_{\lambda,\mu}^\dagger,
\qquad
\theta_\mu(B_\lambda)
=V_{\lambda,\mu}C_1V_{\lambda,\mu}^\dagger.
}
\tag{7}
\]

One way to track the orientation is to write the finite common train as $W_b(\mu)W_a(\lambda)$. Its embedded auxiliary generators are $C_0,C_1$. The identity

\[
R_{ab}(\lambda-\mu)W_a(\lambda)W_b(\mu)
=W_b(\mu)W_a(\lambda)R_{ab}(\lambda-\mu)
\]

expresses the reversed source pair as conjugation of $(C_1,C_0)$ by the embedded $R_{ab}$. The swap in $\check R=\mathsf P R$ returns (7). The remaining exterior auxiliary conjugation disappears in the established common-cutoff absorption limit. This is a finite-source identity before passing to the tracial limit; no completeness of the cut factors is required.

Since $V_{\lambda,\mu}$ commutes with $C_0+C_1$, equation (7) also gives the exact vector conservation identity

\[
\boxed{
B_\lambda+\theta_\lambda(B_\mu)
=B_\mu+\theta_\mu(B_\lambda).
}
\tag{8}
\]

## A local formula for the carrier derivative

Set $\mu=0$ and differentiate at $\lambda=0$. This derivative can be justified directly from (7). The carrier family and transformation family are tracial $L^2$ continuous at fixed finite spin. The projectors of the pair in (6) are fixed finite-degree polynomials in its Casimir; they therefore converge in $L^2$, with uniform operator bounds. The expansion (5) is uniform because the pair always has the same finite spectrum $J=0,\ldots,2s$.

The first identity in (7) then reads

\[
B_0=B_\lambda+i\lambda[h_{0,1},B_0]+o_{L^2}(\lambda),
\]

where $B_1=\theta(B_0)$. Hence

\[
\boxed{
D:=\left.\partial_\lambda B_\lambda\right|_0
=-i[h_{0,1},B_0].
}
\tag{9}
\]

This proves that the derivative is a bounded observable of two adjacent cut factors. It does not differentiate an asymptotic tail estimate or discard a residual tail term.

Differentiating (8), again with $\mu=0$, gives

\[
D+\left.(\partial_\lambda\theta_\lambda)\right|_0(B_0)
=\theta(D).
\tag{10}
\]

Introduce the centered rapidity tangent

\[
\mathcal A
=\left.(\partial_\lambda\theta_\lambda)\right|_0\theta^{-1}.
\tag{11}
\]

On its charge domain this is $\mathcal A=-i\operatorname{ad}_{X_s(0)}$, by the exact transfer-charge derivative in the boundary-transformation note. Equations (7)–(10) explicitly extend the tangent to the finite cut algebra.

All transformation parameters commute. Applying powers of $\theta$ to (10), with $D_j=\theta^jD$, yields

\[
\mathcal A B_j=D_j-D_{j-1},
\qquad
D_j=-i[h_{j,j+1},B_j].
\tag{12}
\]

Total spin conservation on one bond implies

\[
[h_{j-1,j},B_{j-1}+B_j]=0,
\qquad
D_{j-1}=i[h_{j-1,j},B_j].
\]

Therefore

\[
\boxed{
\mathcal A B_j
=-i[h_{j-1,j}+h_{j,j+1},B_j].
}
\tag{13}
\]

The left bond in (13) comes from centering the transformation by $\theta^{-1}$. Keeping only the derivative (9) would omit this bond and would not give the charge flow.

## Finite-cut operator identity

The tangent obeys the Leibniz rule because it is the derivative of bounded trace-preserving automorphisms. Every finite-cut observable is a polynomial in the finite-dimensional spin generators. Thus for $A\in\operatorname{alg}(B_p,\ldots,B_q)$,

\[
\boxed{
-i[X_s(0),A]
=-i\sum_{j=p-1}^{q}[h_{j,j+1},A],
}
\tag{14}
\]

and

\[
\boxed{
-i[Q_a,A]
=-ia\sum_{j=p-1}^{q}[h_{j,j+1},A].
}
\tag{15}
\]

The left sides mean the closed tracial charge derivation, or equivalently the centered rapidity tangent established above. The right sides are finite sums of bounded operators. They are the requested finite-cut identities, including both boundary bonds.

For each fixed $s$, $\|h\|=2H_{2s}<\infty$. The right side is the usual bounded nearest-neighbor spin-chain interaction and defines its unique infinite-volume Babujian–Takhtajan dynamics on $\mathcal K$. In the convention of physical positive-time Heisenberg evolution $i[Q_a,\cdot]$, reverse the sign of the rapidity tangent in (15).

The [finite-window reconstruction theorem](finite-window-primitivity.md) proves $\mathcal K=\mathcal M$ by an explicit absorption argument on both physical half-chains. This is stronger than merely proving that the cut algebra has trivial relative commutant. To identify the full generators, take a cut-local observable supported on $L$ sites. Repeated commutators with the bounded nearest-neighbor interaction enlarge its support by at most two sites at each step, giving a bound $C_{a,L}^m m!$ for its $m$th generator iterate. Such vectors are analytic for a nonzero time interval. The dense cut-local algebra is consequently an essentially self-adjoint core for the tracial Babujian–Takhtajan Liouvillian. The actual self-adjoint charge Liouvillian agrees with it on this core by (15), and hence is its unique self-adjoint closure. Their unitary groups coincide on all of tracial $L^2$; bounded-observable multiplication and trace are preserved by the same identification.

Thus the full $Q_a$ flow is conjugate, through the tracial cut-spin recoding, to the nearest-neighbor spin-$s$ Babujian–Takhtajan flow with interaction $a h$. This does not assert locality of the physical Hamiltonian $H$ or physical translation in the new cut coordinate when $a>1$.

## Normalization check

For $s=1/2$, the two-spin total spin is $J=0,1$, so

\[
h=2P_{J=1}
=2\boldsymbol B_j\cdot\boldsymbol B_{j+1}+\frac32I.
\tag{16}
\]

At $a=1$ and zero rapidity, $B_j$ is the physical spin at the correspondingly shifted site. Thus (14) is precisely $-2i[H,A]$, agreeing with $X_{1/2}(0)=Q_1=2H$. This fixes the sign without an appeal to a ferromagnetic convention.

For $s=1$, writing $x=\boldsymbol B_j\cdot\boldsymbol B_{j+1}$ gives

\[
h=\frac12(x-x^2)+3I,
\qquad
a h=\frac34(x-x^2)+\frac92I.
\tag{17}
\]

These are the standard spin-one Babujian–Takhtajan interaction with the normalization determined by (4), up to the displayed additive scalar.

## Scope

The result identifies an exact tracial spin-chain recoding and an exact local action of one transfer-charge flow in that coordinate. The local identity uses finite source refactorization, finite-dimensional fused-spin projectors, and the cut-factor product trace; full generation uses the separate inverse-exchange absorption theorem. Neither step uses a maximal-spin truncation or a classical large-spin approximation.

It is the $Q_a$ flow that becomes local in cut index. The physical XXX Hamiltonian at $a>1$ has not been identified with this cut Hamiltonian. Passing to a large-spin classical chain, controlling physical position in the new coordinate, and taking the long-time hydrodynamic limit require additional estimates. Those distinctions remain necessary for the stationary KPZ question.
