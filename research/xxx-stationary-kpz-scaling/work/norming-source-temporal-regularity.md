# Near-quadratic temporal regularity of the norming source

Date: 2026-11-01. Status: analytic source estimate, not independently reviewed. No numerical computation was performed.

The positive direct-sum norming-source measure in [the thermodynamic source calculation](thermodynamic-norming-source.md) has a stronger temporal estimate than the first-moment bound recorded there. On a spectral band with $|\lambda|\asymp\Lambda$, its relative high-frequency tail is at most

\[
C\min\left\{1,\left(\frac{\kappa}{\Omega\Lambda}\right)^2
\log\left(e+\frac{\Omega\Lambda}{\kappa}\right)\right\}.
\tag{1}
\]

The thermodynamic limit is taken before increasing $\Lambda$. This estimate uses fractional moments of the actual norming velocity and the exact iid equilibrium law. It assumes no temporal mixing and no independence of distinct poles. It also supplies fractional temporal spectral moments of every order strictly below two. An evaluated truncated derivative energy diverges logarithmically, excluding a uniform full second temporal moment. The measure still belongs to a direct sum of overlapping source projections; the estimate does not identify it with the physical-spin spectral measure.

## Endpoint weight

Use the finite-ring notation of [the source calculation](thermodynamic-norming-source.md): the real poles are $\lambda_a$, the norming residue is $R_a=(w_a/2)(I+m_a\cdot\sigma)$, and

\[
\alpha_a=1-\frac{2(1+\lambda_a^2)}{Lw_a},
\qquad
g_{a,B}=\mathbf1_{\{\lambda_a\in B\}}\alpha_a m_a^z.
\tag{2}
\]

Both $\lambda_a$ and $\alpha_a$ are constants of the Ishimori time evolution. Set $d=1+n_{L-1}\cdot n_0$. For $0\leq q<2$, the product sphere law gives

\[
c_q:=\mathbb E d^{-q/2}
=\frac{2^{-q/2}}{1-q/2}.
\tag{3}
\]

The weighted source identity extends to every such exponent:

\[
\boxed{
\lim_{L\to\infty}
\mathbb E\left[d^{-q/2}\sum_a\alpha_a^2 f(\lambda_a)\right]
=\frac{c_q}{3\pi}\int_{\mathbb R}\frac{f(\lambda)}{1+\lambda^2}\,d\lambda
}
\tag{4}
\]

for smooth compactly supported $f$, and for bounded interval indicators multiplied by continuous functions. The latter follows by approximation using the same locally uniform density bound.

Here is the required extension of the endpoint argument. At a deterministic spectral parameter, the transported axes $X_j$ are iid uniform sphere vectors, and $Y_L=\sum_jX_j$. At fixed terminal group element $g$, the endpoint factor is

\[
w_q(X_0,X_{L-1};g)
=[1+X_0\cdot\operatorname{Ad}(g)X_{L-1}]^{-q/2}.
\]

Its integral over the two endpoint axes is $c_q$, independently of $g$. Its odd endpoint moments vanish under simultaneous inversion of both axes. Every remaining endpoint moment is bounded by a fixed multiple of $c_q$, since the axes are bounded. Condition on the endpoint axes and apply the second- and third-moment Haar-density estimates to the middle $L-2$ factors. The second moment has leading term $c_q L\delta_{\alpha\beta}/3$ and an $O(c_q)$ endpoint correction. The potential order-$L$ third-moment correction is odd in the endpoints and vanishes. The other nontrivial representation terms decay exponentially in $L$ on every fixed compact spectral set, with a constant that may depend on $q$.

Substituting these moment densities into the eigenphase-crossing formula gives the source density

\[
\frac{c_q[1-\cos(L\theta(\lambda))]}{3\pi(1+\lambda^2)}+o(1)
\]

