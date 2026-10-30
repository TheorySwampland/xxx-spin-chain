# A polynomially small full scalar current

Date: 2026-10-29. Status: analytic finite-channel bound, not independently reviewed. No numerical computation was performed.

The bounds below remain valid. The subsequent [exact detector cancellation and source-specific absorption](scalar-tail-cancellation.md) strengthen the optimized full-current estimate to \(O(a^{-1/2}[\log a]^{1/4})\), with the same gauge construction and polynomial locality.

Coherent averages of the commuting boundary transformation give a full microscopic scalar current with vanishing norm. For the target charge $Q_a=aX_{a-1/2}(a)$, let $\Theta=\theta_{a,0}$ and average its canonical current over $N$ iterates. There is an absolute constant $C$ such that

\[
\boxed{
\sup_k\left\|\frac1N\sum_{m=0}^{N-1}\Theta(k)^m\kappa_a^{\rm can}(k)\right\|_k^2
\leq C\left[\frac1N+\frac{N^3\log(2aN)}a\right],
\qquad 2\leq N\leq\sqrt a.
}
\tag{1}
\]

The average is an exact density gauge of the same extensive charge. Choosing $N$ of order $(a/\log(2a))^{1/4}$ gives

\[
\boxed{\sup_k\|\kappa_{a,N}^{\rm can}(k)\|_k^2
\leq C\left[\frac{\log(2a)}a\right]^{1/4}.}
\tag{2}
\]

Reflecting the averaged density and projecting onto its odd part yields the required odd charge with no larger supremum current norm. Since its charge susceptibility is bounded below, this gives $D_a/C_{a,-}\leq C_\gamma a^{-\gamma}$ for every fixed $0<\gamma<1/4$. The gauge and current have polynomially controlled HS locality. No conserved-current projection or physical-time averaging is used.

The new ingredient is control of the entire translated scalar-current return. Its source and detector belong to a composite auxiliary channel containing the target row and all outer probe rows. A coarse $O(a^{-1})$ detector bound already suffices for the positive power in (2).

## Target and canonical current

Set $s=a-1/2$, $c_a=s(s+1)=a^2-1/4$, and fix the target rapidity at $\lambda=a$. The canonical density and its full continuity current are

\[
q_{a,x}=\frac1{2a}\boldsymbol\sigma_x\cdot B_{a,a;x+1},
\qquad
\kappa_{a,x}^{\rm can}=\ell_{a,x}+\frac1{2a}q_{a,x+1},
\]

\[
\boxed{\ell_{a,x}=\frac1a\boldsymbol j_x\cdot B_{a,a;x+2}.}
\tag{3}
\]

The exact boundary expression is derived in [the one-step overlap note](two-carrier-current-overlap.md). Its anchored norms are

\[
C_a=\|q_a(k)\|_k^2=\frac{c_a}{4a^2},
\qquad
\|\ell_a(k)\|_k^2=\frac12C_a,
\tag{4}
\]

independent of momentum. Here $\boldsymbol j_x=\boldsymbol S_x\times\boldsymbol S_{x+1}$ is the physical vector spin current, whereas $\kappa_a$ is a scalar charge current.

The [two-carrier gauge identity](two-carrier-current-gauge.md) proves that every finite average of $\Theta^m\kappa_a$ is the full current of a density gauge of $Q_a$. The transformation is unitary in every translation fiber. Thus the averaged $q$ term in (3) has squared norm at most $C_a/(4a^2)$, uniformly in $k$; no finite-momentum invariance of the density vector is needed.

It remains to estimate the orbit of $\ell_a$. Define

\[
C_m(x)=\tau(\ell_{a,x}\Theta^m\ell_{a,0}),
\qquad
K_m(k)=\sum_xe^{-ikx}C_m(x).
\tag{5}
\]

Right-half-chain support and the anchored first Pauli factor give $C_m(x)=0$ for $x<0$.

## Uniform control of the two local contacts

The detailed local contraction is also recorded in [the scalar collision calculation](scalar-collision-contraction.md). The short argument below fixes the estimates needed for the complete spatial sum.

