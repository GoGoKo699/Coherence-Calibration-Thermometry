# Scientific account

Can a quantum thermometer's coherent-control advantage survive an unknown coherence-decay rate? **A prescribed menu of durations can restore it without independent calibration even though every fixed duration separately loses it.** The common physical dephasing rate is shared across settings. A two-duration experiment gives information exceeding the all-classical-feedback bound by a factor 2.08, including controllers that retain the sensing probe itself.

For a fixed-duration thermal qubit channel with known population-relaxation model and independently unknown dephasing, the answer is exact: **uncalibrated dephasing eliminates every coherent-control improvement in local scalar thermometry**. The optimal experiment is simply to choose an energy eigenstate as input and measure the output energy. This statement covers arbitrary finite quantum memory, entangled probes, collective readout and adaptive processing between contacts.

An independent calibration record containing classical information about the dephasing parameter restores the quantum contribution according to a sharp information law. For $`N`$ thermal contacts and calibration Fisher information *J*, let $`j=J/N`$. The theorem is

```math
I^*(N,J)=N\max_{0\le w\le 1}
\left[
wF_0+(1-w)F_1+
\frac{C_w r_\theta^2 j}{j+C_w r_d^2}
\right],
```

where the definitions and zero-denominator conventions are given in the [model](model.md). The optimum is attainable with a single protected ancilla per contact, no retained coherent memory **between** contacts, and a scalar score measurement. The information is the inverse of the optimal local unbiased scalar variance at a nominal interior point, not a simultaneous estimation bound for both parameters, and not a global minimax risk.

With a prescribed finite duration menu, an exact new frontier has the form of the minimum over one nuisance direction of the largest directional information among permitted settings. Its attaining experiment uses at most two settings and one protected reference during each contact. An affine Bloch-metric increment bound gives the comparison against retained-sensor classical feedback. If, instead, only total exposure is charged and short resets are free, an exact energy-probe rate again sets the limit.

## Reading route

1. [Model, access and theorem](model.md): fixed-slot thermal channel, population versus coherence information, the resource contract, and the exact statement.
2. [Adaptive converse](adaptive-converse.md): least-favorable temperature/dephasing tangent, Kraus gauge, purification recursion, and inclusion of the paid independent calibration score.
3. [Calibration frontier and attainment](calibration-frontier.md): the scalar minimax reduction, single-contact information matrix, and explicit finite-sample local estimator attaining the bound.
4. [Duration-menu theorem](duration-menu.md): optimization over adaptive duration choices, attainment with two randomized settings, and the origin of the self-calibration term.
5. [Coherent-feedback gap](coherent-feedback-gap.md): the amortized Bloch increment, an outward-certified finite comparison, and the ordered high-temperature family.
6. [Contact-time boundary](contact-time.md): the distinct cost-free reset and semigroup subdivision limit.
7. [Interpretation and matched example](interpretation.md): the calibration-resource consequence, a concrete transmon-scale numerical comparison, and a separately scoped unknown-coupling result.

The common learning route is [here](../learning/MILESTONES.md). Related prior work and verification are documented in [references](../references/RELATED_WORK.md) and [verification](../verification/README.md).
