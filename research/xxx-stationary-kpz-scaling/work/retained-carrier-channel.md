# An exact channel on a retained carrier algebra

Date: 2026-11-01. Status: exact repeated-interaction compression and uniform finite-spin contraction estimate, not independently reviewed. No numerical computation was performed.

A finite collection of old carrier transformations and one fixed residual source fit inside a finite tensor algebra at a cut. A new carrier acts on that algebra by collision with a fresh independent auxiliary spin. The conditional compression of every power is exactly a power of the same completely positive channel.

If the sum of the retained carrier parameters is $A$, this channel differs from the common-$\pi$ rotation twirl by at most $CA/\sqrt c$ in normalized Hilbert–Schmidt operator norm. The estimate is uniform over all retained rank-one multiplicities. Thus $c\geq C_0A^2$ gives an actual point-$L^2$ Cesàro bound $3\|H\|_2^2/n$ for every iteration count $n$. Uniformity under coalescing rapidities extends this to the actual difference current: its point covariance decays as $2^{-r}$ and its averaged squared norm is at most $C/n$ for all $n$, with $c\geq C_1a^2$. These results do not bound the full spatial susceptibility tail.

A source-specific analytic argument further lowers the bath scale to $c\geq C_2a$, with averaged squared norm $C[1+\log^2(en)/a^2]/n$. Thus the quadratic threshold is unnecessary for the actual current on polynomial and fixed exponential iteration windows, although a linear-threshold gap on the whole retained algebra remains unproved.

## The finite retained factor

Let $\mathcal M$ be the physical right-half-chain tracial algebra starting at the chosen cut. For a finite ordered list $\boldsymbol a=(a_1,\ldots,a_d)$, put

\[
\Theta_{\boldsymbol a}=\theta_{a_1}\cdots\theta_{a_d},
\qquad A=\sum_{i=1}^d a_i.
\]

The [half-chain factorization](boundary-spin-transform.md) iterates to

\[
\boxed{
\mathcal M=\mathcal A_{\boldsymbol a}\ \overline\otimes\
\Theta_{\boldsymbol a}(\mathcal M),
\qquad
\mathcal A_{\boldsymbol a}\cong\bigotimes_{i=1}^dM_{2a_i}.
}
\tag{1}
\]

The factors have product normalized trace. The $i$th spin in this finite algebra is embedded as

\[
S_i\longmapsto
\theta_{a_1}\cdots\theta_{a_{i-1}}B_{a_i,0}.
\tag{2}
\]

Adjacent interchange of two labels is implemented by the exact fused $R$ matrix in [the two-carrier exchange](two-carrier-gauge-algebra.md). Thus the image algebra $\mathcal A_{\boldsymbol a}$ is independent of the ordering of its label list, although its tensor coordinates change by finite unitary conjugation. Repeated labels are allowed and retain independent sequential factors.

For the actual source take the list

\[
\boldsymbol a=(1,b,r_0,\ldots,r_{k-1}),
\qquad A=1+b+\sum_{i<k}r_i.
\tag{3}
\]

The label $1$ is the physical spin-$1/2$ shift, so $B_{1,0}=S_0$. The algebra with labels $(1,b)$ contains both $S_0$ and $B_{b,0}$, by the two possible sequential orderings. For any subset word $W$ of the old transformations, reorder the retained list with that word first and $(1,b)$ next. Then $W(D_b)$ belongs to the same finite image algebra. In particular,

\[
\boxed{
H=\prod_{i<k}\frac{I+\theta_{r_i}}2D_b
\ \in\mathcal A_{\boldsymbol a},
\qquad D_b=B_{b,0}-4\chi_bS_0.
}
\tag{4}
\]

No physical-support truncation is used in (4).

## Exact fresh-bath compression for every power

Append a new carrier $c$ after the retained list. Its cut factor is $\Theta_{\boldsymbol a}(B_{c,0})$, independent of $\mathcal A_{\boldsymbol a}$. In tensor coordinates set

