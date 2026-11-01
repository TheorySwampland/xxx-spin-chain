# A quantitative radial-step approximation on growing spin packets

Date: 2026-11-01. Status: analytic stationary step estimate and growing-time approximation, not independently reviewed. No numerical computation was performed.

The centered radial Bäcklund step approximates the selected chiral flow with a nearly linear $L^1$ tangent error. Packet summation by parts then makes the approximation uniform on Euler times $t=NT$ for every step sequence satisfying $\sqrt N\epsilon_N\log(e/\epsilon_N)\to0$. In particular $\epsilon_N=N^{-\beta}$ works for every $\beta>1/2$.

This resolves the time-discretization error on an explicit shrinking-radius diagonal. The fixed-radius discrete Euler theorem has not been made uniform on that same diagonal. The continuous chiral Euler assertion is therefore reduced to that specific discrete estimate, rather than proved by interchanging two qualitative limits.

## Actual radial map and current

Use the selected commuting $A/B$ groups and the unit-radius cut chain from [the hierarchy construction](twist-hierarchy.md). Let

\[
T=\mathcal T_{1,0},\qquad
n_j=N_{1,0}(T^jW),\qquad
M_j(\epsilon)=N_{1+\epsilon,0}(T^jW),
\]

\[
\mathcal R_\epsilon=\mathcal T_{1+\epsilon,0}T^{-1},
\qquad 0<\epsilon\leq\frac12.
\tag{1}
\]

The symbol $\mathcal R_\epsilon$ here has displacement $\epsilon$ as its subscript; it is the map denoted $\mathcal R_{1+\epsilon}$ when the subscript is the radius in [the chiral Euler note](chiral-euler-source.md). Its infinitesimal generator is $-B$.

Define

\[
F(n,m)=\frac{m-(n\cdot m)n}{1+n\cdot m},
\qquad
D_{\epsilon,j}=\frac{M_j(\epsilon)-n_j}{\epsilon},
\]

\[
H_{\epsilon,j}=n_j+(1+\epsilon)D_{\epsilon,j},
\qquad
Q_{j+1}=\frac{n_j+n_{j+1}}{1+n_j\cdot n_{j+1}}.
\tag{2}
\]

The exact companion relation in the hierarchy note, with $\eta=1+\epsilon$, is

\[
\boxed{
D_{\epsilon,j}
=\frac{2[m-(n\cdot m)n]+\epsilon(m-n)}
{2\eta(1+n\cdot m)+\epsilon^2},
\qquad n=n_j,\quad m=M_{j+1}(\epsilon).
}
\tag{3}
\]

The exact vector exchange, after centering by $T^{-1}$, gives

\[
\boxed{
\frac{n_j\circ\mathcal R_\epsilon-n_j}{\epsilon}
=H_{\epsilon,j}-H_{\epsilon,j-1}.
}
\tag{4}
\]

At zero displacement, $n_j+F(n_j,n_{j+1})=Q_{j+1}$. Thus the limit of (4) is $Q_{j+1}-Q_j=-Bn_j$, with the sign fixed before the time approximation.

## A spherical singular-kernel estimate

For any two fixed unit vectors $m,m'$ and $r=|m-m'|$, normalized sphere integration satisfies

