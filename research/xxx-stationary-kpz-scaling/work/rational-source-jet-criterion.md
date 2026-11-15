# Local time coefficients as a physical identification test

Date: 2026-11-15. Status: exact microscopic analyticity estimate and an identification criterion for the rational candidate, not independently reviewed. No numerical computation was performed.

The compact rational series can be identified with the physical XXX correlation by proving equality of every time Taylor coefficient at zero. Uniform convergence of a finite-Trotter precursor for all real times would be sufficient, but is not necessary for this route. The reason is an explicit microscopic derivative bound, uniform on the real axis, together with the finite integration-order cutoff for each candidate Taylor coefficient.

The all-order coefficient identification is not established by this criterion. The subsequent [physical endpoint theorem](physical-rational-source.md) supplies another identification route: uniform finite-temperature source bounds, followed by the ordered endpoints, relative to the adopted published master equation. The local coefficient criterion below remains a distinct sufficient method and a source of exact microscopic tests.

## Exact local microscopic coefficient

Use the authoritative coupling and Pauli normalization,

\[
F(x,t)=4\tau(\alpha_t(S_x^z)S_0^z),
\qquad h_{j,j+1}=\boldsymbol S_j\cdot\boldsymbol S_{j+1},
\qquad \|h_{j,j+1}\|=\frac34.
\]

Let $\delta A=i\sum_j[h_{j,j+1},A]$ on local observables. The $k$th derivative of a one-site spin is supported in $[x-k,x+k]$. At the next step only the $2k+2$ bonds meeting that interval can contribute. The elementary commutator norm bound therefore gives

\[
\|\delta^{k+1}S_x^z\|
\leq2\cdot\frac34(2k+2)\|\delta^kS_x^z\|
=3(k+1)\|\delta^kS_x^z\|.
\]

Induction proves

\[
\boxed{\|\delta^kS_x^z\|\leq\frac12\,3^k k!.}
\tag{1}
\]

The local derivation agrees with the generator of the established infinite-volume dynamics on these iterates. Unitarity of real-time evolution and the trace norm bound consequently imply

\[
\boxed{
\sup_{t\in\mathbb R}|\partial_t^kF(x,t)|\leq3^k k!,
\qquad k\geq0.
}
\tag{2}
\]

In particular, the infinite-volume Taylor coefficient is a finite-dimensional quantity:

\[
\boxed{
\partial_t^kF(x,0)
=4i^k\tau_I\!\left(\operatorname{ad}_{H_I}^{k}(S_x^z)S_0^z\right),
}
\tag{3}
\]

where $I$ contains $[x-k,x+k]$ and site zero, and $H_I$ has the open-chain bonds internal to $I$. Every bond needed by the first $k$ commutators is then present. Product-trace factorization removes all unused sites. If site zero lies outside $[x-k,x+k]$, the coefficient is zero. This last sufficient vanishing condition is not asserted to be the sharp propagation order.

Equation (3) has the thermodynamic limit already fixed. It does not require a magnetic-field limit, a thermal form-factor cutoff, or a growing finite-volume calculation to evaluate a fixed coefficient.

## Real analyticity and continuation

Taylor's theorem and (2) bound the remainder at any real $t_0$ by $(3|t-t_0|)^{k+1}$. Thus the Taylor series equals $F(x,t)$ for $|t-t_0|<1/3$, uniformly in $t_0$. The same series gives a holomorphic extension to local complex disks of radius $1/3$; their overlapping extensions agree. This defines a holomorphic function in the strip $|\operatorname{Im}t|<1/3$, with bound

\[
|F(x,t+iy)|\leq\frac1{1-3|y|}.
\tag{4}
\]

The constants are conservative. No assertion of entire microscopic analyticity is needed.

Let $\widetilde F_m(t)$ be an analytic candidate on a connected open neighborhood of the real axis. If