\[
V_{\boldsymbol a,c}
=R_{a_d,c}(0)\cdots R_{a_1,c}(0),
\qquad
\Phi_{\boldsymbol a,c}(X)
=\operatorname{tr}_c\!\left[
V_{\boldsymbol a,c}(X\otimes I)V_{\boldsymbol a,c}^*\right].
\tag{5}
\]

Moving $c$ from the end to the beginning of the sequential list proves

\[
\theta_c(\iota_{\boldsymbol a}(X))
=\iota_{\boldsymbol a,c}\!\left[
V_{\boldsymbol a,c}(X\otimes I)V_{\boldsymbol a,c}^*\right].
\tag{6}
\]

The order of the factors in (5) follows by successively swapping $c$ past $a_d,a_{d-1},\ldots,a_1$.

The successive bath factors are

\[
\mathcal C_j
=\Theta_{\boldsymbol a}\theta_c^{j-1}(\mathcal B_c),
\qquad j\geq1,
\]

where $\mathcal B_c$ is the cut spin-$c$ matrix factor. Repeated use of (1) makes these factors independent of the retained algebra and of each other. Commutation of the transformations gives exactly $\theta_c\mathcal C_j=\mathcal C_{j+1}$. Equation (6) couples the retained algebra only to $\mathcal C_1$.

For example, the second iterate has the ordered conjugation $V_1V_2(X\otimes I)V_2^*V_1^*$, with $V_j$ acting on the retained tensor factors and the $j$th independent bath. Tracing the last bath and then the first yields $\Phi^2(X)$. Induction gives the exact Markov compression

\[
\boxed{
E_{\mathcal A_{\boldsymbol a}}\,
\theta_c^n(\iota_{\boldsymbol a}(X))
=\iota_{\boldsymbol a}(\Phi_{\boldsymbol a,c}^{n}(X)),
\qquad n\geq0.
}
\tag{7}
\]

This is a conditional-expectation identity for the actual automorphism on the full physical chain. It is not an iteration of a one-spin compression without a dilation.

## A uniform fused coherent-state estimate

Consider one retained spin $t=a-1/2$ and bath spin $s=c-1/2$, with $c\geq2a$. The zero-rapidity fused matrix is

\[
R_{a,c}(0)=\sum_{F=s-t}^{s+t}(-1)^{s+t-F}P_F.
\tag{8}
\]

For a bath coherent state $|s,n\rangle$, define the target unitary

\[
U_a(n)=e^{i\pi(t-S_a\cdot n)}.
\]

Up to a scalar phase, this is the physical rotation through $\pi$ about $n$. The following estimate has an absolute constant, independent of the target spin:

\[
\boxed{
\left\|[R_{a,c}(0)-U_a(n)\otimes I]
(\psi\otimes|s,n\rangle)\right\|
\leq\frac{Ca}{\sqrt c}\|\psi\|.
}
\tag{9}
\]

It also holds with arbitrary spectators on the target side.

To prove it, rotate $n$ to the north pole and first take a target magnetic eigenstate $|t,v\rangle$. Its total magnetic number with the bath is $s+v$. Therefore only coupled spins $F=s+u$ with $u\geq v$ occur. The operator $X=S_a\cdot S_c/c$ has eigenvalues

\[
x_u=u+\frac{u^2-t(t+1)}{2c},
\]

and its gaps on the allowed values satisfy $x_u-x_v\geq(1-t/c)(u-v)$. Direct expectation in the product vector gives

\[
\langle X-x_v\rangle
=\frac{t(t+1)-v(v+1)}{2c}
\leq\frac{a^2}{2c}.
\tag{10}
\]

Hence the probability of $u>v$ is at most $Ca^2/c$. The classical phase in (9) is $(-1)^{t-v}$, while the exact fused phase is $(-1)^{t-u}$. Their difference vanishes at $u=v$ and has modulus at most two elsewhere. The squared error is therefore at most $Ca^2/c$.

