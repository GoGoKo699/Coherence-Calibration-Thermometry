# Coherent advantage without independent calibration

Here the duration-menu receiver has no independent calibration record. We compare the full protected-memory model with a classical-feedback controller allowed to keep the sensing qubit coherent from one use to the next, but with only classical side memory. A temporary system used for an instrument or control is allowed provided no coherent reference is retained during the next sensing contact. This is the classical feedback-control distinction used by [Santos and Nimmrichter](../references/RELATED_WORK.md#closest-direct-antecedent-coherent-feedback-thermometry); it is broader than preparing and measuring a fresh probe at every call.

The following bound allows arbitrary sensor inputs, classical histories, retained sensor coherence, and adaptive choices from the same prescribed menu. It counts each contact. Thus a protocol violating this bound with a protected reference has a genuine coherent-feedback advantage in that interface.

## A single nuisance tangent cancels unnormalized coherence

Use the physical channel and common dephasing rate $`\nu`$ in the [duration-menu model](duration-menu.md). Choose the direction $`(\dot\theta,\dot\nu)=(1,-k_\theta/2)`$. Since $`c_\tau=\exp[-(k/2+\nu)\tau]`$, its directional derivative vanishes for **every** supplied duration. The population derivatives remain the temperature derivatives. The crucial distinction is that this tangent cancels the unnormalized coherence $`c_\tau`$ for all durations; it need not cancel the normalized coherence $`r_\tau`$ in the ancilla-labelled no-jump block.

Write the one-qubit channel in Bloch coordinates as

```math
y=Tx+t,\qquad
T=\mathrm{diag}(c,c,\eta),\qquad
t=\alpha e_z,\qquad
\alpha=(1-2p)(1-\eta).
```

All coefficients depend on the chosen duration. Along the selected direction,

```math
b=\dot T x+\dot t=(\eta_\theta x_z+\alpha_\theta)e_z .
```

An incoming parameter-dependent state with Bloch tangent $`v`$ is mapped to tangent $`Tv+b`$. The state may already contain information acquired on previous uses. We therefore need to bound the **increment** of its quantum Fisher information, not just its sensitivity when $`v=0`$.

## Amortized scalar SLD bound on the sensing qubit

For a full-rank qubit with Bloch vector $`x`$, the SLD Fisher metric is

```math
H(x)=I+\frac{xx^T}{1-\|x\|^2}
=(I-xx^T)^{-1}.
```

Let $`K=H(y)`$ and $`D=K^{-1}-T H(x)^{-1}T^T`$. Whenever $`D`$ is positive definite,

```math
(Tv+b)^TK(Tv+b)-v^TH(x)v\le b^TD^{-1}b.
```

To obtain this inequality, $`D\succ0`$ implies $`H(x)-T^TKT\succ0`$ by the two equivalent Schur complements of the positive block matrix with diagonal blocks $`H(x)`$ and $`K^{-1}`$ and off-diagonal blocks $`T^T,T`$. Completing the resulting negative quadratic in $`v`$ gives

```math
\begin{aligned}
\sup_v\big[(Tv+b)^TK(Tv+b)-v^TH(x)v\big]
&=b^T[K+KT(H(x)-T^TKT)^{-1}T^TK]b\\
&=b^TD^{-1}b .
\end{aligned}
```

The last equality is the Schur-complement inverse identity. For a nominal pure input it holds as an inequality by taking $`(x,v)`$ to $`((1-\epsilon)x,(1-\epsilon)v)`$ and letting $`\epsilon`$ decrease to zero. Regular two-sided differentiability at a pure-state point gives $`x^T v=0`$, and the SLD information of the approximants tends to the SLD information of that pure state. The stipulated interior thermal channel has full-rank outputs.

The matrix in the bound simplifies markedly:

```math
D=I-TT^T-(Tx)t^T-t(Tx)^T-tt^T.
```

The unknown input's quadratic $`Txx^TT^T`$ cancels. With the axis and tangent above, its transverse block is $`(1-c^2)I_2`$. Taking the Schur complement of that block, the increment is bounded by

```math
\frac{(\eta_\theta x_z+\alpha_\theta)^2}
{1-\eta^2-2\eta\alpha x_z-\alpha^2
-\dfrac{c^2\alpha^2}{1-c^2}(x_x^2+x_y^2)} .
```

In particular define the input-independent denominator and bound

```math
D_\tau^{\rm low}=1-\eta^2-2\eta|\alpha|-\alpha^2
-\frac{c^2\alpha^2}{1-c^2},
\qquad
U_\tau=\frac{(|\eta_\theta|+|\alpha_\theta|)^2}
{D_\tau^{\rm low}}.
```

If $`D_\tau^{\rm low}\gt 0`$, then $`D\succ0`$ for every Bloch input (use $`|x_z|\le1`$ and $`x_x^2+x_y^2\le1`$), and the directional single-qubit SLD information increases by at most $`U_\tau`$.

### Extension to arbitrary classical feedback

A controller state just before each call is classical–quantum: an ordinary classical record and a conditional one-qubit quantum state. Its directional SLD information is the classical Fisher information of the record plus the probability-weighted conditional quantum Fisher information. For each realized record, the chosen duration is fixed and the affine increment inequality applies to that conditional state. A call does not itself change the probabilities of the earlier labels; averaging the increment therefore adds at most $`\max_\tau U_\tau`$. Parameter-independent instruments and controls, including measurement, recording new labels, resetting and conditioning future actions, cannot increase total SLD information. The initial state is independent of the unknown parameters. Induction over calls gives

```math
I_{\rm cl}(N,0)\le N\max_{\tau\in\mathcal T}U_\tau .
```

The estimator's temperature derivative is one along the selected common nuisance direction, so the directional bound applies to nuisance-efficient inverse variance. It does not assume that the controller resets the sensor or measures energy. Other records or a coherent reference during a contact would change the resource class; retained classical labels, no matter how numerous, do not.

## A finite two-duration separation

Set dimensionless inverse temperature $`\theta=1/10`$, relaxation coefficient $`\gamma=1`$ in fixed time units, and physical dephasing rate $`\nu=1/1000`$ in those units. The allowed durations are $`\tau_1=1/200`$, $`\tau_2=1/8`$. They are held fixed in all derivatives. Assume the true rate remains independently unknown, so there is no extra calibration score.

At each call choose the two durations with equal probability and use the energy-correlated maximally entangled probe, $`w=1/2`$. The [two-setting scalar projection](duration-menu.md#how-duration-diversity-restores-information) gives its attainable information. Alternatively, for even $`N`$ use exactly half of the contacts at each duration. The following outward-bounded intervals are verified by [the numerical certificate](../verification/README.md#duration-menu-checks):

| Quantity | Certified interval (information per call) |
| --- | ---: |
| Classical-feedback directional increment bound at $`\tau_1`$ | $`(4.76048,4.76050)`$ |
| Classical-feedback directional increment bound at $`\tau_2`$ | $`(5.86562,5.86565)`$ |
| Attainable two-duration Bell-probe nuisance-efficient information | $`(12.22699,12.22702)`$ |

The denominator of each classical bound is positive. The all-classical information is below **5.866** per call and the attainable coherent information exceeds **12.22** per call: more than a factor **2.08** at the same allowed menu and call count. This comparison keeps the true unknown dephasing rate fixed. At either duration alone the [fixed-contact theorem](model.md#4-main-theorem-exact-calibration-frontier) precludes all coherent gain.

## High-temperature family and the size of the separation

For additional insight take a sequence of nominal points $`\theta=\vartheta\to0`$ at fixed positive $`\nu`$ and $`\gamma`$. At each nominal point design a menu of durations $`\tau_s=s\vartheta/(2\gamma)`$ for a finite set of fixed positive scaled durations $`s`$. Hold the numerical duration constant in derivatives around each point. This ordering is important; the duration is not adjusted to the actual unknown temperature within differentiation.

In this limit $`p\to1/2`$, $`\eta\to e^{-s}`$, $`c\to e^{-s/2}`$ and $`\alpha\to0`$. The population Fisher informations satisfy

```math
\vartheta^2 F_{0,\tau_s},\quad
\vartheta^2 F_{1,\tau_s}
\;\longrightarrow\; f(s)=\frac{s^2}{e^{2s}-1}.
```

Indeed $`\vartheta\eta_\theta\to s e^{-s}`$, while $`\vartheta\alpha_\theta\to0`$. Thus $`D_{\tau_s}^{\rm low}\to1-e^{-2s}\gt 0`$ and $`\vartheta^2U_{\tau_s}\to f(s)`$. The stronger classical-feedback bound just proved implies

```math
\limsup_{\vartheta\to0}
\frac{\vartheta^2 I_{\rm cl}(N,0)}{N}
\le\max_{s} f(s).
```

The reverse inequality is attained by the energy-basis experiment at the maximizing duration, using the fixed-duration result. These estimates are per contact and uniform in $`N`$.

For the balanced Bell probe the normalized coherence tends to $`\mathrm{sech}(s/2)`$. With the common tangent $`z=\gamma u/\vartheta^2`$ one obtains

```math
\vartheta^2g_{\tau_s,1/2}(\gamma u/\vartheta^2)
\longrightarrow f(s)+k_s[h(s)-u]^2,
```

where

```math
k_s=\frac{(1+e^{-s})s^2}{8\sinh^2(s/2)},
\qquad h(s)=\tanh(s/2).
```

To verify the coherence term, use $`r_\tau=e^{-\nu\tau}/\sqrt{1+p(1-p)(1-\eta)^2/\eta}`$, the identity following from the two stay probabilities. At fixed duration, $`\vartheta r_{\tau,\theta}\to (s/2)\mathrm{sech}(s/2)\tanh(s/2)`$ and $`\vartheta z r_{\tau,\nu}\to -us\mathrm{sech}(s/2)/2`$. Also $`A,B\to(1+e^{-s})/2`$. Inserting these into $`C_{\tau,1/2}(r_{\tau,\theta}+zr_{\tau,\nu})^2`$ gives the displayed $`k_s`$.

For a fair choice of two scaled durations $`s_1,s_2`$, minimization of the averaged quadratics over $`u`$ gives the limiting achievable quantity

```math
\lim_{\vartheta\to0}\frac{\vartheta^2 I_{\rm Bell}(N,0)}{N}
=\frac{f(s_1)+f(s_2)}{2}
+\frac{k_{s_1}k_{s_2}}{2(k_{s_1}+k_{s_2})}
[h(s_1)-h(s_2)]^2 .
```

This limit follows either by the exact two-setting formula or by convergence of the quadratic coefficients with strictly positive limiting nuisance coefficient. At $`(s_1,s_2)=(0.1,2.5)`$ it is approximately 0.1217645, against the exact leading classical value 0.0451666, for a ratio of approximately 2.6959.

One can make the per-call ratio unbounded in this class of prescribed menus. For fixed large $`L`$ choose $`s_2=L`$ and $`s_1=2L^2e^{-2L}`$. First take the high-temperature limit at that fixed menu, then take $`L\to\infty`$. Both classical coefficients are asymptotic to $`L^2e^{-2L}`$, since $`f(s_1)\sim s_1/2`$. Meanwhile $`k_{s_1}\to1`$, $`k_{s_2}\sim L^2e^{-L}/2`$, and $`h(s_2)-h(s_1)\to1`$. The Bell design therefore attains a ratio to the classical optimum asymptotic to $`e^L/4`$. The menu changes with $`L`$; its durations do not supply arbitrary intermediate durations. This ordered limit claims neither large absolute information at fixed temperature as $`L`$ grows nor a uniform joint limit.

## Interpretation

The finite and limiting comparisons identify a self-calibration mechanism: a common nuisance direction can eliminate ordinary probe coherence at both durations, but the protected reference labels the population transfers, changing the normalized-coherence score. Diversity of that score leaves a nonzero response after nuisance projection. The same setup at a single duration admits no coherent advantage. This is a contact-count result for a stipulated duration menu, not an unconstrained contact-time claim; see [the separate time-only limit](contact-time.md).
