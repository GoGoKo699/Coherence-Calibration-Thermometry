# Physical meaning of the calibration law

The fixed-duration result concerns a thermal contact called as a channel. The [duration-menu extension](duration-menu.md) changes this resource while keeping the thermalizing semigroup and independently unknown physical rate common to the settings. Quantum control has access to the input probe, the output probe and protected memory, but not to the microscopic bath or any adjustable controls within a contact.

## 1. Why the advantage is conditional

Thermal relaxation influences two different parts of a qubit channel: the energy populations and the off-diagonal coherence. If all relevant noise parameters are known, the changes of both can carry information about temperature. Ancilla-assisted readout can exploit more of this information than an energy measurement.

The independent extra-dephasing parameter changes the relation between the coherence and populations without changing the population probabilities. The nuisance-adjusted objective requires an estimate that is first-order insensitive to changes of that parameter. The [converse](adaptive-converse.md) therefore allows us to select a temperature direction accompanied by a nuisance direction for which the normalized coherence does not change. In this direction a Kraus representation has zero accumulation of derivative cross terms, and the total available information is bounded by the best population experiment.

This is a stronger statement than observing loss of information in one chosen entangled probe: it applies to every allowed adaptive circuit. The optimum is already achievable by whichever of ground preparation and excited preparation produces the larger Bernoulli information.

If the extra-dephasing strength is instead known, including when it is any small positive value, the nuisance direction is unavailable to the converse. The change in information when moving from known to independently unknown dephasing is a change in the estimation task, not a claim that adding a tiny physical noise destroys every calibrated coherent advantage. At exactly zero extra dephasing with a nonnegativity constraint on the unknown parameter, a boundary analysis with one-sided deviations would be needed.

## 2. How much independent calibration is needed?

Write $`F_{\max}=\max(F_0,F_1)`$ and

```math
f(j)=\max_{0\le w\le1}\left[F_w+
\frac{C_w r_\theta^2j}{j+C_w r_d^2}\right],\qquad j=\frac{J}{N}.
```

Several consequences follow immediately.

- At *J* = 0, the effective information per contact equals $`F_{\max}`$.
- Increasing $`j`$ cannot decrease the optimum. For each fixed weight the positive coherence contribution increases toward its calibrated value.
- In the limit $`j\to\infty`$, the optimum approaches the exact calibrated optimum. This follows, for example, from the uniform convergence of the objective on the compact weight interval.
- Any finite calibration satisfies the bound

```math
F_{\max}\le f(j)\le F_{\max}+j\left(\frac{r_\theta}{r_d}\right)^2.
```

The second inequality is obtained by bounding the coherence term by $`j r_\theta^2/r_d^2`$, or by directly choosing the zero-normalized-coherence tangent. Thus *J* = o(*N*) cannot sustain a strictly positive improvement **per contact** at a fixed nominal point. To sustain an excess of at least $`\varepsilon\gt 0`$ where $`r_\theta\ne0`$, calibration must satisfy

```math
J\ge N\varepsilon\left(\frac{r_d}{r_\theta}\right)^2.
```

This is a necessary paid-information budget, not a universal count of calibration experiments or a statement that nuisance-only calibration can be generated from thermal calls for free.

There is also a useful qualitative property of the frontier. For interior stay probabilities, $`C_w`$ is strictly concave in $`w`$, by the second derivative

```math
\frac{d^2C_w}{dw^2}=
-\frac{8A^2B^2}{(wA+(1-w)B)^3(1-r^2)}.
```

For positive finite $`j`$ and nonzero $`r_\theta`$, the coherence term is an increasing concave function of $`C_w`$, and thus the full objective is strictly concave, as it also is in the calibrated limit. If the calibrated optimum is strictly above $`F_{\max}`$, the inward derivative at a best energy endpoint is positive. For every $`j\gt 0`$, that same inward derivative is unchanged, because $`C_w=0`$ at the endpoint and the derivative of the coherence term there with respect to $`C_w`$ equals $`r_\theta^2`$. Hence every nonzero calibration budget gives some strictly positive improvement in that case. The gain is bounded by a constant times $`j`$ as $`j\to0`$; a finite budget per contact never equals the fully calibrated optimum when the latter has a nonzero coherent gain.