locally, after integration against a fixed test. The deterministic oscillation averages to zero because $\theta'(\lambda)=-2/(1+\lambda^2)$ never vanishes on a compact interval. This proves (4). The argument retains the closing bond at the random spectral crossing; it does not replace that bond by an independent fresh variable. Uniformity as $q\uparrow2$ is unnecessary below: first take $L\to\infty$ at each fixed $q$, then optimize the resulting inequalities.

## Fractional temporal estimate

Write $U_t$ for the stationary periodic Ishimori Koopman group with clock coefficient $\kappa>0$. The exact norming equation gives

\[
\dot R_a=[B(i\lambda_a),R_a],
\qquad
\|B(i\lambda)\|^2\leq\frac{2\kappa^2}{d(1+\lambda^2)},
\qquad
|\dot m_a|\leq2\|B(i\lambda_a)\|.
\tag{5}
\]

For $1\leq q<2$, boundedness of the unit vector and Jensen's inequality imply

\[
\begin{aligned}
|m_a^z(t)-m_a^z(0)|^2
&\leq2^{2-q}|m_a^z(t)-m_a^z(0)|^q\\
&\leq2^{2-q}|t|^{q-1}
\int_0^{|t|}|\dot m_a^z(\operatorname{sgn}(t)s)|^q\,ds.
\end{aligned}
\tag{6}
\]

Multiply by the conserved factor $\mathbf1_{\{\lambda_a\in B\}}\alpha_a^2$, sum over $a$, and use stationarity. The two powers of two in (5) and (6) give

\[
\sum_a\|U_tg_{a,B}-g_{a,B}\|_2^2
\leq4\,2^{q/2}\kappa^q|t|^q
\mathbb E\left[d^{-q/2}\sum_a
\frac{\mathbf1_{\{\lambda_a\in B\}}\alpha_a^2}{(1+\lambda_a^2)^{q/2}}\right].
\tag{7}
\]

For every bounded spectral interval or finite union $B$, equation (4) therefore yields

\[
\boxed{
\limsup_{L\to\infty}\sum_a\|U_tg_{a,B}-g_{a,B}\|_2^2
\leq
\frac{4\kappa^q|t|^q}{3\pi(1-q/2)}
\int_B\frac{d\lambda}{(1+\lambda^2)^{1+q/2}}.
}
\tag{8}
\]

The bound for $q=1$ is the earlier first-moment estimate. Every $q>1$ improves the small-time order. No finite second moment of the instantaneous velocity is asserted.

## Positive frequency estimate

Let $\mathfrak N_L(B,d\omega)$ be the sum of the positive temporal spectral measures of the $g_{a,B}$. Its mass converges to

\[
M_B=\frac1{9\pi}\int_B\frac{d\lambda}{1+\lambda^2}.
\tag{9}
\]

The spectral theorem gives

\[
\sum_a\|U_tg_{a,B}-g_{a,B}\|_2^2
=2\int(1-\cos(t\omega))\,\mathfrak N_L(B,d\omega).
\tag{10}
\]

Integrate against $\Omega e^{-\Omega t}\,dt$ on $t\geq0$. The spectral multiplier is $2\omega^2/(\Omega^2+\omega^2)$, which is at least one on $|\omega|\geq\Omega$. Before taking the thermodynamic limit, (7) bounds the same integral by its weighted static expectation times $\Gamma(q+1)\Omega^{-q}$. Equation (4) then gives

\[
\boxed{
\limsup_{L\to\infty}\mathfrak N_L(B,\{|\omega|\geq\Omega\})
\leq
\frac{4\Gamma(q+1)}{3\pi(1-q/2)}
\left(\frac\kappa\Omega\right)^q
\int_B\frac{d\lambda}{(1+\lambda^2)^{1+q/2}}.
}
\tag{11}
\]

This order of operations avoids exchanging a limsup with an unbounded time integral. The same calculation gives the positive resolvent deficit

