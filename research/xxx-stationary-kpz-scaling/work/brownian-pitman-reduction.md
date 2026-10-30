# A Pitman radius and a hyperbolic carrier queue

Date: 2026-10-29. Status: analytic spatial reduction and comparison with Brownian queue theory, not independently reviewed. No numerical computation was performed.

The [stochastic spin Lax cocycle](stochastic-spin-lax.md) has an exact rank-one Pitman radial law. A different reduction, involving two sequential stationary carriers, gives a positive recurrent hyperbolic Jacobi diffusion with an explicit spectral gap. These are concrete connections with Brownian path transforms.

They do not identify the carrier transformation with a scalar Brownian queue or geometric RSK. Adjacent carrier overlaps have independent exponential workload coordinates at a spatial cut, but their joint spatial quadratic variation retains a hidden torsion angle. Dropping that angle loses the Markov dynamics. All evolution parameters in this note are spatial; no Hamiltonian-time KPZ limit is inferred.

## Lax radius

Fix $z=y+i\xi$, $\xi>0$, and write

\[
D=\xi^2+y^2,\qquad
c=-\frac{i}{2z}=a+ib,\qquad
a=-\frac{\xi}{2D},\qquad
\kappa=2|a|=\frac{\xi}{D}.
\]

The finite-interval cocycle satisfies

\[
dM=c\,\sigma^\alpha\circ dW^\alpha\,M,
\qquad M(0)=I,\qquad \det M=1.
\tag{1}
\]

Set

\[
MM^\dagger=C I+X\cdot\sigma,
\qquad C^2-|X|^2=1,
\qquad C=\cosh R,\quad R\geq0.
\tag{2}
\]

The singular values of $M$ are $e^{R/2}$ and $e^{-R/2}$. In the Stratonovich equation for $(C,X)$, the real part of $c$ generates boosts and its imaginary part generates rotations. Rotations do not act on $C$ or $R$. Direct Itô conversion gives

\[
dC=2a X\cdot dW+6a^2 C\,du.
\]

Consequently the radius is a closed diffusion:

\[
\boxed{
dR=\kappa\,d\beta+\kappa^2\coth R\,du,
\qquad
L_R=\frac{\kappa^2}{2}\partial_R^2
+\kappa^2\coth R\,\partial_R.
}
\tag{3}
\]

At $R=0$ this is the usual entrance law. The time change $s=\kappa^2u$ gives the radial generator of Brownian motion on three-dimensional hyperbolic space. This identifies the radial process; the full matrix process need not be identified with a particular horizontal lift of hyperbolic Brownian motion.

The drifted Pitman theorem now gives an equality of scalar path laws:

\[
\boxed{
\{R(u):u\geq0\}
\overset{\rm law}=
\left\{
2\sup_{0\leq v\leq\kappa^2u}(B_v+v)
-(B_{\kappa^2u}+\kappa^2u):u\geq0
\right\}.
}
\tag{4}
\]

