# A conserved finite-ring parameter for an isolated antipodal defect

Date: 2026-11-01. Status: finite-volume invariant and leading local identification, not independently reviewed. The batch stopped at Owner's quota threshold. No numerical computation was performed.

A simple monodromy-trace zero near the rank-one point gives an exactly conserved finite-ring parameter whose leading value is the complex cylinder momentum. This is a concrete invariant behind the local sign transmission in [the adjacent-gap calculation](adjacent-gap-transfer.md). The statement is for a fixed finite ring and an isolated simple zero. No uniform thermodynamic root isolation or many-defect identification is proved.

## Rank-one cancellation and the conserved zero

Use the polynomial monodromy from [the periodic spectral construction](periodic-spin-spectral-measure.md),

\[
\tau_N(q)=\operatorname{tr}\prod_{j=N-1}^{0}(qI+n_j\cdot\sigma).
\tag{1}
\]

Both selected finite-ring hierarchy flows preserve this trace polynomial. Suppose one adjacent pair $u,v$ approaches $v=-u$, with every remaining bond in the reduced ring nonantipodal. At the limiting configuration,

\[
(qI+v\cdot\sigma)(qI+u\cdot\sigma)=(q^2-1)I,
\]

and hence

\[
\boxed{\tau_N(q)=(q^2-1)\tau_{N-2}^{\rm red}(q).}
\tag{2}
\]

The reduced ring removes the pair and joins its left neighbor $p$ to its right neighbor $w$. Assume $\tau_{N-2}^{\rm red}(1)\ne0$. Then $q=1$ is a simple zero of the limiting trace, with derivative $2\tau_{N-2}^{\rm red}(1)$.

For a smooth family $u+v=\epsilon Q+O(\epsilon^2)$, the implicit-function theorem gives one simple zero $q_*(\epsilon)$ near one. It is exactly conserved by both finite-ring flows, because the entire polynomial is conserved. Its first displacement is

\[
q_*(\epsilon)
=1-\frac{\tau_N(1)}{\tau_N'(1)}+O(\epsilon^2).
\tag{3}
\]

The constants here may depend on the fixed ring and its limiting regular configuration.

## Local identification with cylinder momentum

Let $P_n=(I+n\cdot\sigma)/2=|n\rangle\langle n|$. At $q=1$, rank-one factorization cancels all overlaps away from the defect and gives exactly

\[
\frac{\tau_N(1)}{\tau_{N-2}^{\rm red}(1)}
=4\frac{\langle w|v\rangle\langle v|u\rangle\langle u|p\rangle}
{\langle w|p\rangle}.
\tag{4}
\]

At leading order $Q\perp u$, and

\[
P_vP_u
=\frac\epsilon4(Q-i\,u\times Q)\cdot\sigma+O(\epsilon^2).
\]

The spinor matrix-element identity

\[
\frac{\langle w|\boldsymbol\sigma|p\rangle}{\langle w|p\rangle}
=\frac{p+w+i\,p\times w}{1+p\cdot w}
\]

therefore yields

\[
\frac{\tau_N(1)}{\epsilon\tau_N'(1)}
\longrightarrow
\frac{(Q-i\,u\times Q)\cdot(p+w+i\,p\times w)}
{2(1+p\cdot w)}.
\tag{5}
\]

The right side is $(P_x+iP_y)/2$, for the oriented canonical cylinder coordinate in [the antipodal model](antipodal-chiral-scattering.md). To see this directly, normalize

\[
x=\frac12\log\frac{1+p\cdot u}{1-w\cdot u},
\qquad F=(1+p\cdot u)(1-w\cdot u),
\qquad c=\frac2{1+p\cdot w}.
\]

Then $P_x=cF\,Q\cdot\nabla x$ and $P_y=cF\,Q\cdot(u\times\nabla x)$. Expanding the real and imaginary parts of (5) gives exactly these contractions divided by two.

Consequently

\[
\boxed{
P_{\rm spec}(\epsilon):=\frac{2(1-q_*(\epsilon))}{\epsilon}
\longrightarrow P_x+iP_y.
}
\tag{6}
\]

The left side is an exact finite-ring invariant. At the adjacent-gap crossover, (12) of the transfer note gives $P_x+iP_y=h-i\ell=\overline C$. Thus the previously approximate local invariant is the leading value of this conserved trace-zero displacement.

In the spectral convention $L_z(n)=zI+i n\cdot\sigma$, one has $z=iq$. The same zero is

\[
\boxed{
z_*(\epsilon)
=i+\frac\epsilon2(P_y-iP_x)+O(\epsilon^2).
}
\tag{7}
\]

Its radial displacement from the rank-one label is controlled by the transmitted longitudinal component, while its real displacement retains the other momentum component. This is an identification of a conserved polynomial zero, not an assertion that it already defines an isolated infinite-volume soliton.

## Limitation of the invariant

For any finite number of configurations along a fixed ring's trajectory that admit the same uniformly isolated-defect approximation, (6) identifies their local momenta with one unchanged zero. A longitudinal sign separated from zero cannot change while that approximation remains accurate.

The missing uniform statement is substantive. The reduced rank-one trace and its derivatives depend on the full ring; further small gaps can produce additional nearby roots or worsen the relative derivative bounds. The implicit-function neighborhood in (3) has not been controlled as volume grows in the critical iid background. Accordingly this invariant does not yet establish sign preservation through polynomially many random transfers, an infinite-chain outlier, or the positive no-return response needed by the pulse construction.