Different target magnetic values have different total magnetic numbers, so their error vectors are orthogonal. This proves (9) for every target vector. The same orthogonality argument with vector-valued coefficients supplies the spectator version. No explicit Clebsch–Gordan asymptotic or truncation of coupled-spin channels is needed.

## Full-channel comparison, with multiplicities retained

Telescope the product in (5) against $U_{a_d}(n)\cdots U_{a_1}(n)$. In each telescoping term, the factors on its right are target-only rotations and leave the bath coherent state unchanged. The factors on its left are exact unitaries. Applying (9), including its spectator version, therefore gives

\[
\left\|\left[V_{\boldsymbol a,c}
-\bigotimes_iU_{a_i}(n)\right]
(\psi\otimes|s,n\rangle)\right\|
\leq\frac{CA}{\sqrt c}\|\psi\|.
\tag{11}
\]

The reversed product has the same bound. The normalized bath trace is the uniform coherent-state average. Comparing the two Stinespring isometries at each direction in (11) gives an $\infty\to\infty$ bound $CA/\sqrt c$ for the difference between $\Phi_{\boldsymbol a,c}$ and the common-$\pi$ twirl $\mathcal R_{\boldsymbol a}$. Applying the reversed-product estimate to the adjoint channel gives the same $1\to1$ bound. Schatten interpolation proves

\[
\boxed{
\|\Phi_{\boldsymbol a,c}-\mathcal R_{\boldsymbol a}\|_{2\to2}
\leq\frac{CA}{\sqrt c},
\qquad c\geq2\max_i a_i.
}
\tag{12}
\]

All Hilbert–Schmidt norms use normalized traces. There is no retained-dimension factor in (12).

Both channels are covariant under simultaneous rotation of the retained spins. The class average of the common-$\pi$ rotation acts on every total operator rank $j$ by $\chi_j(\pi)/(2j+1)$. In particular it equals $-I/3$ on the entire rank-one isotypic space, including all of its multiplicities. Consequently

\[
\boxed{
\|\Phi_{\boldsymbol a,c}|_{\mathrm{rank}\,1}\|_{2\to2}
\leq\lambda_c:=\frac13+\frac{CA}{\sqrt c}.
}
\tag{13}
\]

An absolute choice $c\geq C_0A^2$ makes $\lambda_c\leq1/2$. This is a full finite retained-algebra estimate, unlike the source-specific estimate in [the relative-source note](quantum-relative-source.md).

## Actual point-$L^2$ averaging bound

The source $H$ in (4) has total operator rank one. The embedding in (1) is tracially isometric, so (7) and (13) imply

\[
|\langle H,\theta_c^rH\rangle_2|
\leq\lambda_c^r\|H\|_2^2.
\tag{14}
\]

The same statement holds componentwise and after summing the three vector components. The exact Cesàro identity and the geometric sum now give, for every $n\geq1$,

\[
\boxed{
\left\|\frac1n\sum_{r=0}^{n-1}\theta_c^rH\right\|_2^2
\leq\frac{1+\lambda_c}{1-\lambda_c}\frac{\|H\|_2^2}{n}
\leq\frac{3\|H\|_2^2}{n},
\qquad c\geq C_0A^2.
}
\tag{15}
\]

The estimate is uniform over all averaging lengths, and requires no growth of the new bath with $n$. It also gives exponential decay of the retained conditional covariance in (14). It does not claim that the full transformed operator stays in the retained algebra; the fresh bath factors in (6)–(7) are essential.

Spatially translated copies of $H$ need not fit into this same retained algebra with a size independent of their separation. Therefore (15) is a point-$L^2$ statement. Passing to the susceptibility norm, or to the moving residual primitive, still requires control of the overlapping translates and the complete remote source-detector tail. No such spatial sum is inferred from the geometric point covariance alone.

## Uniformity under a real rapidity perturbation