## 3. Matched numerical operating point

The comparison with Santos and Nimmrichter's [Genuine advantages of coherent feedback-control in quantum metrology](https://arxiv.org/abs/2612.04655), Eq. (17) and Appendix C, uses their thermometry operating point:

- probe frequency: 5.327 GHz;
- relaxation coupling: 70 kHz for $`\gamma/(2\pi)`$;
- fixed contact duration: 300 ns;
- mean bath occupation: 19.38, corresponding to about 5.08 K.

In the notation of this project, the operating point is $`\theta\approx0.05031242`$, $`\gamma\tau\approx0.13194689`$, and $`\eta\approx0.00526745`$. At no extra dephasing, our calibrated formula gives about 29.0108 information per contact for dimensionless inverse temperature, reproducing their entangled-probe benchmark. Their classical-feedback upper value is about 14.7046 at this point.

To distinguish calibration from physical noise, consider a **single true channel** obtained by additionally setting $`d=0.001`$ in the model. Its populations do not change. The ground- and excited-input information values are approximately 1.06654 and 0.00432819. The optimal robust information rises with independent calibration as follows.

| Calibration FI per thermal contact | Optimal temperature FI per thermal contact |
| ---: | ---: |
| 0 | 1.06654 |
| 0.001 | 3.17091 |
| 0.01 | 14.28098 |
| 0.01108183 | 15.00961 |
| 0.1 | 26.21009 |
| 1 | 28.65232 |
| Exactly known dephasing | 28.95268 |

The value at about 0.01108 calibration information per contact recovers half of the total difference between the unknown-dephasing and calibrated endpoints. These are numerical evaluations of the proved scalar frontier, not experimental data or interval-certified constants. They use Fisher information in the dimensionless coordinates $`\theta`$ and $`d`$; temperature in kelvins or dephasing rate in inverse seconds requires the corresponding square-Jacobian factors.

The calibrated optimum at this small positive dephasing is over 27 times larger than the uncalibrated optimum. This ratio compares two knowledge conditions, **not** two strategies at the same calibration resource. Under the fully unknown-dephasing contract, the all-strategy coherent versus energy-readout advantage ratio is exactly one.

For a second matched check, if the extra-dephasing strength is known, a maximally entangled two-qubit input followed by the measurements onto $`|01\rangle`$, $`|10\rangle`$, and $`(|00\rangle\pm|11\rangle)/\sqrt2`$ has information about 28.8295 at the same positive $`d`$. It exceeds the original classical-feedback upper value by more than a factor of 1.96. The original model's classical upper bound still upper bounds classical strategies with this known additional dephasing: such strategies can be simulated by the original channel followed by a fixed, parameter-independent dephasing map. Parameter-independent phase randomization needs no coherent memory. The calibrated comparison already established in the cited paper is therefore compatible with, and distinct from, the nuisance-robust impossibility theorem.

The numerical scripts and their limitations are described in [verification](../verification/README.md).

## 4. Separate extension: unknown population contact strength

The main frontier assumed that the population law was supplied. A related uncalibrated result can be stated when the relaxation strength is also unknown, but it is not the model in the preceding numerical comparison.

Write $`q=a+b`$ and $`p=a/q`$, with independent interior unknown population strength $`q`$ and independent unknown coherence nuisance. The target is now the scalar equilibrium excited population $`p`$. In the physical Markov model with given gap, the temperature is a monotonic function of this $`p`$; if the relaxation coupling is unknown, the pair $`(p,q)`$ supplies local population coordinates. Require local unbiasedness for $`p`$ with zero derivative along the two nuisance coordinates. Use no independent calibration.

Let

