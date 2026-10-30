# A bounded discrete current map and a physical-current obstruction

Date: 2026-10-29. Status: analytic consequence of complete one-carrier absorption and the conserved scalar-charge tower, not independently reviewed. No numerical computation was performed.

For each fixed finite probe size $b$, the boundary transformation has an operator-norm analytic momentum symbol on the common anchored-pattern Hilbert space. Its derivative gives a bounded discrete continuity-current map for every canonically anchored invariant density. This is stronger than strong continuity on individual density vectors.

The bounded map and the existing scalar-charge tower imply that the physical XXX spin current has at least logarithmically divergent discrete Poisson response. It therefore does **not** satisfy a fixed-$b$ zero-momentum Fejér estimate of order $1/n$. Consequently any such estimate for the difference current $j_{D_a}$ has constants at least of order $\log a$. This is an obstruction to uniformity in $a$, not a counterexample to the fixed-$a$ difference-current criterion.

## Complete absorption and the left anchor

Write $\Theta=\theta_{b,0}$ and $\mathcal N_m=\mathcal M_{[m,\infty)}$. All Hilbert-space norms in this section are physical tracial $L^2$ norms. Let $E_m$ be conditional expectation onto $\mathcal N_m$ and

\[
\mathcal A_0=L^2(\mathcal N_0)\ominus L^2(\mathcal N_1),
\qquad P_0=E_0-E_1.
\tag{1}
\]

Thus $\mathcal A_0$ is the Hilbert space of Pauli patterns with leftmost occupied site zero. It contains no scalar vector.