The retained list may carry real rapidities $\lambda_i$, while the fresh bath has rapidity zero. The finite factorization and repeated-interaction identity (7) remain exact, with $R_{a_i,c}(\lambda_i)$ in (5). For $c\geq2a$, the fused eigenphases imply

\[
\boxed{
\|R_{a,c}(\zeta)-R_{a,c}(0)\|_\infty
\leq2|\zeta|\sum_{u=c-a+1}^{c+a-1}\frac1u
\leq\frac{Ca|\zeta|}{c}.
}
\tag{16}
\]

Indeed the norm of the logarithmic derivative is at most $2\sum u/(u^2+\zeta^2)$, uniformly along the real integration interval. The same estimate applies to the adjoint. Telescoping as before therefore gives

\[
\boxed{
\|\Phi_{\boldsymbol a,\boldsymbol\lambda;c}
-\mathcal R_{\boldsymbol a}\|_{2\to2}
\leq C\left[
\frac A{\sqrt c}+\frac1c\sum_i a_i|\lambda_i|
\right].
}
\tag{17}
\]

Thus bounded retained rapidities do not change the sufficient condition $c\geq C_0A^2$, after increasing the absolute constant. In particular the contraction is uniform as two retained rapidities coalesce. The finite image algebra may change with the rapidity; its dimension and the norm estimate do not.

## The actual difference current

Use the physical difference flow and normalization from [the mixed-current source Gram](mixed-current-source-gram.md):

\[
K_a=\frac{Q_a(0)}{2a^3\gamma_a},
\quad D_a=H-K_a,
\quad\gamma_a=\frac{4a^2-1}{3a^2},
\quad j_{D_a}=j_H-j_{K_a}.
\]

The symbol $D_a$ here denotes the difference charge; it is distinct from the residual vector $D_b$ in (4). The exact current identity is

\[
\theta_{a,0}j_{D_a,x}
=\theta_{a,0}j_{H,x}
-\frac1{2a^2\gamma_a}
\left.\partial_\lambda B_{a,\lambda;x+1}\right|_0.
\tag{18}
\]

For $0<|\epsilon|\leq1$, replace the derivative by its finite difference and call the resulting vector $H_\epsilon$. It belongs to the finite retained algebra with labels

\[
(a,0),\quad(a,\epsilon),\quad(1,0),\quad(1,0).
\tag{19}
\]

To check the placement, $\theta_{a,0}j_{H,x}$ is supported in the sequential factors $(a,0),1,1$, while $B_{a,\epsilon;x+1}$ and $B_{a,0;x+1}$ lie in the corresponding factors after one physical shift. Reordering the full list (19) places each term in its image algebra. Its size budget is $A=2a+2$, and its rapidity cost in (17) is only $a|\epsilon|$.

It follows that a bath $c\geq C_1a^2$ contracts the entire rank-one retained channel by $1/2$, uniformly in $\epsilon$. The established physical-$L^2$ derivative in (18) gives $H_\epsilon\to\theta_{a,0}j_{D_a,x}$. Passing (14)–(15) to this limit, then using commutation and tracial unitarity of $\theta_{a,0}$, proves

\[
\boxed{
|\langle j_{D_a,x},\theta_c^rj_{D_a,x}\rangle_2|
\leq2^{-r}\|j_{D_a,x}\|_2^2,
\qquad r\geq0,\quad c\geq C_1a^2,
}
\tag{20}
\]

\[
\boxed{
\left\|\frac1n\sum_{r=0}^{n-1}\theta_c^rj_{D_a,x}\right\|_2^2
\leq\frac{3\|j_{D_a,x}\|_2^2}{n}
\leq\frac Cn,
\qquad n\geq1,\quad c\geq C_1a^2.
}
\tag{21}
\]

These statements hold for each Cartesian component and for their vector sum. The last constant is uniform in $a\geq1$: the exact point norm is $\|j_{K_a,x}^\alpha\|_2^2=t_a/(4a^4\gamma_a^2)$ with $t_a=O(\log(e+a))$, while $\|j_{H,x}^\alpha\|_2^2=1/8$. No uniform operator norm of the rapidity derivative is needed.

