# Stationary flux into a defective buffer

Date: 2026-11-01. Status: exact joint crossing law and flow-transport bound, not independently reviewed. No numerical computation was performed.

A distant buffer can fail during the short life of a tracked singular defect. Its failure probability cannot be read from independent initial spins at a stopping time. There is instead an exact stationary joint flux: a remote gap crosses its cutoff while a second small gap is present. This flux can be transported back to an originating section, provided the tracking construction controls the multiplicity of that map.

The result supplies a quantitative estimate for an actual dynamical bad event. The remaining geometric obligations are stated explicitly; a full no-return theorem is not asserted here.

## Exact remote crossing law

Use the selected stationary chiral chain and put

\[
d_j=\frac{1+n_j\cdot n_{j+1}}2\in(0,1),
\qquad e_j=-\log d_j.
\tag{1}
\]

At every deterministic time the spins are iid uniform. Let $\nu_{j,b}^{\downarrow}$ be the stationary flux measure for downward crossings of $d_j=b$. The [current-crossing calculation](current-crossing-intensity.md) gives, for almost every $b\in(0,1)$,

\[
\nu_{j,b}^{\downarrow}(1)
=\frac{\kappa\pi}{4}\sqrt{b(1-b)}.
\tag{2}
\]

The crossing density depends only on $n_{j-1},n_j,n_{j+1},n_{j+2}$. Indeed $\mathsf B e_j=\kappa\sqrt{d_j^{-1}-1}\operatorname{Re}Z_j$, where $Z_j$ is the difference of the two exterior stereographic variables.

If $|i-j|\geq3$, the two spins defining $d_i$ are disjoint from those four spins. Thus, for every $0\leq a\leq1$,

\[
\boxed{
\nu_{j,b}^{\downarrow}(d_i\leq a)
=a\frac{\kappa\pi}{4}\sqrt{b(1-b)}.
}
\tag{3}
\]

This is an exact flux factorization. It retains the exterior bias of the crossing bond; independence is used only between disjoint sets of spins at the same time.

For completeness, multiply the level-integrated coarea identity for $e_j$ by $\mathbf1_{\{d_i\leq a\}}$. Its expectation factors because $d_i$ is uniform and independent of the local energy and its velocity. The resulting density is $a$ times the one in the crossing note. A countable dense set of $a$ and monotone extension permit one common full-measure set of $b$ for all $a$. Changing from $e_j$ to $d_j$ does not multiply the crossing count by a Jacobian; the count concerns the same level surface. This proves (3).

For a finite set $\mathcal P$ of ordered pairs $(i,j)$ with $|i-j|\geq3$, let $\Gamma$ be the union of these bad crossing sections, each restricted by $d_i\leq a$. Counting different output labels separately gives

\[
\boxed{
\nu_\Gamma(1)
\leq |\mathcal P|\,a\frac{\kappa\pi}{4}\sqrt b.
}
\tag{4}
\]

No decorrelation in time enters this estimate.

## Transport from an originating section

Let $\Sigma$ be a stationary incoming section for the same flow, with flux measure $\nu_\Sigma$. Let $E\subset\Sigma$ be a set of initial entries, and suppose a measurable stopping rule sends each $x\in E$ to a finite transverse crossing

\[
\Psi(x)=G_{\sigma(x)}x\in\Gamma.
\tag{5}
\]

Assume this labeled hitting map has multiplicity at most $m$: an output crossing has at most $m$ originating entries in $E$. Stationary flux transport then gives

\[
\boxed{
\nu_\Sigma(E)\leq m\nu_\Gamma(1)
\leq \frac{\kappa\pi}{4}m|\mathcal P|a\sqrt b.
}
\tag{6}
\]

The transport statement follows by partitioning into injective local flow tubes. On a tube, invariant probability measure is elapsed time times section flux. Translating the tube to its hitting section preserves that measure and hence preserves the transverse flux. Summing injective pieces charges each output point at most $m$ times. Equivalently one may use the same flow-tube disintegration as in [the stationary pulse construction](stationary-current-pulse.md). Tangential or nontransverse exceptional sets must be excluded or controlled by the proposed stopping construction; (6) is not a claim about arbitrary stopping times.

A bounded stopping horizon is not needed in (6), and no factor equal to that horizon is introduced. Its role in an application is to bound the possible output locations and the multiplicity.

## Shell arithmetic

Suppose an $\epsilon_n=2^{-n}$ defect is tracked up to its first failure. At a remote buffer failure assume the still-tracked defect makes one bond satisfy

\[
d_i\leq a_n=C\epsilon_n n^{B},
\tag{7}
\]

and the failed buffer bond crosses $d_j=b_n$, with $|i-j|\geq3$. This detection threshold includes the leading adjacent crossover, whose two small gaps have size $O(\epsilon_n)$; a single isolated defect has a smaller gap of order $\epsilon_n^2$.

If the available pair labels and the hitting multiplicity satisfy

\[
|\mathcal P_n|\leq Cn^D,
\qquad m_n\leq Cn^E,
\qquad b_n\asymp n^{-K},
\tag{8}
\]

then (6) gives the actual incoming failure-flux bound

\[
\boxed{
\nu_{\Sigma_n}(E_n^{\rm buffer})
\leq C\kappa\epsilon_n n^{B+D+E-K/2}.
}
\tag{9}
\]

Hence any prescribed $\epsilon_n n^{-q}$ bound follows by choosing $K>2(B+D+E+q)$. One can choose the cutoff inside $[n^{-K},2n^{-K}]$ in the full-measure set where the coarea formula holds. Its polynomially small size is compatible with the exponentially small defect errors in [the quantitative root estimate](quantitative-defect-root.md).

For an injective first-failure map, $m_n=1$. One way to establish injectivity is a deterministic good-trajectory statement that forbids another originating entry before the first failure: two origins mapped to the same output would lie on the same orbit, with the later origin preceding the earlier one's failure. This argument requires that the stopping rule and tracked labels be consistent under such a restart. It must be verified for the actual tracking construction.

## Application boundary

The [initial crossover flux estimate](initial-crossover-flux.md) controls irregularity already present at the first section. Formula (9) addresses a different event: a distant buffer first becomes irregular while an identifiable defect remains nearby. It uses the actual full-chain crossing measure and therefore allows invasion from arbitrarily far away; no finite propagation speed is assumed.

To apply it to the [rapid-return criterion](pulse-return-roof.md), the deterministic construction must still provide: a persistent detectable small gap until first failure, polynomially many possible labels, controlled hitting multiplicity, and a decomposition placing every relevant remote loss of regularity on one of these sections. Near-defect failures, grazing crossings, and arbitrary relabelings are not covered automatically. Those obligations are geometric, rather than a missing assumption of fresh independence after stopping.
