# Rational train pair factor

Date: 2026-11-15. Status: exact local meromorphic factorization and residue theorem, not independently reviewed. No numerical quadrature or simulation was performed. Both source families and both determinants are retained. The result classifies the pure shifted-row residues and exposes an exact Cauchy determinant between disjoint trains; it does not perform a global contour deformation.

The starting object is the complete rational master-equation integrand from [the determinant source note](rational-determinant-source.md), with its second determinant written by [the source-contour factorization](rational-source-contour.md). The local first-determinant pole cancellation is proved in [the row-train note](rational-row-train-residue.md). The source variables remain $z=(a,1+b)$ and $q=(a,b)$; they are not identified with each other.

## Complete row factor

For $n$ row variables, define

\[
\Delta(w)=\prod_{i<j}(w_j-w_i),\qquad
E(w)=\prod_{i<j}[(w_i-w_j)^2-1],\qquad
V(w)=\frac{\Delta(w)^2}{E(w)}.
\tag{1}
\]

Fix the source variables generically. Work locally away from all row–source poles and from the bare dynamical singularities $w_i=0,1$. Let $\mathcal I_\kappa(w;a,b;m,t)$ denote the complete coefficient integrand, including its rational prefactor, both determinants, its counting prefactor, and its phase. The constant occupation and factorial normalization may either be included in $\mathcal I_\kappa$ or restored afterward; the following identity is unaffected.

Then

\[
\boxed{
\mathcal I_\kappa(w;a,b;m,t)
=V(w)\,\mathcal H_\kappa(w;a,b;m,t),
}
\tag{2}
\]

where $\mathcal H_\kappa$ is symmetric in the row variables and holomorphic across every row-coincidence and shifted-row divisor in this local domain. It is still a joint function of all rows and sources, with their complete counting and dynamical dependence.

To prove (2), recall the first-determinant row form

\[
M_\kappa(j,:)=A_jC(w_j-1)+\kappa B_jC(w_j),
\qquad
C(x)_k=\frac1{(x-z_k)(x-z_k+1)}.
\]

At $w_j=w_i+1+\delta$, the two potentially singular row vectors are proportional to $C(w_i)$ and $C(w_i+\delta)$. Their determinant vanishes to first order in $\delta$. The apparent double pole is therefore at most simple. Multiplying by $E(w)$ removes every shifted-row denominator. This cancellation extends to their intersections by holomorphic divisibility, since the generic cancellation removes the corresponding polynomial factor identically.

The product $E(w)\det M_\kappa$ is now holomorphic in the rows and alternating under row permutation. It is consequently divisible by $\Delta(w)$, including at simultaneous row coincidences. The second determinant, after source factorization, is $\det[g(w_j-q_k)]$ times a symmetric row factor. It is also alternating and holomorphic in the chosen row domain, hence divisible by another $\Delta(w)$. All remaining factors are symmetric and have no row-difference poles. This proves (2).

This argument uses the zero of each determinant. Bounding or replacing the second determinant before taking a row residue would lose one of the two Vandermonde factors and would not give (2).

## Ordered train residue

Partition the row labels into $k$ ordered trains with positive integer lengths $s_1,\ldots,s_k$, where $\sum_\alpha s_\alpha=n$. On train $\alpha$ use the unit-Jacobian coordinates

\[
w_{\alpha,0}=u_\alpha,\qquad
w_{\alpha,j}=u_\alpha+j+\sum_{h=1}^{j}\delta_{\alpha,h},
\qquad 1\leq j<s_\alpha.
\tag{3}
\]

Initially keep the train centers generic so that there are no additional row collisions. The ordered residue is the coefficient of $\prod_{\alpha,h}\delta_{\alpha,h}^{-1}$. Because $\mathcal H_\kappa$ is holomorphic across these divisors, it is evaluated at the exact train configuration after taking this residue; no derivative of it appears.

The internal part of $V$ on a length-$s$ train has residue

\[
I_s=\frac1{2^{s-1}}
\prod_{r=2}^{s-1}\left(\frac{r^2}{r^2-1}\right)^{s-r}
=\frac1s,
\qquad I_1=1.
\tag{4}
\]

Each adjacent pair contributes $1/2$, because its denominator is $(1+\delta)^2-1=2\delta+O(\delta^2)$. A gap $r\geq2$ contributes $r^2/(r^2-1)$ and occurs $s-r$ times. For the last equality, the ratio of successive products is

\[
\frac{I_s}{I_{s-1}}
=\frac12\prod_{r=2}^{s-1}\frac{r^2}{(r-1)(r+1)}
=\frac{s-1}{s},
\]

which proves (4) by induction.

## Train interaction

For lengths $s,t$ and center difference $d=u-v$, the full cross factor is

\[
\begin{aligned}
F_{s,t}(d)
&=\prod_{i=0}^{s-1}\prod_{j=0}^{t-1}
\frac{(d+i-j)^2}{(d+i-j-1)(d+i-j+1)}\\
&=\boxed{\frac{d(d+s-t)}{(d-t)(d+s)}}.
\end{aligned}
\tag{5}
\]

For a fixed $j$, the product over $i$ is