There is an explicitly positive point-Poisson version. For $J=j_{D_a,x}$ and $0<\rho<1$, the unitary spectral theorem and (20) give

\[
\boxed{
0\leq\operatorname{Re}\langle J,
(I+\rho\theta_c)(I-\rho\theta_c)^{-1}J\rangle_2
\leq\frac{1+\rho/2}{1-\rho/2}\|J\|_2^2
\leq3\|J\|_2^2\leq C.
}
\tag{22}
\]

Indeed expand the Poisson operator as $I+2\sum_{r\geq1}\rho^r\theta_c^r$ and sum the absolute covariance bound. The same upper bound holds after multiplying $\theta_c$ by any unit phase. Thus the physical point source has a bounded spectral density for this large-probe iteration, uniformly in the stated parameters. The norm and inner product in (22) remain the ordinary physical tracial ones.

Equation (21) is an estimate on the actual difference current, for all averaging lengths, obtained without a finite-difference error depending on that length. It remains a point-$L^2$ estimate: the sum over spatially separated current contacts is not included. In particular it does not by itself establish the selected Poisson-response or susceptibility bound required for the fundamental-flow comparison.

## A source-specific linear bath scale

The quadratic threshold above is sufficient for a norm gap on the whole retained algebra. For the actual difference current, a different argument permits a bath proportional to $a$, at the price of a logarithmic averaging factor:

\[
\boxed{
\left\|\frac1n\sum_{r<n}\theta_c^rj_{D_a,x}\right\|_2^2
\leq\frac Cn\left[1+\frac{\log^2(en)}{a^2}\right],
\qquad c\geq C_2a,\quad n\geq1.
}
\tag{22}
\]

All constants are absolute. In particular, for every fixed $\kappa>0$, the right side is $C_\kappa/n$ uniformly over $1\leq n\leq e^{\kappa a}$ with a linear bath. This is a positive source-specific estimate; it does not assert a linear-threshold norm gap for the full algebra with labels $(a,a,1,1)$.

For a single retained carrier $(a,\lambda)$, the rank-one operator space has multiplicity one. Its exact channel eigenvalue is

\[
\eta_{a,c}(\lambda)
=1-\frac{\kappa_{ac}(\lambda)}{a^2-1/4}.
\tag{23}
\]

Total-spin conservation gives this identity: the normalized vector pairing of the target spin with its conjugate is $a^2-1/4-\kappa_{ac}(\lambda)$. The [positive Racah expansion](mixed-spin-kernel.md) gives the explicit bound

\[
\boxed{
-\frac13\leq\eta_{a,c}(\lambda)\leq\frac1{45},
\qquad |\lambda|\leq1,\quad c\geq2a.
}
\tag{24}
\]

For a direct check, put $c_a=a^2-1/4$ and pair the Racah nodes $c+d$, $d=-a+1,-a+2,\ldots,a-1$. At zero rapidity their sum reduces to

\[
\kappa_{ac}(0)=\frac43c_a
-\frac1{4a}\sum_d\frac{(a^2-d^2)^2}{c^2-d^2},
\qquad
\frac{\kappa_{ac}(0)}{c_a}
\geq\frac43-\frac{a^2}{3(c^2-a^2)}\geq\frac{11}{9}.
\]

Here $\sum_d(a^2-d^2)^2=a(16a^4-1)/15$, and $a\geq1$ bounds this sum by $4a^3c_a/3$.
Each positive summand at real $\lambda$ is reduced by at most the factor
$(c-a+1)^2/[(c-a+1)^2+\lambda^2]\geq4/5$.
Thus $44/45\leq\kappa_{ac}(\lambda)/c_a\leq4/3$, proving (24). Let $T_n=n^{-1}\sum_{r<n}\theta_c^r$. The exact single-carrier compression therefore gives

