# The exact frontier with more than one contact duration

The fixed-contact no-gain result changes when the receiver can select the duration of each contact while the unknown extra dephasing is described by one common physical rate. This page gives an exact finite-call theorem, including adaptivity and a matching experiment.

## The menu and the resource

The receiver supplies a finite nonempty set of positive durations $`\tau\in\mathcal T`$. A call applies the [qubit thermalization channel](model.md) for the chosen duration, with a fresh inaccessible environment. The choice of duration may be classical and adaptive; coherent superpositions of contact durations are not supplied. The relaxation coefficient $`\gamma`$, probe gap and the durations are known. Write

```math
\begin{aligned}
\bar n&=(e^\theta-1)^{-1},& p&=\frac{\bar n}{2\bar n+1},\\
k&=\gamma(2\bar n+1),& \eta_\tau&=e^{-k\tau},\\
a_\tau&=p(1-\eta_\tau),& b_\tau&=(1-p)(1-\eta_\tau),\\
c_\tau&=\sqrt{\eta_\tau}\,e^{-\nu\tau}.
\end{aligned}
```

The physical pure-dephasing rate $`\nu\gt 0`$ is unknown, independently of dimensionless inverse temperature $`\theta\gt 0`$. For a single duration its accumulated strength is $`d=\nu\tau`$, the coordinate used in the fixed-contact theorem. Every duration uses the same two unknown parameters. In local derivatives the chosen duration is held fixed, even if the design was selected for a specified nominal operating point. There are exactly $`N`$ sensing calls, with the option of an independent rate-only calibration record with Fisher information $`J`$ about $`\nu`$. All outcomes and choices are counted. There is no access to the environment or intermediate control within a contact. Arbitrary parameter-independent controls and protected quantum memory are allowed between them.

Set $`A_\tau=1-a_\tau`$, $`B_\tau=1-b_\tau`$ and $`r_\tau=c_\tau/\sqrt{A_\tau B_\tau}`$. For each $`\tau`$ define the single-slot coefficients from the fixed-contact model:

```math
\begin{aligned}
F_{0,\tau}&=\frac{a_{\tau,\theta}^2}{a_\tau A_\tau},&
F_{1,\tau}&=\frac{b_{\tau,\theta}^2}{b_\tau B_\tau},\\
F_{\tau,w}&=wF_{0,\tau}+(1-w)F_{1,\tau},&
C_{\tau,w}&=\frac{4w(1-w)A_\tau B_\tau}
{[wA_\tau+(1-w)B_\tau](1-r_\tau^2)} .
\end{aligned}
```

Subscripts after a comma denote partial derivatives. The scalar temperature estimate is locally unbiased in $`\theta`$ and has zero derivative of its mean in the nuisance direction $`\nu`$. For a direction $`(\dot\theta,\dot\nu)=(1,z)`$ let

```math
g_{\tau,w}(z)=F_{\tau,w}
+C_{\tau,w}(r_{\tau,\theta}+z r_{\tau,\nu})^2 .
```

## Exact arbitrary-adaptive optimum

Let $`I^*(N,J)`$ be the supremum of inverse variance for the local scalar estimation task. Under the preceding contract, with any finite nonnegative $`J`$ and $`j=J/N`$,

```math
\boxed{
\frac{I^*(N,J)}{N}
=\min_{z\in\mathbb R}\left[
j z^2+\max_{\tau\in\mathcal T,\ 0\le w\le1} g_{\tau,w}(z)
\right].}
```

One independently randomized experiment on at most **two** pairs $`(\tau,w)`$, repeated on every call, attains this optimum. It uses one protected ancillary qubit during each contact and a label-dependent scalar measurement. No coherent state must persist between calls. The random setting label is retained: there is exactly one charged call per draw. For a specified deterministic schedule with the same proportions the corresponding additive information law holds; arbitrary optimal real proportions need not be integer multiples of $`1/N`$. The theorem permits classical randomization and does not impose a separate hard total-time budget.

### Converse: all adaptive choices of duration

Fix a real nuisance direction $`z`$. For one selected duration the [orthogonal Kraus derivative gauge](adaptive-converse.md) and its [weight minimax calculation](calibration-frontier.md) give an isometry $`V_\tau`$ with $`V_\tau^\dagger\dot V_\tau=0`$ and

```math
4\|\dot V_\tau^\dagger\dot V_\tau\|_\infty
=\max_{0\le w\le1} g_{\tau,w}(z).
```

For the two diagonal derivative costs, minimizing their maximum over the real Kraus-angle derivative is exactly the maximizing-weight expression on the right; this is the single-direction version of the fixed-slot proof. The gauge is mathematical and may depend on the nominal point and on $`z`$, not on the actual unknown deviation.

