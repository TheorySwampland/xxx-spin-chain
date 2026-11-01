# A conditional roof bound for the actual pulse response

Date: 2026-11-01. Status: proved return-operator inequality and polynomial-horizon reduction; the required actual rapid-return flux estimate remains unproved. Saved at the requested quota stop. No numerical computation was performed.

The stationary pulse construction can use a polynomial horizon in the shell index instead of a power of the inverse current scale. This reduces the number of neighboring transfers needed for a no-return estimate from exponentially many to polynomially many. An explicit bound on the stationary flux of rapid returns would then prove that the ordinary chiral Abel current has finite variance.

The finite-variance conclusion below is conditional. The controlled adjacent crossover preserves direction and transports the background, but the required growing sequence of seam-to-seam estimates has not been proved. A separate suspension example shows why stationarity, finite diagonal pulse energy, and the existing \(L^p\) decay do not replace that geometric estimate.

The resumed [actual pulse-return theorem](actual-pulse-return-bound.md) subsequently proves the required geometric and flux estimate for the selected chain, closing this conditional implication. The abstract suspension example remains a valid restriction on using only the weaker inputs of this note.

## A positive return inequality

Let \(P\) be an invertible return map preserving its finite incoming flux measure \(\nu\), with roof \(\tau>0\). Write
\[
S_m(x)=\sum_{j=0}^{m-1}\tau(P^jx),
\qquad
T_\eta h=e^{-\eta\tau}h\circ P.
\]
Assume the forward and backward return times diverge, as they do for the locally finite stationary entry process. For a pulse mark \(J_\eta\), let
\[
H_\eta(x)=\sum_{m\geq0}e^{-\eta S_m(x)}J_\eta(P^mx),
\qquad
\tau_-(x)=\tau(P^{-1}x).
\tag{1}
\]

The positive weights
\[
e^{-\eta S_m(x)}[1-e^{-\eta\tau(P^mx)}]
\]
sum to one. Weighted Cauchy–Schwarz, followed by the change of variables \(y=P^mx\), gives

\[
\boxed{
\int(1-e^{-2\eta\tau_-})|H_\eta|^2\,d\nu
\leq
2\int\frac{|J_\eta|^2}{1-e^{-\eta\tau}}\,d\nu.
}
\tag{2}
\]

For the last step, the backward sum is at most two:
\[
\sum_{m\geq0}e^{-\eta S_m^-(y)}
[1-e^{-2\eta\tau(P^{-m-1}y)}]\leq2.
\]
This follows from \(1-e^{-2x}\leq2(1-e^{-x})\) and telescoping. Finite sums prove the inequality first; monotone domination gives the same statement when an integral is infinite.

If \(A(x)=\int|j_x(t)|\,dt\) is the absolute pulse impulse, then \(|J_\eta|\leq A\). Combining (2) with the exact flow-tube formula from [the stationary pulse note](stationary-current-pulse.md) yields

\[
\boxed{
\|\text{future-entry part of }Q_\eta p\|_2^2
\leq
\int\left(\eta+\frac1\tau\right)A^2\,d\nu.
}
\tag{3}
\]

Here \(\eta/(1-e^{-\eta\tau})\leq\eta+\tau^{-1}\) was used. No independence, renewal law, or unweighted return spectral gap is assumed.

The inequality can be applied separately to each shell's own first-return map. Summing the resulting \(L^2\) norms controls the full current without replacing the superposed return roof by an artificial independent one.

## Polynomial pulse horizon

Keep the shell scale and initial geometry of the stationary pulse construction:
\[
\epsilon_n=2^{-n},\qquad
E_n=\{\epsilon_n^{-1}\leq|g|<2\epsilon_n^{-1}\},
\qquad b_n=n^{-K_0},\quad K_0>1.
\]

Its actual local comparison, flux, and pulse estimates have constants
\(C_n\leq Cn^M\) for some finite \(M\), after \(K_0\) is fixed. Choose

\[
\boxed{
T_n=n^A,\qquad h_n=\epsilon_n n^A,\qquad A>M+2.
}
\tag{4}
\]

These horizons lie below the allowed rescaled comparison time
\(c_n\epsilon_n^{-1/2}\) for all sufficiently large \(n\), since every \(c_n^{-1}\) grows only polynomially.

