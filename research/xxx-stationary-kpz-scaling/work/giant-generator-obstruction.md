# A static obstruction to synthesizing the Hamiltonian from giant charges

Date: 2026-10-29. Status: analytic Hilbert-space estimate, not independently reviewed. No numerical computation was performed.

Let $\mathcal T_{\geq N}$ be the closed susceptibility span of all real-rapidity transfer charges with auxiliary index $n\geq N$, where the shifted auxiliary size is $a=(n+1)/2$. Then the physical Hamiltonian has only a vanishing projection onto this entire bare high-spin family:

\[
\boxed{\|P_{\mathcal T_{\geq N}}H\|_0\leq\frac C N.}
\tag{1}
\]

The word “bare” matters: this is the span of the actual high-spin transfer charges, with arbitrary real spectral smearing and arbitrary coefficients, rather than the orthogonal high-spin innovation tail. The latter is orthogonal to $H$ by construction; (1) is a different statement.

Consequently no linear combination of fixed-positive giant-label charge generators approximates $H$ in the extensive charge susceptibility norm, even if its coefficients are allowed to grow. This obstructs a stable generator-norm synthesis of physical time from those flows. It does not prove that their unitary actions cannot approximate physical time on a restricted coarse-observable class.

## Charge space and Fourier fibers

Use the rescaled transfer family from [the static-capacity note](static-charge-capacity.md),

\[
Y_n(\lambda)=\bigl(\lambda^2+a^2\bigr)X_{a-1/2}(\lambda),
\qquad a=\frac{n+1}{2}.
\]

At each point $(n,\lambda)$ this is a nonzero scalar rescaling, so its closed spans are the same as those of $X_{a-1/2}(\lambda)$ or $Q_{a,\lambda}=aX_{a-1/2}(\lambda)$. The fundamental normalization is

\[
Y_1(0)=X_{1/2}(0)=2H,
\qquad \|H\|_0^2=\frac3{16}.
\tag{2}
\]

Fourier transformation in the auxiliary rapidity difference, with frequency $k$, gives the Gram kernel $\pi K_{nm}(x)$, where $x=e^{-|k|}$. This frequency is not physical spatial momentum.

The exact innovations $Z_n$ satisfy

\[
Z_n=Y_n-p_nY_{n-1}+r_nY_{n-2},
\qquad Z_1=Y_1,
\]

\[
\langle Z_n,Z_m\rangle_k=\delta_{nm}\widetilde K_n(k),
\qquad
\frac14e^{-|k|}\leq\widetilde K_n(k)\leq e^{-|k|},
\qquad \widetilde K_1(k)=\frac34e^{-|k|}.
\tag{3}
\]

The common factor $\pi$ is suppressed in the fiber formulas. The innovation recurrence and inverse are proved in [the full high-spin-tail calculation](cross-shell-current-bound.md).

## The high bare tail has only two low-spin boundary directions

Fix a Fourier frequency. Because the innovation recurrence has order two,

\[
\boxed{
\overline{\operatorname{span}}\{Y_n:n\geq N\}
=\operatorname{span}\{Y_N,Y_{N+1}\}
\ \mathbin{\oplus}\ 
\overline{\operatorname{span}}\{Z_n:n\geq N+2\}.
}
\tag{4}
\]

The sum is orthogonal. Indeed every future innovation is orthogonal to all lower-spin charges. Conversely, $Z_n$ for $n\geq N+2$ is a combination of three charges already in the bare tail, and the recurrence reconstructs every later $Y_n$ from the first two tail charges and these innovations.

Since $Y_1=Z_1$, its projection onto (4) is entirely determined by the two-dimensional space $\operatorname{span}\{Y_N,Y_{N+1}\}$. Arbitrarily many higher bare charges do not add another low-spin direction at a fixed Fourier frequency.

The reduction also holds for arbitrary rapidity smearings. Multiplication by the bounded recurrence coefficients preserves the appropriate direct-integral coefficient spaces; finite smooth smearings are dense. The point charge in (2) can be obtained by an approximate identity in rapidity and the boundedness of orthogonal projection.

## A quadratic-polynomial representation

Put $z=e^{-|k|/2}$ and $x=z^2$. The inverse innovation coefficient for $m\leq n$ is

\[
Y_n=\sum_{m=1}^n A_{nm}Z_m,
\]

\[
A_{nm}=z^{n-m}\frac{m+1}{(n+1)D_{m+1}(x)}
(n-m+1)\bigl[n((m+1)-(m-1)x)+2(m+1)\bigr],
\]

\[
D_{m+1}(x)=(1-x)m^2+(3+x)m+2.
\tag{5}
\]

For fixed $n$, this can be written

\[
A_{nm}=z^{n-m}h_m(x)P_n(m;x),
\qquad h_m(x)=\frac{m+1}{D_{m+1}(x)},
\tag{6}
\]