The drift-one normalization follows from the generator $\tfrac12\partial_r^2+\coth r\,\partial_r$ in [O'Connell–Yor, Section 2](https://maths.ucd.ie/~noconnell/pubs/oy01.pdf) and [Matsumoto–Yor, Theorem 6.2](https://arxiv.org/pdf/math/0511519). Equation (4) is not a pathwise identification of its scalar Brownian driver with a fixed component of the physical three-dimensional noise.

For example, its entrance density at clock $s>0$ is

\[
p_s(r)=\sqrt{\frac2\pi}\,
s^{-3/2}r\sinh r\,
\exp\!\left[-\frac{r^2}{2s}-\frac s2\right],
\qquad r>0.
\tag{5}
\]

This follows directly by applying the Doob transform $h(r)=\sinh r$ to Brownian motion killed at zero and taking its entrance limit. The radius has asymptotic speed $\kappa^2$, so the top log-singular value has speed $\kappa^2/2$, in agreement with the Lyapunov exponent in the Lax note.

The radial correspondence is the zero-temperature Pitman transform, not the finite-temperature Whittaker transform. For comparison, the rank-two geometric RSK diffusion reduces, after a deterministic shift and time rescaling, to

\[
\frac12\partial_q^2+
\partial_q\log K_\mu(e^{-q})\,\partial_q.
\tag{6}
\]

Indeed, with $c_0=(x_1+x_2)/2$, $r_0=(x_1-x_2)/2$, the Whittaker function is $2e^{(\lambda_1+\lambda_2)c_0}K_{\lambda_1-\lambda_2}(2e^{-r_0})$, and $q_s=r_0(2s)-\log2$ gives (6). This follows from the integral representation and generator in [O'Connell, Theorem 5.1](https://maths.ucd.ie/~noconnell/pubs/noc13.pdf). A relation between the Matsumoto–Yor process and hyperbolic radial Brownian motion requires a spectral-bottom transform and increasing dimension in [Bougerol, Theorem 3.10](https://arxiv.org/pdf/1408.2108); it is not an identification of (3) at fixed dimension.

## Sequential carrier angle

Let $N_1$ be the stationary carrier of label $(\xi_1,y_1)$ driven by $W$, and let $N_2$ be the stationary carrier of label $(\xi_2,y_2)$ driven by its output $\mathcal T_1W$. The [Burke factorization](orientation-noise-transform.md) makes $N_1,N_2$ independent uniform sphere variables at every cut. Put

\[
w=N_1\cdot N_2,\qquad
A=\xi_1\xi_2,\quad
B=\xi_1^2+\xi_2^2+(y_1-y_2)^2,\quad
K=(\xi_1^2+y_1^2)(\xi_2^2+y_2^2).
\]

The angle is itself a closed diffusion, with invariant density $dw/2$ on $[-1,1]$:

\[
\boxed{
L_w=\frac{v(w)}2\partial_w^2+
\frac{v'(w)}2\partial_w,
\qquad
v(w)=\frac{(1-w^2)(B+2Aw)}K.
}
\tag{7}
\]

For distinct labels, this also follows without expanding the sequential SDE. The [refactorization formula](orientation-refactorization.md) sends the sequential angle to the same-input angle

\[
z=\frac{2A+Bw}{B+2Aw}.
\]

The latter has quadratic variation $(1-z^2)(B-2Az)/K$. Applying the inverse change of variable gives $v$ in (7). Its uniform stationary measure and zero boundary flux fix the drift to $v'/2$. The sequential SDE is smooth in the positive labels, so (7) extends to identical labels even though the displayed fractional-linear map degenerates there.

For identical labels $(\xi,y)$, set $\kappa=\xi/(\xi^2+y^2)$ as above. Then

\[
\boxed{
L_w=\kappa^2\left[
(1-w)(1+w)^2\partial_w^2
+(1-2w-3w^2)\partial_w
\right].
}
\tag{8}
\]

The variable $w$ here compares the first and second sequential carriers. It is not the same-input angle of two identical labels, which is identically one.

## Hyperbolic coordinate and spectral gap

Define

\[
x=\operatorname{arcosh}\sqrt{\frac2{1+w}},
\qquad
Q=-\log\frac{1+w}{2}=2\log\cosh x,
\qquad
Y=e^Q=\frac2{1+w}.
\tag{9}
\]

The three equivalent generators and stationary laws are

\[
\boxed{
L_x=\frac{\kappa^2}{2}
\left[\partial_x^2+(\coth x-3\tanh x)\partial_x\right],
\qquad
\pi_x(dx)=\frac{2\sinh x}{\cosh^3x}\,dx,
}
\tag{10}
\]

\[
L_Q=2\kappa^2\left[
(1-e^{-Q})\partial_Q^2+(2e^{-Q}-1)\partial_Q\right],
\qquad \pi_Q(dQ)=e^{-Q}dQ,
\tag{11}
\]

\[
L_Y=2\kappa^2\left[Y(Y-1)\partial_Y^2+\partial_Y\right],
\qquad \pi_Y(dY)=Y^{-2}dY,\quad Y\geq1.
\tag{12}
\]

Equation (10) is a hyperbolic Jacobi diffusion. At zero it has the entrance behavior of a two-dimensional Bessel radius. At infinity it approaches a Brownian motion with negative constant drift. These boundary properties differ from a reflected Brownian workload even though (11) has an exponential stationary distribution.

Its $L^2(\pi_x)$ gap is exactly

\[
\boxed{\operatorname{gap}(-L_x)=\frac{\kappa^2}{2}.}
\tag{13}
\]

Here is a direct factorization proof. Set

\[
b(x)=\frac12\coth x-\frac32\tanh x,
\qquad
\mathcal A=\frac1{\sqrt2}(\partial_x-b(x)).
\]

Multiplication by $\sqrt{\pi_x}$ conjugates $-L_x/\kappa^2$ to

\[
H=\mathcal A^*\mathcal A
=-\frac12\partial_x^2+
\frac12-\frac1{8\sinh^2x}-\frac{15}{8\cosh^2x}.
\tag{14}
\]

The invariant vector $\sqrt{\pi_x}$ spans its kernel. The natural diffusion form selects the Friedrichs behavior at the critical inverse-square endpoint $x=0$. Its partner has

\[
\boxed{
\mathcal A\mathcal A^*
=-\frac12\partial_x^2+
\frac12+\frac3{8\sinh^2x\cosh^2x}
\geq\frac12.
}
\tag{15}
\]

The nonzero spectra of the two closed factorizations coincide. Cutoff plane waves translated to large $x$ give the essential threshold $1/2$. Thus there is no nonzero spectrum between zero and $1/2$, and the threshold is attained as a spectral edge. In particular, for centered $f,g\in L^2(dw/2)$,

\[
|\langle f,e^{uL_w}g\rangle|
\leq e^{-\kappa^2u/2}\|f\|_2\|g\|_2.
\tag{16}
\]

For distinct labels, the Dirichlet form in (7) is the sum of $(A/K)$ times the equal-label form normalized by $\kappa^2=1$, and $(B-2A)/K$ times the usual Legendre form. Consequently its gap is at least

\[
\frac{A}{2K}+\frac{B-2A}{K}.
\tag{17}
\]

The scalar gap does not automatically bound the spin-one endpoint sector of a many-carrier transfer channel. That sector is the separate problem in [the residual-carrier representation](residual-carrier-channel.md).

## Independent workload at a cut

Iterate one fixed zero-rapidity transform and write

\[
N_i=N_{\xi,0}(\mathcal T_{\xi,0}^{\,i-1}W),
\qquad
w_i=N_i\cdot N_{i+1},
\qquad
Q_i=-\log\frac{1+w_i}{2}.
\tag{18}
\]

At every spatial cut the $N_i$ are independent uniform sphere variables. Conditioning successively on $N_i$ shows that the adjacent angles $w_i$ are independent uniform variables on $[-1,1]$. Hence

\[
\boxed{Q_1,Q_2,\ldots\text{ are independent }\operatorname{Exp}(1)
\text{ variables at each cut}.}
\tag{19}
\]

Each individual workload process has generator (11), with $\kappa=1/\xi$. This matches the product form of an equilibrium Brownian tandem queue at one time, but not its generator.

There is also an elementary matrix meaning for this workload. At the common Darboux root $z=i\xi$, each elementary factor is $2i\xi$ times a rank-one spinor projection. The norm of a product of $n$ such factors, after dividing out $(2\xi)^n$, is

\[
\prod_{i=1}^{n-1}\sqrt{\frac{1+w_i}{2}}
=\exp\!\left[-\frac12\sum_{i=1}^{n-1}Q_i\right].
\tag{20}
\]

Thus the logarithmic root amplitude has a sum of independent exponential increments at a cut. This is an exact spectral factorization identity, not a positive path-sum representation.

## The hidden torsion prevents a scalar tandem closure

Take three carriers at the same zero-rapidity label and put

\[
w=N_1\cdot N_2,\qquad
v=N_2\cdot N_3,\qquad
t=N_1\cdot N_3.
\]

Let $P_i=I-N_iN_i^{\mathsf T}$ and $O_i=2N_iN_i^{\mathsf T}-I$. Their Stratonovich noise coefficients, in the original input filtration, are

\[
\xi^{-1}P_1,\qquad
\xi^{-1}P_2O_1,\qquad
\xi^{-1}P_3O_2O_1.
\tag{21}
\]

For the first pair, the noise coefficient of $w$ is

\[
\frac{1+w}{\xi}\,[N_2+(1-2w)N_1].
\]

The corresponding coefficient for $v$ is the same expression for the second pair, multiplied by $O_1$ when expressed in the original driver. Taking their scalar product, then applying $Q_1'=-1/(1+w)$ and $Q_2'=-1/(1+v)$, gives

\[
\boxed{
\frac{d[Q_1,Q_2]_u}{du}
=\frac1{\xi^2}\,[t+w+v-1-2wv].
}
\tag{22}
\]

Conditional on $w,v$ at a cut, the remaining torsion angle $\phi$ is independent uniform on $[0,2\pi)$ and

\[
t=wv+\sqrt{(1-w^2)(1-v^2)}\cos\phi.
\tag{23}
\]

For $w,v$ in the interior, (22) therefore has nonzero conditional variance given $(Q_1,Q_2)$. It cannot be replaced by its conditional mean in an exact dynamical identification.

This also proves failure of a Markov diffusion closure on the two workload coordinates under the stationary law. Their quadratic variation is measurable from their own path, and its continuous density at a positive spatial time is obtained from the left derivative of that pathwise quadratic variation. Thus the instantaneous covariance is measurable from their past. If their current pair were a Markov diffusion state, the short-increment conditional covariance would be a function of that current pair alone. Equations (22)–(23) contradict this requirement. The full Gram or phase data must be retained.

The obstruction appears with only three carriers. It does not exclude a larger integrable system containing the torsion, or an additional asymptotic averaging theorem that removes it in a controlled limit.

## Total workload and endpoint data

Summing the workloads removes part of the hidden geometry, but does not produce an endpoint closure. Define the reflected-frame orientations

\[
K_i=(O_{i-1}\cdots O_1)^{\mathsf T}N_i,
\qquad K_1=N_1.
\]

The noise coefficient of the $i$-th workload telescopes:

\[
dQ_i\big|_{\rm mart}
=\frac1\xi(K_{i+1}-K_i)\cdot dW.
\]

Indeed, $K_{i+1}=(O_{i-1}\cdots O_1)^{\mathsf T}(2w_iN_i-N_{i+1})$; substituting this into the pair coefficient preceding (22) gives the identity. Consequently

\[
\boxed{
\frac{d[\sum_{i=1}^{n-1}Q_i]_u}{du}
=\frac2{\xi^2}(1-K_1\cdot K_n).
}
\tag{23a}
\]

The reflected endpoint $K_n$ includes the internal reflection holonomy. It is not determined by the two physical endpoints and the real total workload. For $n=3$,

\[
K_1\cdot K_3=2wv-t,
\qquad
e^{-(Q_1+Q_2)}=\frac{(1+w)(1+v)}4.
\]

Fix perpendicular physical endpoints, $t=0$. The middle-spin projections $(w,v)=(0,0)$ and $(1/2,-1/3)$ are both realizable and both have $Q_1+Q_2=\log4$. Their total-workload variances in (23a) are respectively $2/\xi^2$ and $8/(3\xi^2)$. Thus adding only the two physical endpoints to the real root amplitude in (20) still leaves a missing dynamical variable. A complex overlap phase or more of the Darboux polynomial is required before such a closure can be tested.

## Comparison with a scalar Brownian queue

The standard stationary Brownian workload and the geometric workload in [O'Connell–Yor, Sections 2–3](https://maths.ucd.ie/~noconnell/pubs/oy01.pdf) have generators

\[
L_{\rm queue}=\partial_q^2-m\partial_q,
\qquad q\geq0\text{ with reflection},
\qquad \pi(dq)=me^{-mq}dq,
\tag{24}
\]

\[
L_{\rm geom}=\partial_r^2+(e^{-r}-m)\partial_r,
\qquad r\in\mathbb R,
\qquad
\pi(dr)=\Gamma(m)^{-1}e^{-mr-e^{-r}}dr.
\tag{25}
\]

Neither equals (11). Passing to the constant-diffusion coordinate (10) makes the difference invariant under smooth scalar coordinate changes with deterministic time rescaling: another constant-diffusion coordinate is affine in $x$. It cannot turn the entrance endpoint at $x=0$ into a reflecting regular endpoint, or turn the half-line into the full line of (25).

There is a second possible false identification using just one sphere component. If $Z=N\cdot e$ at a fixed carrier label, then

\[
L_Z=\frac1{2D}[(1-Z^2)\partial_Z^2-2Z\partial_Z],
\qquad \pi_Z(dZ)=\frac12dZ.
\]

The variable $Q_0=-\log[(1+Z)/2]$ also has an exponential stationary marginal, but its local generator is

\[
\boxed{
L_{Q_0}=\frac{e^{Q_0}-1}{2D}\partial_{Q_0}^2
+\frac1{2D}\partial_{Q_0}.
}
\tag{26}
\]

The positive local drift in (26) must not be averaged against the invariant law: this unbounded coordinate is outside the relevant generator domain, and the diffusion variance has infinite invariant expectation. More invariantly, the component diffusion has compact resolvent with the complete Legendre eigenbasis. The queue and geometric queue have nonempty essential spectrum: ground-state conjugation gives potentials $m^2/4$ and $\tfrac14e^{-2r}-\tfrac12(m+1)e^{-r}+m^2/4$, respectively, and translated cutoff waves give their continuous spectral tails. This excludes a stationary scalar coordinate conjugacy with constant time rescaling.

Finally, the physical noise output itself obeys $Y-W=-2\xi(N-N_0)$ and hence has a uniformly bounded difference from the input. Its nonzero linear scalar projection cannot be the usual Brownian queue input-output pair, whose stationary workload difference has unbounded support. Nonlinear, nonlocal transformations are not excluded by this particular observation.

## Consequence for the research target

The exact Pitman radius and the hyperbolic Jacobi angle identify solvable spatial sectors of the continuum carrier construction. The angle's explicit inverse gap can inform a scalar part of the composite spatial-channel analysis. The full Gram process and the spin-one endpoint sector are more appropriate continuation targets than an assumed scalar tandem queue.

The [KPZ fixed-point construction](https://arxiv.org/abs/1701.00018) uses Brownian hitting kernels obtained from a specific TASEP representation. The scalar Pitman law in (4), the cut factorization (19), and the spin Lax connection do not supply that representation or its transition kernel. In particular they do not remove the hidden torsion in (22), identify Hamiltonian time with spatial carrier evolution, or establish the stationary two-point profile of the fixed XXX chain.