Define each pulse by the same first-entry age rule, now stopped at \(h_n\). The proved residence and flux estimates give

\[
\|r_n\|_2^2
\leq Cn^M(n^{-A}+\epsilon_n n^A),
\]

\[
\int A_n^2\,d\nu_n
\leq Cn^M\epsilon_n\log(e+n),
\qquad
\nu_n(1)\leq Cn^M\epsilon_n.
\tag{5}
\]

The late-age remainder is summable, and the bad exterior-geometry contribution is still bounded by \(C\sum n^{-K_0}\). Thus the actual decomposition \(g=r+\sum p_n\), with \(r\in L^2\), remains valid. Initial pulse overhangs remain summable as well; their bounds are at most a polynomial in \(n\) times \(\eta^2\epsilon_n^2\).

The source of pulse \(n\) is zero outside \(E_n\), so it has the exact amplitude bound \(2/\epsilon_n\), independently of the larger comparison constants.

## A sufficient actual rapid-return flux estimate

Let \(\tau_n\) be the time from an incoming entry in \(D_n\) to the next incoming entry into that same domain. The pulse's support length is at most its first exit time \(\ell_n\), and
\[
\ell_n\leq\tau_n,\qquad
A_n\leq\frac2{\epsilon_n}\min(\ell_n,h_n).
\tag{6}
\]

Consider the additional condition

\[
\boxed{
\nu_n(\tau_n<h_n)
\leq C\epsilon_n n^{-q},
\qquad q>A+2.
}
\tag{7}
\]

This is a stationary flux estimate for the actual first-return process. It is not proved in this note.

On the complementary event, equations (4)–(5) give
\[
\int_{\{\tau_n\geq h_n\}}\frac{A_n^2}{\tau_n}\,d\nu_n
\leq Cn^{M-A}\log(e+n).
\]
On the rapid-return event, (6) gives
\[
\frac{A_n^2}{\tau_n}
\leq\frac4{\epsilon_n^2}\min(\ell_n,h_n)
\leq\frac4{\epsilon_n}n^A.
\]
Therefore (7) implies

\[
\boxed{
\int\frac{A_n^2}{\tau_n}\,d\nu_n
\leq C\left[n^{M-A}\log(e+n)+n^{A-q}\right].
}
\tag{8}
\]

This step handles arbitrarily short return roofs. No additional negative roof moment is needed on the exceptional set.

The square roots of both terms in (8) are summable because
\(A>M+2\) and \(q>A+2\). Equation (3), the diagonal mark estimate in (5), and the initial-overhang estimate consequently prove the conditional conclusion

\[
\boxed{
\text{If (7) holds, then }
Q_\eta^B g\in L^2
\text{ for every }\eta>0,\qquad
\sup_{0<\eta\leq1}\|Q_\eta^B g\|_2<\infty.
}
\tag{9}
\]

The same summable shell bounds make the high-shell \(L^2\) tail uniform in \(0<\eta\leq1\). Every fixed finite sum of pulse shells is bounded. The averaged fixed remainder \(Q_\eta r\), with \(r\in L^2\), is uniformly \(L^2\)-integrable by bounded approximation and contraction. Hence the entire family in (9) is uniformly \(L^2\)-integrable.

The proved [ordinary cross-current \(L^p\) decay](quantitative-cross-current.md) would then imply the stronger conditional conclusion

\[
\boxed{
\|Q_\eta^B g\|_2\longrightarrow0
\quad\text{as }\eta\downarrow0.
}
\tag{10}
\]

This uses convergence in probability plus uniform integrability. It does not claim a power rate for the \(L^2\) norm.

## Relation to the actual crossover

The [adjacent-gap transfer](adjacent-gap-transfer.md) and [crossover flux calculation](crossover-flux-law.md) supply relevant local input:

* At a regular, nonresonant crossover, the leading invariant \(C=h+i\ell\) and canonical momentum \(P=(h,-\ell)\) are transmitted, so the longitudinal direction is preserved.
* The emitted background spin is the next untouched background spin to leading order. The background is transported, rather than replaced by fresh independent data.
* On compact retained sets, the crossover comparison has a positive power of \(\epsilon\), with logarithmic factors, and its stationary flux has explicit small-set bounds for exterior degeneracy and \(h\) near zero.