where $P_n$ is a polynomial of degree at most two in $m$:

\[
P_n(m;x)=
-\frac{n(1-x)+2}{n+1}m^2
+\frac{n(n+2)(1-x)}{n+1}m
+n(1+x)+2.
\tag{7}
\]

Thus the first $N$ innovation coordinates of an arbitrary vector
$v=\alpha Y_N+\beta Y_{N+1}$ have the form

\[
v_m=z^{N-m}h_m(x)P(m),\qquad1\leq m\leq N,
\tag{8}
\]

for some quadratic polynomial $P=\alpha P_N+\beta zP_{N+1}$. Bounding the larger space of all quadratic polynomials is sufficient below.

Let $\rho_N(k)$ be the squared fraction of the $Y_1$ norm captured by the high-tail projection at this frequency. By (3), dropping the nonnegative $Z_{N+1}$ contribution to $\|v\|^2$ gives

\[
\boxed{
\rho_N(k)
\leq3\sup_{\deg P\leq2}
\frac{z^{2(N-1)}h_1(x)^2|P(1)|^2}
{\sum_{m=1}^Nz^{2(N-m)}h_m(x)^2|P(m)|^2}.
}
\tag{9}
\]

The zero polynomial is omitted; if a particular boundary vector has all these coordinates zero, its overlap with $Y_1$ is zero as well. Notice $h_1=1/3$ exactly.

## Uniform frequency estimate

We use the elementary discrete polynomial estimate: on an interval of $L\geq3$ consecutive integers ending at $N$, every polynomial of degree at most two obeys

\[
|P(1)|^2
\leq\frac{C}{L}\left(1+\frac NL\right)^4
\sum_{m=N-L+1}^{N}|P(m)|^2.
\tag{10}
\]

One proof chooses three separated subintervals, picks in each an evaluation point whose squared value is at most its local average, and applies quadratic Lagrange interpolation. For the finitely many lengths $3\leq L\leq5$, the same inequality follows directly from the three endpoint/interior nodes. The constant is absolute and the argument also covers complex coefficients.

Write $t=|k|$. If $t\leq N^{-1}$, all exponential weights in (9) lie between fixed positive constants. Also

\[
\frac1{6}\leq h_m(e^{-t})\leq\frac13
\qquad(1\leq m\leq N),
\]

because $(1-e^{-t})m\leq1$. Equation (10) with $L=N$ yields

\[
\rho_N(k)\leq\frac C N\qquad(0\leq t\leq N^{-1}).
\tag{11}
\]

For $N^{-1}\leq t\leq1/3$, choose $L=\lfloor1/t\rfloor\geq3$ and retain only the final $L$ terms of the denominator in (9). On that interval,

\[
z^{2(N-m)}\geq e^{-1},
\qquad h_m(e^{-t})\geq\frac{c}{1+Nt},
\qquad L^{-1}\leq2t.
\]

The numerator contains $z^{2(N-1)}\leq Ce^{-Nt}$. Equation (10) therefore gives

\[
\rho_N(k)\leq Ct(1+Nt)^6e^{-Nt}
\qquad(N^{-1}\leq t\leq1/3).
\tag{12}
\]

For $t\geq1/3$, keep the final three terms instead. Their exponential weights are at least $e^{-2t}$ and $h_m\geq(N+2)^{-1}$. The same interpolation bound gives

\[
\rho_N(k)\leq CN^6e^{-(N-3)t}.
\tag{13}
\]

The trivial bound $\rho_N\leq1$ may always be inserted. Equations (11)–(13) are adequate for $N\geq8$, with an enlarged constant covering the finitely many smaller indices.

## Integrated projection bound

The point charge $Y_1(0)$ has auxiliary-frequency spectral norm density proportional to $\widetilde K_1(k)=3e^{-|k|}/4$. Hence

\[
\|P_{\mathcal T_{\geq N}}H\|_0^2
\leq C\int_0^\infty e^{-t}\rho_N(t)\,dt.
\]

The first region in (11) contributes $O(N^{-2})$. In the second, set $u=Nt$ in (12):

\[
\int_{1/N}^{1/3}t(1+Nt)^6e^{-Nt}dt
\leq\frac1{N^2}\int_1^\infty u(1+u)^6e^{-u}du.
\]

The final region in (13) is exponentially small in $N$ and is also bounded by $C/N^2$. This proves (1).

In particular,

\[
\boxed{
\inf_{Q\in\mathcal T_{\geq N}}\|H-Q\|_0^2
=\frac3{16}-\|P_{\mathcal T_{\geq N}}H\|_0^2
\geq\frac3{16}-\frac{C}{N^2}.
}
\tag{14}
\]

