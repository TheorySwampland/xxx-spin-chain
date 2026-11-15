# Rational source integrated continuation

Date: 2026-11-15. Status: a finite-order source continuation and exact contact-jump identity, not independently reviewed. No numerical simulation or quadrature was performed. The stationary KPZ limit remains unresolved.

The small source circles in [the origin Bessel operation](rational-origin-bessel-transform.md) do not themselves bound the analytic continuation of the source-integrated amplitude. At every fixed original order, the marked-origin amplitude extends to a disk whose size is independent of the original source radius. An exact Cauchy jump describes the difference between its inner and outer source prescriptions. That jump becomes holomorphic after multiplication by the marked row phase and hence has zero row integral.

This local improvement does not reach the physical momentum circle. The actual regular kernel has genuine shifted-source singularities. The complete one-row calculation in [the marked source obstruction](rational-marked-source-obstruction.md) exhibits an essential singularity at momentum coordinate $x=1/2$, after both source families, the counting Hessian, the spatial difference and time subtraction. Its loop is a surviving anchor contribution, not a contact-null term.

## Complete amplitude

Fix an original order $n$, a sector $(L,K)$ with $L+K=n$, and a set $S$ of $k\geq1$ marked rows. All marked rows use the physical regular kernel

\[
H(w,q)=\frac12\left(\frac1{w-q-1}+\frac1{w-q+1}\right),
\]

and every unmarked row uses the same kernel $G$ as in [the holomorphic-row theorem](rational-holomorphic-row-delay.md). The argument also applies to any $H$ holomorphic on all the disks used below. Write the marked variables as $w=(w_1,\ldots,w_k)$ and the unmarked variables as $u$. Keep every $u$ on $|u_j|=c<1/2$.

Let $\mathcal F_{S;L,K}(w,u;a,b;\kappa)$ denote the complete rational integrand with all row and source phase factors omitted. It includes both determinants, the factored source numerator and denominator, the occupation and factorial normalization, and the full factor $\kappa^{M-n+K}$. Thus no counting or source factor is being replaced. In the marked polydisk it has the form

\[
\mathcal F_{S;L,K}=\Delta(w)^2\mathcal R_{S;L,K}.
\tag{1}
\]

The quotient is holomorphic there because each determinant is alternating in the common marked row variables. Set

\[
\widehat{\mathcal R}_{S;L,K}(w,u;\kappa,M,t)
=\oint\prod_{i=1}^L\frac{da_i}{2\pi i}
\prod_{j=1}^K\frac{db_j}{2\pi i}\,
\frac{\mathcal R_{S;L,K}(w,u;a,b;\kappa)}
{\prod_i b_{M,t}(a_i)\prod_j b_{M,t}(1+b_j)}.
\tag{2}
\]

The marked rows lie inside every source contour. The remaining coefficient is exactly the marked-row integral of $\Delta(w)^2\widehat{\mathcal R}\prod_r b_{M,t}(w_r)$, followed by the unchanged unmarked-row integrals and phases. In contrast to the spectator amplitude before source integration, (2) depends on time.

## Radius enlargement

Define

\[
d_*=
\begin{cases}
c,&k<n,\\
1/2,&k=n.
\end{cases}
\tag{3}
\]

For every $0<s<d_*$, (2) has a holomorphic extension to the marked polydisk $|w_r|<s$. This extension is independent of the original sufficiently small source radii.

To prove the assertion, choose

\[
s<\rho_b<\rho_a<d_*.
\tag{4}
\]

Use $|a_i|=\rho_a$ and $|b_j|=\rho_b$ in (2), omitting the unused family if necessary. Starting from the original tiny marked polydisk, enlarge the source contours together, preserving their nesting. No mixed-source divisor is crossed, so no use of a pointwise mixed-collision cancellation is needed.

Every source pole at a marked contact $a_i=w_r$ stays inside its source contour throughout this deformation. Every unmarked kernel pole $q=u_j$ stays outside because $\rho_a<c$ when unmarked rows are present. The first determinant's shifted original-source contact $w_r=1+b_j$, every shifted kernel contact, every same-family denominator shifted by one, and every shifted row difference stay separated by (4) and $2d_*\leq1$. The source phase singularity away from its origin is also outside: it is at $a=1$ or $b=-1$.

On the enlarged contours the integrand of (2) is holomorphic for all $|w_r|<s$, including repeated marked variables after division by the two alternants. The source contours are compact and separated, so integration preserves this holomorphy. Equality on the original tiny polydisk supplies the claimed continuation. Different choices satisfying (4) agree by the same deformation and the identity theorem.

After the exact momentum change $w=x/(x-1)$, define

\[
\widehat A(x,u;\kappa,M,t)
=(-1)^k\prod_{r=1}^k(1-x_r)^{-2k}
\widehat{\mathcal R}\left(\frac{x_1}{x_1-1},\ldots,
\frac{x_k}{x_k-1},u;\kappa,M,t\right).
\tag{5}
\]

It is holomorphic on every closed polydisk strictly inside

\[
\boxed{\quad |x_r|<\frac{d_*}{1+d_*}.\quad}
\tag{6}
\]