Retain the two physical sites $0,1$ and the target boundary algebra at site two. The exact conditional channel from the two-carrier gauge note is

\[
\Psi(Z)=\operatorname{tr}_b
\left[R W_b^\dagger(Z\otimes I_b)W_bR^\dagger\right],
\]

where the independent probe has size $b=a$ and rapidity zero, the target has rapidity $a$, and $R=R_{aa}(a)$. It is unital, trace preserving, and completely positive. Conditional expectation of $\Theta^m$ onto this retained algebra is $\Psi^m$.

Write $L=a^{-1}\boldsymbol j_0\cdot S_a$ in the finite retained algebra. The local rotation estimate and exact fused-$R$ trace in the one-step note give

\[
\boxed{\Psi(L)=\gamma_aL+E_a,
\qquad \|E_a\|_{\rm op}\leq C/a,}
\]

\[
\gamma_a=1-\frac{2\kappa_{aa}(a)}{c_a}.
\tag{6}
\]

The coefficient in (6) is exact for the leading local rotation: after tracing the probe, rotational covariance leaves the unique auxiliary rank-one vector, proportional to $S_a$. The discarded term is uniformly $O(a^{-1})$ in operator norm, not merely after taking its scalar overlap.

There is a uniform spectral bound

\[
\boxed{|\gamma_a|\leq\frac35.}
\tag{7}
\]

Indeed $\kappa_{aa}(a)/c_a$ is a positive weighted average of $r^2/(a^2+r^2)$ over $1\leq r\leq2a-1$. It is at most $4/5$. Its weighted mean of $r^2$ is $(4a^2-1)/3$, and $r^2/(a^2+r^2)\geq r^2/(5a^2)$; hence the average is at least $1/5$.

Unital complete positivity makes $\Psi$ an operator-norm contraction. Iterating (6) and summing the geometric error yields

\[
\boxed{\|\Psi^m(L)-\gamma_a^mL\|_{\rm op}\leq C/a
\quad(m\geq0).}
\tag{8}
\]

Consequently

\[
C_m(0)=\frac{C_a}{2}\gamma_a^m+O(a^{-1}),
\tag{9}
\]

uniformly in $m$.

The nearest contact is controlled in the same way by retaining three physical sites and the target boundary at site three. The actual $\ell_{a,0}$ differs from the bare $a^{-1}\boldsymbol j_0\cdot S_a$ by $O(a^{-1})$ in operator norm, because one target scattering changes a boundary-spin component by at most one. A third outer physical gate changes the normalized probe spin by $O(a^{-1})$, so the one-step approximate eigenvector relation (6) still holds in this larger retained algebra. Its iterates again obey (8). The detector $\ell_{a,1}=a^{-1}\boldsymbol j_1\cdot S_a$ is orthogonal in trace to the bare $j_0$ expression. Therefore

\[
\boxed{|C_m(1)|\leq C/a\quad(m\geq0).}
\tag{10}
\]

The rest of the spatial sum cannot be removed by these local estimates. It is treated next.

## Exact scalar source, propagation, and detector

For $m$ outer iterations, introduce one target auxiliary spin and $m$ independent zero-rapidity probe spins, all of size $a-1/2$. Use the sequential product cut ordered as target first, then probes. Let $R_m$ be the unitary fused intertwiner moving the target row through all probe rows.

Let $Q_m^\alpha$ be the two-physical-site vector-current source of the $m$ probes alone, as defined in [the iterated-current note](iterated-current-gauge.md). It has the exact bound

\[
\|Q_m^z\|_2^2\leq\frac{m(m-1)}{9a^4},
\qquad Q_1=0.
\tag{11}
\]

Tracing the two initial physical sites of $\Theta^m\ell_{a,0}$ gives the scalar auxiliary source

\[
\boxed{
S_m=\frac1aR_m\left(\sum_\alpha Q_m^\alpha S_a^\alpha\right)R_m^\dagger.
}
\tag{12}
\]

It is centered. The target and probe factors have product trace, so rotational covariance and $\operatorname{tr}_a(S_a^\alpha S_a^\beta)=c_a\delta_{\alpha\beta}/3$ give

