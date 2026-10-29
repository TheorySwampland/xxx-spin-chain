# Stationary KPZ exploration

The exploration is active. The fixed XXX-chain conjecture has not been proved or disproved. The analytic work establishes exact reformulations, transport and response constraints, and explicit giant-string data for a possible dynamical resummation.

Read [ENTRY.md](ENTRY.md) in full when resuming. The authoritative problem is [Physics Atlas 98](input/98-xxx-stationary-kpz-scaling.md), with provenance in [the input guide](input/README.md). The input has been preserved.

## Current result

The [research report](output/report.md) gives the current assessment, evidence, and continuation priority.

| Record | Main contribution | Status |
| --- | --- | --- |
| [Exact correlation structure](work/exact-structure.md) | Uniform Fourier bound, compactness, temporal spectral positivity, exact current identities | Derived |
| [Resolvent criterion](work/resolvent-criterion.md) | Averaged resolvent convergence is equivalent to the requested weak limit | Derived |
| [Projected memory](work/memory-route.md) | Exact density resolvent and profile-sensitive memory target; a scalar power-law closure gives a different profile | Derived reduction; microscopic asymptotic missing |
| [Hydrodynamic route](work/hydrodynamic-route.md) | Exact energy-current bias response; coupling selection, symmetry, boost and matrix Burgers analysis | Local microscopic identity and effective-model derivation; dynamical matching missing |
| [Integrable route](work/integrable-route.md) | Failure of a Markov shortcut, singular string limit, residual slow-mode hierarchy | Exact finite-volume calculation and conditional TBA analysis |
| [Transport bound](work/transport-bound.md) | Optimized bilocal-charge bound excludes sublinear second-moment growth | Derived microscopic inequality; not a superdiffusion bound |
| [Boost identity](work/boost-identity.md) | Exact all-time drift response and the distinction between a state bias and a boost flow | Derived microscopic identity; profile response unproved |
| [Giant-string measure](work/giant-string-measure.md) | Explicit susceptibility weight of mass \(1/4\) and algebraic free-streaming velocity tail | Derived equilibrium TBA limit |
| [Giant-string drift](work/giant-string-drift.md) | Common velocity shift under a finite scaled energy-current bias, with uniform control of the string sum | Derived within TBA; fluctuating-field boost covariance unproved |
| [Matrix route](work/matrix-route.md) | Auxiliary coupled-KPZ construction and tangent response; limits of matrix Cole–Hopf methods | Effective-model result; microscopic identification missing |
| [Local current Hessian](work/local-current-hessian.md) | Exact \(Q_3\) current and its coupling to energy and the next conserved charge | Derived local algebra; reproducible symbolic calculation included |

The derivations are exploratory and have not undergone independent review. No numerical simulation was performed. A targeted [exact Pauli calculation](work/local-current-algebra.py) resolves the local-current coefficient and records its thermodynamic contractions.

## Continuation

The central target is the momentum-averaged low-frequency resolvent in [the equivalence theorem](work/resolvent-criterion.md). The giant-string measure now supplies an explicit equilibrium weight, while the current-bias response supplies a velocity constraint. Investigate whether a thermal form-factor expansion or a continuum giant-string description controls the full resolvent with errors uniform in string size and rapidity.

For the effective-equation route, extend the controlled equilibrium giant-string boost to a covariance statement for the fluctuating dynamics and account for omitted slow fields. At the proposed scaling, scattering-induced broadening is as large as free-streaming displacement. Symmetry, a common drift, and an equilibrium projection alone do not identify the exact profile.

Progress and source scope are recorded in the report and linked derivations; there is no running computation to resume.