When a protocol chooses duration using a classical record, retain the duration label and purify the record. The isometry that applies the corresponding $`V_\tau`$ on each orthogonal branch can be chosen block diagonal under that label. Its cross term still vanishes; its squared derivative is bounded by the largest one-slot cost among the durations. Each interleaved parameter-independent isometry preserves the derivative norm. Thus the full directional Fisher information cannot exceed $`N\max_{\tau,w}g_{\tau,w}(z)`$. If the calibration record is supplied first, apply the same bound conditionally on its value; the classical score chain rule adds $`Jz^2`$.

Every scalar estimator unbiased in both of the specified directions has derivative one along every $`(1,z)`$. The directional Cramér–Rao inequality gives the proposed upper bound after minimizing in $`z`$. The argument permits arbitrary entangled probes, memory, and collective measurement. Adaptive durations do not increase the per-call maximum.

### Attainment: only two settings

The objective of the minimum is a maximum of differentiable convex quadratics plus $`jz^2`$. It is continuous and coercive: for any supplied duration and interior weight, $`C_{\tau,w}\gt 0`$ and $`r_{\tau,\nu}=-\tau r_\tau\ne0`$. Let $`z_*`$ minimize it. The set of maximizers $`(\tau,w)`$ at $`z_*`$ is nonempty and compact. The left and right derivatives of the upper envelope are respectively the smallest and largest derivative among those maximizers (this follows from compactness and the first-order expansion of the quadratics, uniform on the compact set of settings). Thus zero is in the interval generated by the active derivatives after including $`2jz_*`$. It can be written as the average of at most two of them.

Choose these two active settings with precisely those probabilities, and let $`P`$ denote their distribution. Then $`z_*`$ minimizes the convex quadratic

```math
G_P(z)=jz^2+\mathbb E_P[g_{\tau,w}(z)].
```

Both settings are active at $`z_*`$, so the minimum equals the converse value. This also proves a useful experimental-design identity:

```math
\min_z\left[jz^2+\max_{\tau,w}g_{\tau,w}(z)\right]
=\max_P\min_z G_P(z).
```

In the physical experiment choose $`(\tau,w)`$ independently from $`P`$, prepare $`|\psi_w\rangle=\sqrt w|00\rangle+\sqrt{1-w}|11\rangle`$ and send one qubit through the chosen duration. The [output SLD metric](calibration-frontier.md) at each setting has directional quadratic form $`g_{\tau,w}(z)`$. The information matrix of a labelled random experiment is the probability-weighted sum of the conditional matrices because the choices are independent of the unknown parameters. Across $`N`$ experiments the sum is additive; the calibration record adds $`J`$ to the nuisance diagonal entry. Its scalar efficient information is exactly $`N\min_z G_{P}(z)`$.

More explicitly, with the total matrix $`M`$ (including calibration), choose $`z_*=-M_{\theta\nu}/M_{\nu\nu}`$ when the denominator is positive. Measure $`L_\theta+z_*L_\nu`$ in each output's known setting-dependent eigenbasis, add $`z_*`$ times the independent classical calibration score, and divide the sum of these centered scores by the scalar efficient information. After adding the nominal temperature coordinate, its mean derivatives are one and zero and its variance is the reciprocal of that information, by the [same SLD argument as before](calibration-frontier.md#4-exact-finite-n-scalar-attainment). When the nuisance diagonal vanishes the off-diagonal entry vanishes as well, and the unprojected temperature score suffices. If efficient information is zero, no finite-variance locally unbiased estimator exists.

## How duration diversity restores information

For one duration the direction $`z=-r_{\tau,\theta}/r_{\tau,\nu}`$ exactly removes the normalized-coherence term. If different durations have distinct such directions, no single direction can remove both terms. For example take two interior weights, with positive setting probabilities $`P_i`$, and put

```math
q_i=C_{\tau_i,w_i}r_{\tau_i,\nu}^2,\qquad
h_i=-r_{\tau_i,\theta}/r_{\tau_i,\nu}.
```

With no independent calibration, the attainable scalar information per call is

```math
P_1F_{\tau_1,w_1}+P_2F_{\tau_2,w_2}
+\frac{P_1q_1P_2q_2}{P_1q_1+P_2q_2}(h_1-h_2)^2.
```

The last term is the minimized sum of the two squared nuisance penalties. It is positive whenever the two normalized-coherence tangents differ. Positivity itself does not prove a coherent-over-classical advantage, because an unentangled controller may select both durations too. The [next result](coherent-feedback-gap.md) gives a matched comparison against all classical-feedback controls, including those retaining the sensing qubit coherently.
