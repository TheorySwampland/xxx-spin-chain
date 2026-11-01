# Prefix reconstruction through a total-spin channel return

Date: 2026-11-01. Status: exact finite-channel identity and conditional growing-spin reconstruction, not independently reviewed. No numerical computation was performed.

The physical-spin overlap of a prefix of cut carriers is exactly a total-spin return under the finite composite spatial channel. The entire variance-saturation error, including the contribution outside the physical one-spin sector, is one scalar matrix element. This removes the need to prove a separate momentum-uniform Euler estimate when transferring a quantitative finite-carrier spatial limit to a growing-spin packet reconstruction.

The identity itself does not bound the return uniformly as the carrier number grows. The matching criterion below isolates that estimate; the companion [spatial-channel comparison](spatial-channel-comparison.md) supplies it on an explicit growing-spin window.

## Finite rectangle

Fix $a=s+1/2\geq1$, let $\theta_a=\theta_{s,0}$, and use one spin component. Write

\[
\chi_a=\frac{a^2-1/4}{3},\qquad v_a=4\chi_a,
\qquad Q_{a,N}=\sum_{r=0}^{N-1}\theta_a^rB_{a,0}^z.
\tag{1}
\]

On $N$ independent auxiliary spin-$s$ factors, define

\[
K_N=\sum_{r=1}^NS_r^z,\qquad
V_N=U_N\cdots U_1,\qquad
U_r=\frac{1/2+\boldsymbol\sigma\cdot\boldsymbol S_r}{a},
\]

\[
\mathcal E_{a,N}(X)
=\operatorname{tr}_{1/2}[V_N^*(I\otimes X)V_N].
\tag{2}
\]

The channel convention and trace-preserving embedding are those of [the composite-carrier calculation](composite-carrier-gap.md): the auxiliary generator $S_r$ embeds as $\theta_a^{r-1}B_{a,0}$. In particular

\[
\|Q_{a,N}\|_2^2=\|K_N\|_2^2=N\chi_a.
\tag{3}
\]

Let $M_L=\sum_{x=0}^{L-1}S_x^z$ be the physical spin in the first $L$ sites after the cut. Let $W_{N,L}$ be the finite rectangular train of $N$ carriers through these $L$ physical spins, in the row/column convention of the channel note, and set

\[
Z_{N,L}=W_{N,L}^*(I\otimes K_N)W_{N,L}.
\]

Every elementary gate conserves its physical plus auxiliary spin. Consequently the rectangle conserves $K_N+M_L$, and trace invariance gives

\[
\langle Z_{N,L},K_N+M_L\rangle
=\langle K_N,K_N+M_L\rangle=N\chi_a.
\tag{4}
\]

Tracing the physical sites gives the exact channel power, hence

\[
\langle Z_{N,L},K_N\rangle
=\langle\mathcal E_{a,N}^{L}K_N,K_N\rangle.
\tag{5}
\]

All scalar products use normalized product trace. The matrix element in (5) is real because the channel preserves Hermitian matrices; normality or self-adjointness of the channel is not assumed.

Appending further physical columns to the rectangle does not change its correlation with $M_L$. Indeed the added columns conjugate only the remaining auxiliary factors and fresh physical sites. Partial trace over those factors is invariant under that unitary conjugation. Passing to the established physical embedding therefore gives the exact identity

\[
\boxed{
\tau(Q_{a,N}M_L)
=N\chi_a-\langle K_N,\mathcal E_{a,N}^{L}K_N\rangle.
}
\tag{6}
\]

This proof avoids choosing a direction for a separate source/detector transfer. It uses total-spin conservation before taking the stationary embedding limit.

## Complete reconstruction error

Since $\|M_L\|_2^2=L/4$, equation (6) yields

\[
\boxed{
\|Q_{a,N}-M_L\|_2^2
=\frac L4-N\chi_a
+2\langle K_N,\mathcal E_{a,N}^{L}K_N\rangle.
}
\tag{7}
\]

The left side includes every physical Pauli-weight sector. No projection onto individual physical spins is needed to apply (7). At $L=\operatorname{round}(v_aN)$,

\[
\boxed{
\frac{\|Q_{a,N}-M_L\|_2^2}{\chi_aN}
=\frac{2\langle K_N,\mathcal E_{a,N}^{L}K_N\rangle}{\chi_aN}
+O\!\left(\frac1{a^2N}\right).
}
\tag{8}
\]

The remainder is only endpoint rounding. Thus growing-spin block reconstruction is equivalent to vanishing of the normalized return in (8), along the same chosen parameter sequence. The nonnegative left side does not make the full channel self-adjoint or every channel matrix element nonnegative.