\[
\partial_t^k\widetilde F_m(0)=\partial_t^kF(m,0)
\quad\text{for every integer }k\geq0,
\tag{5}
\]

then its local Taylor series agrees with the physical one. The analytic identity theorem, continued through overlapping real-axis neighborhoods, gives

\[
\boxed{\widetilde F_m(t)=F(m,t)\quad\text{for every real }t.}
\tag{6}
\]

A finite number of correct coefficients does not establish (6). Nor does a bound on coefficients, or their formal existence, establish their equality.

## Application to the compact rational candidate

The [rational convergence theorem](rational-series-convergence.md) defines a normally convergent compact-contour generating candidate $\widetilde{\mathcal Q}_\kappa(m,t)$. It is entire in $t$ and locally analytic in $\kappa$ near one, with the fixed source nesting retained. For integer $m\geq1$, define

\[
\widetilde F_m(t)
=2\Delta_m\left.\partial_\kappa^2
\widetilde{\mathcal Q}_\kappa(m,t)\right|_{\kappa=1}-1.
\tag{7}
\]

This is an analytic candidate for the separated-site Pauli correlation. It is not made physical by its definition.

The same theorem has a useful finite-coefficient property. In a contour sector with $\ell$ variables near zero and $r$ near one, $n=\ell+r$, its $t^k$ coefficient vanishes whenever

\[
\ell^2+r^2-\ell r-m(\ell-r)>k.
\tag{8}
\]

Indeed its nested source-radius bound has precisely this positive power after taking $k$ time derivatives, while the fixed coefficient is invariant under a small common change of that radius. Taking the radius to zero proves vanishing. With $d=\ell-r$,

\[
\ell^2+r^2-\ell r-md
=\frac{n^2+3d^2}{4}-md
\geq\frac{n^2}{4}-\frac{m^2}{3}.
\]

Hence a generating coefficient of order $k$ uses only

\[
\boxed{n\leq2\sqrt{k+m^2/3}.}
\tag{9}
\]

For the physical source (7), apply the bound to its three spatial arguments; a safe common cutoff replaces $m$ by $m+1$. The counting derivative does not change the radius power. Thus each identity in (5) compares an explicit finite collection of rational residues with the finite local trace (3).

This reduces the candidate-identification problem to all-order finite algebra. It does not prove that the resulting finite coefficients equal those of the rational finite-Trotter source. In particular, the cutoff theorem for the limiting continuum coefficients cannot be applied silently to the precursor's large-order tail before its limit. One must prove the corresponding coefficient identity, a uniform precursor coefficient truncation, or a different argument that retains that tail.

## Initial microscopic target

The first physical coefficients provide fixed normalization and contour tests. They are

\[
F(x,0)=\mathbf1_{x=0},
\qquad \partial_t^{2k+1}F(x,0)=0,
\tag{10}
\]

and

\[
\boxed{
\partial_t^2F(0,0)=-1,\qquad
\partial_t^2F(\pm1,0)=\frac12,\qquad
\partial_t^2F(x,0)=0\quad(|x|\geq2).
}
\tag{11}
\]

For (11), the exact continuity equation is $\delta S_x^z=j_{x-1}-j_x$, with $j_x=(\boldsymbol S_x\times\boldsymbol S_{x+1})^z$, $\tau(j_x^2)=1/8$, and orthogonal currents on distinct bonds. Skew-adjointness then gives

\[
\partial_t^2F(x,0)
=-4\tau[(j_{x-1}-j_x)(j_{-1}-j_0)],
\]

which evaluates to (11). Evenness in time gives (10). These identities test the input time and spin normalization, not the hydrodynamic asymptotic.

Even after (5) is proved for all orders, the original problem would still require the large-time asymptotic of (7) with $m\asymp t^{2/3}$, followed by the specified Schwartz pairing and the retained contact at zero separation. The value of the coefficient route is that physical identification can be separated from that collective asymptotic without demanding an unnecessarily strong all-time Trotter convergence estimate at the outset.