\[
\boxed{
\|S_m\|_2^2=\frac{c_a}{a^2}\|Q_m^z\|_2^2
\leq\frac{m^2}{9a^4}.
}
\tag{13}
\]

At one intermediate physical site, the full composite gate contains the target and all probes,

\[
V_m=U_{b_m}\cdots U_{b_1}U_a,
\qquad
\mathcal E_m(X)=\operatorname{tr}_{1/2}[V_m^\dagger(I\otimes X)V_m].
\tag{14}
\]

The target rapidity is $a$ and the other rapidities are zero. The two-site composite train is $W_m=V_{m,0}V_{m,1}$. Define the centered detector

\[
\boxed{
D_m=\frac1a\operatorname{tr}_{0,1}
\left[W_m(\boldsymbol j_0\cdot S_a)W_m^\dagger\right].
}
\tag{15}
\]

The exact offsite current correlation is

\[
\boxed{
C_m(x)=\langle D_m,\mathcal E_m^{x-2}S_m\rangle_{\rm aux},
\qquad x\geq2.
}
\tag{16}
\]

To verify the ordering, first trace physical sites $0,1$ at a cut just after them, obtaining (12). Moving this cut to site $x$ traces each intervening physical site and applies (14). At the final bond the original target current is $a^{-1}j_x\cdot S_a$, with target boundary at $x+2$. Cyclically moving the two final composite gates through the trace gives (15). All these operations are finite matrix contractions before the physical tail embedding. No current projection is introduced.

## A coarse but sufficient detector bound

The detector obeys

\[
\boxed{
\|D_m\|_2\leq\|D_m\|_{\rm op}
\leq C\left[\frac1a+\frac{(m+1)^2}{a^2}\right],
\qquad m+1\leq a.
}
\tag{17}
\]

Here is a bound that does not diagonalize the composite channel. Reorder $W_m$ into auxiliary rows. All probe rows commute with $S_a$. Only the target row's two physical gates can change it, and total physical–auxiliary spin conservation gives

\[
\|W_mS_a^\alpha W_m^\dagger-S_a^\alpha\|_{\rm op}\leq2.
\tag{18}
\]

Using (18) in (15) costs $O(a^{-1})$. The remaining term contains $S_a/a$ times the physical trace of a transformed vector current. That trace has the bound

\[
\left\|\operatorname{tr}_{0,1}(W_m\boldsymbol j_0W_m^\dagger)\right\|_{\rm op}
\leq C\frac{(m+1)^2}{a^2}.
\tag{19}
\]

For completeness, (19) follows from the finite Sutherland marker with possibly different base rapidities. Shift all $m+1$ row rapidities together and write their exact one-site affine spin action as

\[
U_i^\dagger\boldsymbol\sigma U_i=A_i\boldsymbol\sigma+v_i.
\]

At base rapidities $0$ or $\pm a$, the operator norms, including the three-dimensional vector index, satisfy

\[
\|A_i\|\leq1+C/a,
\qquad \|\partial A_i\|\leq C/a,
\qquad \|v_i\|\leq C/a,
\qquad \|\partial v_i\|\leq C/a^2.
\tag{20}
\]

The last bound includes the nonzero target-row derivative. The vector-current trace is, up to its fixed orientation sign, $-1/4$ times the common-rapidity derivative of the affine source

\[
\sum_{j=1}^{m+1}A_1\cdots A_{j-1}v_j.
\]

The Sutherland identity is linear in the derivative of each row, so the same finite identity applies to these mixed base rapidities. The reverse train in (19) merely reverses the row order and changes all rapidity signs; the bounds (20) are unchanged.

There are at most $(m+1)^2$ derivative terms. Each contains either $A_i'v_j$ or $v_j'$, of norm $O(a^{-2})$, and the remaining matrix product has norm at most $e^{C(m+1)/a}$. This is bounded for $m+1\leq a$ and proves (19), hence (17).

## Mixed-row composite inverse

The [composite-carrier absorption proof](composite-carrier-gap.md) applies to (14) with only a constant change. The target row at rapidity $a$ has one-carrier absolute HS transfer gap at least $1/(16a^2)$, while every zero-rapidity row has gap at least $1/(4a^2)$. All row transformations are unitary and have the same completely bounded auxiliary-absorption argument. The telescoping proof therefore gives a centered contraction envelope