There is also an exact formula for the first-spin projection kernel. Define

\[
\beta_{a,N}(x)=4\tau(Q_{a,N}S_x^z),\qquad
R_{a,N}(L)=\langle K_N,\mathcal E_{a,N}^{L}K_N\rangle.
\]

Half-chain causality gives $\beta_{a,N}(x)=0$ for $x<0$, and differences of (6) give

\[
\boxed{
\beta_{a,N}(x)=4[R_{a,N}(x)-R_{a,N}(x+1)],\qquad x\geq0.
}
\tag{9}
\]

Equivalently it is the scalar matrix element of $4\mathcal E_{a,N}^x(I-\mathcal E_{a,N})K_N$. Complete absorption gives $R_{a,N}(L)\to0$ at fixed $a,N$, and hence $\sum_x\beta_{a,N}(x)=v_aN$. Neither the differences nor the associated physical spin correlations are assumed nonnegative.

At the fundamental value $a=1$, each elementary gate is a swap. The rectangle shifts auxiliary spins into the physical block, giving $R_{1,N}(L)=\frac14(N-L)_+$. Equation (7) then gives zero error at $L=N$, as required by the exact translation case. This is an algebraic normalization check, not a numerical calculation.

## Classical return and its known large-prefix limit

Let $\mathcal L_N$ be the spatial generator of $N$ sequential unit-radius carriers from [the sequential source calculation](sequential-carrier-source.md), in product-uniform stationary law. Put

\[
K_N^{\mathrm{cl}}=\sum_{r=1}^Nn_r^z,
\qquad
R_N^{\mathrm{cl}}(u)
=\langle K_N^{\mathrm{cl}},e^{u\mathcal L_N}K_N^{\mathrm{cl}}\rangle,
\qquad u\geq0.
\tag{10}
\]

Its variance is $N/3$. The summed classical input/output identity on an interval of length $u$ is

\[
W([0,u])-Y_N([0,u])
=2[K_N^{\mathrm{cl}}(u)-K_N^{\mathrm{cl}}(0)].
\tag{11}
\]

The final cut tuple is independent of the preceding output increments by the iterated Burke factorization. Pairing (11) with $2K_N^{\mathrm{cl}}(u)$ therefore gives

\[
\mathbb E[2K_N^{\mathrm{cl}}(u)W([0,u])]
=4\left[\frac N3-R_N^{\mathrm{cl}}(u)\right].
\]

Both the input interval and the carrier sum have their exact stationary variances. Consequently

\[
\boxed{
\|2K_N^{\mathrm{cl}}(u)-W([0,u])\|_2^2
=u-\frac{4N}{3}+8R_N^{\mathrm{cl}}(u).
}
\tag{12}
\]

At the Euler length $u=4N/3$, the established [classical packet reconstruction](continuum-spin-chain-packet.md) identifies the two normalized variables strongly. Thus

\[
\boxed{
e_N^{\mathrm{cl}}
:=\frac6N R_N^{\mathrm{cl}}(4N/3)
\longrightarrow0.
}
\tag{13}
\]

No rate in (13) is asserted. The exact formula explains which finite-dimensional diffusion matrix element that qualitative reconstruction controls.

## A sufficient finite-carrier matching estimate

Normalize the quantum total carrier by $\widehat K_{a,N}=K_N/a$, and set $\eta_a=\chi_a/a^2$. For $L_{a,N}=\operatorname{round}(4\chi_aN)$ define the discrepancy

\[
\boxed{
\Delta_{a,N}
=\frac1N\left|
\left\langle\widehat K_{a,N},
\mathcal E_{a,N}^{L_{a,N}}\widehat K_{a,N}\right\rangle
-R_N^{\mathrm{cl}}(4N/3)
\right|.
}
\tag{14}
\]

The spatial quantum-to-classical scaling in this expression is explicit:

\[
\frac{L_{a,N}}{a^2}
=\frac{4N}{3}-\frac{N}{3a^2}+O(a^{-2}).
\tag{15}
\]

Equation (8), $\eta_a\in[1/4,1/3]$, and channel/semigroup contractivity give

\[
\boxed{
\frac{\|Q_{a,N}-M_{L_{a,N}}\|_2^2}{\chi_aN}
\leq e_N^{\mathrm{cl}}+8\Delta_{a,N}
+C\left(a^{-2}+(a^2N)^{-1}\right).
}
\tag{16}
\]

