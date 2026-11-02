# Gaussian current algebra and a half-wave commutator obstruction

Date: 2026-11-01. Status: analytic representation and cubic-vertex calculation, not independently reviewed. No numerical computation was performed.

The critical Brownian gauge has a concrete representation on Gaussian Fock space, but it is a cubic chaos-changing operator rather than a second-quantized one-particle motion. A natural quadratic critical-time candidate, the unconstrained equation $\partial_tu=u\times|D|u$, passes several elementary covariance and scaling checks. It nevertheless fails the stronger commutator test: its commutator with the proved gauge contains an explicit cubic spatial mode that cannot be supplied by translation or by a spatially common temporal-frame rotation. Wick contractions cannot remove that cubic coefficient.

The exclusion concerns the specified scalar-multiplier quadratic family at critical homogeneity. It does not classify all current-algebra representations, prove existence of a critical generator, or exclude a singular limiting flow with additional terms or variables.

## The exact Gaussian representation

Write $u=\partial_xW$ for the three-component spatial white noise. The [critical gauge theorem](critical-spatial-twist.md) and [area-source calculation](critical-frame-ward.md) construct a measure-preserving one-parameter group with Koopman generator $K$ and

\[
Ku(f)=-2\int f(x)W(x)\times dW(x).
\tag{1}
\]

For smooth fields its vector-field expression is

\[
Ku(x)=-2w(x)\times u(x),\qquad
w(x)=J_0u(x):=\int_0^x u(y)\,dy.
\tag{2}
\]

Equation (1), with the established oriented convention on the negative half, gives the actual white-noise meaning of (2).

There is also an ordinary deterministic local-rotation current algebra. For smooth compactly supported $h:\mathbb R\to\mathbb R^3$, define

\[
\mathcal J(h)F(u)
=\left.\frac{d}{d\epsilon}
F(e^{-\epsilon h\times}u)\right|_{\epsilon=0}.
\]

Pointwise orthogonality preserves white-noise measure. On Gaussian Fock space over $L^2(\mathbb R;\mathbb R^3)$ this is second quantization of the one-particle operator $f\mapsto h\times f$. Thus

\[
\mathcal J(h)u=-h\times u,
\qquad
[\mathcal J(h),\mathcal J(k)]=\mathcal J(h\times k),
\qquad \mathcal J(h)1=0.
\tag{3}
\]

The sign in (3) follows from the displayed pullback convention. There is no central term in this representation. The spin fields $u(f)$ themselves are commuting multiplication operators; they are not the noncommuting generators $\mathcal J(h)$.

The gauge generator has the formal current expression $K=2\mathcal J(J_0u)$, meaning (2), with a random coefficient. It is therefore not a fixed deterministic element of the current algebra. Its first-chaos action is nonzero second chaos, whereas every $\mathcal J(h)$ preserves chaos order.

More precisely, on finite Gaussian polynomial cylinders with smooth compact spatial profiles, $K$ has only adjacent-chaos blocks:

\[
\boxed{K=K_+-K_+^*,\qquad
K_+:\mathcal H_n\longrightarrow\mathcal H_{n+1}.}
\tag{4}
\]

Here the equality specifies matrix elements on the polynomial domain; the closed skew-adjoint $K$ is already supplied by the proved gauge group. To see (4), the derivation rule and the second-chaos source (1) imply that $K$ applied to a polynomial of degree $n$ has degree at most $n+1$ and opposite parity. Skew-adjointness implies that its projection to every chaos below $n-1$ vanishes: pair with a chaos-$m$ test and move $K$ to that test, whose degree is at most $m+1<n$. Thus only $n+1$ and $n-1$ remain. In creation/annihilation notation these are cubic blocks of types $a^*a^*a$ and $a^*aa$.

This is a useful explicit Fock structure, but it does not close on the one-particle space. The known compression

\[
P_1e^{\gamma K}u(f)=u(fe^{-4\gamma^2|\cdot|})
\]

already detects that failure of one-particle closure.

## What the path-group representation supplies