```math
D=(1-p)\sqrt{a(1-a)}+p\sqrt{b(1-b)}.
```

With the same fixed-contact resource contract and independently adjustable coherence preserving $`\lvert r\rvert\lt 1`$, the exact optimal variance is

```math
\mathrm{Var}_0(\widehat p)_{\min}=\frac{D^2}{Nq^2}.
```

For the converse choose a local tangent in the two transition probabilities

```math
\dot a=s\sqrt{a(1-a)},\qquad
\dot b=-s\sqrt{b(1-b)},\qquad s=\frac{q}{D}.
```

It has $`\dot p=((1-p)\dot a-p\dot b)/q=1`$. Choose the independent coherence nuisance so that $`\dot r=0`$. The Kraus-gauge and purification argument is identical to the previous converse, but the population directional Fisher informations both equal $`s^2`$. Hence inverse variance at most $`Ns^2`$.

To attain it, independently choose the ground input with nominal probability

```math
w=\frac{(1-p)\sqrt{a(1-a)}}{D}
```

and the excited input otherwise. Retain the input label; let $`U=1`$ denote ground preparation and $`X=1`$ a transition of the energy. The centered single-call influence at nominal constants is

```math
Z=\frac{(1-p)U(X-a)}{qw}
-\frac{p(1-U)(X-b)}{q(1-w)}.
```

It has mean zero, derivative equal to the differential of $`p`$ with respect to the true transition probabilities, and no dependence on the coherence nuisance. Its variance is $`D^2/q^2`$ by the minimizing weight. The nominally centered estimator $`p_0+N^{-1}\sum_i Z_i`$ has exactly the stated local variance. The randomization uses every call and avoids any divisibility restriction on a finite number of contacts. This extension is still a regular local statement: it does not supply a finite-calibration frontier when multiple nuisances are unknown.

## 5. Duration as an internal calibration resource

At a single duration, a nuisance direction keeping normalized coherence constant suffices for the no-gain theorem. With multiple durations and one shared unknown physical dephasing rate, the normalized-coherence tangent depends on duration. Pooling distinct settings can restore information without a separate calibration record. The [exact menu frontier](duration-menu.md) accounts for all calls and includes arbitrary adaptive choices and protected quantum memory; two settings suffice for attainment.

The [matched comparison](coherent-feedback-gap.md) is stronger than merely beating energy preparation. Its classical upper bound includes arbitrary single-qubit controls and a retained coherent sensing probe with only classical side records. At two prescribed durations the same coherent-reference architecture attains more than twice that bound. This is an information-per-contact statement. The [time-only limit](contact-time.md) explains why free contact subdivision and resets would invalidate the per-call interpretation as a universal time advantage.

## 6. Limits of the interpretation

- The uncertainty is an independently stable, interior nuisance. A supplied functional relationship tying dephasing to temperature is different and may leave useful coherent sensitivity.
- This is a regular local precision theorem, with inputs and estimators fixed at a nominal parameter point. It does not provide a globally unbiased finite-sample estimator or claim a uniform minimax rate over parameter intervals.
- Fresh environments are used for every contact. The fixed-duration frontier, finite duration menu and ideal time-only limit specify distinct resources. The menu theorem assumes one shared physical dephasing rate, not independent unrelated nuisance parameters at each duration. Intermediate pulses inside a microscopic contact, accessible environment measurements, bath memory and extra temperature-dependent probes are not covered.
- The additional calibration record contains only nuisance information and is independent as specified in the model. A real calibration device would need a separate model and accounting of its physical cost. The formula does not count external calibration Fisher information as though it were the same unit as a thermal contact. Duration diversity uses only the charged contacts and does not need this external record in the two-setting separation.
- A nonzero local Fisher-information gain does not by itself guarantee a practical wall-clock, energy or hardware-cost advantage. The exact theorems identify statistical resource laws and attaining circuits. Hardware comparison would need timing overhead, preparation and readout cost, and validity of the Markov approximation on the chosen durations.