\[
\boxed{\|T_n B_{a,\lambda}^\alpha\|_2
\leq C a/\sqrt n,\qquad |\lambda|\leq1,\quad c\geq2a.}
\tag{25}
\]

To transfer this bound to the rapidity derivative, retain the analytic structure of the actual carrier as a Hilbert-space vector. The [equal-size Racah covariance](mixed-spin-kernel.md) is

\[
\begin{aligned}
\langle B_{a,\lambda}^\alpha,B_{a,\mu}^\alpha\rangle_2
&=K_a(\lambda-\mu),\\
K_a(x)&=\sum_{\ell=1}^{2a-1}
\frac{w_{a,\ell}}{\ell^2+x^2},
\qquad
w_{a,\ell}=\frac{\ell^3(4a^2-\ell^2)}{12a^2}>0.
\end{aligned}
\tag{26}
\]

In particular $K_a(0)=\chi_a$. Its stationary positive kernel identifies the closed span of the real-rapidity carriers with a cyclic Fourier space whose spectral density is a positive sum of $e^{-\ell|p|}$. Hence $B_{a,z}^\alpha$ has a Hilbert-valued holomorphic extension to $|\operatorname{Im}z|<1/2$. For $z=x+iy$, $|y|\leq1/4$,

\[
\boxed{
\|B_{a,z}^\alpha\|_2^2
=K_a(2iy)
\leq\frac43K_a(0)\leq Ca^2.
}
\tag{27}
\]

This is analytic continuation of a Hilbert vector, not a claim that a boundary transformation at complex rapidity is unitary or completely positive.

Apply $T_n$, which is a contraction on the physical Hilbert space. The holomorphic vector $F_n(z)=T_nB_{a,z}^\alpha$ is bounded by $Ca$ on the strip, and by $Ca/\sqrt n$ on the real interval $[-1,1]$. Polynomial approximation on that interval gives

\[
\boxed{\|F_n'(0)\|_2\leq Ca\log(en)/\sqrt n.}
\tag{28}
\]

For clarity, choose a fixed Bernstein ellipse around $[-1,1]$ lying in the strip. Its parameter $\varrho>1$ is independent of $a,c,n$. The degree-$M$ Chebyshev truncation $P_M$ of $F_n$ has uniform error $Ca\varrho^{-M}$ on the interval and derivative error at zero bounded by $CaM\varrho^{-M}$, since $|T_j'(0)|\leq j$. Bernstein's interior derivative inequality, applied to every Hilbert-space dual functional, gives $\|P_M'(0)\|_2\leq M\sup_{[-1,1]}\|P_M\|_2$. Choose $M$ of order $\log(en)$ so that $\varrho^{-M}\leq n^{-1/2}$. This proves (28), including bounded $n$ after enlarging the constant. It does not differentiate the scalar eigenvalue (23), which would not control mixed-rapidity source derivatives.

Finally, (18), commutation with $T_n$, and (28) imply

\[
\|T_n j_{K_a,x}\|_2
\leq\frac{C\log(en)}{a\sqrt n}.
\]

The physical current $j_H$ has a fixed two-spin retained algebra, so (15) gives $\|T_nj_H\|_2\leq C/\sqrt n$ once $c$ exceeds an absolute constant. The triangle inequality proves (22).

The same reasoning applies to the positive geometric average
$T_\rho=(1-\rho)(I-\rho\theta_c)^{-1}$.
The single-carrier gap gives $\|T_\rho B_{a,\lambda}\|_2\leq Ca\sqrt{1-\rho}$ on the real interval, while the strip bound stays $Ca$. Thus

\[
\boxed{
\|T_\rho j_{D_a,x}\|_2^2
\leq C(1-\rho)
\left[1+\frac{\log^2(e/(1-\rho))}{a^2}\right],
\qquad c\geq C_2a.
}
\tag{29}
\]

This improves the bath-size requirement for the stated actual-current point averages, including polynomial and fixed exponential iteration windows. It neither proves a linear-bath gap on all rank-one multiplicities nor controls the spatially summed Poisson response.