The [complete absorption estimate](composite-carrier-gap.md#complete-one-carrier-absorption), equations (9)–(10), has constants independent of the length of the input interval and of spectator algebras. Together with $\Theta^{-1}=\mathsf R\Theta\mathsf R$, it implies

\[
\boxed{
\|(I-E_1)\Theta^{-1}A\|_2
\leq Cb^2e^{-(m-1)/(8b^2)}\|A\|_2,
\qquad A\in L^2(\mathcal N_m),\quad m\geq1.
}
\tag{2}
\]

Here is the support argument for (2). First take $A$ supported on $[m,R]$. The inverse finite train on $[1,R]$ gives an observable supported on those physical sites and the external auxiliary factor. Reflect the train so that its fresh absorption buffer has length $m-1$. The complete estimate bounds its distance from $\Theta^{-1}A\otimes I$ by the right side of (2), independently of $R$. Taking the normalized external auxiliary trace supplies an approximant in $L^2(\mathcal N_1)$ with no larger error. Conditional expectation minimizes the error among such approximants. Finally, finite-interval conditional expectations of $A$ extend the result to every $A\in L^2(\mathcal N_m)$. No operator-norm tail bound for arbitrary physical observables is used.

For $q\in\mathcal A_0$ and $A\in L^2(\mathcal N_m)$, unitarity and $q\perp L^2(\mathcal N_1)$ give

\[
|\langle A,\Theta q\rangle|
=|\langle(I-E_1)\Theta^{-1}A,q\rangle|
\leq Cb^2e^{-(m-1)/(8b^2)}\|A\|_2\|q\|_2.
\]

Therefore

\[
\boxed{
\|E_m\Theta P_0\|_{2\to2}
\leq\min\{1,Cb^2e^{-(m-1)/(8b^2)}\},
\qquad m\geq1.
}
\tag{3}
\]

This estimates the displacement of the *left anchor* uniformly over the entire anchored input Hilbert space. It follows from the inverse transformation's complete absorption; a tail estimate for one carrier spin alone would not establish it.

## An analytic momentum symbol

Let $P_\ell=E_\ell-E_{\ell+1}$ for $\ell\geq0$, and define operators from $\mathcal A_0$ to itself by

\[
K_\ell=\tau_{-\ell}P_\ell\Theta\big|_{\mathcal A_0}.
\tag{4}
\]

Right causality gives $\Theta\mathcal A_0\subseteq L^2(\mathcal N_0)$. The tracial mean remains zero, so the orthogonal anchor decomposition and (3) yield

\[
\Theta q=\sum_{\ell\geq0}\tau_\ell K_\ell q,
\qquad
\|K_\ell\|\leq\min\{1,Cb^2e^{-(\ell-1)/(8b^2)}\}
\quad(\ell\geq1).
\tag{5}
\]

In the convention that $\tau_\ell$ acts by $e^{ik\ell}$ in a momentum fiber, its symbol is

\[
\boxed{
U_b(k)=\sum_{\ell\geq0}e^{ik\ell}K_\ell.
}
\tag{6}
\]

The series converges in operator norm, and is holomorphic for $|\operatorname{Im}k|<1/(8b^2)$. For real $k$, it is the unitary momentum-fiber action of $\Theta$. One way to justify the identification is to Fourier-transform the orthogonal translate decomposition on local patterns. Equality holds almost everywhere by the physical direct integral; norm continuity and the unitary identities extend it to every real momentum.

For every fixed nonnegative integer $p$,

\[
\sup_{k\in\mathbb R}\|\partial_k^pU_b(k)\|
\leq\sum_{\ell\geq0}\ell^p\|K_\ell\|<\infty
\tag{7}
\]

with the $p=0$ term at $\ell=0$ understood normally. In particular put

\[
M_b=\sum_{\ell\geq1}\ell\|K_\ell\|.
\]

The contractive exponential envelope in (5), split at $\ell\asymp b^2\log(2b)$, gives the sufficient bound

\[
M_b\leq Cb^4[\log(2b)]^2.
\tag{8}
\]

The precise power in (8) is not needed below: the probe $b$ stays fixed.

## A canonical discrete current

Let $q\in\mathcal A_0$ be an invariant zero-momentum density, $U_b(0)q=q$. For a local or exponentially quasilocal such density, define

\[
c_q=\sum_{\ell\geq1}\sum_{r=0}^{\ell-1}\tau_rK_\ell q.
\tag{9}
\]

The series converges in every momentum fiber by (5), uniformly in momentum. Direct telescoping gives an exact physical density identity

\[
\boxed{
\Theta q-q=(\tau_1-I)c_q,
\qquad
\sup_k\|c_q(k)\|_k\leq M_b\|q\|_0.
}
\tag{10}
\]

The cancellation of the nontranslated term in (9) is precisely $\sum_\ell K_\ell q=q$. Thus (10) is the current of the full discrete evolution, rather than its invariant projection. The map extends by continuity to the invariant subspace of $U_b(0)$.

For an integer moving frame $\Psi=\tau_{-v}\Theta$, the same telescoping construction uses the displacements $\ell-v$, with oriented finite sums when these are negative. It gives

\[
\boxed{
\Psi q-q=(\tau_1-I)c_q^{\mathrm{mov}},
\qquad
\sup_k\|c_q^{\mathrm{mov}}(k)\|_k
\leq(M_b+|v|)\|q\|_0.
}
\tag{11}
\]

The bound for the translation correction uses unitarity of $U_b(k)$; one need not replace it by the absolute sum of all $K_\ell$.

For each fixed quasilocal input, the constructed current retains exponential physical $L^2$ tails, after reducing the positive decay exponent if necessary. To see this, truncate the input range, use the original forward complete absorption estimate to truncate $\Theta q$, and then use (5) for the anchor sums in (9). Each operation introduces only finitely many polynomial range factors. This fixed-input locality suffices for the product argument below; no uniform large-target locality assertion is required.

## A discrete product bound

Fix $b$ and an integer $v$, and let $U=\Psi(0)=U_b(0)$. Physical translations are the identity in the zero-momentum quotient, so the choice of $v$ does not change this unitary. Let $q$ be a fixed centered Hermitian SU(2)-scalar transfer-charge density, canonically anchored. The [fused-phase identity](two-carrier-current-gauge.md#exact-fused-phase-primitive) implies $Uq=q$. Set

\[
C_q=\|q\|_0^2,
\qquad
A_q=\sum_{x,y}\tau\!\left(j_{H,0}^z\frac{\{S_x^z,q_y\}}2\right).
\tag{12}
\]

The complete contact is absolutely convergent for each fixed exponentially quasilocal charge.

For a real separation profile $f$, use the susceptibility density

\[
F_f=\sum_r f_r\frac{\{S_r^z,q_0\}}2.
\tag{13}
\]

Take $f_r=F(\varepsilon r)$, with $F$ a fixed smooth decaying profile satisfying $F(0)=1$. The discrete continuity equations for $S^z$ and $q$ give $(U-I)F_f$ as a sum with the discrete derivative of $f$. Away from the fixed contact region, product-trace factorization, the vanishing scalar–vector pairings, and (11) give

\[
\begin{aligned}
\|F_f\|_0^2&\leq C C_q\varepsilon^{-1}+o_q(\varepsilon^{-1}),\\
\|(U-I)F_f\|_0^2&\leq C_b C_q\varepsilon+o_q(\varepsilon),\\
\langle j_H^z,F_f\rangle_0&\longrightarrow A_q.
\end{aligned}
\tag{14}
\]

The second bound follows by a triangle inequality between the two product-current terms. The discrete spin current has a fixed bounded fiber norm by (11), while the scalar current norm is at most $(M_b+|v|)\sqrt{C_q}$. Hence the constants multiplying the displayed leading terms depend on $b,v$, but not on the selected charge. For each fixed charge the contact corrections are lower order. Finite-range truncation followed by removal of the exponential tail justifies (14), as in [the conserved-charge product construction](conserved-charge-dressing.md#general-conserved-scalar-family). The charge is fixed before $\varepsilon\downarrow0$.

The positive-operator variational inequality therefore proves

\[
\boxed{
\liminf_{\varepsilon\downarrow0}
\varepsilon\left\langle j_H^z,
[\varepsilon^2+(I-U)^*(I-U)]^{-1}j_H^z\right\rangle_0
\geq c_b\frac{|A_q|^2}{C_q}.
}
\tag{15}
\]

Every fixed finite linear combination of scalar charges is admissible. The [sparse auxiliary tower](conserved-charge-dressing.md#divergent-static-capacity) supplies charges with $|A_q|^2/C_q\to\infty$. Consequently

\[
\boxed{
\varepsilon\left\langle j_H^z,
[\varepsilon^2+(I-U_b(0))^*(I-U_b(0))]^{-1}j_H^z\right\rangle_0
\longrightarrow+\infty.
}
\tag{16}
\]

This is a thermodynamic-first statement in the zero-momentum susceptibility Hilbert space. No physical-time relaxation estimate or Bethe completeness assumption enters it.

## A quantitative logarithmic lower bound

The tower can grow with the spectral scale without changing the preceding current map. Let $q^{(N)}$ be the canonically anchored odd part of the sum of the charges with auxiliary sizes $\{2^j:0\leq j<N\}$, and write $A=2^{N-1}$. The established estimates are

\[
\|q^{(N)}\|_0^2\leq5N/4,
\qquad A_{q^{(N)}}\geq N/16,
\qquad
\|q^{(N)}_r\|_2\leq CN e^{-r/(8A^3)}.
\tag{16a}
\]

Here $q^{(N)}_r$ is the exact-span-$r$ anchored component; the last estimate follows from [the quantitative tower range bound](field-drude-bound.md#quantitative-charge-input).

For this specific family there is also a direct operator bound on each span increment. Before odd reflection projection the canonical density is

\[
q_{a,0}=\frac1{2a}\boldsymbol\sigma_0\cdot\boldsymbol B_{a,a;1},
\qquad\|q_{a,0}\|_{\rm op}\leq3/4.
\]

Its exact-span increment is a difference of two physical conditional expectations, so has operator norm at most $3/2$. Reflecting a finite span and reanchoring it does not change that norm. Therefore

\[
\boxed{
\|q^{(N)}_r\|_{\rm op}\leq CN,
\qquad
\|q^{(N)}_{\leq R}\|_{\rm op}\leq CNR.
}
\tag{16b}
\]

This uses the [bounded explicit density](operator-density-bound.md), not a conversion from its Hilbert–Schmidt norm and not operator-norm summability of the full canonical odd density.

The discrete current construction preserves exponential $L^2$ range tails up to polynomial prefactors, with constants uniform over this tower at fixed $b$. A concrete truncation makes the required statement transparent. Retain input spans $r\leq R$, anchor displacements $\ell\leq R$, and truncate the transformed input at physical endpoint $2R$. In (9) there are at most $O(R^3)$ input-span, anchor, and antiderivative terms. Conditional expectations, translations, and $\Theta$ preserve or contract operator norm; each retained term is bounded by $CN$ using (16b). Thus the truncated current has operator norm at most $C_bNR^3$ and range $O(R)$. The omitted input spans are controlled by (16a) and the bounded current map. The omitted anchors are controlled by (5). For the transformed-input truncation, every retained input has a fresh right buffer of length at least $R$, so complete absorption gives an exponentially small error independent of its span. The resulting $L^2$ and fiber errors, including any fixed number of range moments, are bounded by

\[
C_bN(1+A+R)^m e^{-c_bR/A^3}
\tag{16c}
\]

for some fixed finite $m$, after reducing $c_b>0$. The same assertion holds for $\Psi q^{(N)}$. Use differences of these explicit finite-range approximants as the tail increments: their operator norms are polynomially bounded because both approximants are, while their $L^2$ norms are bounded by the sum of the two approximation errors. They need not be conditional-expectation increments of an unbounded full current. To pass from a physical tail bound to a fiber bound, use the elementary support estimate $\|X\|_k\leq C\sqrt L\|X\|_2$ on an interval of length $L$; summing the exponential increment envelope introduces only another polynomial. The moving translation adds a fixed number of sites.

Use the full, exactly conserved densities in (13), and choose $f$ equal to one on $|r|\leq12R$, decreasing exponentially on scale $\varepsilon^{-1}$ outside the plateau. Then

\[
\sum_rf_r^2\leq C(R+\varepsilon^{-1}),
\qquad
\sum_r|f_{r+1}-f_r|^2\leq C\varepsilon.
\tag{16d}
\]

For the truncated scalar density, split the product into $|r|\leq12R$ and its complement. The separated-cluster norm on the complement is bounded by $CN\|f\|_{\ell^2}^2$. In the contact part there are $O(R)$ terms, their joint support has length $O(R)$, and each term has operator norm at most $CNR$. The elementary support bound consequently gives the sufficient, deliberately coarse estimate $CN^2R^5$ for its squared susceptibility norm.

Every nonzero profile gradient is outside the contact region of all truncated factors. The exact product-continuity identity and (11) therefore bound its squared norm by $C_bN\varepsilon$, by the same separated-cluster Fourier factorization as in (14). The source contact equals the complete contact of the truncated scalar density, since the plateau contains all of its overlaps with the local physical current.

The full-density errors in these statements are bounded by an expression of the form

\[
C_bN^{m'}(1+A+R)^{m'}\varepsilon^{-m'}
e^{-c_bR/A^3}
\tag{16e}
\]

with one fixed finite exponent $m'$. For clarity, no dimension estimate is hidden in this assertion. Expand the input density into its exact spans and the transformed density and current into differences of the finite-range approximants just constructed. Use (16a)–(16c). In each product one factor is the local spin or the fixed-$b$ bounded spin current; when both increments are present, (16b) and the polynomial operator bounds for the approximants supply the other factor. Bound the product in either orientation and take the smaller bound, so at least one exponential increment factor remains in every double tail sum. A product supported on two intervals has susceptibility norm at most the square root of their total span times its physical $L^2$ norm. Summing over the profile or its discrete derivative costs only polynomial moments of $R+\varepsilon^{-1}$, while the exponential increment sum costs polynomial moments of $A^3$. These are finitely many polynomial sums, giving (16e). Thus the full continuity identity is retained throughout; no truncated density is declared conserved.

Now choose

\[
N=1+\left\lfloor\frac{\log_2(1/\varepsilon)}{100}\right\rfloor,
\qquad A\leq\varepsilon^{-1/100},
\qquad R=\lceil\varepsilon^{-1/10}\rceil.
\tag{16f}
\]

Then $R/A^3\geq\varepsilon^{-7/100}$, so (16e) is smaller than every prescribed power of $\varepsilon$. This makes the unknown but fixed polynomial exponents harmless. Also $\varepsilon N R^5\to0$. The actual full trial consequently obeys

\[
|\langle j_H,F_f\rangle_0|\geq cN,
\qquad
\|F_f\|_0^2\leq C[N\varepsilon^{-1}+N^2R^5],
\qquad
\|(I-U)F_f\|_0^2\leq C_bN\varepsilon.
\tag{16g}
\]

Resolvent Cauchy–Schwarz gives the quantitative strengthening of (16):

\[
\boxed{
\varepsilon\left\langle j_H,
[\varepsilon^2+(I-U_b(0))^*(I-U_b(0))]^{-1}j_H\right\rangle_0
\geq c_b\log(1/\varepsilon)
}
\tag{16h}
\]

for all sufficiently small $\varepsilon>0$. The cutoff exponents in (16f) are conservative choices, not transport exponents.

## Consequence for the Fejér constant

For a unitary $U$ and a vector $J$, a bound

\[
\left\|\frac1n\sum_{r=0}^{n-1}U^rJ\right\|^2\leq\frac Cn
\tag{17}
\]

for every $n\geq2$ implies boundedness as $\varepsilon\downarrow0$ of

\[
\varepsilon\langle J,[\varepsilon^2+(I-U)^*(I-U)]^{-1}J\rangle.
\tag{18}
\]

There is an exact positive comparison. With

\[
F_n(J)=n\left\|\frac1n\sum_{r=0}^{n-1}U^rJ\right\|^2,
\qquad
P_J(\rho)=\int\frac{1-\rho^2}{|1-\rho e^{i\vartheta}|^2}
\,\mu_J(d\vartheta),
\]

direct geometric summation gives

\[
P_J(\rho)=\frac{(1-\rho)^2}{\rho}
\sum_{n\geq1}\rho^n nF_n(J),\qquad0<\rho<1.
\tag{18a}
\]

The coefficients are nonnegative and sum to one. Moreover, with
$\varepsilon=(1-\rho)/\sqrt\rho$,

\[
P_J(\rho)=\frac{1+\rho}{\sqrt\rho}\,
\varepsilon\langle J,
[\varepsilon^2+(I-U)^*(I-U)]^{-1}J\rangle.
\tag{18b}
\]

Thus a uniform bound on $F_n$ bounds (18). The omitted $n=1$ term in (17) is harmless: its value is $\|J\|^2$. Equation (16) proves

\[
\boxed{
\sup_{n\geq2}n\left\|\frac1n\sum_{r=0}^{n-1}
U_b(0)^rj_H^z\right\|_0^2=+\infty.
}
\tag{19}
\]

Now set $J_a=j_{D_a}=j_H-j_{K_a}$ with the normalization in [the difference-current criterion](difference-current-fejer.md). The [exact corrected-current covariance](mixed-current-source-gram.md#exact-corrected-current-covariance) proves

\[
\|J_a-j_H\|_0^2=O(\log a/a^2)\longrightarrow0.
\tag{20}
\]

Define the possibly infinite optimal zero-momentum constant

\[
\mathfrak C_{a,b}
=\sup_{n\geq2}n\left\|\frac1n\sum_{r=0}^{n-1}
U_b(0)^rJ_a\right\|_0^2.
\tag{21}
\]

For each fixed $n$, the averaging operator is a contraction and (20) gives convergence to the corresponding physical-current average. Equation (19), followed by this fixed-$n$ limit, proves

\[
\boxed{\mathfrak C_{a,b}\longrightarrow+\infty\qquad(a\to\infty).}
\tag{22}
\]

There is also an exact finite-$a$ comparison. Set

\[
\kappa_a^2=\|j_{K_a}\|_0^2
=\frac{t_a(2a^2-1)}{4a^4\gamma_a^2},
\qquad
t_a=\frac13\left(2H_{2a-1}-1+\frac1{2a}\right).
\tag{23}
\]

The square root of the positive Poisson weight defines a seminorm. Its operator norm squared is $(1+\rho)/(1-\rho)$. The reverse triangle inequality gives

\[
\boxed{
P_{J_a}(\rho)\geq
\left[\sqrt{P_{j_H}(\rho)}
-\kappa_a\sqrt{\frac{1+\rho}{1-\rho}}\right]_+^2.
}
\tag{24}
\]

Choose $\rho=1-a^{-1}$. Equations (16h), (18b), and (23) give

\[
P_{j_H}(1-a^{-1})\geq c_b\log a,
\qquad
(2a-1)\kappa_a^2=O(\log a/a).
\]

The $n=1$ weight in (18a) is exactly $(1-\rho)^2$, so more precisely

\[
P_{J_a}(\rho)
\leq(1-\rho)^2\|J_a\|_0^2
+[1-(1-\rho)^2]\mathfrak C_{a,b}.
\tag{24a}
\]

Equations (24)–(24a) are an explicit finite-parameter lower bound on $\mathfrak C_{a,b}$, without an endpoint ambiguity from $n=1$. At $\rho=1-a^{-1}$, the response is at least $c_b'\log a$, whereas the $n=1$ contribution is $O(a^{-2})$ by (20). Consequently

\[
\boxed{\mathfrak C_{a,b}\geq c_b'\log a\qquad(a\ \text{sufficiently large}).}
\tag{25}
\]

The same product argument supplies a necessary test for any fixed quasilocal spin-vector source $J$: only its contact numerator changes. In the extended sense,

\[
\max\left\{\|J\|_0^2,
\sup_{n\geq2}n\left\|n^{-1}\sum_{r<n}U_b(0)^rJ\right\|_0^2\right\}
\geq c_b\sup_q\frac{|A_J(q)|^2}{\|q\|_0^2},
\tag{26}
\]

where $q$ ranges over fixed admissible invariant scalar charges and
$A_J(q)=\sum_{x,y}\tau(J_0\{S_x^z,q_y\}/2)$.
Thus a finite difference-current Fejér constant forces boundedness of this complete scalar-charge contact functional. The contact is a three-point susceptibility; a signed one-carrier overlap does not substitute for it.

Any momentum-uniform difference-current estimate covering every $n\geq2$ must therefore use constants at least of order $\log a$. In particular the bounded-constant option in the diagonal condition of the difference-current note is unavailable. Its sufficient condition $C_{a_\delta,b}/L_\delta\to0$ would require $L_\delta/\log a_\delta\to\infty$ if it uses such global constants.

The supremum over all $n$ matters. Neither (22) nor (25) proves that $\limsup_{n\to\infty}n\|n^{-1}\sum_{r<n}U_b(0)^rJ_a\|^2$ grows with $a$. The obstruction may be concentrated at intermediate iteration scales; the choice $1-\rho=a^{-1}$ tests scales of order $a$. A bound uniform only for $n\geq N(a)$, or directly at the selected critical iteration scale, remains a possible weaker route. The present result does not rule out every microscopic-to-classical diagonal, and does not disprove the fixed-$a$ difference-current criterion.