\[
\|\mathcal E_m^r-P\|_{2\to2}
\leq\min\{1,K_{a,m}e^{-r/[64a^2(m+1)]}\},
\]

where $\log K_{a,m}\leq C(m+1)\log(2a(m+1))$ and $P$ is normalized auxiliary trace. Summing the envelope yields

\[
\boxed{
\sum_{r\geq0}\|\mathcal E_m^r-P\|_{2\to2}
\leq Ca^2(m+1)^2\log(2a(m+1)).
}
\tag{21}
\]

This uses the complete centered auxiliary algebra, so no separate irreducibility assumption about the scalar source sector is required.

Combining (13), (16), (17), and (21) gives

\[
\sum_{x\geq2}|C_m(x)|
\leq C\left[\frac{m^3}{a}+\frac{m^5}{a^2}\right]\log(2am).
\]

In particular,

\[
\boxed{
\sum_{x\geq2}|C_m(x)|
\leq C\frac{m^3\log(2am)}a,
\qquad 2\leq m\leq\sqrt a.
}
\tag{22}
\]

The one-step tail is zero by (11). The absolute sum in (22) is uniform in any inserted spatial Fourier phase.

## Average and reflection projection

The exact Cesàro norm of $L_N(k)=N^{-1}\sum_{m<N}\Theta(k)^m\ell_a(k)$ is

\[
\|L_N(k)\|_k^2
=\frac1{N^2}
\left[\frac{NC_a}{2}
+2\sum_{m=1}^{N-1}(N-m)\operatorname{Re}K_m(k)\right].
\]

Use the geometric bound (7) for the leading same-site term, the uniform $O(a^{-1})$ contact errors (9)–(10), and (22). Since $\sum_{m<N}(N-m)m^3\leq CN^5$,

\[
\sup_k\|L_N(k)\|_k^2
\leq C\left[\frac1N+\frac1a+
\frac{N^3\log(2aN)}a\right].
\tag{23}
\]

The averaged density term in (3) has norm at most $\sqrt{C_a}/(2a)$. Adding it by the triangle inequality proves (1), with an enlarged absolute constant.

Choose an allowed integer $N$ comparable to $(a/\log(2a))^{1/4}$ for sufficiently large $a$. It satisfies $2\leq N\leq\sqrt a$, and (1) proves (2). In particular, for each $\gamma<1/4$, the bound is at most $C_\gamma a^{-\gamma}$.

Now take the odd-reflection part of the averaged scalar density. Reflection reverses current orientation, so the corresponding full current is the even-reflection projection of the averaged current, up to the harmless bond-origin shift. Reflection is an isometry and exchanges momentum $k$ with $-k$. Therefore this projection cannot increase the supremum over momentum in (2). Its extensive charge is exactly

\[
Q_{a,-}=\frac12[Q_{a,a}-Q_{a,-a}],
\]

whose susceptibility obeys $C_{a,-}\geq9/128$ on the selected ray by the previous static kernel bounds. Thus the small full-current-to-charge ratio follows without evaluating the three-carrier odd cross Gram separately.

## Locality and scope

Every finite average is an explicit density gauge by the fused-phase primitive. The [two-carrier gauge construction](two-carrier-current-gauge.md) bounds its composed primitive and current tails by a polynomial prefactor in $(a,N)$ times an exponential with length of order $a^2(N+1)$, allowing harmless logarithmic factors in a chosen support cutoff. With $N$ polynomial in $a$, the required finite number of range moments is polynomial as well.

The result therefore supplies both a vanishing full scalar-current norm and polynomial spatial locality, including the odd-reflection charge. The exponent $1/4$ with a logarithmic loss is a bound from a deliberately coarse detector estimate; no optimality or $a^{-2}$ rate is claimed.

This construction is an exact equilibrium automorphism average. It does not approximate Hamiltonian time evolution by a Markov process. Its use in a transport bootstrap still requires the independent product-trial and contact estimates stated elsewhere; it does not by itself determine the stationary KPZ exponent or profile.