\[
\boxed{
\int_{S^2}|F(n,m)-F(n,m')|\,d\omega(n)
\leq C r\log(e/r),\qquad 0<r\leq2.
}
\tag{5}
\]

The right side is assigned value zero at $r=0$. To prove the bound for small $r$, remove caps of radius $Cr$ around the two antipodes $-m,-m'$. Since $|F(n,m)|\leq2/|n+m|$, the integral over their union is at most $Cr$. On the complement, follow the short geodesic from $m$ to $m'$. Differentiating $F$ in that tangent direction gives a bound $Cr/|n+m|^2$, because the geodesic stays a comparable distance from $-n$. The sphere area at distance $s$ from $-m$ is proportional to $s\,ds$, so integration from $Cr$ to a fixed radius gives $Cr\log(e/r)$. For $r$ bounded below, the uniform first moment of each $F$ gives the same estimate after changing the absolute constant.

There is a second uniform estimate for the regularized quotient in (3), with $n,m$ independent and uniform:

\[
\boxed{
\mathbb E\left|
\frac{2[m-(n\cdot m)n]+\epsilon(m-n)}
{2(1+\epsilon)(1+n\cdot m)+\epsilon^2}
-F(n,m)\right|
\leq C\epsilon\log(e/\epsilon).
}
\tag{6}
\]

For a direct calculation write $d=1+n\cdot m$ and $v=m-(n\cdot m)n$. The difference is

\[
\frac{-2\epsilon d\,v-\epsilon^2v+\epsilon d(m-n)}
{d[2(1+\epsilon)d+\epsilon^2]}.
\]

Use $|v|\leq\sqrt{2d}$ and $|m-n|\leq2$. Since $d$ is uniform on $[0,2]$, its three terms are bounded after integration by constants times

\[
\epsilon\int_0^2\frac{\sqrt d}{d+\epsilon^2}\,dd,
\qquad
\epsilon^2\int_0^2\frac{d^{-1/2}}{d+\epsilon^2}\,dd,
\qquad
\epsilon\int_0^2\frac{dd}{d+\epsilon^2}.
\]

The first two are $O(\epsilon)$ and the last is $O(\epsilon\log(e/\epsilon))$, proving (6). No second moment of the limiting tangent is used.

## Coupled future carriers give a nearly linear tangent rate

The Burke factorization makes $n_j$ independent of the entire future cut algebra after one base transformation. In particular it is independent of the pair

\[
(M_{j+1}(\epsilon),n_{j+1}).
\]

The two members of that pair are coupled through the same output noise; they are not independent. Their relative angle is given by the exact stationary two-carrier law in [the joint-carrier note](joint-boundary-spin-law.md). For

\[
r=|M_{j+1}(\epsilon)-n_{j+1}|,
\qquad \eta=1+\epsilon,
\]

its radial density is

\[
\boxed{
p_\epsilon(r)=
\frac{\epsilon^2(\eta+1)^2r}
{2(\epsilon^2+\eta r^2)^2},
\qquad 0<r<2.
}
\tag{7}
\]

Indeed the relative cosine density is $(\eta^2-1)^2/[2(1+\eta^2-2\eta z)^2]$, and $z=1-r^2/2$. Splitting the integral at $r=\epsilon$, or rescaling there, gives

\[
\boxed{
\mathbb E[r\log(e/r)]\leq C\epsilon\log(e/\epsilon).
}
\tag{8}
\]

Condition first on this future pair and apply (5), then use (8). Combining with (6) yields

\[
\boxed{
\|D_{\epsilon,j}-F(n_j,n_{j+1})\|_1
\leq C\epsilon\log(e/\epsilon).
}
\tag{9}
\]

The quotient in (3) has uniformly bounded first moment, either directly from that formula or from (9). Therefore

\[
\boxed{
\|H_{\epsilon,j}-Q_{j+1}\|_1
\leq C\epsilon\log(e/\epsilon),
\qquad
\sup_{0<\epsilon\leq1/2}\|H_{\epsilon,j}\|_1\leq C.
}
\tag{10}
\]

All constants are independent of the cut index. The same estimates hold componentwise. This is a rate for the actual coupled carriers in their common probability space, not just convergence of their separate marginal distributions.

## Packet cancellation and time discretization

For a real Schwartz profile set

\[
Z_N(f)=\sqrt{\frac3N}\sum_j f(j/N)n_j^z,
\qquad
\mathcal D_\epsilon=\frac{\mathcal R_\epsilon-I}{\epsilon}.
\tag{11}
\]

Complex profiles follow by linearity. Summation by parts in (4), followed by (10), gives

\[
\boxed{
\|\mathcal D_\epsilon Z_N(f)+BZ_N(f)\|_1
\leq C_fN^{-1/2}\epsilon\log(e/\epsilon),
\qquad
\|\mathcal D_\epsilon Z_N(f)\|_1\leq C_fN^{-1/2}.
}
\tag{12}
\]

The estimate uses $\sum_j|f(j/N)-f((j-1)/N)|\leq\|f'\|_1$. Bounding each spin increment before using this cancellation would lose a factor $N$.

The selected $G_B$ group commutes exactly with $\mathcal R_\epsilon$. Duhamel's formula in $L^1$, on the actual packet generator domain, therefore gives

\[
\|G_B(-t)Z_N-e^{t\mathcal D_\epsilon}Z_N\|_1
\leq t\|(-B-\mathcal D_\epsilon)Z_N\|_1.
\]

The bounded semigroup $e^{t\mathcal D_\epsilon}$ is the Poisson average of $\mathcal R_\epsilon^r$, with mean $t/\epsilon$. If $m=\lfloor t/\epsilon\rfloor$, telescoping the integer powers and using the Poisson absolute deviation gives

\[
\|e^{t\mathcal D_\epsilon}Z_N-\mathcal R_\epsilon^mZ_N\|_1
\leq(\sqrt{t\epsilon}+\epsilon)
\|\mathcal D_\epsilon Z_N\|_1.
\]

Consequently, for every $t\geq0$,

\[
\boxed{
\|G_B(-t)Z_N(f)-\mathcal R_\epsilon^{\lfloor t/\epsilon\rfloor}Z_N(f)\|_1
\leq\frac{C_f}{\sqrt N}
\left[t\epsilon\log(e/\epsilon)+\sqrt{t\epsilon}+\epsilon\right].
}
\tag{13}
\]

The packet belongs to the $L^1$ generator domain: finite sums do so by the established $L^p$, $p>1$, coordinate equation, and their Schwartz tails converge in graph norm by the current's uniform first moment. Strong continuity of the probability-preserving group on $L^1$ follows from its strong continuity on bounded $L^2$ functions and density. These facts justify the Duhamel argument without an $L^2$ cylinder core.

At each fixed $N$, both evolved packets have the same distribution as the initial packet. The iid bounded component spins imply a uniform fourth-moment bound, so their difference $E$ satisfies

\[
\|E\|_2\leq\|E\|_1^{1/3}\|E\|_4^{2/3}
\leq C_f\|E\|_1^{1/3}.
\tag{14}
\]

Equations (13)–(14) give an actual Hilbert-space and covariance approximation. Negative times follow by the inverse powers and isometry; rounding changes the estimate only by the last term in (13).

## A specified shrinking-radius Euler diagonal

Set $t=NT$, with $|T|\leq T_0$. Then

\[
\boxed{
\sup_{|T|\leq T_0}
\|G_B(-NT)Z_N(f)
-\mathcal R_{\epsilon}^{\lfloor NT/\epsilon\rfloor}Z_N(f)\|_2
\leq C_{f,T_0}
\left[\sqrt N\epsilon\log(e/\epsilon)
+\sqrt\epsilon+\frac\epsilon{\sqrt N}\right]^{1/3}.
}
\tag{15}
\]

In particular this error tends to zero whenever

\[
\boxed{
\epsilon_N\downarrow0,
\qquad \sqrt N\epsilon_N\log(e/\epsilon_N)\longrightarrow0.
}
\tag{16}
\]

Every power choice $\epsilon_N=N^{-\beta}$ with $\beta>1/2$ qualifies. One may also take $\epsilon_N=N^{-1/2}(\log N)^{-q}$ with any fixed $q>1$. These are sufficient choices, not optimality claims.

The statement is uniform under arbitrary common Ishimori evolution. Indeed $G_A(s)$ commutes with both operators in (15) and is an $L^2$ isometry. Applying it to both terms leaves their difference norm unchanged for every $s\in\mathbb R$, including $s$ growing as $N^{3/2}$ or faster.

For any one sequence satisfying (16), the continuous Euler assertion

\[
\sup_{|T|\leq T_0}
\|G_B(-NT)Z_N(f)-Z_N(f(\cdot-2T))\|_2\longrightarrow0
\tag{17}
\]

is equivalent to the shrinking-radius discrete assertion

\[
\boxed{
\sup_{|T|\leq T_0}
\|\mathcal R_{\epsilon_N}^{\lfloor NT/\epsilon_N\rfloor}Z_N(f)
-Z_N(f(\cdot-(2+\epsilon_N)T))\|_2\longrightarrow0.
}
\tag{18}
\]

The equivalence follows from (15) and continuity of profile translation; the extra shift $\epsilon_NT$ has vanishing packet norm. The phase $(2+\epsilon_N)T$ is the exact centered discrete Euler velocity $(\eta^2-1)T/\epsilon_N$. Integer rounding changes its location by $O(\epsilon_N/N)$ and is harmless. Both assertions have the same uniform extension after a common $G_A(s)$.

The fixed-radius theorem in the chiral Euler note proves (18) only after fixing $\epsilon$ before increasing $N$. It supplies no estimate on the fast diagonal (16). Thus (15) closes the actual Euler-time Trotter side of the limit exchange and identifies one precise remaining uniform discrete Euler estimate. It does not prove (17), remove the residual current, or establish the stationary KPZ profile.