No bound on the coefficients or the norm of $Q$ is needed in (14). For a bounded-norm sequence, the corresponding overlap estimate is
$|(H,Q)_0|\leq C\|Q\|_0/N$.

## Consequence for positive giant labels

If every generator label satisfies $a\geq\xi_0/\delta$ for a fixed $\xi_0>0$, its real-rapidity transfer-charge span is contained in $\mathcal T_{\geq N_\delta}$ with $N_\delta\asymp2\xi_0/\delta$. Therefore

\[
\|P_{\rm giant}H\|_0\leq C\delta/\xi_0,
\qquad
\operatorname{dist}(H,\mathcal T_{\rm giant})^2
\longrightarrow\frac3{16}.
\tag{15}
\]

All rapidity flows commute. Products and real-parameter paths of these flows therefore add their charge derivations; Baker–Campbell–Hausdorff commutators cannot generate a missing low-spin Hamiltonian component. Real spectral smearing over the same positive auxiliary-size region stays inside the span covered by (15).

This does not exclude constructions using the finite-spin boundary, nonlinear observables beyond this transfer-charge span, or singular analytic continuations whose vectors leave the real-rapidity susceptibility closure. In particular a fusion identity involving complex spectral shifts cannot be used as a stable real-charge approximation without separately controlling that continuation and its norm.

## An adjacent-current obstruction on coarse spin tests

There is also a directly observable generator constraint. Let

\[
A_\delta[\varphi]
=\delta\sum_x\varphi(\delta^2x)\sigma_x^z,
\]

and let $P_{\rm adj}$ project onto the physical Pauli-weight-two nearest-neighbor current sector. The exact span-two coefficient of $Q_{a,\lambda}$ is

\[
b_{a,\lambda}
=\frac23\frac{a(a^2-1/4)}{(a^2+\lambda^2)^2},
\qquad
q_{a,\lambda;2}=b_{a,\lambda}\boldsymbol\sigma_0\cdot\boldsymbol\sigma_1.
\tag{16}
\]

Commutation with a one-spin packet preserves Pauli weight. All other spans and weights are orthogonal to the selected adjacent-current sector. Since $h_x=\boldsymbol\sigma_x\cdot\boldsymbol\sigma_{x+1}/4$,

\[
\boxed{
P_{\rm adj}\,i[Q_{a,\lambda}/\xi,A_\delta]
=\frac{4b_{a,\lambda}}\xi\,\delta_HA_\delta.
}
\tag{17}
\]

For $\delta a=\xi$, $\delta\lambda=y$,

\[
\frac{4b_{a,\lambda}}\xi
=\frac83\delta\frac{\xi^2}{(\xi^2+y^2)^2}+O(\delta^3).
\tag{18}
\]

If the scaled labels lie in a compact region with $\xi\geq\xi_0>0$, this coefficient is uniformly $O(\delta)$. Meanwhile the physical continuity equation gives

\[
\|\delta_HA_\delta[\varphi]\|_2^2
=\frac{\delta^2}{2}\sum_x
|\varphi(\delta^2(x+1))-\varphi(\delta^2x)|^2
\sim\frac{\delta^4}{2}\|\varphi'\|_2^2.
\tag{19}
\]

Consider a linear combination of giant rapidity generators with instantaneous coefficients $v_i(\delta)$. Strong matching to the critical physical generator $\delta^{-3}\delta_H$ on any nonconstant Schwartz packet requires, already after $P_{\rm adj}$,

\[
\sum_i v_i(\delta)\frac{4b_{a_i,\lambda_i}}{\xi_i}
=\delta^{-3}+o(\delta^{-2}).
\]

Therefore a necessary coefficient budget is

\[
\boxed{\sum_i|v_i(\delta)|\geq c\delta^{-4}.}
\tag{20}
\]

The same conclusion applies to an integrable real-parameter speed measure in place of a finite sum. Bounded-variation positive-label paths cannot supply this strong generator matching. Large coefficients would have to cancel the much larger nonlocal generator components as well; the fixed-positive-label spatial convergence theorem supplies no such estimate.

## Limit of the obstruction

Equations (14)–(20) obstruct specific strong generator-matching strategies. They do not imply that the microscopic unitary dynamics has no limit on coarse spin observables, or that an appropriately singular product of commuting transformations cannot have that limit. A small amount of fast spectral weight can dominate generator norms while contributing negligibly to bounded-time characteristic functions. This distinction already occurs in the exact boundary-spin frequency moments.

The existing giant-flow results control fixed finite collections of positive labels and, after rapidity testing, their weak derivatives. A critical-time synthesis would require additional estimates uniform in the number of transformations and in the singular coefficient budget, or a controlled treatment of the finite-spin boundary $\xi=\delta$. The present theorem identifies why replacing that requirement by static charge-norm completeness or a bounded positive-label Trotter path is invalid.