For the usual $c=1/4$, this gives radius $1/5$ when unmarked rows remain, and radius $1/3$ when every row is marked. These are sufficient radii, not maximal domains. In particular the explicit one-row formula extends further, up to its first singularity at $x=1/2$.

The Schur/Bessel operation and its weighted estimate therefore apply after source integration with any radius in (6). Explicitly, with $D=k(M+k)$ and $M_{\widehat A}(R,t)=\sup_{|x_r|\leq R}|\widehat A(x,t)|$,

\[
|\mathfrak B_{k,M,t}[\widehat A(\cdot,t)]|
\leq k!M_{\widehat A}(R,t)R^D
\exp\left[\frac{k|t|}{2}(R^{-1}-R)\right].
\tag{7}
\]

The source norm in (7) is time dependent. Bounding its source phases on the enlarged circles still gives exponential growth in $|t|$, and the rational factors can grow with $n$. Equation (7) is not a uniform KPZ-scale estimate or a replacement for the all-order majorant.

## Exact contact jump

The contour enlargement above avoids crossings. A complementary identity describes a crossing explicitly and identifies the precise null class supplied by the contact theorem.

Keep one marked row $w_r=v$ and one unshifted source $a_i$. Work initially away from other coincident divisors. Omit the factor $b_{M,t}(v)$ from the full integrand but retain every source phase. Its residue in the variable $a_i$ at $a_i=v$ has the form

\[
\operatorname*{Res}_{a_i=v}\mathcal J(v;a_i,\ldots)
=-b_{M,t}(v)^{-1}\mathcal C_i(v;\ldots).
\tag{8}
\]

Here $\mathcal C_i$ is the complete rational row-contact coefficient, with all remaining phases and normalizations retained. The sign is due to $\operatorname{Res}_{a_i=v}(v-a_i)^{-1}=-1$.

The crucial property is that $\mathcal C_i$ is holomorphic in $v$ near the row origin, uniformly over separated spectator contours. The first-determinant contact cofactor deletes the selected source and row and has only shifted spectator differences in its contact prefactor. For every shifted source $b_j$, the original numerator supplies one factor $v-b_j$, and the common-source second determinant supplies another. They cancel the two mixed denominator powers. The reciprocal phase of the deleted source is exactly the factor displayed in (8); after it is removed, no essential $v=0$ singularity remains. These are the same complete-source cancellations proved in the holomorphic-row theorem.

Let $\Phi_{\rm in}$ denote the source integral whose $a_i$ contour encloses $v$, and $\Phi_{\rm out}$ the one whose contour excludes $v$, both enclosing the source origin. After the other source integrations, the Cauchy jump is

\[
\boxed{
\Phi_{\rm in}(v)-\Phi_{\rm out}(v)
=-b_{M,t}(v)^{-1}\widehat{\mathcal C}_i(v).
}
\tag{9}
\]

The integrated coefficient $\widehat{\mathcal C}_i$ is holomorphic near zero. Consequently

\[
\oint\frac{dv}{2\pi i}\,
b_{M,t}(v)\bigl(\Phi_{\rm in}(v)-\Phi_{\rm out}(v)\bigr)=0.
\tag{10}
\]

If several source contacts are crossed, their finite sum gives the corresponding formula. Multiple marked rows can be treated sequentially, without dividing the jump by $\Delta(w)^2$: division would introduce artificial collision denominators into an identity that is naturally an identity of full densities. The counting derivatives, centered spatial difference and time subtraction commute with (9)–(10).

Thus the natural contact quotient is by amplitudes of the form $b_{M,t}(v)^{-1}H(v)$ with $H$ holomorphic near the origin, together with their iterated multirow versions. The jump is finite in its source labels, but its source-phase dependence need not be a finite Laurent polynomial.

## What cannot be discarded

For nonzero time, a contact-null amplitude $b_{M,t}^{-1}H$ is generally essential at the marked origin. In one row, if both $A$ and $A+b_{M,t}^{-1}H$ are holomorphic near zero and $H$ is holomorphic there, then $H=0$: a nonzero holomorphic germ has finite vanishing order and cannot cancel the essential factor $\exp[it/(2v(v-1))]$. Hence this particular contact quotient does not provide an alternative holomorphic representative of a one-row amplitude. Its useful role is to relate different meromorphic source prescriptions whose phased row integrals agree.

More decisively, the physical $H$ has shifted poles at $w=q-1$. Their phases do not cancel a deleted source phase. In the full one-row source integral, the associated singularity sits at $w=-1$, or $x=h(-1)=1/2$. The companion calculation gives an explicit nonzero loop after the physical mark and static subtraction. Deleting that loop from a contour transport changes its answer. Subtracting its local singular part from the phased density could instead move the difficulty into an essential singularity of the amplitude at the marked origin; the one-row uniqueness observation above excludes doing this while retaining a holomorphic Bessel amplitude there. A quotient by arbitrary functions with only a vanishing scalar row integral is much larger than (9), and no exclusion of every such reparametrization is claimed.

The remaining analytic task is an estimate for a continuation retaining those shifted-source anchor functions, possibly together with the interacting row joins that appear for more rows. Removing the arbitrary small source radius is valid; removing the genuine shifted-source contribution is not. No ordinary holomorphic unit-disk continuation, unweighted propagator estimate for the complete source, or stationary KPZ profile follows from the contact theorem alone.