\[
\limsup_{L\to\infty}
\int\frac{\omega^2}{z^2+\omega^2}\,\mathfrak N_L(B,d\omega)
\leq
\frac{2\Gamma(q+1)}{3\pi(1-q/2)}
\left(\frac\kappa z\right)^q
\int_B\frac{d\lambda}{(1+\lambda^2)^{1+q/2}}.
\tag{12}
\]

If $B\subset\{|\lambda|\geq\Lambda\}$ and $M_B>0$, divide (11) by (9) and write $r=\kappa/[\Omega\sqrt{1+\Lambda^2}]$. The relative upper bound is

\[
\min\left\{1,\inf_{1\leq q<2}
\frac{12\Gamma(q+1)}{1-q/2}\,r^q\right\}.
\tag{13}
\]

For $0<r\leq e^{-1}$, choose $q=2-1/\log(1/r)$. Then $r^q=e r^2$, $1-q/2=[2\log(1/r)]^{-1}$, and $\Gamma(q+1)\leq2$. Thus

\[
\boxed{
\limsup_{L\to\infty}
\frac{\mathfrak N_L(B,\{|\omega|\geq\Omega\})}{M_B}
\leq C\min\{1,r^2\log(e+r^{-1})\}.
}
\tag{14}
\]

The universal constant can be chosen conservatively; $48e$ controls the optimized expression when $r\leq e^{-1}$. Equations (8) and (12) have the corresponding near-quadratic modulus and resolvent bounds, with $r$ replaced by $\kappa|t|/\sqrt{1+\Lambda^2}$ and $\kappa/[z\sqrt{1+\Lambda^2}]$, respectively. For $B_\Lambda=\{\Lambda\leq|\lambda|\leq2\Lambda\}$, $M_{B_\Lambda}\sim1/(9\pi\Lambda)$ as $\Lambda\to\infty$. This proves (1).

## Fractional spectral moment

The estimate also gives a quantitative fractional-energy bound. For every $0<s<2$, choose $q$ with $\max\{1,s\}<q<2$, and put $\omega_0=\kappa/\sqrt{1+\Lambda^2}$. At finite volume use the trivial mass bound below $\omega_0$ and the $q$-moment bound obtained from (7) above $\omega_0$. The layer-cake identity

\[
\int|\omega|^s\,\mathfrak N_L(B,d\omega)
=s\int_0^\infty\Omega^{s-1}
\mathfrak N_L(B,\{|\omega|>\Omega\})\,d\Omega
\]

then involves only the finite-volume mass and the static weighted expectation in (7). Take their limits using (4) and (9). This proves

\[
\boxed{
\limsup_{L\to\infty}
\int|\omega|^s\,\mathfrak N_L(B,d\omega)
\leq C_sM_B
\left(\frac\kappa{\sqrt{1+\Lambda^2}}\right)^s,
\qquad 0<s<2.
}
\tag{15}
\]

Taking $q=(s+2)/2$ for $s$ near two gives $C_s=O((2-s)^{-2})$. Equivalently, the direct-sum source has controlled fractional generator norm of every order below one. This is a genuine gain over the original $|\omega|^{-1}$ tail, which only controlled moments below one.

The tail bound gives tightness of these finite positive temporal measures on every fixed spectral band. Any thermodynamic subsequential source measure inherits the mass and bounds above. It does not establish uniqueness of that nonlocal norming-source measure across volumes; the local-spin ring-limit theorem addresses a different observable.

## Divergent full derivative energy

The second-moment endpoint cannot be added to (15). Let $f\geq0$ be smooth and compactly supported, and let $\mathsf A$ be the time generator. At a pole, write $B(i\lambda_a)=i b_a\cdot\sigma$. Since $\dot m_a=-2b_a\times m_a$ and $\alpha_a$ is conserved, define the nonnegative truncated derivative energy

\[
E_{L,\epsilon}(f)
=\mathbb E\left[
\mathbf1_{\{d\geq\epsilon\}}\sum_a f(\lambda_a)
|\mathsf A(\alpha_a m_a^z)|^2\right],
\qquad 0<\epsilon<2.
\tag{16}
\]