The $O(a^{-2})$ term is the susceptibility normalization change from $\eta_a$ to $1/3$. Thus an estimate $\Delta_{a_N,N}\to0$, with $a_N,N\to\infty$, transfers the existing classical saturation to the quantum prefix on that same diagonal. This requires only one real scalar channel matrix element at an explicitly fixed spatial time; a norm estimate on the full exponentially large auxiliary algebra is stronger than necessary.

The composite-channel inverse bound alone does not provide (14): its available worst-case relaxation length is longer than the time $L_{a,N}\asymp a^2N$ at which (16) needs the return. Finite-carrier spatial convergence without a growing-$N$ error also does not establish a prescribed diagonal. Equation (14) is the additional estimate to be supplied by a quantitative spatial generator or transfer calculation.

## Signed prefix by reflection

Let $\mathsf R$ reflect the physical lattice about the cut between $-1$ and $0$, so $\mathsf R(S_x)=S_{-1-x}$. The [full-chain inverse identity](boundary-spin-transform.md#full-chain-inverse) gives $\mathsf R\theta_a\mathsf R=\theta_a^{-1}$ at zero rapidity. Reflect the exchange relation $\theta_aS_x-S_x=B_{a,x+1}-B_{a,x}$, and compare it with the inverse exchange relation. Their difference shows that

\[
\mathsf R B_{a,x}-\theta_a^{-1}B_{a,-x}
\]

has zero spatial increment. It is a centered physical $L^2$ vector, so translation ergodicity makes it zero. Consequently

\[
\boxed{\mathsf R B_{a,x}=\theta_a^{-1}B_{a,-x}.}
\tag{17}
\]

Define the signed negative prefix by $Q_{a,-N}=-\sum_{r=-N}^{-1}\theta_a^rB_{a,0}^z$. Equation (17) gives

\[
\boxed{
Q_{a,-N}=-\mathsf R Q_{a,N},\qquad
\left\|Q_{a,-N}+\sum_{x=-L}^{-1}S_x^z\right\|_2
=\|Q_{a,N}-M_L\|_2.
}
\tag{18}
\]

Thus negative-prefix reconstruction has exactly the same error as positive-prefix reconstruction. No Euler-rate estimate is needed to move a positive block into the negative half-chain.

## Passage from prefix to smooth packet

Suppose the right side of (16) tends to zero for $N$ and for each prefix length $\lfloor cN\rfloor$ used in a fixed finite set of constants $c>0$, with the same auxiliary size $a=a_N$. For any real $u<w$, the signed prefixes satisfy the exact cut-block identity

\[
\sum_{r=\lfloor uN\rfloor}^{\lfloor wN\rfloor-1}
\theta_a^rB_{a,0}^z
=Q_{a,\lfloor wN\rfloor}-Q_{a,\lfloor uN\rfloor}.
\tag{19}
\]

The triangle inequality, normalized by $\sqrt{\chi_aN}$, now reconstructs that cut block by the physical interval between the rounded positions $v_a\lfloor uN\rfloor$ and $v_a\lfloor wN\rfloor$. Replacing those by $v_auN,v_awN$ costs at most $O(N^{-1/2})$ in normalized $L^2$: a cut-index rounding changes a physical interval by $O(v_a)$ sites, whose variance is $O(\chi_a)$.

Equation (18) supplies the same bound for any negative endpoints in this identity. Finite linear combinations therefore prove reconstruction for arbitrary compact step profiles. Both normalized packet families have exact product-trace norms tending to the same $L^2$ profile norm, uniformly in auxiliary size. Step approximation and tail truncation prove, for every Schwartz profile,

\[
\boxed{
\left\|
\frac1{\sqrt{\chi_aN}}\sum_jf(j/N)\theta_a^jB_{a,0}^z
-\frac1{\sqrt{v_aN}}\sum_xf(x/(v_aN))\sigma_x^z
\right\|_2\longrightarrow0.
}
\tag{20}
\]

Any common trace-preserving time evolution leaves the norm error in (20) unchanged. In particular the actual $Q_a$ evolution on the cut variables is the local harmonic-Casimir chain, so Cauchy–Schwarz transfers (20) to its two-point functions uniformly over all physical times, including times growing with $N$ and $a$. This step requires no new dynamical propagation estimate once (14) is established.

The result here is a criterion for growing-spin physical-to-cut reconstruction. The companion spatial-channel comparison verifies its scalar estimate in a window compatible with growing-time semiclassical matching. Neither result proves a fundamental-Hamiltonian comparison or a KPZ asymptotic.