The standard energy representation is a nearby, distinct construction. In [Hasebe, equation (2.4)](https://arxiv.org/pdf/0805.1329), its action on a coherent vector is

\[
\mathsf E(g)\exp(f)
=\exp\!\left(-\frac12\|\beta(g)\|^2
-\langle\beta(g),V(g)f\rangle\right)
\exp(V(g)f+\beta(g)),
\tag{5}
\]

where $V(g)$ is the pointwise adjoint action and $\beta(g)=dg\,g^{-1}$ is the Maurer–Cartan cocycle. This is an ordinary, nonprojective representation. [Albeverio–Driver–Gordina–Vershik](https://arxiv.org/abs/1511.07378) prove equivalence of the Brownian and energy representations for the finite-energy path group.

Neither result identifies $K$ with a generator in that deterministic path group. For $\gamma\ne0$, the random path $U_\gamma(W;x)$ has nonzero quadratic variation and is almost surely not a finite-energy path. Moreover, the gauge is a measure-preserving pullback and fixes the constant observable, whereas (5) sends the vacuum to a nonconstant coherent vector whenever $\beta(g)\ne0$. Substituting the noise-dependent Brownian path into (5) is not an allowed representation-theoretic step. In particular (3)–(5) provide no central extension or quadratic Hamiltonian identity from which the critical physical time could be recovered.

## The natural quadratic test family

Consider only the following proposed smooth drift:

\[
A_mu=u\times Lu,\qquad L=m(D),
\tag{6}
\]

with a real even scalar Fourier multiplier $m$. This is an auxiliary test family, not a derived effective equation. It has several reasons to look plausible:

* It is rotation covariant and even under $u\mapsto-u$, as needed for a reversible quadratic spin drift.
* Its pointwise scalar product with $u$ is zero. A finite Fourier projection therefore preserves the Gaussian quadratic energy $\frac12\int|u|^2$.
* Its finite-dimensional divergence is zero: differentiating a quadratic component contracts two color indices in the antisymmetric tensor. Together with the previous property, this proves invariance of the finite-cutoff Gaussian density.
* Self-adjointness of $L$ gives $\int u\times Lu=0$, so total spin is conserved.

For white-noise scaling $u_b(x)=b^{1/2}u(bx)$, a multiplier homogeneous of degree $r$ gives the clock $t\mapsto b^{r+1/2}t$. The critical $3/2$ clock consequently requires $r=1$. A real even scalar degree-one homogeneous multiplier on the line is

\[
m(p)=c|p|.
\tag{7}
\]

Adding a constant to $m$ does not change (6), since $u\times u=0$.

The equation with $c=1$ has the algebraic form of half-wave maps. The actual half-wave maps equation in [Gérard–Lenzmann](https://arxiv.org/abs/1707.05028) has a sphere-valued field and a Lax pair; their stated connection is to the Haldane–Shastry chain. A white-noise field is not sphere valued, so these facts do not transfer their equation or its solution theory to the present problem. The following calculation tests (6) directly, without using that integrability result.

## Exact cubic commutator

Use the derivation commutator convention

\[
[K,A_m]F=K(A_mF)-A_m(KF).
\tag{8}
\]

Differentiate (2) and (6) as ordinary polynomial vector fields. Since $A_mw=J_0(u\times Lu)$, the rotation derivation identity gives

\[
\boxed{
[K,A_m]u
=-2u\times\left([L,w\times]u
+J_0(u\times Lu)\right).
}
\tag{9}
\]

For clarity, before simplification the right side is

\[
-2(w\times u)\times Lu
-2u\times L(w\times u)
+2J_0(u\times Lu)\times u
+2w\times(u\times Lu).
\]

The first and last terms combine to $2u\times(w\times Lu)$, giving (9).

The anchor contributes only a spatially common rotation. On a periodic mean-zero test field, let $J$ be the zero-mean Fourier primitive and put $c(u)=(Ju)(0)$. Then $J_0u=Ju-c(u)$. Since $L$ commutes with a constant color rotation and $A_m$ conserves the zero mode,

\[
[K_0,A_m]u
=[K_{\mathrm{per}},A_m]u
+2u\times\bigl(J(u\times Lu)\bigr)(0).
\tag{10}
\]

Here $K_0$ uses $J_0$, while $K_{\mathrm{per}}$ uses $J$. The last term is common in space. Equation (10) is used only on the smooth test field below, where both vector-field derivatives and all displayed primitives are well defined; no periodic Brownian-gauge theorem is assumed.

Take $L=|D|$ and, first, complexify the polynomial identity with

\[
u(x)=a e_1e^{ix}+b e_2e^{2ix}.
\tag{11}
\]

For the periodic primitive,

\[
[|D|,(Ju)\times]u=0,
\qquad
u\times|D|u=ab e_3e^{3ix},
\qquad
J(u\times|D|u)=\frac{ab}{3i}e_3e^{3ix}.
\]

Thus (9) has the nonzero Fourier coefficient

\[
\boxed{
\widehat{[K_{\mathrm{per}},A_{|D|}]u}(4)
=\frac{2a^2b}{3i}e_2.
}
\tag{12}
\]

The analogous mode $5$ is nonzero as well. The anchor term in (10) has only the spatial modes already present in $u$, so it cannot alter (12).

Complexification is legitimate here because the tested identity is a real polynomial identity among finitely many Fourier coordinates. If it held for all real fields, its polarization would hold in the complexification. There is also a direct real witness: for

\[
u(x)=a e_1\cos x+b e_2\cos2x,
\]

the $e_2\sin4x$ coefficient of (9) is $a^2b/6$. In this example the two primitives in (10) vanish at the anchor, so the witness already uses the anchored field.

The test also applies directly on the line. Replace the four real-field Fourier atoms at $\pm1,\pm2$ by sufficiently narrow smooth bumps, retaining colors $e_1,e_2$ respectively. The cubic vertex is continuous near the triple $(1,1,2)$, since all primitive denominators involved there are separated from zero, and its nonzero value is (12). Suitable nonnegative bumps therefore give a nonzero output near frequency $4$. The input, its derivative, and any spatially common rotation of it have no Fourier support there. These real Schwartz fields remove any need to assume that a line dynamics extends to periodic configurations.

## Comparison with the required frame term

The microscopic critical intertwining has a common temporal frame and the chiral profile translation $f\mapsto f(\cdot+4\sqrt3\gamma t)$. If an ordinary differentiable limiting physical generator and frame existed on the tested field algebra, differentiating that identity would require

\[
[K,A]u+4\sqrt3\,Pu
=\Omega(u)\times u,
\qquad Pu=-\partial_xu,
\tag{13}
\]

up to the equivalent sign convention for the angular velocity $\Omega$. Here $P$ is fixed by $Pu(f)=u(f')$, and $\Omega$ is spatially common because the temporal frame sits at one cut. Equation (13) is a necessary test for such a regular candidate; the established finite-difference Ward identity itself does not assert existence of these derivatives.

For (11), both $Pu$ and $\Omega(u)\times u$ have zero Fourier coefficient at mode $4$, for every angular velocity independent of $x$, regardless of its dependence on the entire field. Equation (12) therefore violates (13). Multiplying $A_{|D|}$ by any nonzero constant retains the violation. This excludes the nonzero degree-one scalar-multiplier quadratic family (7) as an ordinary realization of the critical gauge/frame algebra.

The obstruction is stronger than a failure of a norm estimate: it is a nonzero highest-degree polynomial coefficient. Under a Fourier cutoff retaining these low input, intermediate, and output modes, the coefficient in (12) is unchanged. Rewriting the cubic polynomial in Wick order can add degree-one contractions, but cannot change its degree-three part. A common frame rotation always has the factor $u_4$ in its mode-$4$ output, so it cannot generate the monomial $a^2b$ when $u_4=0$. Thus neither a linear contraction anomaly nor retention of the anchor removes the defect. This argument does not exclude new nonlinear counterterms that change the cubic commutator itself.

## The separate ultraviolet issue

The same candidate also lacks a naive $L^2$ generator on white-noise packets. Its quadratic Fourier vertex is proportional to

\[
m(q)-m(p),\qquad p+q=k.
\]

For $m(p)=|p|$ and fixed $k\ne0$, the difference $|k-p|-|p|$ approaches $-k$ or $k$ at the two ultraviolet ends. Consequently its finite-cutoff output variance is proportional to

\[
\int_{|p|,|k-p|\leq M}
\bigl(|k-p|-|p|\bigr)^2dp
=2Mk^2+O_k(1).
\tag{14}
\]

The quadratic color-antisymmetric source already has zero mean, so ordinary Wick subtraction does not repair (14). This is only a cylinder-generator domain obstruction. Singular stationary dynamics can exist without an instantaneous $L^2$ quadratic drift, and the selected microscopic spin source already has such domain difficulties. Equation (14) therefore does not rule out a weak limiting flow. The additional, model-specific information here is the surviving cubic vertex (12), which must be changed or compensated in any proposed current-algebra closure.

The exact gauge Fock blocks (4) remain available for testing other closures. A successful identification must supply the missing critical-time blocks and reproduce the common-frame commutator, rather than importing the time evolution from Gaussian invariance, critical dimensional counting, or a named integrable equation.