The crossing calculation used for (4) also applies with this bounded endpoint-and-eigenaxis insertion. At fixed terminal matrix $g$, the leading $Y_L$ second moment is isotropic, so its contraction with the eigenaxis $r$ is $L/3$ independent of $r$. The physical endpoints are $n_0=X_0$ and $n_{L-1}=\operatorname{Ad}(g)X_{L-1}$. After Haar mixing of the middle factors they are independent uniform sphere variables, independently of $g$. The leading source density is therefore the unweighted density $[3\pi(1+\lambda^2)]^{-1}$ multiplied by the conditional rotational average of $4(b\times r)_z^2\mathbf1_{\{d\geq\epsilon\}}$. All subleading second-moment endpoint terms are $O_\epsilon(L^{-1})$, and the third-moment contribution vanishes or is smaller after the crossing normalization. As before, the determinant oscillation averages away against $f$.

The endpoint average is explicit. The exact time matrix gives

\[
|b|^2
=\kappa^2\left[
\frac{2}{d(1+\lambda^2)}
-\frac{\lambda^2}{(1+\lambda^2)^2}\right].
\tag{17}
\]

The axis $r$ is uniform independently of the isotropic endpoint pair, so

\[
\mathbb E_r\mathbb E_{n_0,n_{L-1}}
\left[4(b\times r)_z^2\mathbf1_{\{d\geq\epsilon\}}\right]
=\frac89\mathbb E\left[|b|^2\mathbf1_{\{d\geq\epsilon\}}\right].
\]

Using the uniform law of $d$ on $[0,2]$ consequently yields

\[
\boxed{
\lim_{L\to\infty}E_{L,\epsilon}(f)
=\frac{8\kappa^2}{27\pi}\int f(\lambda)
\left[
\frac{\log(2/\epsilon)}{(1+\lambda^2)^2}
-\frac{\lambda^2(2-\epsilon)}{2(1+\lambda^2)^3}
\right]d\lambda.
}
\tag{18}
\]

The coefficient of $\log(2/\epsilon)$ is strictly positive for every nonzero $f\geq0$. For each $\epsilon$, (16) is bounded above by the full squared generator norm, interpreted as $+\infty$ when necessary. Indeed, if the full temporal second moment is finite, the Hilbert-space derivative agrees with the pathwise derivative in (5); otherwise that inequality is automatic. Thus, denoting the spectral-source weighted temporal measure by $\mathfrak N_L(f,d\omega)$,

\[
\boxed{
\liminf_{L\to\infty}
\int\omega^2\,\mathfrak N_L(f,d\omega)=+\infty
\qquad(f\geq0,\ f\not\equiv0).
}
\tag{19}
\]

The order is first $L\to\infty$ with fixed $\epsilon$, then $\epsilon\downarrow0$. This excludes a uniform second-moment bound; it does not identify an exact high-frequency tail or prove that every weak subsequential limit retains an infinite second moment. A small amount of spectral mass can escape to high frequencies while its second moment diverges.

## Scope for the physical spin

The estimates apply to $\sum_a\nu_{g_{a,B}}$, not to $\nu_{\sum_ag_{a,B}}$. Summing the source vectors introduces cross-pole correlations absent from (7)–(15). The [coherent-source calculation](norming-source-coherence.md) now proves that the naive sum with a fixed nonzero smooth spectral weight has divergent squared norm as the ring grows. Uniform control of the diagonal temporal energies therefore cannot justify adding those source masses in the physical Hilbert space. A nonzero-momentum physical trial must additionally retain the cut dependence of the residue directions and remove the conserved total-spin sector.

Consequently the improved temporal regularity sharpens a specified auxiliary source measure. It gives neither a microscopic XXX resolvent comparison nor the long-time spin profile of the selected Ishimori chain. Its useful output is an explicit near-quadratic spectral concentration estimate available to a future construction that controls the physical cross terms.