For example the local crossover balance permits an error of order
\(\epsilon^{1/3}\log^2(1/\epsilon)\) at one convenient overlap choice, before polynomial cutoff constants. The coarea estimate has leading density proportional to \(\epsilon |h|/|C|^2\); a near-zero-\(h\) interval of width \(h_0\) has flux bounded by
\(C\epsilon h_0^2+C\epsilon^{3/2}h_0\).

With (4), only polynomially many neighboring transfers can be relevant before the horizon \(h_n=\epsilon_n n^A\). Later-transfer regularity cutoffs may therefore be chosen as \(n^{-K_1}\), with \(K_1\) much larger than the initial \(K_0\). Their comparison constants remain polynomial and can be beaten by the positive power of \(\epsilon_n\). Flux transport through actual exits permits union bounds without independence.

These observations specify a plausible route to (7), but do not establish it. The missing theorem must propagate the seam-to-seam matching and background margins through the required growing number of transfers, and prove that a return to the original shell at the original bond before \(h_n\) lies in a flux-small exceptional set. Fixed finitely many sign-preserving crossovers are insufficient. No arbitrary repeated-transfer uniformity is assumed in (9).

## Why the abstract pulse inputs alone do not close the response

A simple suspension model shows the limitation of a proof using only finite entry flux, finite diagonal marks, and positive-power \(L^p\) decay. It is not a model of the spin chain.

Take a section
\[
\Sigma=(0,1)\times\mathbb T,\qquad
P(\tau,\phi)=(\tau,\phi+\tau^5),\qquad
d\nu=2\,d\tau\,\frac{d\phi}{2\pi},
\]
with roof \(\tau\). Its suspension probability measure is
\[
d\mu=2\,d\tau\,\frac{d\phi}{2\pi}\,ds,\qquad 0\leq s<\tau.
\]
Define the continuous phase \(\Theta=\phi+\tau^4s\) and current
\[
g=\tau^{-1}\cos\Theta.
\tag{11}
\]
The suspension flow advances \(\Theta\) at frequency \(\tau^4\). Each return interval is one pulse, of duration \(\tau\), with absolute impulse at most one. The total flux is two and every diagonal mark moment is finite. On the shell \(\tau\asymp\epsilon_n\), its flux is \(O(\epsilon_n)\), while its bulk mass is \(O(\epsilon_n^2)\). The current has a weak second-moment tail.

For every \(1<p<2\), direct integration gives
\[
\|Q_\eta g\|_p^p
=C_p\int_0^1
\tau^{1-p}
\left(\frac{\eta^2}{\eta^2+\tau^8}\right)^{p/2}d\tau
\asymp\eta^{(2-p)/4}.
\]
Hence

\[
\boxed{
\|Q_\eta g\|_p\asymp
\eta^{(2-p)/(4p)}\longrightarrow0,
\qquad
\|Q_\eta g\|_2=\infty
\quad\text{for every }\eta>0.
}
\tag{12}
\]

The second assertion is the divergence of
\(\int_0^1\tau^{-1}\eta^2/(\eta^2+\tau^8)\,d\tau\).
The current has zero invariant conditional mean. Its \(L^p\) decay is at least as strong as the exponent in the cross-current theorem, but its roof is \(\tau\asymp\epsilon_n\), so it violates (7) for every polynomial horizon in (4).

One can also add a second commuting time direction on the same suspension torus that advances \(\Theta\) at frequency \(\tau^{-1}\). The integrated current in that direction is then bounded by two. Thus finite variance of a regularization in the other time direction alone does not eliminate the coherent short-roof mechanism either.

The example supplies no counterexample to (7) for the actual chain. Its purpose is to isolate the needed additional geometric content: short returns must be controlled with their flux and their marks, rather than inferred from deterministic-time stationarity or one-point \(L^p\) convergence.

## Stopping point

The proved contributions are the positive inequality (2)–(3), the valid polynomial-horizon pulse decomposition, and the conditional closure theorem (7)–(10). The actual many-transfer rapid-return flux bound (7) remains missing. The adjacent crossover is useful local evidence, but it has not yet supplied that bound. No finite-variance perpendicular current or KPZ profile is claimed.