\[
\frac{(d-j)(d+s-1-j)}{(d-j-1)(d+s-j)}.
\]

The two remaining products over $j$ telescope to $d/(d-t)$ and $(d+s-t)/(d+s)$, respectively, proving (5) as a meromorphic identity.

In particular,

\[
F_{2,1}(d)=\frac{d(d+1)}{(d-1)(d+2)},\qquad
F_{2,2}(d)=\frac{d^2}{d^2-4}.
\tag{6}
\]

The apparent overlap poles at intermediate integer separations have canceled. A genuine pair pole can remain only at $d=t$ or $d=-s$, where the two trains are adjacent without sharing a row position. The numerator zeros at $d=0$ and $d=t-s$ correspond to coinciding lower endpoints and coinciding upper endpoints; for equal lengths they combine to a double zero.

These are conclusions for the complete integrand. The first determinant alone can still have overlap poles. For example, two length-two trains can have first-determinant poles at $d=\pm1$. At either value the second determinant has coincident rows and supplies the zero required to remove that pole from the complete expression.

## Cauchy determinant for the full partition

Combining (4) and (5) gives

\[
\operatorname*{Res}_{\delta=0}V(w)
=\prod_{\alpha=1}^k\frac1{s_\alpha}
\prod_{\alpha<\beta}
\frac{(u_\alpha-u_\beta)
(u_\alpha+s_\alpha-u_\beta-s_\beta)}
{(u_\alpha-u_\beta-s_\beta)
(u_\alpha+s_\alpha-u_\beta)}.
\tag{7}
\]

Equivalently, the classical Cauchy determinant identity gives the more concise formula

\[
\boxed{
\operatorname*{Res}_{\delta=0}V(w)
=\det_{1\leq\alpha,\beta\leq k}
\frac1{u_\alpha+s_\alpha-u_\beta}.
}
\tag{8}
\]

For clarity, set $x_\alpha=u_\alpha+s_\alpha$ and $y_\alpha=u_\alpha$. The Cauchy determinant is

\[
\det\frac1{x_\alpha-y_\beta}
=\frac{\prod_{\alpha<\beta}(x_\beta-x_\alpha)(y_\alpha-y_\beta)}
{\prod_{\alpha,\beta}(x_\alpha-y_\beta)}.
\]

Its diagonal denominator gives $\prod_\alpha s_\alpha$, while each cross pair gives precisely (5). Therefore the complete ordered partition residue is

\[
\boxed{
\operatorname*{Res}_{\delta=0}\mathcal I_\kappa
=\det_{\alpha,\beta}
\frac1{u_\alpha+s_\alpha-u_\beta}
\;\mathcal H_\kappa(w_{\alpha,j}=u_\alpha+j;a,b;m,t).
}
\tag{9}
\]

No train-permutation multiplicity or new factorial is inserted in (9). It is the residue for the chosen labeled train partition, in the coordinates (3), with the normalization convention already fixed in (2).

The Cauchy determinant is only the universal row interaction. The factor $\mathcal H_\kappa$ still contains the complete joint determinant quotient and source dependence. Equation (9) does not replace that factor by a product of one-train weights or assume a positive measure.

## Concatenation recurrence

The only possible pair-pole residues in (5) are

\[
\operatorname*{Res}_{d=t}F_{s,t}(d)=\frac{st}{s+t},
\qquad
\operatorname*{Res}_{d=-s}F_{s,t}(d)=-\frac{st}{s+t}.
\tag{10}
\]

After multiplication by the two internal factors $1/s$ and $1/t$, these become $\pm1/(s+t)$, exactly the internal factor of the concatenated train. At $d=t$, the length-$t$ train begins at $v$ and is followed by the length-$s$ train; at $d=-s$, the order is reversed. Every interaction with a third train combines to the interaction of the concatenated train, directly from the product definition in (5). The holomorphic factor in (9) is evaluated on the same merged set of row positions. It is symmetric in those positions, so row relabeling introduces no further scalar sign.

Consequently successive pure shifted-row residues close on disjoint consecutive trains, with (10) giving the local scalar orientation sign. An attempted attachment to an occupied interior row position has no remaining row-collision pole in the complete integrand. This statement concerns the residue algebra; changing contour coordinates or selecting a contour-crossing direction still requires retaining the corresponding differential orientation.

## Source operation and limit

The universal factor (8) is independent of $m,t,\kappa$. Both counting derivatives, the centered spatial difference, and subtraction of the time-zero coefficient therefore act on $\mathcal H_\kappa$ in (9). They preserve the absence of overlap poles away from the excluded row–source and bare dynamical divisors. Thus the overlap cancellation applies to the complete spin mark, including both source-contour families.

The result gives a local partition structure suitable for a contour expansion: pure shifted-row fusion produces trains, their universal interaction is a finite Cauchy determinant, and endpoint concatenation has the exact recurrence (10). The separate [vertical-chamber theorem](rational-vertical-chamber.md) now performs a complete finite deformation with its mixed source anchors, essential singularities, crossing multiplicities and ordered cutoffs retained. It does not assert separate convergence of individual improper residue families. Uniform cancellation estimates and an unbounded-time asymptotic remain open; no stationary KPZ limit follows from the local algebra alone.
